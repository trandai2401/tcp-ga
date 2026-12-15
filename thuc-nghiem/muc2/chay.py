"""Đẩy từng commit của chuỗi lên GitHub, chờ ba cấu hình chạy xong rồi tải kết quả. Chạy lại thì tiếp tục từ chỗ dừng.

    python chay.py <bản sao networkx, nhánh thuc-nghiem> [số commit tối đa của lượt này]
"""
import gzip
import json
import shutil
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from loi import thay

KHO = "trandai2401/networkx"
DONG_TAC_GIA = "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
DAY = Path(__file__).resolve().parent
RA = DAY.parents[1] / "ket-qua" / "muc2" / "tho"


def lenh(*a, cwd=None, lan=8):
    """Chạy một lệnh; lỗi mạng thì thử lại với thời gian chờ tăng dần."""
    for i in range(lan):
        r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        print(f"   thử lại {i + 1}: {' '.join(a[:4])}: {r.stderr.strip()[:160]}", flush=True)
        time.sleep(min(15 * 2 ** i, 300))
    raise SystemExit(f"LỖI: {' '.join(a)}\n{r.stderr}")


def api(duong_dan):
    return json.loads(lenh("gh", "api", f"repos/{KHO}/{duong_dan}"))


def sua_ma(repo, buoc, ds_loi):
    if buoc["viec"] == "dua_loi":
        thay(repo, ds_loi[buoc["loi"]])
    elif buoc["viec"] == "sua_loi":
        thay(repo, ds_loi[buoc["sua"]], nguoc=True)
    else:
        with open(repo / buoc["tep"], "a", encoding="utf-8") as f:
            f.write(f"# Thay đổi không ảnh hưởng đến lỗi, commit {buoc['so']}\n")


def tao_commit(repo, buoc, ds_loi):
    """Tạo và đẩy commit; nếu commit đã có từ lượt trước thì dùng lại."""
    thong_diep = f"Commit {buoc['so']:02d}"
    lenh("git", "checkout", "-q", "--", ".", cwd=repo)
    if lenh("git", "log", "-1", "--format=%s", cwd=repo).strip() != thong_diep:
        sua_ma(repo, buoc, ds_loi)
        lenh("git", "commit", "-q", "-am", thong_diep, "-m", DONG_TAC_GIA, cwd=repo)
    lenh("git", "push", "-q", "origin", "thuc-nghiem", cwd=repo)
    return lenh("git", "rev-parse", "HEAD", cwd=repo).strip()


def cho_xong(run_id):
    while True:
        r = api(f"actions/runs/{run_id}")
        if r["status"] == "completed":
            return r
        time.sleep(15)


def chay_mot(repo, buoc, ds_loi):
    sha = tao_commit(repo, buoc, ds_loi)
    for _ in range(60):
        runs = api(f"actions/runs?head_sha={sha}&event=push")["workflow_runs"]
        if runs:
            break
        time.sleep(5)
    else:
        raise SystemExit(f"LỖI: GitHub không tạo lượt chạy cho {sha}")
    run_id, chay_lai = runs[0]["id"], []
    run = cho_xong(run_id)
    for _ in range(3):
        co = {a["name"] for a in api(f"actions/runs/{run_id}/artifacts?per_page=100")["artifacts"]}
        jobs = api(f"actions/runs/{run_id}/jobs?filter=latest")["jobs"]
        thieu = [j for j in jobs if f"ket-qua-{j['name']}" not in co]
        if not thieu:
            break
        for j in thieu:        # sự cố hạ tầng: chạy lại riêng cấu hình này
            chay_lai.append(j["name"])
            lenh("gh", "run", "rerun", "-R", KHO, "--job", str(j["id"]))
            time.sleep(20)
            run = cho_xong(run_id)
    else:
        raise SystemExit(f"LỖI: commit {buoc['so']} thiếu kết quả sau 3 lần chạy lại")
    tam = RA / f"tam-{buoc['so']:02d}"
    shutil.rmtree(tam, ignore_errors=True)
    lenh("gh", "run", "download", str(run_id), "-R", KHO, "-D", str(tam))
    loi = ds_loi[buoc["loi"]] if buoc["loi"] is not None else None
    tt = {"so": buoc["so"], "viec": buoc["viec"], "loi": buoc["loi"], "sha": sha, "run_id": run_id, "url": run["html_url"],
          "tao_luc": run["created_at"], "chay_lai": chay_lai,
          "trang_thai": [{k: s[k] for k in ("state", "description", "created_at", "context")} for s in api(f"commits/{sha}/statuses")],
          "cong_viec": {j["name"]: {"ket_luan": j["conclusion"], "bat_dau": j["started_at"], "ket_thuc": j["completed_at"],
                                    "buoc": {s["name"]: [s["started_at"], s["completed_at"], s["conclusion"]] for s in j["steps"]}} for j in jobs},
          "van_de": []}
    hong = {}
    for c in "ABC":
        d = tam / f"ket-qua-{c}"
        hong[c] = sorted(json.loads((d / "moc-thoi-gian.json").read_text())["ca_that_bai"])
        (d / "report.xml.gz").write_bytes(gzip.compress((d / "report.xml").read_bytes(), 9, mtime=0))
        (d / "report.xml").unlink()
        if hong[c] != (loi["that_bai"] if loi else []):
            tt["van_de"].append(f"{c}: tập ca thất bại khác dự kiến")
    kho = tam / "ket-qua-C" / "history.sqlite"
    with sqlite3.connect(kho) as db:
        tt["so_lan_trong_kho"] = db.execute("SELECT count(*) FROM runs").fetchone()[0]
    db.close()
    if tt["so_lan_trong_kho"] != buoc["so"]:
        tt["van_de"].append(f"C: kho có {tt['so_lan_trong_kho']} lần chạy, cần {buoc['so']}")
    if [s["state"] for s in tt["trang_thai"]] != ["failure" if hong["C"] else "success"]:
        tt["van_de"].append("C: trạng thái trên commit không đúng")
    shutil.move(kho, RA / "history.sqlite")          # chỉ giữ kho mới nhất, đã gồm mọi lần trước
    (tam / "thong-tin.json").write_text(json.dumps(tt, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tam.rename(RA / f"commit-{buoc['so']:02d}")
    print(f"{time.strftime('%H:%M:%S')} commit {buoc['so']:02d} {buoc['viec']:9s} lỗi={buoc['loi']} hỏng A/B/C="
          f"{'/'.join(str(len(hong[c])) for c in 'ABC')} {'; '.join(tt['van_de']) or 'ổn'}"
          f"{' | chạy lại ' + ','.join(chay_lai) if chay_lai else ''}", flush=True)


def main():
    repo, toi_da = Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 999
    ke_hoach = json.loads((DAY / "chuoi.json").read_text())
    RA.mkdir(parents=True, exist_ok=True)
    con = [b for b in ke_hoach["commit"] if not (RA / f"commit-{b['so']:02d}").exists()]
    for buoc in con[:toi_da]:
        chay_mot(repo, buoc, ke_hoach["loi"])
    print("XONG" if len(con) <= toi_da else f"còn {len(con) - toi_da} commit")


if __name__ == "__main__":
    main()

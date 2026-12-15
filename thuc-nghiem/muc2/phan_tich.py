"""Tính bảng và hình của mức 2 từ ket-qua/muc2/tho. Thước đo: QUY-TRINH.md.

    python phan_tich.py
"""
import gzip
import json
import sqlite3
import statistics as st
import tempfile
from datetime import datetime
from pathlib import Path

from tcp_ga.junit import read_report

GOC = Path(__file__).resolve().parents[2]
RA = GOC / "ket-qua" / "muc2"
BUOC = "Kiểm thử"


def giay(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def doc_xml(tep):
    """[(mã ca, thất bại, thời gian)] theo thứ tự đã chạy, đọc bằng chính hàm của công cụ (bỏ ca bị bỏ qua)."""
    return [(r.name, r.failed, r.duration) for r in read_report(gzip.decompress(tep.read_bytes()))[1]]


def do_thu_tu(ca, thoi_gian=None):
    """TTFF, APFD, APFDc của một lỗi, được phát hiện ở ca thất bại đầu tiên."""
    d = [thoi_gian[m] if thoi_gian else t for m, _, t in ca]
    vt = next((i for i, (_, hong, _) in enumerate(ca) if hong), None)
    if vt is None:
        return None
    truoc, tong, n = sum(d[:vt]), sum(d), len(d)
    return {"vi_tri": vt + 1, "ttff": truoc + d[vt], "apfd": 1 - (vt + 1) / n + 1 / (2 * n), "apfdc": (tong - truoc - d[vt] / 2) / tong}


def mot_commit(thu_muc, ds_loi):
    tt = json.loads((thu_muc / "thong-tin.json").read_text())
    ca = {c: doc_xml(thu_muc / f"ket-qua-{c}" / "report.xml.gz") for c in "ABC"}
    moc = {c: json.loads((thu_muc / f"ket-qua-{c}" / "moc-thoi-gian.json").read_text()) for c in "ABC"}
    chung = {}
    for c in "ABC":
        for m, _, t in ca[c]:
            chung.setdefault(m, []).append(t)
    chung = {m: st.median(v) for m, v in chung.items()}
    h = {"so": tt["so"], "loi": tt["loi"], "viec": tt["viec"], "url": tt["url"], "van_de": tt["van_de"], "chay_lai": tt["chay_lai"],
         "truong_hop": "không lỗi" if tt["loi"] is None else "đầu tiên" if tt["viec"] == "dua_loi" else "chưa sửa"}
    tap = {c: sorted(m for m, _, _ in ca[c]) for c in "ABC"}
    h["cung_tap_ca"] = tap["A"] == tap["B"] == tap["C"]
    for c in "ABC":
        bat_dau, ket_thuc, _ = tt["cong_viec"][c]["buoc"][BUOC]
        t0 = float((thu_muc / f"ket-qua-{c}" / "t0.txt").read_text())
        k = {"so_ca": len(ca[c]), "so_that_bai": sum(x[1] for x in ca[c]), "tong": sum(x[2] for x in ca[c]),
             "buoc_kiem_thu": giay(ket_thuc) - giay(bat_dau), "khoi_dong": moc[c]["xong_thu_thap"] - t0,
             "cho_may": giay(bat_dau) - giay(tt["tao_luc"])}
        if (d := do_thu_tu(ca[c])):
            k.update(d)
            k["ttff_quy_doi"] = do_thu_tu(ca[c], chung)["ttff"]
            k["bao_khi_xong"] = giay(ket_thuc) - giay(tt["tao_luc"])
            k["bao_som"] = moc[c]["that_bai_dau_tien"] - giay(tt["tao_luc"])
            k["phan_hoi"] = k["bao_khi_xong"]
            if c == "C":
                k["phan_hoi"] = min(giay(s["created_at"]) for s in tt["trang_thai"]) - giay(tt["tao_luc"])
        h[c] = k
    return h


def mo_kho(dich):
    """Giải nén kho lịch sử của cấu hình C (bản sau commit cuối) vào `dich`."""
    dich.write_bytes(gzip.decompress((RA / "tho" / "history.sqlite.gz").read_bytes()))


def so(x, n=1):
    return "–" if x is None else f"{x:.{n}f}".replace(".", ",")


def tv(ds):
    return st.median(ds) if ds else None


def main():
    chuoi = json.loads((Path(__file__).parent / "chuoi.json").read_text())
    ds = [mot_commit(p, chuoi["loi"]) for p in sorted((RA / "tho").glob("commit-*"))]
    (RA / "ket-qua.json").write_text(json.dumps(ds, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    o = ["# Số liệu mức 2", "", "Tệp do `phan_tich.py` sinh ra, không sửa tay.", ""]
    o += ["## Bảng 4.8. Trung vị, giây", "", "| Trường hợp | Số commit | Tiêu chí | A | B | C |", "|---|---|---|---|---|---|"]
    ten = [("ttff", "Time to First Failure", 1), ("ttff_quy_doi", "TTFF quy đổi cùng tốc độ máy", 1), ("phan_hoi", "Time to Feedback", 0),
           ("bao_som", "Time to Feedback nếu cả ba đều báo sớm", 0), ("apfd", "APFD", 3), ("apfdc", "APFDc", 3)]
    for th in ("đầu tiên", "chưa sửa"):
        nhom = [h for h in ds if h["truong_hop"] == th]
        for k, t, n in ten:
            o.append(f"| {th} | {len(nhom)} | {t} | " + " | ".join(so(tv([h[c][k] for h in nhom]), n) for c in "ABC") + " |")
    o += ["", "Trung bình:", "", "| Trường hợp | Tiêu chí | A | B | C |", "|---|---|---|---|---|"]
    for th in ("đầu tiên", "chưa sửa"):
        nhom = [h for h in ds if h["truong_hop"] == th]
        for k, t, n in ten:
            o.append(f"| {th} | {t} | " + " | ".join(so(st.mean(h[c][k] for h in nhom) if nhom else None, n) for c in "ABC") + " |")
    o += ["", "## Từng commit có lỗi", "", "Mỗi ô: A / B / C.", "",
          "| Commit | Lỗi | Trường hợp | Số ca thất bại | Vị trí | TTFF quy đổi (giây) | Time to Feedback (giây) |", "|---|---|---|---|---|---|---|"]
    for h in ds:
        if h["loi"] is not None:
            o.append(f"| [{h['so']}]({h['url']}) | {h['loi'] + 1} | {h['truong_hop']} | {h['A']['so_that_bai']} | "
                     + " | ".join(" / ".join(so(h[c][k], n) for c in "ABC") for k, n in (("vi_tri", 0), ("ttff_quy_doi", 2), ("phan_hoi", 0))) + " |")
    o += ["", "## Lỗi đã đưa vào", "", "| Lỗi | Dạng | Vị trí | Sửa | Số ca thất bại |", "|---|---|---|---|---|"]
    for i, l in enumerate(chuoi["loi"]):
        o.append(f"| {i + 1} | {l['dang']} | `{l['tep']}:{l['dong']}` | `{l['sua']}` | {len(l['that_bai'])} |")
    with tempfile.TemporaryDirectory() as tam:
        mo_kho(Path(tam) / "history.sqlite")
        db = sqlite3.connect(Path(tam) / "history.sqlite")
        chay = db.execute("SELECT sort_seconds, record_seconds FROM runs ORDER BY run_id").fetchall()
        w = db.execute("SELECT run_id, w1, w2, w3, w4, w5, w6, w7, fitness, train_seconds FROM weights ORDER BY run_id").fetchall()
        db.close()
    tong = {c: [h[c]["tong"] for h in ds] for c in "ABC"}
    them = [(a or 0) + (b or 0) for a, b in chay]
    o += ["", "## Chi phí và hoạt động", "", "| Tiêu chí | Kết quả |", "|---|---|",
          f"| Sắp xếp, trung vị / lớn nhất | {so(tv([a for a, _ in chay if a is not None]), 2)} / {so(max(a for a, _ in chay if a is not None), 2)} giây |",
          f"| Ghi kết quả, trung vị / lớn nhất | {so(tv([b for _, b in chay if b is not None]), 2)} / {so(max(b for _, b in chay if b is not None), 2)} giây |",
          f"| Hai bước trên so với tổng thời gian các ca | {so(100 * sum(them) / sum(tong['C']), 2)}% |",
          f"| Cập nhật trọng số | {', '.join(so(x[9], 1) for x in w)} giây, sau lần {', '.join(str(x[0]) for x in w)} |",
          f"| Tổng thời gian các ca, trung vị A / B / C | {' / '.join(so(tv(tong[c]), 0) for c in 'ABC')} giây |",
          f"| Tỷ số tổng thời gian C / A cùng commit, trung vị | {so(tv([c / a for a, c in zip(tong['A'], tong['C'])]), 3)} |",
          f"| Commit mà A, B, C thực thi cùng một tập ca | {sum(h['cung_tap_ca'] for h in ds)}/{len(ds)} |",
          f"| Số ca mỗi lần | {min(h['C']['so_ca'] for h in ds)}–{max(h['C']['so_ca'] for h in ds)} |",
          f"| Commit không có vấn đề gì | {sum(not h['van_de'] for h in ds)}/{len(ds)} |",
          f"| Cấu hình phải chạy lại do hạ tầng | {sum(len(h['chay_lai']) for h in ds)} |"]
    for h in ds:
        o += [f"- Commit {h['so']}: {v}" for v in h["van_de"]]
    o += ["", "## Trọng số qua từng lần cập nhật", "", "| Sau lần chạy | x1 | x2 | x3 | x4 | x5 | x6 | x7 | APFDc trên dữ liệu học |", "|---|---|---|---|---|---|---|---|---|"]
    o += [f"| {x[0]} | " + " | ".join(so(v, 2) for v in x[1:8]) + f" | {so(x[8], 3)} |" for x in w]
    (RA / "bang-so-lieu.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("\n".join(o))


if __name__ == "__main__":
    main()

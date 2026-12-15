"""Liệt kê, áp dụng và chọn lỗi đưa vào mã nguồn; tạo chuỗi commit. Quy tắc: QUY-TRINH.md.

    python loi.py ung-vien <networkx> <ban-thu.json> ung-vien.json
    python loi.py ap-dung <networkx> ung-vien.json <mã ứng viên>
    python loi.py chuoi ung-vien.json <thư mục kết quả lọc> chuoi.json <networkx>
"""
import ast
import json
import random
import sys
from pathlib import Path

HAT = 2026
SO_UNG_VIEN = {"điều kiện": 10, "toán tử": 10, "biên": 16}
SO_LOI_MOI_DANG, TOI_DA_THAT_BAI, SO_COMMIT, KHONG_LOI_DAU = 3, 50, 40, 3
SO_SANH = {ast.Eq: ("==", "!=", "điều kiện"), ast.NotEq: ("!=", "==", "điều kiện"),
           ast.Lt: ("<", "<=", "biên"), ast.LtE: ("<=", "<", "biên"),
           ast.Gt: (">", ">=", "biên"), ast.GtE: (">=", ">", "biên")}
CONG_TRU = {ast.Add: ("+", "-", "toán tử"), ast.Sub: ("-", "+", "toán tử")}


def tep_nguon(root):
    return [p for p in sorted((root / "networkx").rglob("*.py"))
            if not {"tests", "drawing"} & set(p.parts) and p.name != "conftest.py"]


def vi_tri(root, tep):
    nguon = tep.read_text(encoding="utf-8")
    dong = nguon.splitlines(keepends=True)
    for n in ast.walk(ast.parse(nguon)):
        if isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in SO_SANH:
            trai, phai, (cu, moi, dang) = n.left, n.comparators[0], SO_SANH[type(n.ops[0])]
        elif isinstance(n, ast.BinOp) and type(n.op) in CONG_TRU:
            trai, phai, (cu, moi, dang) = n.left, n.right, CONG_TRU[type(n.op)]
        elif isinstance(n, ast.BoolOp):
            trai, phai, dang = n.values[0], n.values[1], "điều kiện"
            cu, moi = ("and", "or") if isinstance(n.op, ast.And) else ("or", "and")
        else:
            continue
        if trai.end_lineno != phai.lineno:
            continue
        giua = dong[phai.lineno - 1].encode()[trai.end_col_offset:phai.col_offset].decode()
        if giua.strip() == cu:
            yield {"tep": tep.relative_to(root).as_posix(), "dong": phai.lineno, "dau": trai.end_col_offset,
                   "cuoi": phai.col_offset, "cu": giua, "moi": giua.replace(cu, moi), "dang": dang, "sua": f"{cu} -> {moi}"}


def ung_vien(root, ban_thu):
    da_dung = {(x["file"], x["line"]) for x in json.loads(Path(ban_thu).read_text())}
    tat_ca = [v for p in tep_nguon(root) for v in vi_tri(root, p)]
    random.Random(HAT).shuffle(tat_ca)
    chon, dem = [], dict.fromkeys(SO_UNG_VIEN, 0)
    for v in tat_ca:
        if (v["tep"], v["dong"]) not in da_dung and dem[v["dang"]] < SO_UNG_VIEN[v["dang"]]:
            dem[v["dang"]] += 1
            chon.append({"ma": len(chon) + 1, **v})
    print(f"{len(tat_ca)} vị trí; {len(chon)} ứng viên: {dem}")
    return chon


def thay(root, loi, nguoc=False):
    """Đưa lỗi vào (hoặc sửa lại khi `nguoc`)."""
    tep = Path(root) / loi["tep"]
    dong = tep.read_bytes().splitlines(keepends=True)
    d, (tu, sang) = dong[loi["dong"] - 1], ((loi["moi"], loi["cu"]) if nguoc else (loi["cu"], loi["moi"]))
    tu, dau = tu.encode(), loi["dau"]
    if d[dau:dau + len(tu)] != tu:
        raise SystemExit(f"{loi['tep']}:{loi['dong']} không còn đúng nội dung cần sửa")
    dong[loi["dong"] - 1] = d[:dau] + sang.encode() + d[dau + len(tu):]
    tep.write_bytes(b"".join(dong))


def ly_do_loai(loi, ket_qua):
    """None nếu ứng viên đạt. `ket_qua`: {thứ tự: {"xong": bool, "that_bai": [...]}}."""
    if len(ket_qua) < 2 or not all(k["xong"] for k in ket_qua.values()):
        return "không chạy xong"
    a, b = (sorted(k["that_bai"]) for k in ket_qua.values())
    if a != b:
        return "hai lần chạy cho tập ca thất bại khác nhau"
    if not a:
        return "không ca nào phát hiện"
    return f"{len(a)} ca thất bại, quá {TOI_DA_THAT_BAI}" if len(a) > TOI_DA_THAT_BAI else None


def chuoi(ds, thu_muc, root):
    chon, dem, tep = [], dict.fromkeys(SO_UNG_VIEN, 0), set()
    for v in ds:
        kq = {t: json.loads(p.read_text()) for t in ("macdinh", "tron")
              if (p := Path(thu_muc) / f"loc-{v['ma']}-{t}.json").exists()}
        ly_do = ly_do_loai(v, kq)
        if ly_do is None and v["tep"] in tep:
            ly_do = "tệp đã có lỗi khác"
        if ly_do is None and dem[v["dang"]] == SO_LOI_MOI_DANG:
            ly_do = "đạt, nhưng đã đủ lỗi dạng này"
        v["ket_luan"] = ly_do or "chọn"
        v["so_that_bai"] = len(kq["macdinh"]["that_bai"]) if kq.get("macdinh", {}).get("xong") else None
        if ly_do is None:
            dem[v["dang"]] += 1
            tep.add(v["tep"])
            chon.append({**v, "that_bai": sorted(kq["macdinh"]["that_bai"])})
    if set(dem.values()) != {SO_LOI_MOI_DANG}:
        raise SystemExit(f"chưa đủ lỗi: {dem}")
    rng = random.Random(HAT)
    rng.shuffle(chon)
    ton_tai = [1, 2, 3] * (len(chon) // 3)
    rng.shuffle(ton_tai)
    nghi = [1] * len(chon)
    for _ in range(SO_COMMIT - KHONG_LOI_DAU - sum(ton_tai) - len(chon)):
        nghi[rng.randrange(len(chon))] += 1
    tep_ds = [p.relative_to(root).as_posix() for p in tep_nguon(Path(root))]
    cac_buoc = [{"viec": "chu_thich", "loi": None}] * KHONG_LOI_DAU
    for i, (song, n) in enumerate(zip(ton_tai, nghi)):
        cac_buoc += [{"viec": "dua_loi", "loi": i}] + [{"viec": "chu_thich", "loi": i}] * (song - 1)
        cac_buoc += [{"viec": "sua_loi", "loi": None, "sua": i}] + [{"viec": "chu_thich", "loi": None}] * (n - 1)
    cac_buoc = [{"so": k + 1, **b, **({"tep": rng.choice(tep_ds)} if b["viec"] == "chu_thich" else {})} for k, b in enumerate(cac_buoc)]
    assert len(cac_buoc) == SO_COMMIT
    return {"hat": HAT, "loi": chon, "commit": cac_buoc}


def ghi(tep, du_lieu):
    Path(tep).write_text(json.dumps(du_lieu, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    lenh, *a = sys.argv[1:]
    if lenh == "ung-vien":
        ghi(a[2], ung_vien(Path(a[0]), a[1]))
    elif lenh == "ap-dung":
        thay(a[0], next(v for v in json.loads(Path(a[1]).read_text()) if v["ma"] == int(a[2])))
    elif lenh == "chuoi":
        ds = json.loads(Path(a[0]).read_text())
        ghi(a[2], chuoi(ds, a[1], a[3]))
        ghi(a[0], ds)

"""Phân tích thêm, KHÔNG có trong quy trình chốt trước: cùng lịch sử của cấu hình C, nếu dùng cách sắp xếp khác thì sao?

Phát lại kho lịch sử của C; ở mỗi commit có lỗi, sắp xếp lại bằng từng cách rồi tính TTFF với thời gian quy đổi
(trung vị của ba cấu hình ở cùng commit). Kết quả: ket-qua/muc2/doi-chung.json.
"""
import json
import statistics as st
import tempfile
from pathlib import Path

import numpy as np
from phan_tich import RA, doc_xml, mo_kho
from scipy.stats import wilcoxon

from tcp_ga.engine import replay
from tcp_ga.learner import HAND_WEIGHTS, Params
from tcp_ga.ranking import rank, score
from tcp_ga.store import Store

P = Params(window=20, decay=0.8, every=10, memory=20, budget=500)


def main():
    ds = json.loads((RA / "ket-qua.json").read_text())
    with tempfile.TemporaryDirectory() as tam:
        mo_kho(Path(tam) / "history.sqlite")
        with Store(Path(tam)) as kho:
            past = kho.past_runs()
            w_theo_lan = kho.db.execute("SELECT run_id, w1, w2, w3, w4, w5, w6, w7 FROM weights ORDER BY run_id").fetchall()
    ra = []
    for h in ds:
        if h["loi"] is None:
            continue
        i, d = h["so"], RA / "tho" / f"commit-{h['so']:02d}"
        ca = {c: doc_xml(d / f"ket-qua-{c}" / "report.xml.gz") for c in "ABC"}
        t = {}
        for c in "ABC":
            for m, _, s in ca[c]:
                t.setdefault(m, []).append(s)
        ten = [m for m, _, _ in ca["A"]]
        hong = np.array([x[1] for x in ca["A"]])
        tg = np.array([st.median(t[m]) for m in ten])
        hist, _ = replay(past[:i - 1], P)
        x = hist.features(ten)
        hoc = [r for r in w_theo_lan if r[0] < i]
        w = np.array(hoc[-1][1:]) if hoc else HAND_WEIGHTS
        ngan = np.zeros(7); ngan[4] = -1.0
        ket = np.zeros(7); ket[4] = -1.0; ket[2] = 1.0
        ttff = {}
        for k, v in {"cong_cu": w, "chon_tay": HAND_WEIGHTS, "ca_ngan": ngan, "vua_hong_va_ca_ngan": ket}.items():
            o = rank(score(x, v))
            vt = int(np.flatnonzero(hong[o])[0])
            ttff[k] = [vt + 1, float(tg[o][:vt + 1].sum())]
        ra.append({"so": i, "loi": h["loi"] + 1, "truong_hop": h["truong_hop"], "da_hoc": bool(hoc), "that": [h["C"]["vi_tri"], h["C"]["ttff_quy_doi"]], **ttff})
    (RA / "doi-chung.json").write_text(json.dumps(ra, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for r in ra:
        if r["truong_hop"] == "đầu tiên":
            print(r["so"], "lỗi", r["loi"], "đã học" if r["da_hoc"] else "chọn tay", {k: (v[0], round(v[1], 2)) for k, v in r.items() if isinstance(v, list)})
    for th in ("đầu tiên", "chưa sửa"):
        n = [r for r in ra if r["truong_hop"] == th]
        print(th, {k: (round(st.median(r[k][1] for r in n), 2), round(st.mean(r[k][1] for r in n), 2)) for k in ("that", "cong_cu", "chon_tay", "ca_ngan", "vua_hong_va_ca_ngan")})
    for c in "BC":
        ty = [h[c]["tong"] / h["A"]["tong"] for h in ds]
        print(f"tổng thời gian {c}/A: trung vị {st.median(ty):.3f}, {min(ty):.2f}–{max(ty):.2f}, lớn hơn 1 ở {sum(x > 1 for x in ty)}/40, Wilcoxon p={wilcoxon(np.log(ty)).pvalue:.3f}")


if __name__ == "__main__":
    main()

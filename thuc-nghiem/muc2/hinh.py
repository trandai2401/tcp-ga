"""Hình 4.4: Time to Feedback của ba cấu hình trên từng commit có lỗi."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from phan_tich import RA

MAU = {"A": ("#8a8985", "s", "A: thứ tự mặc định"), "B": ("#eb6834", "^", "B: pytest --ff"), "C": ("#2a78d6", "o", "C: công cụ")}


def main():
    ds = json.loads((RA / "ket-qua.json").read_text())
    nhom = [("Commit đầu tiên có lỗi", [h for h in ds if h["truong_hop"] == "đầu tiên"]),
            ("Lỗi chưa được sửa", [h for h in ds if h["truong_hop"] == "chưa sửa"])]
    plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 10})
    fig, truc = plt.subplots(1, 2, figsize=(8.6, 3.9), sharex=True)
    for ax, (ten, hs) in zip(truc, nhom):
        for y, h in enumerate(hs):
            gt = [h[c]["phan_hoi"] for c in "ABC"]
            ax.plot([min(gt), max(gt)], [y, y], color="#dddcd8", lw=1.5, zorder=1)
            for c in "ABC":
                mau, dau, nhan = MAU[c]
                ax.scatter(h[c]["phan_hoi"], y, s=52, color=mau, marker=dau, edgecolor="white", lw=0.8, zorder=3, label=nhan if y == 0 else None)
        ax.set_yticks(range(len(hs)), [f"Commit {h['so']} (lỗi {h['loi'] + 1})" for h in hs])
        ax.invert_yaxis()
        ax.set_xlim(0, 215)
        ax.set_title(ten, fontsize=10.5, loc="left")
        ax.set_xlabel("Time to Feedback (giây)")
        ax.grid(axis="x", color="#ecebe7", lw=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#c9c8c3")
    h, l = truc[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(RA / "hinh-4-4-phan-hoi.png", dpi=200, facecolor="white")


if __name__ == "__main__":
    main()

"""Kiểm định, lập bảng và vẽ biểu đồ từ kết quả thô của chay.py. Xem QUY-TRINH.md."""
import json

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from mo_phong import DATASETS, RESULTS

NAMES = {"default": "Thứ tự mặc định", "random": "Thứ tự ngẫu nhiên", "failed_first": "Ca vừa thất bại chạy trước",
         "kim_porter": "Phương pháp của Kim & Porter", "hand": "Trọng số chọn tay", "random_search": "Tìm kiếm ngẫu nhiên",
         "fastest": "Ca ngắn chạy trước", "fastest_recent": "Ca ngắn + ca mới thất bại", "ga": "Phương pháp đề xuất (GA)",
         "optimal": "Thứ tự tối ưu (tham khảo)"}
SIMPLE = ["default", "random", "failed_first", "kim_porter"]
SECONDARY = ["hand", "random_search", "fastest", "fastest_recent"]
WEIGHT_NAMES = ["x1 tỷ lệ thất bại", "x2 độ gần thất bại", "x3 vừa thất bại", "x4 thất bại giảm dần",
                "x5 thời gian chạy", "x6 lâu chưa chạy", "x7 ca mới"]


def a12(x, y):
    """Xác suất một giá trị của x lớn hơn một giá trị của y (bằng nhau tính một nửa)."""
    x, y = np.asarray(x)[:, None], np.asarray(y)[None, :]
    return float((x > y).mean() + 0.5 * (x == y).mean())


def holm(p):
    p = np.asarray(p, dtype=float)
    order = np.argsort(p)
    adjusted = np.maximum.accumulate(p[order] * (len(p) - np.arange(len(p))))
    out = np.empty(len(p))
    out[order] = np.minimum(adjusted, 1)
    return out


def load(dataset, suffix=""):
    """Với mỗi phương pháp và mỗi lần chạy CI: trung bình qua các lần lặp."""
    d = pd.read_csv(RESULTS / f"do-{dataset}{suffix}.csv.gz")
    return d, d.groupby(["method", "cycle"])[["apfd", "apfdc", "ttff", "ttff_ratio"]].mean()


def compare(per_cycle, other):
    a, b = per_cycle.loc["ga"].apfdc.to_numpy(), per_cycle.loc[other].apfdc.to_numpy()
    diff = a - b
    rng = np.random.default_rng(0)
    boot = rng.choice(diff, (10_000, len(diff))).mean(axis=1)
    return {"other": other, "diff": diff.mean(), "low": np.quantile(boot, .025), "high": np.quantile(boot, .975),
            "p": float(wilcoxon(a, b).pvalue), "a12": a12(a, b),
            "win": int((diff > 1e-9).sum()), "tie": int((abs(diff) <= 1e-9).sum()), "lose": int((diff < -1e-9).sum())}


def vn(x, digits=3):
    if x and round(x, digits) == 0:      # giữ lại dấu của số rất nhỏ, ví dụ cận dưới −0,0003
        digits = 4
    return f"{x:.{digits}f}".replace(".", ",").replace("-", "−")


def p_text(p):
    return "< 0,001" if p < 0.001 else vn(p)


def effect(a):
    d = abs(a - 0.5)
    return "không đáng kể" if d < .06 else "nhỏ" if d < .14 else "vừa" if d < .21 else "lớn"


def table(header, rows):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def means(data, column):
    return [[NAMES[m]] + [vn(data[d].loc[m][column].mean()) for d in data] for m in NAMES]


def comparison_rows(data, pairs):
    rows = [(d, compare(data[d], m)) for d, m in pairs]
    adjusted = holm([r["p"] for _, r in rows])
    return [[DATASETS[d], NAMES[r["other"]], f"{vn(r['diff'])} [{vn(r['low'])}; {vn(r['high'])}]", p_text(p), vn(r["a12"], 2),
             effect(r["a12"]), f"{r['win']}/{r['tie']}/{r['lose']}"] for (d, r), p in zip(rows, adjusted)]


def best_simple(per_cycle):
    return max(SIMPLE, key=lambda m: per_cycle.loc[m].apfdc.mean())


def main():
    info = {d: json.loads((RESULTS / f"thong-tin-{d}.json").read_text()) for d in DATASETS}
    raw, data, weights = {}, {}, {}
    for d in DATASETS:
        raw[d], data[d] = load(d)
        weights[d] = pd.read_csv(RESULTS / f"trong-so-{d}.csv.gz")
    labels, out = list(DATASETS.values()), []
    say = lambda title, *body: out.append(f"## {title}\n\n" + "\n\n".join(body))

    say("Dữ liệu sau khi gộp dòng trùng", table(
        ["Bộ dữ liệu", "Số ca", "Số lần chạy CI", "Số lượt thực thi sau khi gộp", "Tỷ lệ thất bại", "Lần chạy ở phần đánh giá", "Đánh giá được",
         "Loại: không có thất bại", "Loại: mọi ca đều thất bại", "Loại: dưới 6 ca"],
        [[DATASETS[d], i["tests"], i["cycles"], i["executions"], vn(100 * i["failure_rate"], 2) + "%", i["eval_cycles"], i["eval_usable"],
          int(i["dropped_no_failure"]), int(i["dropped_all_failed"]), int(i["dropped_small"])] for d, i in info.items()]))
    p = {d: i["params"] for d, i in info.items()}
    say("Bảng 4.4. Tham số được chọn", table(
        ["Bộ dữ liệu", "W", "λ", "R", "K", "B", "α (Kim & Porter)", "APFDc trên 20% đầu: thấp nhất / trung vị / cao nhất của 81 tổ hợp"],
        [[DATASETS[d], q["window"], vn(q["decay"], 1), q["every"], q["memory"], q["budget"], vn(q["alpha"], 1),
          " / ".join(vn(q[k]) for k in ("apfdc_min", "apfdc_median", "apfdc_best"))] for d, q in p.items()]))
    say("Bảng 4.5. APFDc trung bình", table(["Phương pháp", *labels], means(data, "apfdc")))
    say("Phụ lục B. APFD trung bình", table(["Phương pháp", *labels], means(data, "apfd")))
    say("TTFF trung bình, tính theo phần của tổng thời gian chạy bộ kiểm thử", table(["Phương pháp", *labels], means(data, "ttff_ratio")))
    header = ["Bộ dữ liệu", "So với", "Chênh lệch APFDc trung bình [KTC 95%]", "p (Wilcoxon, Holm)", "A12", "Mức khác biệt", "Thắng/hòa/thua"]
    say("Bảng 4.6. GA so với phương pháp đơn giản tốt nhất", table(header, comparison_rows(data, [(d, best_simple(data[d])) for d in data])))
    say("GA so với các phương pháp còn lại", table(header, comparison_rows(
        data, [(d, m) for d in data for m in SIMPLE + SECONDARY if m != best_simple(data[d])])))

    rows = []
    for d in data:
        w = weights[d].pivot_table(index=["rep", "seen"], columns="method", values="fitness")
        reps = raw[d][raw[d].method == "ga"].groupby("rep").apfdc.mean()
        rows.append([DATASETS[d], len(w.index.unique("seen")), vn(w.ga.mean(), 4), vn(w.random_search.mean(), 4),
                     f"{100 * (w.ga > w.random_search).mean():.0f}%", vn(data[d].loc["ga"].apfdc.mean(), 4),
                     vn(data[d].loc["random_search"].apfdc.mean(), 4), vn(reps.std(), 4)])
    say("Vai trò của GA: trên dữ liệu học và trên các lần chạy sau đó", table(
        ["Bộ dữ liệu", "Số lần cập nhật", "Dữ liệu học: GA", "Dữ liệu học: ngẫu nhiên", "Số lần GA hơn khi học", "Lần chạy sau: GA",
         "Lần chạy sau: ngẫu nhiên", "Độ lệch chuẩn giữa 30 lần lặp của GA"], rows))
    say("Bảng 4.7. Thời gian tính toán", table(
        ["Bộ dữ liệu", "Sắp xếp một lần chạy CI: trung bình / lớn nhất (mili giây)", "Một lần cập nhật: trung bình / lớn nhất (giây)",
         "Tổng thời gian các ca, trung bình mỗi lần chạy (đơn vị gốc của dữ liệu)"],
        [[DATASETS[d], f"{vn(1000 * i['timing']['sort_mean'], 2)} / {vn(1000 * i['timing']['sort_max'], 2)}",
          f"{vn(i['timing']['update_mean'], 2)} / {vn(i['timing']['update_max'], 2)}", f"{i['suite_mean']:,.0f}".replace(",", ".")]
         for d, i in info.items()]), f"Máy: {info['gsdtsr']['machine']}")
    last = []
    for d in data:
        g = weights[d][weights[d].method == "ga"].copy()
        cols = [f"w{i}" for i in range(1, 8)]
        g[cols] = g[cols].div(g[cols].abs().max(axis=1), axis=0)
        last.append([DATASETS[d], *(vn(v, 2) for v in g[cols].mean())])
    say("Trọng số trung bình do GA tìm được (đã chia cho trọng số lớn nhất)", table(["Bộ dữ liệu", *WEIGHT_NAMES], last))

    if all((RESULTS / f"do-{d}-khong-gop.csv.gz").exists() for d in DATASETS):
        other = {d: load(d, "-khong-gop")[1] for d in DATASETS}
        n = json.loads((RESULTS / "thong-tin-gsdtsr-khong-gop.json").read_text())["reps"]
        say("Độ nhạy: không gộp dòng trùng", f"Số lần lặp: {n} (GSDTSR).", table(["APFDc trung bình", *labels], means(other, "apfdc")),
            table(header, comparison_rows(other, [(d, m) for d in other for m in (best_simple(other[d]), "hand", "random_search")])))
    (RESULTS / "bang-so-lieu.md").write_text("# Số liệu mức 1\n\nTệp do `phan_tich.py` sinh ra, không sửa tay.\n\n" + "\n\n".join(out) + "\n")
    draw(data, weights)
    print("\n\n".join(out))


def draw(data, weights):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 9, "text.color": "#191919",
                         "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#191919"})
    blue, gray, ink = "#257de0", "#c9c9c9", "#191919"

    # Hình 4.2: phân bố APFDc theo từng lần chạy CI
    order = [m for m in NAMES][::-1]
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 4.0), sharey=True, layout="constrained")
    for ax, d in zip(axes, data):
        box = ax.boxplot([data[d].loc[m].apfdc for m in order], orientation="horizontal", widths=0.55, patch_artist=True,
                         showmeans=True, flierprops=dict(marker="o", markersize=2, markerfacecolor="#9c9c9c", markeredgewidth=0, alpha=0.5),
                         meanprops=dict(marker="D", markersize=4, markerfacecolor="white", markeredgecolor=ink, markeredgewidth=0.9),
                         medianprops=dict(color=ink, linewidth=1.4), whiskerprops=dict(color="#9c9c9c"), capprops=dict(color="#9c9c9c"))
        for m, patch in zip(order, box["boxes"]):
            patch.set(facecolor=blue if m == "ga" else gray, edgecolor="none")
        ax.set(title=DATASETS[d], xlim=(-0.02, 1.02), xlabel="APFDc")
        ax.set_yticks(range(1, len(order) + 1), [NAMES[m] for m in order])
        ax.xaxis.grid(True, color="#e8e8e8", linewidth=0.7)
        ax.set_axisbelow(True)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0)
        ax.set_xticks([0, .25, .5, .75, 1], ["0", "0,25", "0,5", "0,75", "1"])
    fig.savefig(RESULTS / "hinh-4-2-apfdc.png", dpi=220)

    # Hình 4.3: trọng số qua các lần cập nhật, trung bình 30 lần lặp
    cmap = LinearSegmentedColormap.from_list("d", ["#ec4647", "#efefef", "#257de0"])
    cols = [f"w{i}" for i in range(1, 8)]
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 2.9), sharey=True, layout="constrained")
    for ax, d in zip(axes, data):
        g = weights[d][weights[d].method == "ga"].copy()
        g[cols] = g[cols].div(g[cols].abs().max(axis=1), axis=0)
        m = g.groupby("seen")[cols].mean()
        image = ax.imshow(m.T, cmap=cmap, vmin=-1, vmax=1, aspect="auto", interpolation="nearest")
        ax.set_yticks(range(7), WEIGHT_NAMES)
        step = max(1, len(m) // 5)
        ax.set_xticks(range(0, len(m), step), m.index[::step])
        ax.set_yticks(np.arange(-.5, 7), minor=True)
        ax.grid(which="minor", axis="y", color="white", linewidth=2)
        ax.tick_params(which="both", length=0)
        ax.spines[:].set_visible(False)
        ax.set(title=DATASETS[d], xlabel="Số lần chạy CI đã qua")
    bar = fig.colorbar(image, ax=axes, shrink=0.9, ticks=[-1, 0, 1])
    bar.ax.set_yticklabels(["−1: xếp sau", "0", "1: xếp trước"])
    bar.outline.set_visible(False)
    fig.savefig(RESULTS / "hinh-4-3-trong-so.png", dpi=220)


if __name__ == "__main__":
    main()

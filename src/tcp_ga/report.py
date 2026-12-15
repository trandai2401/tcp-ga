"""Bảng tóm tắt dạng Markdown, dùng được cho trang kết quả của GitHub Actions."""
import numpy as np

from .engine import DEFAULT, HAND, LEARNED, replay
from .features import FEATURES
from .learner import HAND_WEIGHTS
from .metrics import apfd, apfdc, ttff
from .store import weight_values

MAX_ROWS = 20          # số dòng tối đa của bảng ca thất bại


def number(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


def seconds(value):
    if value is None:
        return "không đo được"
    if value < 1:
        return f"{number(value * 1000, 0 if value >= 0.01 else 1)} ms"
    return f"{number(value, 1)} giây"


def code(text):
    """Mã ca kiểm thử trong một ô của bảng Markdown."""
    fence = "``" if "`" in text else "`"
    pad = " " if fence == "``" else ""
    return f"{fence}{pad}{text.replace('|', chr(92) + '|')}{pad}{fence}"


def _compare(run):
    """Thước đo của (thứ tự đã chạy, thứ tự mặc định). `run` có các ca xếp theo thứ tự mặc định."""
    actual, default = np.argsort(run.position), np.arange(len(run.tests))
    return [(ttff(o, run.failed, run.duration), apfd(o, run.failed), apfdc(o, run.failed, run.duration))
            for o in (actual, default)]


def _reason(x, weights):
    """Hai đặc trưng đưa ca lên cao nhất, tính theo phần điểm hơn mức trung bình của các ca trong lần chạy."""
    parts = x * weights
    best = [j for j in np.argsort(-parts) if parts[j] > 0.005][:2]
    return ", ".join(f"{FEATURES[j][3:]} (+{number(parts[j], 2)})" for j in best) or "không có đặc trưng nào"


def summary(store, config) -> str:
    past = store.past_runs()
    if not past:
        return "## tcp-ga\n\nChưa có lần chạy nào trong kho lịch sử."
    run, info = past[-1], store.run_info(past[-1].run_id)
    learned = store.weights(info["weights_id"]) if info["weights_id"] else None
    weights = HAND_WEIGHTS if learned is None else weight_values(learned)
    ranked = info["ordered_by"] in (HAND, LEARNED)
    n_failed = int(run.failed.sum())

    out = ["## tcp-ga: ưu tiên ca kiểm thử", "",
           f"Lần chạy thứ {run.run_id}" + (f", commit `{info['commit_sha'][:10]}`" if info["commit_sha"] else "")
           + f": {len(run.tests)} ca đã chạy, **{n_failed} ca thất bại**. "
           + (f"Thứ tự: {info['ordered_by']}." if info["ordered_by"] else "Lần chạy này không dùng `--tcp`."), ""]
    if info["not_run"]:
        out += [f"> Lần chạy dừng sớm, còn {info['not_run']} ca chưa chạy. Các số đo chỉ tính trên những ca đã chạy.", ""]

    if n_failed:
        rows = _compare(run)
        if ranked:
            out += ["| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |", "|---|---|---|",
                    f"| Phát hiện lỗi đầu tiên sau | {seconds(rows[0][0])} | {seconds(rows[1][0])} |",
                    f"| APFD | {number(rows[0][1])} | {number(rows[1][1])} |",
                    f"| APFDc | {number(rows[0][2])} | {number(rows[1][2])} |", ""]
        else:
            out += ["| Phát hiện lỗi đầu tiên sau | APFD | APFDc |", "|---|---|---|",
                    f"| {seconds(rows[0][0])} | {number(rows[0][1])} | {number(rows[0][2])} |", ""]
        out += ["Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest."]
        if info["first_failure_seconds"] is not None:
            out += [f"Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện {seconds(info['first_failure_seconds'])} sau khi "
                    f"pytest khởi động. Trạng thái trên commit: {info['status'] or 'không rõ'}."]
        x = None
        if ranked:
            _, runs = replay(past, config.params, {run.run_id})
            x = runs[run.run_id].x
            x = x - x.mean(axis=0)        # đặc trưng mà mọi ca đều như nhau thì không làm đổi thứ tự
        out += ["", "### Ca thất bại", "",
                "| Ca kiểm thử | Vị trí chạy | Vị trí mặc định |" + (" Được đưa lên nhờ (điểm hơn mức trung bình) |" if ranked else ""),
                "|---|---|---|" + ("---|" if ranked else "")]
        failed = sorted(np.flatnonzero(run.failed), key=lambda i: run.position[i])
        for i in failed[:MAX_ROWS]:
            out.append(f"| {code(run.tests[i])} | {run.position[i] + 1} | {i + 1} |"
                       + (f" {_reason(x[i], weights)} |" if ranked else ""))
        if len(failed) > MAX_ROWS:
            out += ["", f"Còn {len(failed) - MAX_ROWS} ca thất bại khác, xem tệp JUnit XML."]
        out.append("")

    latest = store.weights()
    out += ["### Thời gian tính thêm", "", "| Bước | Thời gian |", "|---|---|",
            f"| Sắp xếp (plugin) | {seconds(info['sort_seconds'])} |",
            f"| Ghi kết quả (`record`) | {seconds(info['record_seconds'])} |"]
    if latest and latest["run_id"] == run.run_id:
        out.append(f"| Cập nhật trọng số (`train`) | {seconds(latest['train_seconds'])} |")
    out += [f"| Tổng thời gian của các ca kiểm thử | {seconds(run.duration.sum())} |", ""]

    out += [f"### Trọng số đã dùng ({HAND if learned is None else 'học sau lần chạy thứ ' + str(learned['run_id'])})"
            if ranked else "### Trọng số hiện có", ""]
    shown = weights if ranked or latest is None else weight_values(latest)
    out += ["| Đặc trưng | Trọng số |", "|---|---|"]
    out += [f"| {name} | {'+' if w > 0 else ''}{number(w, 2)} |" for name, w in zip(FEATURES, shown)]
    out += ["", "Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau."]
    if latest and ranked and latest["weights_id"] != info["weights_id"]:
        out.append(f"Từ lần chạy sau sẽ dùng bộ trọng số mới (APFDc trên dữ liệu học: {number(latest['fitness'])}).")

    earlier = [p for p in past if 0 < p.failed.sum() < len(p.tests) and store.run_info(p.run_id)["ordered_by"] in
               (DEFAULT, HAND, LEARNED)]
    if len(earlier) > 1:
        values = np.array([_compare(p) for p in earlier])
        mean, median = values.mean(axis=0), np.median(values[:, :, 0], axis=0)
        out += ["", f"### {len(earlier)} lần chạy có ca thất bại trong kho", "",
                "| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |", "|---|---|---|",
                f"| Phát hiện lỗi đầu tiên, trung vị | {seconds(median[0])} | {seconds(median[1])} |",
                f"| APFD trung bình | {number(mean[0][1])} | {number(mean[1][1])} |",
                f"| APFDc trung bình | {number(mean[0][2])} | {number(mean[1][2])} |"]
    return "\n".join(out)

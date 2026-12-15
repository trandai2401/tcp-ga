"""Thước đo: APFD, APFDc, Time to First Failure (công thức 2.1 và 2.2 trong báo cáo).

Mỗi ca kiểm thử thất bại được coi là một lỗi. `order[j]` là chỉ số của ca chạy ở vị trí thứ j.
"""
import numpy as np


def _failure_positions(order, failed):
    pos = np.flatnonzero(np.asarray(failed, dtype=bool)[order])
    if len(pos) == 0:
        raise ValueError("Không có ca thất bại: APFD, APFDc và TTFF không xác định.")
    return pos


def apfd(order, failed) -> float:
    pos = _failure_positions(order, failed)
    n = len(order)
    return float(1 - (pos + 1).sum() / (n * len(pos)) + 1 / (2 * n))


def apfdc(order, failed, duration) -> float:
    pos = _failure_positions(order, failed)
    d = np.asarray(duration, dtype=float)[order]
    end = np.cumsum(d)                       # thời điểm từng ca chạy xong
    remaining = end[-1] - end[pos] + d[pos] / 2
    return float(remaining.sum() / (len(pos) * end[-1]))


def ttff(order, failed, duration) -> float:
    """Thời gian chạy đến lúc ca thất bại đầu tiên chạy xong (cùng đơn vị với `duration`)."""
    pos = _failure_positions(order, failed)
    return float(np.cumsum(np.asarray(duration, dtype=float)[order])[pos[0]])

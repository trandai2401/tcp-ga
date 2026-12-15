"""Bộ mô phỏng CI: đọc dữ liệu ABB, Google và phát lại lịch sử theo đúng trình tự thời gian."""
import pathlib
from dataclasses import dataclass

import numpy as np
import pandas as pd

from tcp_ga import History, OnlineLearner, Run, apfd, apfdc, rank, score, ttff

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, RESULTS = ROOT / "du-lieu", ROOT / "ket-qua" / "muc1"
DATASETS = {"paintcontrol": "Paint Control", "iofrol": "IOF/ROL", "gsdtsr": "GSDTSR"}
TUNING_SHARE = 0.2


@dataclass(frozen=True)
class Cycle:
    """Dữ liệu thô của một lần chạy CI, theo thứ tự mặc định."""
    cycle: int
    tests: np.ndarray
    failed: np.ndarray
    duration: np.ndarray


def load_cycles(path, merge=True):
    d = pd.read_csv(path, sep=";", usecols=["Name", "Duration", "Verdict", "Cycle"])
    d["position"] = np.arange(len(d))
    if merge:
        d = d.groupby(["Cycle", "Name"], as_index=False).agg(
            Duration=("Duration", "mean"), Verdict=("Verdict", "max"), position=("position", "min"))
    d = d.sort_values(["Cycle", "position"])
    return [Cycle(int(c), g.Name.to_numpy(), g.Verdict.to_numpy(dtype=np.int8), g.Duration.to_numpy(dtype=float))
            for c, g in d.groupby("Cycle", sort=True)]


def split_point(cycles):
    """Số lần chạy CI thuộc phần chọn tham số (20% đầu)."""
    return int(len(cycles) * TUNING_SHARE)


def build_runs(cycles, window, decay):
    """Tính đặc trưng cho từng lần chạy, chỉ từ các lần trước đó."""
    history, runs = History(window=window, decay=decay), []
    for c in cycles:
        runs.append(Run(history.features(c.tests), c.failed, c.duration))
        history.update(c.tests, c.failed, c.duration)
    return runs


def kim_porter_scores(cycles, alpha):
    """P_0 = h_1; P_k = alpha * h_k + (1 - alpha) * P_(k-1). Ca mới có điểm 0."""
    state, scores = {}, []
    for c in cycles:
        scores.append(np.array([state.get(t, 0.0) for t in c.tests]))
        for t, f in zip(c.tests, c.failed):
            state[t] = alpha * f + (1 - alpha) * state[t] if t in state else float(f)
    return scores


def measure(order, run):
    t = ttff(order, run.failed, run.duration)
    return apfd(order, run.failed), apfdc(order, run.failed, run.duration), t, t / run.duration.sum()


def simple_orders(run, kp_score, hand_weights):
    """Thứ tự của các phương pháp không có yếu tố ngẫu nhiên."""
    x = run.x
    fast = 1 - x[:, 4] + x[:, 6]      # ca mới chưa biết thời gian chạy: xếp trước
    return {
        "default": np.arange(len(run.failed)),
        "failed_first": rank(x[:, 2]),
        "kim_porter": rank(kp_score),
        "hand": rank(score(x, hand_weights)),
        "fastest": rank(fast),
        "fastest_recent": rank(fast + x[:, 1]),
        "optimal": np.lexsort((run.duration, -run.failed)),
    }


def replay(runs, params, search, rng, start=0):
    """Phát lại toàn bộ lịch sử với trọng số tự cập nhật; đo từ lần chạy thứ `start`."""
    learner, rows = OnlineLearner(params, rng, search), []
    for i, run in enumerate(runs):
        if i >= start and run.usable:
            rows.append((i, *measure(rank(score(run.x, learner.weights)), run)))
        learner.observe(run)           # chỉ học sau khi đã sắp xếp và đo
    return rows, learner.updates

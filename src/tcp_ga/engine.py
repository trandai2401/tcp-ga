"""Nối phần lõi với kho lịch sử: sắp xếp danh sách ca và cập nhật trọng số."""
import time
from dataclasses import dataclass

import numpy as np

from .features import History
from .learner import HAND_WEIGHTS
from .ranking import rank_grouped, score
from .search import Run, genetic_search
from .store import Store, weight_values

DEFAULT, HAND, LEARNED = "mặc định", "trọng số chọn tay", "trọng số học được"


@dataclass(frozen=True)
class Order:
    indices: list               # indices[j] là vị trí mặc định của ca chạy thứ j
    ordered_by: str
    weights_id: int | None = None


def replay(past, params, wanted=()):
    """Phát lại lịch sử. Trả về History và {run_id: Run} của các lần chạy trong `wanted`.

    Đặc trưng của một lần chạy được tính trước khi ghi kết quả của chính nó.
    """
    history, runs = History(window=params.window, decay=params.decay), {}
    for p in past:
        if p.run_id in wanted:
            runs[p.run_id] = Run(history.features(p.tests), p.failed, p.duration)
        history.update(p.tests, p.failed, p.duration)
    return history, runs


def order_tests(folder, names, config, group_names=None) -> Order:
    """Sắp xếp `names` (mã ca trong JUnit XML). Chưa có lịch sử thì giữ thứ tự mặc định."""
    try:
        store = Store(folder)
    except FileNotFoundError:
        return Order(list(range(len(names))), DEFAULT)
    with store:
        past, learned = store.past_runs(), store.weights()
    if not past:
        return Order(list(range(len(names))), DEFAULT)
    history, _ = replay(past, config.params)
    weights = HAND_WEIGHTS if learned is None else weight_values(learned)
    order = rank_grouped(score(history.features(names), weights), group_names or names, config.groups).tolist()
    if sorted(order) != list(range(len(names))):
        raise RuntimeError("danh sách sau khi sắp xếp không đủ ca kiểm thử")
    return Order(order, HAND, None) if learned is None else Order(order, LEARNED, learned["weights_id"])


def train(store, config, force=False):
    """Tìm bộ trọng số mới nếu đến lúc (hoặc `force`). Trả về (đã cập nhật hay chưa, lời giải thích)."""
    params, past, last = config.params, store.past_runs(), store.weights()
    if not past:
        return False, "Kho lịch sử còn trống."
    since = past[-1].run_id - (last["run_id"] if last else 0)
    if since < params.every and not force:
        return False, f"Chưa đến lượt cập nhật trọng số ({since}/{params.every} lần chạy)."
    usable = [p.run_id for p in past if Run(None, p.failed, p.duration).usable][-params.memory:]
    needed = min(params.min_failed_runs, params.memory)
    if len(usable) < needed:
        return False, f"Chưa đủ dữ liệu để học: {len(usable)}/{needed} lần chạy có ca thất bại dùng được."
    start = time.perf_counter()
    _, runs = replay(past, params, set(usable))
    current = HAND_WEIGHTS if last is None else weight_values(last)
    rng = np.random.default_rng([config.seed, past[-1].run_id])
    weights, value = genetic_search(list(runs.values()), current, params.budget, rng)
    seconds = time.perf_counter() - start
    store.add_weights(past[-1].run_id, weights, value, seconds)
    return True, f"Đã cập nhật trọng số từ {len(usable)} lần chạy có ca thất bại, trong {seconds:.1f} giây."

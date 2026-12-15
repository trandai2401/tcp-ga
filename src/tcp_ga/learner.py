"""Cập nhật trọng số định kỳ trong quá trình sử dụng (mục 2.5 trong báo cáo)."""
import time
from collections import deque
from dataclasses import dataclass

import numpy as np

from .search import genetic_search

# Trọng số chọn tay, dùng khi chưa đủ dữ liệu để học: ưu tiên ca vừa thất bại, rồi đến ca chạy nhanh.
# Chốt ngày 15/12/2026, trước khi chạy thực nghiệm chính thức; không chỉnh theo kết quả.
HAND_WEIGHTS = np.array([0.5, 0.8, 1.0, 0.5, -0.3, 0.1, 0.5])


@dataclass(frozen=True)
class Params:
    window: int = 10        # W
    decay: float = 0.8      # lambda
    every: int = 10         # R: số lần chạy CI giữa hai lần cập nhật
    memory: int = 20        # K: học trên tối đa K lần chạy gần nhất có ca thất bại
    budget: int = 500       # B: số lượt đánh giá hàm thích nghi
    min_failed_runs: int = 5  # bắt đầu học khi có ít nhất chừng này lần chạy có ca thất bại


class OnlineLearner:
    """Giữ bộ trọng số hiện tại; gọi `observe()` sau mỗi lần chạy CI."""

    def __init__(self, params: Params, rng, search=genetic_search, weights=HAND_WEIGHTS):
        self.params, self.rng, self.search = params, rng, search
        self.weights = np.array(weights, dtype=float)
        self.train = deque(maxlen=params.memory)
        self.since_update = 0
        self.updates = []           # (số lần chạy CI đã qua, trọng số, thích nghi, số giây)
        self.seen = 0

    def observe(self, run) -> bool:
        """Ghi nhận một lần chạy đã xong. Trả về True nếu trọng số vừa được cập nhật."""
        self.seen += 1
        self.since_update += 1
        if run.usable:
            self.train.append(run)
        needed = min(self.params.min_failed_runs, self.params.memory)
        if self.since_update < self.params.every or len(self.train) < needed:
            return False
        start = time.perf_counter()
        self.weights, value = self.search(list(self.train), self.weights, self.params.budget, self.rng)
        self.updates.append((self.seen, self.weights.copy(), value, time.perf_counter() - start))
        self.since_update = 0
        return True

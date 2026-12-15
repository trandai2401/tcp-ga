"""Bảy đặc trưng lấy từ lịch sử kiểm thử (Bảng 2.1 trong báo cáo).

Cách dùng bắt buộc theo thứ tự: gọi `features()` cho lần chạy hiện tại TRƯỚC, rồi mới `update()`
bằng kết quả của lần đó. Nhờ vậy đặc trưng không bao giờ chứa kết quả của chính lần đang sắp xếp.
"""
from collections import deque
from dataclasses import dataclass, field

import numpy as np

FEATURES = (
    "x1 tỷ lệ thất bại gần đây",
    "x2 độ gần của lần thất bại cuối",
    "x3 vừa thất bại",
    "x4 số lần thất bại có giảm dần",
    "x5 thời gian chạy",
    "x6 lâu chưa chạy",
    "x7 ca mới",
)


@dataclass
class _TestState:
    recent: deque                  # kết quả W lần chạy gần nhất (1 = thất bại)
    since_fail: int | None = None  # số lần chạy kể từ lần thất bại cuối; None nếu chưa từng thất bại
    decayed: float = 0.0           # tổng lambda^a
    duration: float = 0.0          # thời gian chạy lần gần nhất
    last_run: int = 0              # số thứ tự lần chạy CI gần nhất có ca này


@dataclass
class History:
    window: int = 10               # W
    decay: float = 0.8             # lambda
    runs: int = 0                  # số lần chạy CI đã ghi
    _tests: dict = field(default_factory=dict)

    def features(self, test_ids) -> np.ndarray:
        """Ma trận n x 7, mọi giá trị nằm trong khoảng 0 đến 1."""
        x = np.zeros((len(test_ids), 7))
        for i, name in enumerate(test_ids):
            s = self._tests.get(name)
            if s is None:
                x[i, 6] = 1.0
                continue
            x[i, 0] = sum(s.recent) / len(s.recent)
            x[i, 1] = 0.0 if s.since_fail is None else 1 / (1 + s.since_fail)
            x[i, 2] = s.recent[-1]
            x[i, 3] = s.decayed
            x[i, 4] = s.duration
            x[i, 5] = self.runs - s.last_run
        for j in (3, 4, 5):        # chia cho giá trị lớn nhất trong lần chạy hiện tại
            top = x[:, j].max(initial=0.0)
            if top > 0:
                x[:, j] /= top
        return x

    def update(self, test_ids, failed, duration) -> None:
        """Ghi kết quả của một lần chạy CI."""
        for name, f, d in zip(test_ids, failed, duration):
            s = self._tests.get(name)
            if s is None:
                s = self._tests[name] = _TestState(deque(maxlen=self.window))
            f = int(bool(f))
            s.recent.append(f)
            if f:
                s.since_fail = 0
            elif s.since_fail is not None:
                s.since_fail += 1
            s.decayed = s.decayed * self.decay + f
            s.duration = float(d)
            s.last_run = self.runs
        self.runs += 1

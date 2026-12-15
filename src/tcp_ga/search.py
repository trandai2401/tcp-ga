"""Tìm bộ trọng số: giải thuật di truyền (pymoo) và tìm kiếm ngẫu nhiên để đối chứng.

Hàm thích nghi là APFDc trung bình trên các lần chạy CI dùng để học (công thức 2.4).
"""
from dataclasses import dataclass

import numpy as np

N_FEATURES = 7
POP_SIZE = 25
N_VARIANTS = 9        # số biến thể nhỏ của bộ trọng số đang dùng trong quần thể đầu
VARIANT_SD = 0.15


@dataclass(frozen=True)
class Run:
    """Một lần chạy CI: đặc trưng (chỉ từ các lần trước), kết quả và thời gian chạy."""
    x: np.ndarray
    failed: np.ndarray
    duration: np.ndarray

    @property
    def usable(self) -> bool:
        """Lần chạy có phân biệt được thứ tự tốt, xấu: từ 6 ca, có ca thất bại và có ca đạt."""
        return len(self.failed) >= 6 and 0 < int(self.failed.sum()) < len(self.failed)


def fitness(population, runs) -> np.ndarray:
    """APFDc trung bình của từng bộ trọng số (mỗi dòng của `population`)."""
    population = np.atleast_2d(population)
    total = np.zeros(len(population))
    for r in runs:
        order = np.argsort(-(r.x @ population.T), axis=0, kind="stable")
        d, f = r.duration[order], r.failed[order].astype(bool)
        end = np.cumsum(d, axis=0)
        total += np.where(f, end[-1] - end + d / 2, 0.0).sum(axis=0) / (f.sum(axis=0) * end[-1])
    return total / len(runs)


def genetic_search(runs, current, budget, rng):
    """Trả về (trọng số tốt nhất, giá trị thích nghi). Có khởi động ấm từ `current`."""
    from pymoo.algorithms.soo.nonconvex.ga import GA
    from pymoo.core.problem import Problem
    from pymoo.operators.crossover.sbx import SBX
    from pymoo.operators.mutation.pm import PM
    from pymoo.optimize import minimize

    class WeightProblem(Problem):
        def __init__(self):
            super().__init__(n_var=N_FEATURES, n_obj=1, xl=-1.0, xu=1.0)

        def _evaluate(self, x, out, *args, **kwargs):
            out["F"] = -fitness(x, runs)[:, None]      # pymoo tìm giá trị nhỏ nhất

    current = np.asarray(current, dtype=float)
    variants = np.clip(current + rng.normal(0, VARIANT_SD, (N_VARIANTS, N_FEATURES)), -1, 1)
    others = rng.uniform(-1, 1, (POP_SIZE - 1 - N_VARIANTS, N_FEATURES))
    result = minimize(
        WeightProblem(),
        GA(pop_size=POP_SIZE, sampling=np.vstack([current, variants, others]),
           crossover=SBX(prob=0.9, eta=15), mutation=PM(eta=20)),
        ("n_eval", budget), seed=int(rng.integers(2**31)), verbose=False)
    return np.asarray(result.X, dtype=float), float(-result.F[0])


def random_search(runs, current, budget, rng):
    """Cùng ngân sách, cùng có bộ trọng số đang dùng; các bộ còn lại lấy ngẫu nhiên đều."""
    candidates = np.vstack([current, rng.uniform(-1, 1, (budget - 1, N_FEATURES))])
    values = np.concatenate([fitness(candidates[i:i + POP_SIZE], runs) for i in range(0, budget, POP_SIZE)])
    best = int(values.argmax())
    return candidates[best], float(values[best])

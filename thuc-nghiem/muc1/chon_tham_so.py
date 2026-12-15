"""Chọn W, lambda, R, K và alpha chỉ trên 20% lần chạy CI đầu tiên. Xem QUY-TRINH.md."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "1")
import itertools
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from mo_phong import DATA, DATASETS, RESULTS, build_runs, kim_porter_scores, load_cycles, measure, replay, split_point
from tcp_ga import Params, genetic_search, rank

GRID = {"window": (5, 10, 20), "decay": (0.6, 0.8, 0.9), "every": (5, 10, 20), "memory": (10, 20, 40)}
ALPHAS = [round(0.1 * i, 1) for i in range(1, 10)]
SEEDS, BUDGET = 5, 500
_cycles, _cache = None, {}


def _init(dataset):
    global _cycles
    cycles = load_cycles(DATA / f"{dataset}.csv")
    _cycles = cycles[:split_point(cycles)]      # phần đánh giá không bao giờ được đưa vào đây


def _job(config):
    window, decay, every, memory, seed = config
    if (window, decay) not in _cache:
        _cache.clear()
        _cache[window, decay] = build_runs(_cycles, window, decay)
    params = Params(window, decay, every, memory, BUDGET)
    rows, updates = replay(_cache[window, decay], params, genetic_search, np.random.default_rng(seed))
    return (*config, np.mean([r[2] for r in rows]), len(rows), len(updates))


def tune(dataset, jobs=8):
    start = time.time()
    configs = [(*c, s) for c in itertools.product(*GRID.values()) for s in range(SEEDS)]
    with ProcessPoolExecutor(jobs, initializer=_init, initargs=(dataset,)) as pool:
        raw = list(pool.map(_job, configs, chunksize=SEEDS))
    table = pd.DataFrame(raw, columns=[*GRID, "seed", "apfdc", "cycles", "updates"])
    table.to_csv(RESULTS / f"chon-tham-so-{dataset}.csv", index=False)
    mean = table.groupby(list(GRID), as_index=False).apfdc.mean()
    mean["key"] = mean.apfdc.round(12)
    best = mean.sort_values(["key", "every", "memory"], ascending=[False, False, True]).iloc[0]

    _init(dataset)
    runs = build_runs(_cycles, 10, 0.8)
    kp = {a: float(np.mean([measure(rank(s), r)[1] for s, r in zip(kim_porter_scores(_cycles, a), runs) if r.usable]))
          for a in ALPHAS}
    alpha = max(ALPHAS, key=kp.get)
    chosen = {"window": int(best.window), "decay": float(best.decay), "every": int(best.every),
              "memory": int(best.memory), "budget": BUDGET, "alpha": alpha,
              "tuning_cycles": len(_cycles), "tuning_usable": int(table.cycles.iloc[0]),
              "apfdc_best": float(best.apfdc), "apfdc_min": float(mean.apfdc.min()), "apfdc_median": float(mean.apfdc.median()),
              "kim_porter": kp}
    print(DATASETS[dataset], f"{time.time() - start:.0f}s", json.dumps(chosen), flush=True)
    for name in GRID:
        print("   ", name, mean.groupby(name).apfdc.mean().round(4).to_dict(), flush=True)
    return chosen


if __name__ == "__main__":
    RESULTS.mkdir(parents=True, exist_ok=True)
    path = RESULTS / "tham-so.json"
    result = json.loads(path.read_text()) if path.exists() else {}
    for dataset in sys.argv[1:] or DATASETS:
        result[dataset] = tune(dataset)
        path.write_text(json.dumps(result, indent=2, ensure_ascii=False))

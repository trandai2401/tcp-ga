"""Chạy chính thức mức 1 với tham số đã chọn. Kết quả thô ghi vào ket-qua/muc1/."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "1")
import argparse
import json
import platform
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from mo_phong import (DATA, DATASETS, RESULTS, build_runs, kim_porter_scores, load_cycles, measure, replay,
                      simple_orders, split_point)
from tcp_ga import HAND_WEIGHTS, History, Params, genetic_search, random_search, rank, score

SEARCH = {"ga": genetic_search, "random_search": random_search}
COLUMNS = ["method", "rep", "cycle", "apfd", "apfdc", "ttff", "ttff_ratio"]
_runs = _cycles = _params = _start = None


def _init(dataset, merge, chosen):
    global _runs, _cycles, _params, _start
    _cycles = load_cycles(DATA / f"{dataset}.csv", merge)
    _params = Params(chosen["window"], chosen["decay"], chosen["every"], chosen["memory"], chosen["budget"])
    _runs, _start = build_runs(_cycles, _params.window, _params.decay), split_point(_cycles)


def _job(task):
    method, rep = task
    rng = np.random.default_rng([rep, sorted([*SEARCH, "random"]).index(method)])
    if method == "random":
        rows = [(i, *measure(rng.permutation(len(r.failed)), r)) for i, r in enumerate(_runs) if i >= _start and r.usable]
        return [(method, rep, _cycles[i].cycle, *m) for i, *m in rows], []
    rows, updates = replay(_runs, _params, SEARCH[method], rng, _start)
    return ([(method, rep, _cycles[i].cycle, *m) for i, *m in rows],
            [(method, rep, seen, *w, value) for seen, w, value, _ in updates])


def timing():
    """Đo thời gian tính toán trong một tiến trình duy nhất, không chạy song song."""
    history, sort_times = History(_params.window, _params.decay), []
    for c in _cycles:
        t = time.perf_counter()
        rank(score(history.features(c.tests), HAND_WEIGHTS))
        sort_times.append(time.perf_counter() - t)
        history.update(c.tests, c.failed, c.duration)
    _, updates = replay(_runs, _params, genetic_search, np.random.default_rng(0))
    return {"sort_mean": np.mean(sort_times[_start:]), "sort_max": max(sort_times[_start:]),
            "update_mean": np.mean([u[3] for u in updates]), "update_max": max(u[3] for u in updates), "updates": len(updates)}


def main(dataset, reps, jobs, merge):
    chosen = json.loads((RESULTS / "tham-so.json").read_text())[dataset]
    started = time.time()
    _init(dataset, merge, chosen)
    evaluated = [(i, r) for i, r in enumerate(_runs) if i >= _start and r.usable]
    kp = kim_porter_scores(_cycles, chosen["alpha"])
    rows = [(m, 0, _cycles[i].cycle, *measure(o, r)) for i, r in evaluated
            for m, o in simple_orders(r, kp[i], HAND_WEIGHTS).items()]
    weights = []
    tasks = [(m, rep) for m in ("random", *SEARCH) for rep in range(reps)]
    with ProcessPoolExecutor(jobs, initializer=_init, initargs=(dataset, merge, chosen)) as pool:
        for r, w in pool.map(_job, tasks):
            rows += r
            weights += w
    suffix = "" if merge else "-khong-gop"
    pd.DataFrame(rows, columns=COLUMNS).to_csv(RESULTS / f"do-{dataset}{suffix}.csv.gz", index=False)
    pd.DataFrame(weights, columns=["method", "rep", "seen", *(f"w{i}" for i in range(1, 8)), "fitness"]).to_csv(
        RESULTS / f"trong-so-{dataset}{suffix}.csv.gz", index=False)
    later = _runs[_start:]
    info = {
        "dataset": dataset, "merge": merge, "reps": reps, "params": chosen,
        "executions": int(sum(len(r.failed) for r in _runs)), "tests": len({t for c in _cycles for t in c.tests}),
        "cycles": len(_runs), "failure_rate": float(sum(r.failed.sum() for r in _runs) / sum(len(r.failed) for r in _runs)),
        "eval_cycles": len(later), "eval_usable": len(evaluated),
        "dropped_no_failure": sum(r.failed.sum() == 0 for r in later),
        "dropped_all_failed": sum(0 < r.failed.sum() == len(r.failed) for r in later),
        "dropped_small": sum(0 < r.failed.sum() < len(r.failed) < 6 for r in later),
        "suite_mean": float(np.mean([r.duration.sum() for r in later])),
        "timing": timing() if merge else None, "wall_seconds": time.time() - started,
        "machine": f"{platform.platform()}, {os.cpu_count()} nhân, Python {platform.python_version()}",
    }
    (RESULTS / f"thong-tin-{dataset}{suffix}.json").write_text(json.dumps(info, indent=2, ensure_ascii=False, default=float))
    print(f"{DATASETS[dataset]} gộp={merge}: {len(evaluated)} lần chạy CI được đánh giá, {time.time() - started:.0f} giây", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("datasets", nargs="*", default=list(DATASETS))
    p.add_argument("--reps", type=int, default=30)
    p.add_argument("--jobs", type=int, default=8)
    p.add_argument("--khong-gop", action="store_true", help="phân tích độ nhạy: giữ nguyên các dòng trùng")
    a = p.parse_args()
    for name in a.datasets:
        main(name, a.reps, a.jobs, not a.khong_gop)

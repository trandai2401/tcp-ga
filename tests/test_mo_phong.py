import numpy as np
import pytest

from mo_phong import Cycle, build_runs, kim_porter_scores, load_cycles, replay, simple_orders, split_point
from tcp_ga import HAND_WEIGHTS, Params, apfdc, random_search


def make_cycles(n=40, tests=15, seed=0):
    r = np.random.default_rng(seed)
    out = []
    for c in range(n):
        t = np.sort(r.choice(tests, int(r.integers(7, tests + 1)), replace=False))
        out.append(Cycle(c + 1, t, (r.random(len(t)) < 0.25).astype(np.int8), r.random(len(t)) + 0.1))
    return out


def test_khong_dung_ket_qua_cua_lan_hien_tai_hay_tuong_lai():
    """Đổi toàn bộ kết quả từ lần chạy thứ 20 trở đi: đặc trưng đến hết lần 20 không được đổi."""
    a = make_cycles()
    b = a[:20] + [Cycle(c.cycle, c.tests, 1 - c.failed, c.duration * 100) for c in a[20:]]
    ra, rb = build_runs(a, 10, 0.8), build_runs(b, 10, 0.8)
    for i in range(21):
        assert (ra[i].x == rb[i].x).all()
    assert any((ra[i].x != rb[i].x).any() for i in range(21, 40))
    ka, kb = kim_porter_scores(a, 0.5), kim_porter_scores(b, 0.5)
    assert all((ka[i] == kb[i]).all() for i in range(21))


def test_phuong_phap_hoc_cung_khong_nhin_truoc():
    a = make_cycles()
    b = a[:20] + [Cycle(c.cycle, c.tests, np.roll(c.failed, 1), c.duration) for c in a[20:]]
    p = Params(every=3, memory=10, budget=50)
    rows = [replay(build_runs(c, 10, 0.8), p, random_search, np.random.default_rng(0))[0] for c in (a, b)]
    before = [[r for r in x if r[0] < 20] for x in rows]
    assert before[0] == before[1] and len(before[0]) > 10


def test_thu_tu_toi_uu_khong_kem_thu_tu_nao():
    r = np.random.default_rng(0)
    for run in build_runs(make_cycles(), 10, 0.8):
        if run.usable:
            best = apfdc(simple_orders(run, np.zeros(len(run.failed)), HAND_WEIGHTS)["optimal"], run.failed, run.duration)
            assert all(apfdc(r.permutation(len(run.failed)), run.failed, run.duration) <= best + 1e-12 for _ in range(100))


def test_moi_phuong_phap_tra_ve_du_so_ca():
    for run in build_runs(make_cycles(), 10, 0.8):
        for order in simple_orders(run, np.zeros(len(run.failed)), HAND_WEIGHTS).values():
            assert sorted(order) == list(range(len(run.failed)))


def test_kim_porter_tinh_tay():
    cycles = [Cycle(i, np.array([7]), np.array([f]), np.ones(1)) for i, f in enumerate([1, 0, 1])]
    assert [s[0] for s in kim_porter_scores(cycles + cycles[:1], 0.4)] == pytest.approx([0, 1, .6, .76])


def test_gop_dong_trung(tmp_path):
    f = tmp_path / "a.csv"
    f.write_text("Id;Name;Duration;Verdict;Cycle\n1;5;10;0;1\n2;3;4;0;1\n3;5;20;1;1\n4;3;4;0;2\n")
    c = load_cycles(f)
    assert len(c) == 2 and c[0].tests.tolist() == [5, 3] and c[0].failed.tolist() == [1, 0] and c[0].duration.tolist() == [15, 4]
    assert len(load_cycles(f, merge=False)[0].tests) == 3


def test_chia_20_phan_tram():
    assert split_point(range(352)) == 70

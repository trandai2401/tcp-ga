import numpy as np
import pytest

from tcp_ga import (HAND_WEIGHTS, History, OnlineLearner, Params, Run, apfd, apfdc, fitness, genetic_search,
                    random_search, rank, score, ttff)
from tcp_ga.search import N_FEATURES


def random_runs(n_runs=12, n_tests=40, seed=0):
    r = np.random.default_rng(seed)
    return [Run(r.random((n_tests, 7)), (r.random(n_tests) < 0.2).astype(int), r.random(n_tests) + 0.01)
            for _ in range(n_runs)]


# ---- Thước đo, so với ví dụ tính tay trong báo cáo ----

def test_apfd_vi_du_5_ca():
    failed = [0, 0, 0, 1, 0]
    assert apfd(np.arange(5), failed) == pytest.approx(0.3)
    assert apfd(np.array([3, 0, 1, 2, 4]), failed) == pytest.approx(0.9)


def test_apfdc_bang_apfd_khi_thoi_gian_bang_nhau():
    r = np.random.default_rng(1)
    for _ in range(50):
        n = int(r.integers(2, 30))
        failed = r.random(n) < 0.3
        failed[0] = True
        order = r.permutation(n)
        assert apfdc(order, failed, np.full(n, 7.0)) == pytest.approx(apfd(order, failed))


def test_khong_co_ca_that_bai_thi_bao_loi():
    with pytest.raises(ValueError):
        apfdc(np.arange(3), [0, 0, 0], [1, 1, 1])


def test_vi_du_minh_hoa_muc_2_3_3():
    """Bảng 2.2: bốn ca A, B, C, D sau 10 lần chạy."""
    h = History(window=10, decay=0.8)
    b = [0, 0, 0, 1, 0, 0, 0, 0, 0, 0]        # thất bại cách lần gần nhất 6 lần
    c = [0, 0, 0, 0, 0, 1, 1, 0, 0, 1]        # a = 4, 3 và 0
    for i in range(10):
        h.update("ABC", [0, b[i], c[i]], [20, 30, 10])
    x = h.features("ABCD")
    expected = [[0, 0, 0, 0, .667, 1, 0], [.1, .143, 0, .136, 1, 1, 0], [.3, 1, 1, 1, .333, 1, 0], [0, 0, 0, 0, 0, 0, 1]]
    assert x == pytest.approx(np.array(expected), abs=5e-4)
    s = score(x, [.6, .8, .5, .3, -.4, .1, .2])
    assert s == pytest.approx([-.167, -.085, 1.747, .2], abs=5e-4)
    order, failed, duration = rank(s), [0, 0, 1, 0], [20, 30, 10, 5]
    assert "".join("ABCD"[i] for i in order) == "CDBA"
    default = np.arange(4)
    assert (ttff(default, failed, duration), ttff(order, failed, duration)) == (60, 10)
    assert (apfd(default, failed), apfd(order, failed)) == (0.375, 0.875)
    assert (apfdc(default, failed, duration), apfdc(order, failed, duration)) == pytest.approx((.154, .923), abs=5e-4)


# ---- Đặc trưng và sắp xếp ----

def test_kho_trong_thi_giu_thu_tu_mac_dinh():
    x = History().features(["b", "a", "c"])
    assert (x[:, 6] == 1).all() and (x[:, :6] == 0).all()
    assert rank(score(x, HAND_WEIGHTS)).tolist() == [0, 1, 2]


def test_x6_dem_theo_lan_chay_ci_va_dac_trung_trong_khoang_0_1():
    h = History()
    h.update(["a", "b"], [1, 0], [5, 9])
    h.update(["b"], [0], [9])
    h.update(["b"], [1], [3])
    x = h.features(["a", "b"])
    assert x[:, 5].tolist() == [1, pytest.approx(1 / 3)]     # a: 3 lần, b: 1 lần
    assert x[0, 1] == 1                                      # a vẫn vừa thất bại ở lần chạy gần nhất của nó
    assert x.min() >= 0 and x.max() <= 1


def test_cua_so_w_bo_lan_chay_cu():
    h = History(window=3)
    for f in (1, 0, 0, 0):
        h.update(["a"], [f], [1])
    x = h.features(["a"])
    assert x[0, 0] == 0 and x[0, 1] == pytest.approx(1 / 4)


def test_sap_xep_la_hoan_vi_va_giu_thu_tu_khi_bang_diem():
    assert rank([1, 2, 1, 2]).tolist() == [1, 3, 0, 2]
    s = np.random.default_rng(0).integers(0, 5, 500)
    assert sorted(rank(s)) == list(range(500))


# ---- Tìm trọng số ----

def test_fitness_khop_voi_thuoc_do():
    runs, pop = random_runs(), np.random.default_rng(2).uniform(-1, 1, (9, 7))
    expected = [np.mean([apfdc(rank(score(r.x, w)), r.failed, r.duration) for r in runs]) for w in pop]
    assert fitness(pop, runs) == pytest.approx(expected)


def test_nhan_trong_so_voi_so_duong_khong_doi_thu_tu():
    runs = random_runs()
    assert fitness(HAND_WEIGHTS, runs) == pytest.approx(fitness(HAND_WEIGHTS * 0.25, runs))


@pytest.mark.parametrize("search", [genetic_search, random_search])
def test_ket_qua_khong_kem_bo_cu_dung_gioi_han_va_lap_lai_duoc(search):
    runs = random_runs()
    w, value = search(runs, HAND_WEIGHTS, 200, np.random.default_rng(3))
    assert value >= fitness(HAND_WEIGHTS, runs)[0]
    assert value == pytest.approx(fitness(w, runs)[0])
    assert w.shape == (N_FEATURES,) and abs(w).max() <= 1
    again, _ = search(runs, HAND_WEIGHTS, 200, np.random.default_rng(3))
    assert (w == again).all()


@pytest.mark.parametrize("search", [genetic_search, random_search])
def test_dung_dung_ngan_sach_B(search, monkeypatch):
    import tcp_ga.search as m
    count, real = [0], m.fitness
    monkeypatch.setattr(m, "fitness", lambda p, r: (count.__setitem__(0, count[0] + len(p)), real(p, r))[1])
    search(random_runs(), HAND_WEIGHTS, 200, np.random.default_rng(0))
    assert count[0] == 200


# ---- Cập nhật định kỳ ----

def test_chi_hoc_khi_du_R_lan_chay_va_du_lan_that_bai():
    calls = []
    def fake(runs, w, budget, rng):
        calls.append(len(runs))
        return w, 0.0
    learner = OnlineLearner(Params(every=4, memory=6, min_failed_runs=5), None, fake)
    good, clean = random_runs(1)[0], Run(np.zeros((8, 7)), np.zeros(8, int), np.ones(8))
    updated = [learner.observe(r) for r in [good, clean, good, good, good, good] + [good] * 8]
    assert [i + 1 for i, u in enumerate(updated) if u] == [6, 10, 14]
    assert calls == [5, 6, 6]                # tối đa K = 6


def test_lan_chay_khong_phan_biet_duoc_thu_tu_bi_loai():
    x = np.zeros((8, 7))
    assert not Run(x, np.zeros(8, int), np.ones(8)).usable
    assert not Run(x, np.ones(8, int), np.ones(8)).usable
    assert not Run(x[:5], np.array([1, 0, 0, 0, 0]), np.ones(5)).usable
    assert Run(x, np.array([1] + [0] * 7), np.ones(8)).usable

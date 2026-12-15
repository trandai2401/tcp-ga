"""Kho lịch sử, lệnh record / train / report / order, và plugin pytest."""
import json
import sqlite3
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import numpy as np
import pytest

from tcp_ga import OnlineLearner, Params, Run, rank, score
from tcp_ga.cli import main
from tcp_ga.config import load_config
from tcp_ga.engine import replay, train
from tcp_ga.features import History
from tcp_ga.github import commit_sha
from tcp_ga.junit import junit_id, read_report
from tcp_ga.ranking import rank_grouped
from tcp_ga.store import KEEP_RUNS, Store, weight_values

SUITE = """
    import os, pathlib, pytest
    def log(name):
        with open("da-chay.txt", "a") as f: f.write(name + " ")
    def test_a(): log("a")
    def test_b(): log("b")
    def test_c():
        log("c")
        assert not pathlib.Path("hong").exists()
    def test_d(): log("d")
"""


@pytest.fixture(autouse=True)
def no_github(monkeypatch):
    for name in ("GITHUB_ACTIONS", "GITHUB_EVENT_PATH", "GITHUB_SHA", "GITHUB_TOKEN", "GITHUB_REPOSITORY"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture
def project(pytester):
    pytester.makepyfile(test_x=SUITE)
    return Project(pytester)


class Project:
    def __init__(self, pytester):
        self.pytester, self.path = pytester, pytester.path

    def run(self, *args, record=True, tcp=True):
        (self.path / "da-chay.txt").unlink(missing_ok=True)
        result = self.pytester.runpytest_subprocess(*(["--tcp"] if tcp else []), "--junitxml=r.xml", *args)
        ran = self.path / "da-chay.txt"
        result.order = ran.read_text().split() if ran.exists() else []
        if record:
            assert main(["record", "r.xml"]) == 0
        return result

    def break_it(self, broken=True):
        (self.path / "hong").touch() if broken else (self.path / "hong").unlink()

    def rows(self, sql):
        db = sqlite3.connect(self.path / ".tcp" / "history.sqlite")
        try:
            return db.execute(sql).fetchall()
        finally:
            db.close()


def xml(cases, timestamp="2026-12-18T10:00:00"):
    body = "".join(f'<testcase classname="m" name="{n}" time="{d}">{"<failure/>" if f else ""}</testcase>' for n, f, d in cases)
    return f'<testsuites><testsuite timestamp="{timestamp}">{body}</testsuite></testsuites>'


def record_runs(folder, n, seed=0, tests=12):
    """Ghi n lần chạy giả bằng lệnh record. Trả về dữ liệu đã ghi."""
    r, data = np.random.default_rng(seed), []
    for i in range(n):
        picked = np.sort(r.choice(tests, int(r.integers(7, tests + 1)), replace=False))
        failed = (r.random(len(picked)) < 0.25).astype(int)
        duration = np.round(r.random(len(picked)) + 0.01, 3)
        (folder / "r.xml").write_text(xml([(f"t{t}", f, d) for t, f, d in zip(picked, failed, duration)], f"lần {i}"))
        assert main(["record", "r.xml"]) == 0
        data.append(([f"m::t{t}" for t in picked], failed, duration))
    return data


# ---- Sắp xếp và chạy qua plugin ----

def test_khong_co_tcp_thi_pytest_chay_nhu_thuong(project):
    result = project.run(record=False, tcp=False)
    assert result.order == list("abcd") and not (project.path / ".tcp").exists()
    result.stdout.no_fnmatch_line("*= tcp-ga =*")


def test_khong_co_tcp_thi_khong_nap_numpy(pytester):
    pytester.makepyfile("import sys\ndef test_a(): assert 'numpy' not in sys.modules")
    assert pytester.runpytest_subprocess().ret == 0


def test_ca_vua_that_bai_duoc_chay_truoc(project):
    project.break_it()
    first = project.run()
    assert first.order == list("abcd") and first.ret == 1           # kho còn trống: thứ tự mặc định
    second = project.run()
    assert second.order[0] == "c" and sorted(second.order) == list("abcd")
    assert project.rows("SELECT position, default_position FROM results NATURAL JOIN tests WHERE run_id = 2 AND name LIKE '%test_c'") == [(0, 2)]
    assert [r[0] for r in project.rows("SELECT ordered_by FROM runs")] == ["mặc định", "trọng số chọn tay"]


def test_thang_thu_tu_cua_plugin_khac(project):
    """Một plugin khác đảo ngược danh sách; thứ tự cuối cùng vẫn do --tcp quyết định."""
    project.pytester.makeconftest("import pytest\n@pytest.hookimpl(trylast=True)\ndef pytest_collection_modifyitems(items): items.reverse()")
    project.break_it()
    project.run()
    assert project.run().order[0] == "c"


def test_ca_moi_doi_ten_va_bi_xoa(project):
    project.run()
    project.pytester.makepyfile(test_x=SUITE.replace('test_b(): log("b")', 'test_moi(): log("moi")').replace('    def test_d(): log("d")', ""))
    result = project.run()
    assert result.ret == 0 and result.order[0] == "moi" and sorted(result.order) == ["a", "c", "moi"]


def test_nhom_phu_thuoc_chay_lien_nhau_theo_thu_tu_mac_dinh(project):
    (project.path / "tcp-ga.toml").write_text('groups = [["test_x.py::test_a", "test_x.py::test_c"]]')
    project.break_it()
    project.run()
    assert project.run().order[:2] == ["a", "c"]


def test_chi_chay_mot_phan(project):
    project.break_it()
    project.run()
    assert project.run("-k", "a or c").order == ["c", "a"]
    project.run("-x")
    assert project.rows("SELECT not_run FROM runs ORDER BY run_id") == [(0,), (0,), (3,)]


def test_xdist_thi_canh_bao(project):
    pytest.importorskip("xdist")
    result = project.run("-n", "2", record=False)
    assert result.ret == 0
    result.stdout.fnmatch_lines("*chưa hỗ trợ chạy song song*")


# ---- Sự cố (Bảng 3.6) ----

@pytest.mark.parametrize("damage", [
    lambda p: (p / ".tcp/history.sqlite").write_bytes(b"khong phai sqlite" * 100),
    lambda p: (p / ".tcp/history.sqlite").write_bytes((p / ".tcp/history.sqlite").read_bytes()[:5000]),
    lambda p: (p / ".tcp/history.sqlite").write_bytes(b""),
], ids=["rac", "bi-cat", "rong"])
def test_kho_hong_thi_chay_mac_dinh_va_tao_kho_moi(project, damage, capsys):
    project.break_it()
    project.run()
    damage(project.path)
    result = project.run()
    assert result.order == list("abcd")
    result.stdout.fnmatch_lines(["*CẢNH BÁO*", "Chạy theo thứ tự mặc định."])
    assert "tạo kho mới" in capsys.readouterr().err
    assert (project.path / ".tcp/history.sqlite.hong").exists()
    assert project.rows("SELECT count(*) FROM runs") == [(1,)]
    assert project.run().order[0] == "c"                              # lần sau lại hoạt động bình thường


def test_mat_kho_thi_chay_mac_dinh_va_ghi_lai_tu_dau(project):
    project.break_it()
    project.run()
    (project.path / ".tcp/history.sqlite").unlink()
    result = project.run()
    assert result.order == list("abcd")
    result.stdout.no_fnmatch_line("*CẢNH BÁO*")
    assert project.rows("SELECT run_id FROM runs") == [(1,)]


def test_kho_dang_bi_khoa_thi_khong_bi_coi_la_hong(project, monkeypatch):
    project.run()
    monkeypatch.setattr("tcp_ga.store.sqlite3.connect", lambda *a, _c=sqlite3.connect, **k: _c(*a, **{**k, "timeout": 0.1}))
    db = sqlite3.connect(project.path / ".tcp/history.sqlite", isolation_level=None)
    db.execute("BEGIN EXCLUSIVE")
    project.run(record=False)
    assert main(["record", "r.xml"]) == 1
    db.execute("ROLLBACK")
    db.close()
    assert not (project.path / ".tcp/history.sqlite.hong").exists()
    assert main(["record", "r.xml"]) == 0


@pytest.mark.parametrize("text", ["window = ", "khong_co = 1", "window = 0", 'groups = ["a"]'])
def test_cau_hinh_sai_khong_lam_hong_lan_chay(project, text):
    project.break_it()
    project.run()
    (project.path / "tcp-ga.toml").write_text(text)
    result = project.run(record=False)
    assert result.order == list("abcd")
    result.stdout.fnmatch_lines("*CẢNH BÁO*tcp-ga.toml*")
    assert main(["record", "r.xml"]) == 1


def test_loi_khi_cham_diem_thi_giu_thu_tu_mac_dinh(project):
    project.pytester.makeconftest(
        "import tcp_ga.engine\ndef broken(*a, **k): raise RuntimeError('thử')\ntcp_ga.engine.order_tests = broken")
    project.break_it()
    result = project.run()
    assert result.order == list("abcd") and result.ret == 1
    result.stdout.fnmatch_lines("*RuntimeError: thử")


def test_loi_khi_hoc_thi_van_ghi_ket_qua(pytester, monkeypatch, capsys):
    (pytester.path / "tcp-ga.toml").write_text("every = 3\nmin_failed_runs = 1\nbudget = 50")
    monkeypatch.setattr("tcp_ga.engine.genetic_search", lambda *a: 1 / 0)
    record_runs(pytester.path, 4)
    assert "không cập nhật được trọng số" in capsys.readouterr().err
    with Store(".tcp") as store:
        assert len(store.past_runs()) == 4 and store.weights() is None


# ---- Báo lỗi sớm ----

class FakeGitHub:
    def __init__(self, code=201):
        outer, self.calls = self, []

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                outer.calls.append((self.path, self.headers["Authorization"], body))
                self.send_response(code)
                self.end_headers()

            def log_message(self, *_):
                pass

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def env(self, monkeypatch):
        for k, v in {"GITHUB_ACTIONS": "true", "GITHUB_API_URL": f"http://127.0.0.1:{self.server.server_port}",
                     "GITHUB_REPOSITORY": "ai/do", "GITHUB_SHA": "abc123", "GITHUB_TOKEN": "bi-mat", "GITHUB_RUN_ID": "7"}.items():
            monkeypatch.setenv(k, v)


@pytest.fixture
def github(monkeypatch):
    fake = FakeGitHub()
    fake.env(monkeypatch)
    yield fake
    fake.server.shutdown()
    fake.server.server_close()


def test_gui_dung_mot_trang_thai_that_bai(project, github):
    project.pytester.makepyfile(test_y="def test_1(): assert 0\ndef test_2(): assert 0")
    project.break_it()
    result = project.run()
    (path, auth, body), = github.calls                                # ba ca thất bại, một lần gửi
    assert path == "/repos/ai/do/statuses/abc123" and auth == "Bearer bi-mat"
    assert body["state"] == "failure" and "test_x.py::test_c" in body["description"] and len(body["description"]) <= 140
    assert body["target_url"].endswith("/ai/do/actions/runs/7")
    assert result.order == list("abcd")                               # các ca còn lại vẫn chạy
    assert project.rows("SELECT commit_sha, status FROM runs") == [("abc123", "đã gửi")]


def test_gui_truoc_khi_lan_chay_ket_thuc(pytester, github):
    """Ca sau chờ đến khi máy chủ giả nhận được trạng thái: chỉ đạt nếu trạng thái được gửi ngay."""
    pytester.makepyfile(f"""
        import time, urllib.request, pathlib
        def test_1(): assert 0
        def test_2():
            end = time.time() + 5
            while time.time() < end and not pathlib.Path("nhan").exists(): time.sleep(.02)
            assert pathlib.Path("nhan").exists()
    """)
    original = github.calls.append
    github.calls = type("L", (list,), {"append": lambda s, v: (list.append(s, v), (pytester.path / "nhan").touch())})()
    pytester.runpytest_subprocess("--tcp").assert_outcomes(failed=1, passed=1)


def test_chay_lai_thanh_cong_thi_xoa_trang_thai_cu(project, github):
    project.run()
    assert [c[2]["state"] for c in github.calls] == ["success"]


def test_khong_goi_duoc_api_thi_van_chay_tiep(project, monkeypatch):
    fake = FakeGitHub(403)
    fake.env(monkeypatch)
    project.break_it()
    result = project.run()
    result.stdout.fnmatch_lines("*mã 403 (cần quyền statuses: write)*")
    assert result.order == list("abcd")
    fake.server.shutdown()
    fake.server.server_close()                                        # giờ không còn máy chủ nào
    result = project.run()
    result.stdout.fnmatch_lines("*không gọi được GitHub API*")
    assert sorted(result.order) == list("abcd")


def test_pull_request_dung_commit_dau_nhanh(tmp_path, monkeypatch):
    monkeypatch.setenv("GITHUB_SHA", "commit-gop-tam")
    assert commit_sha() == "commit-gop-tam"
    event = tmp_path / "event.json"
    event.write_text('{"pull_request": {"head": {"sha": "dau-nhanh"}}}')
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    assert commit_sha() == "dau-nhanh"


# ---- Đọc JUnit XML ----

def test_ma_ca_khop_voi_tep_cua_pytest(pytester):
    """Mã do plugin tính phải trùng với mã đọc từ tệp XML thật, kể cả tên lạ."""
    pytester.mkpydir("goi")
    (pytester.path / "goi/test_la.py").write_text('''
import pytest
PARAMS = ["a|b::c[1]", "x/y.py", "có dấu", "dòng\\nmới", "\\x01", "tab\\tcách", "<&>"]
@pytest.mark.parametrize("s", PARAMS, ids=PARAMS)
def test_s(s): pass
class TestLop:
    class TestTrong:
        def test_m(self): pass
def ham():
    """
    >>> 1 + 1
    2
    """
''')
    for extra in ((), ("--junitprefix=tien.to",)):
        pytester.runpytest_subprocess("--tcp", "--junitxml=r.xml", "--doctest-modules", *extra)
        expected = json.loads((pytester.path / ".tcp/last-run.json").read_text())["default"]
        _, results, _ = read_report((pytester.path / "r.xml").read_bytes())
        assert [r.name for r in results] == expected and len(expected) == 9
    assert junit_id("a/test_b.py::T::test_c[x::y]") == "a.test_b.T::test_c[x::y]"


def test_phan_loai_ket_qua(pytester):
    pytester.makepyfile("""
        import pytest
        @pytest.fixture
        def hong_truoc(): raise ValueError
        @pytest.fixture
        def hong_sau():
            yield
            raise ValueError
        def test_dat(): pass
        def test_truot(): assert 0
        def test_loi_chuan_bi(hong_truoc): pass
        def test_loi_don_dep(hong_sau): pass
        def test_truot_va_loi_don_dep(hong_sau): assert 0
        def test_bo_qua(): pytest.skip()
        @pytest.mark.xfail
        def test_biet_truoc(): assert 0
        @pytest.mark.xfail(strict=True)
        def test_xfail_lai_dat(): pass
    """)
    pytester.runpytest_subprocess("--junitxml=r.xml")
    _, results, skipped = read_report((pytester.path / "r.xml").read_bytes())
    assert {r.name.split("::test_")[1]: r.failed for r in results} == {
        "dat": False, "truot": True, "loi_chuan_bi": True, "loi_don_dep": True, "truot_va_loi_don_dep": True,
        "biet_truoc": False, "xfail_lai_dat": True}
    assert skipped == 1 and all(r.duration > 0 for r in results)


def test_khong_nap_duoc_tep_kiem_thu_thi_khong_ghi(pytester, capsys):
    pytester.makepyfile("import khong_co_thu_vien_nay")
    pytester.runpytest_subprocess("--tcp", "--junitxml=r.xml")
    assert main(["record", "r.xml"]) == 0
    assert "không ghi gì" in capsys.readouterr().out and not (pytester.path / ".tcp/history.sqlite").exists()


# ---- Lệnh ----

def test_ghi_hai_lan_cung_mot_tep_thi_bo_qua(project):
    project.run()
    assert main(["record", "r.xml"]) == 0
    assert project.rows("SELECT count(*) FROM runs") == [(1,)]


def test_loi_nguoi_dung_bao_mot_dong(pytester, capsys):
    (pytester.path / "r.xml").write_text("khong phai xml")
    for args in (["record", "khong-co.xml"], ["record", "r.xml"], ["report"], ["train"]):
        assert main(args) == 1
        assert capsys.readouterr().err.startswith("LỖI: ")


def test_thong_tin_phien_cu_khong_bi_dung_nham(project, capsys):
    project.run(record=False)
    (project.path / "r.xml").write_text(xml([("la", 1, 1), ("khac", 0, 1)]))
    assert main(["record", "r.xml"]) == 0
    assert "không so sánh được" in capsys.readouterr().err
    assert project.rows("SELECT ordered_by FROM runs") == [(None,)]


def test_cong_cu_hoc_dung_nhu_bo_mo_phong(pytester, monkeypatch):
    """Cùng dữ liệu: đặc trưng, thời điểm học, dữ liệu học phải trùng với OnlineLearner dùng ở mức 1."""
    seen = {"cong-cu": [], "mo-phong": []}

    def spy(where):
        def search(runs, current, budget, rng):
            seen[where].append([(r.x.copy(), r.failed.copy(), r.duration.copy()) for r in runs])
            return np.full(7, 0.5), 0.9
        return search

    (pytester.path / "tcp-ga.toml").write_text("window = 5\ndecay = 0.7\nevery = 4\nmemory = 8\nmin_failed_runs = 5\n")
    monkeypatch.setattr("tcp_ga.engine.genetic_search", spy("cong-cu"))
    data = record_runs(pytester.path, 40)
    params = load_config(".").params
    history, learner = History(params.window, params.decay), OnlineLearner(params, None, spy("mo-phong"))
    for names, failed, duration in data:
        learner.observe(Run(history.features(names), failed, duration))
        history.update(names, failed, duration)
    with Store(".tcp") as store:
        when = [r[0] for r in store.db.execute("SELECT run_id FROM weights")]
    assert when == [u[0] for u in learner.updates] and len(when) >= 8
    for a, b in zip(seen["cong-cu"], seen["mo-phong"], strict=True):
        for ra, rb in zip(a, b, strict=True):
            assert all((x == y).all() for x, y in zip(ra, rb))


def test_hoc_that_roi_dung_trong_so_moi(pytester, capsys):
    (pytester.path / "tcp-ga.toml").write_text("every = 10\nmin_failed_runs = 5\nbudget = 100")
    record_runs(pytester.path, 10)
    assert "Đã cập nhật trọng số" in capsys.readouterr().out
    names = [f"m::t{i}" for i in range(12)]
    (pytester.path / "ds.txt").write_text("\n".join(names) + "\nm::moi\n")
    assert main(["order", "ds.txt"]) == 0
    printed = capsys.readouterr().out.split()
    with Store(".tcp") as store:
        row = store.weights()
        history, _ = replay(store.past_runs(), Params())
        order = rank(score(history.features(names + ["m::moi"]), weight_values(row)))
        assert row["run_id"] == 10 and 0 < row["fitness"] <= 1
    assert printed == [(names + ["m::moi"])[i] for i in order]
    assert main(["train"]) == 0                                       # gọi riêng, không chờ đến lượt
    with Store(".tcp") as store:
        assert store.db.execute("SELECT count(*) FROM weights").fetchone()[0] == 2


def test_hoc_lap_lai_duoc(pytester):
    found = []
    for folder in ("mot", "hai"):
        (pytester.path / folder).mkdir()
        with pytest.MonkeyPatch.context() as m:
            (pytester.path / folder / "tcp-ga.toml").write_text("budget = 100")
            m.chdir(pytester.path / folder)
            record_runs(pytester.path / folder, 10)
            with Store(".tcp") as store:
                found.append(weight_values(store.weights()))
    assert (found[0] == found[1]).all()


def test_chi_giu_cac_lan_chay_gan_day(pytester, monkeypatch):
    monkeypatch.setattr("tcp_ga.store.KEEP_RUNS", 5)
    (pytester.path / "tcp-ga.toml").write_text("every = 1000")
    record_runs(pytester.path, 8)
    with Store(".tcp") as store:
        assert [p.run_id for p in store.past_runs()] == [4, 5, 6, 7, 8]
        assert store.db.execute("SELECT min(run_id) FROM results").fetchone()[0] == 4
        assert train(store, load_config("."))[0] is False             # vẫn đếm đúng số lần chạy kể từ lần học trước
    assert KEEP_RUNS >= 100


def test_bao_cao_so_voi_thu_tu_mac_dinh(project, capsys):
    project.break_it()
    project.run()
    project.run()
    db = sqlite3.connect(project.path / ".tcp/history.sqlite")
    db.execute("UPDATE results SET duration = 2")                     # để tính tay được
    db.commit()
    db.close()
    capsys.readouterr()
    assert main(["report"]) == 0
    text = capsys.readouterr().out
    assert "4 ca đã chạy, **1 ca thất bại**" in text and "Thứ tự: trọng số chọn tay" in text
    assert "| Phát hiện lỗi đầu tiên sau | 2,0 giây | 6,0 giây |" in text
    assert "| APFD | 0,875 | 0,375 |" in text and "| APFDc | 0,875 | 0,375 |" in text
    assert "| `test_x::test_c` | 1 | 3 | vừa thất bại (+0,75), độ gần của lần thất bại cuối (+0,60) |" in text
    project.break_it(False)
    project.run()
    assert main(["report"]) == 0
    text = capsys.readouterr().out
    assert "**0 ca thất bại**" in text and "### Ca thất bại" not in text


def test_bao_cao_khi_khong_dung_plugin(pytester, capsys):
    (pytester.path / "r.xml").write_text(xml([("a|b", 0, 3), ("c", 1, 1)]))
    assert main(["record", "r.xml", "--commit", "0123456789abcdef"]) == 0
    assert main(["report"]) == 0
    text = capsys.readouterr().out
    assert "không dùng `--tcp`" in text and "commit `0123456789`" in text and "| 4,0 giây | 0,250 |" in text


# ---- Nhóm ca phụ thuộc nhau ----

def test_nhom_la_mot_khoi_co_diem_cao_nhat():
    names = ["a::1", "b::1", "a::2", "c::1", "ab::1"]
    assert rank_grouped([0, 5, 9, 7, 8], names, [["a"]]).tolist() == [0, 2, 4, 3, 1]      # "ab" không thuộc nhóm "a"
    r = np.random.default_rng(0)
    for _ in range(50):
        s = r.integers(0, 5, 30)
        assert rank_grouped(s, [str(i) for i in range(30)], []).tolist() == rank(s).tolist()

"""Plugin pytest: `pytest --tcp` sắp lại thứ tự và báo ngay khi có ca thất bại đầu tiên.

Nguyên tắc: lỗi của công cụ không được làm hỏng lần kiểm thử. Mọi sự cố đều quay về thứ tự mặc định.
"""
import json
import threading
from pathlib import Path
from time import perf_counter

import pytest

SESSION_FILE = "last-run.json"     # thứ tự và số đo của lần chạy, để lệnh `record` đọc


def pytest_addoption(parser):
    group = parser.getgroup("tcp-ga", "ưu tiên ca kiểm thử (tcp-ga)")
    group.addoption("--tcp", action="store_true", help="chạy trước các ca dễ thất bại, báo ngay khi có ca thất bại")
    group.addoption("--tcp-dir", default=".tcp", metavar="DIR", help="thư mục chứa kho lịch sử (mặc định: .tcp)")


def pytest_configure(config):
    if config.getoption("--tcp") and not hasattr(config, "workerinput"):      # không chạy trong tiến trình con của xdist
        config.pluginmanager.register(Prioritizer(config), "tcp-ga-prioritizer")


class Prioritizer:
    def __init__(self, config):
        from .github import CommitStatus

        self.root = Path(config.invocation_params.dir)
        self.folder = self.root / config.getoption("--tcp-dir")
        self.prefix = config.getoption("junitprefix", None)
        self.started = perf_counter()
        self.status = CommitStatus()
        self.thread = None
        self.ran = set()
        self.session = {}
        self.messages = []

    def _safely(self, action, *args):
        try:
            return action(*args)
        except Exception as e:
            self.messages.append(f"CẢNH BÁO: {type(e).__name__}: {e}")

    # ---- Sắp xếp ----

    @pytest.hookimpl(wrapper=True, tryfirst=True)      # chạy sau mọi plugin khác có đổi thứ tự
    def pytest_collection_modifyitems(self, items):
        result = yield
        start = perf_counter()
        self._safely((self.folder / SESSION_FILE).unlink, True)                # bỏ thông tin của lần chạy trước
        default = list(items)
        self._safely(self._sort, items)
        if self.messages:
            items[:] = default
            self.messages.append("Chạy theo thứ tự mặc định.")
        self.session["sort_seconds"] = perf_counter() - start
        self._safely(self._save)
        return result

    def _sort(self, items):
        from .config import load_config
        from .engine import DEFAULT, order_tests
        from .junit import junit_id

        nodeids = [i.nodeid for i in items]
        names = [junit_id(n, self.prefix) for n in nodeids]
        self.session = {"default": names, "ordered_by": DEFAULT, "weights_id": None}
        order = order_tests(self.folder, names, load_config(self.root), nodeids)
        items[:] = [items[i] for i in order.indices]
        self.session.update(ordered_by=order.ordered_by, weights_id=order.weights_id, order=order.indices)

    def _save(self):
        if "default" in self.session:
            self.folder.mkdir(parents=True, exist_ok=True)
            (self.folder / SESSION_FILE).write_text(json.dumps(self.session, ensure_ascii=False), encoding="utf-8")

    # ---- Báo lỗi sớm ----

    def pytest_runtest_logreport(self, report):
        self.ran.add(report.nodeid)
        if report.failed and self.thread is None:
            self.session["first_failure"] = {"test": report.nodeid, "seconds": perf_counter() - self.started}
            self.thread = threading.Thread(target=self._send_failure, args=(report.nodeid,), daemon=True)
            self.thread.start()                        # gửi ở luồng riêng, các ca sau không phải chờ

    def _send_failure(self, nodeid):
        self.session["status"] = self.status.send("failure", f"Thất bại: {nodeid}")

    def pytest_sessionfinish(self, exitstatus):
        if self.thread:
            self.thread.join(12)
            self.session.setdefault("status", "CẢNH BÁO: GitHub API không trả lời kịp")
        elif exitstatus == 0 and self.ran:
            # xóa trạng thái thất bại cũ khi chạy lại cùng một commit
            self.session["status"] = self.status.send("success", f"{len(self.ran)} ca kiểm thử đã chạy, không có ca thất bại")
        self._safely(self._save)

    def pytest_terminal_summary(self, terminalreporter, config):
        line = terminalreporter.write_line
        terminalreporter.section("tcp-ga")
        for m in self.messages:
            line(m)
        if getattr(config.option, "numprocesses", None):
            line("CẢNH BÁO: chưa hỗ trợ chạy song song bằng xdist; các ca chạy theo thứ tự mặc định.")
        elif "order" in self.session and not self.messages:
            line(f"Thứ tự: {self.session['ordered_by']}; sắp xếp mất {self.session['sort_seconds']:.2f} giây.")
        if failure := self.session.get("first_failure"):
            line(f"Ca thất bại đầu tiên sau {failure['seconds']:.2f} giây: {failure['test']}")
        if "status" in self.session:
            line(f"Trạng thái trên commit: {self.session['status']}.")

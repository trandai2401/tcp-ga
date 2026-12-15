"""Công cụ dòng lệnh: `tcp-ga record | train | report | order`."""
import argparse
import hashlib
import json
import sqlite3
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from .config import load_config
from .engine import order_tests, train
from .github import commit_sha
from .junit import read_report
from .pytest_plugin import SESSION_FILE
from .report import summary
from .store import BrokenStore, Store, now, open_for_writing


class UserError(Exception):
    """Lỗi người dùng sửa được; in một dòng, không in dấu vết."""


def warn(message):
    print(f"CẢNH BÁO: {message}", file=sys.stderr)


def _take_session(folder, names):
    """Đọc rồi xóa thông tin plugin để lại. Trả về {} nếu không có hoặc không thuộc lần chạy này."""
    path = Path(folder) / SESSION_FILE
    try:
        session = json.loads(path.read_text(encoding="utf-8"))
        missing = len(set(names) - set(session["default"]))
    except FileNotFoundError:
        return {}
    except (ValueError, KeyError, TypeError) as e:
        warn(f"không đọc được {path} ({e}); không so sánh được với thứ tự mặc định.")
        return {}
    if missing:
        warn(f"{missing} ca trong tệp kết quả không có trong danh sách của plugin; không so sánh được với thứ tự mặc định.")
        return {}
    return session


def record(args):
    start = time.perf_counter()
    config = load_config(".")
    try:
        content = Path(args.report).read_bytes()
        started_at, results, skipped = read_report(content)
    except FileNotFoundError:
        raise UserError(f"không có tệp {args.report}. Lệnh pytest cần tùy chọn --junitxml={args.report}") from None
    except (ET.ParseError, ValueError) as e:
        raise UserError(f"{args.report} không phải tệp JUnit XML hợp lệ ({e})") from None
    if not results:
        print("Không có ca kiểm thử nào được chạy; không ghi gì.")
        return
    report_hash = hashlib.sha256(content).hexdigest()
    with open_for_writing(args.dir, warn) as store:
        if store.has_report(report_hash):
            print("Tệp kết quả này đã được ghi trước đó; bỏ qua.")
            return
        session = _take_session(args.dir, [r.name for r in results])
        default = {name: i for i, name in reversed(list(enumerate(session.get("default", [r.name for r in results]))))}
        failure = session.get("first_failure") or {}
        run_id = store.add_run({
            "commit_sha": args.commit or commit_sha(), "started_at": started_at or now(), "report_hash": report_hash,
            "ordered_by": session.get("ordered_by"), "weights_id": session.get("weights_id"),
            "not_run": max(0, len(default) - len(results) - skipped), "sort_seconds": session.get("sort_seconds"),
            "first_failure_seconds": failure.get("seconds"), "status": session.get("status"),
        }, results, default)
        (Path(args.dir) / SESSION_FILE).unlink(missing_ok=True)
        store.set_record_seconds(run_id, time.perf_counter() - start)
        print(f"Đã ghi lần chạy thứ {run_id}: {len(results)} ca, {sum(r.failed for r in results)} thất bại, {skipped} bị bỏ qua.")
        try:
            print(train(store, config)[1])
        except Exception as e:          # kết quả đã được ghi; lần sau vẫn dùng bộ trọng số cũ
            warn(f"không cập nhật được trọng số ({type(e).__name__}: {e}); giữ bộ trọng số đang dùng.")


def _existing(folder):
    try:
        return Store(folder)
    except FileNotFoundError:
        raise UserError(f"chưa có kho lịch sử trong {folder}. Hãy chạy `tcp-ga record` trước") from None


def train_now(args):
    _existing(args.dir).db.close()
    with open_for_writing(args.dir, warn) as store:
        print(train(store, load_config("."), force=True)[1])


def report(args):
    with _existing(args.dir) as store:
        print(summary(store, load_config(".")))


def order(args):
    text = sys.stdin.read() if args.list == "-" else Path(args.list).read_text(encoding="utf-8")
    names = [line.strip() for line in text.splitlines() if line.strip()]
    for i in order_tests(args.dir, names, load_config(".")).indices:
        print(names[i])


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")          # máy CI có thể không đặt sẵn UTF-8
    parser = argparse.ArgumentParser(prog="tcp-ga", description="Ưu tiên ca kiểm thử hồi quy từ lịch sử CI.")
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name, run, text):
        p = commands.add_parser(name, help=text, description=text)
        p.add_argument("--dir", default=".tcp", help="thư mục chứa kho lịch sử (mặc định: .tcp)")
        p.set_defaults(run=run)
        return p

    p = command("record", record, "Ghi tệp JUnit XML vào kho lịch sử; tự cập nhật trọng số khi đến lượt.")
    p.add_argument("report", help="tệp JUnit XML")
    p.add_argument("--commit", help="mã commit (mặc định lấy từ GitHub Actions)")
    command("train", train_now, "Tìm lại bộ trọng số ngay, không chờ đến lượt.")
    command("report", report, "In bảng tóm tắt dạng Markdown của lần chạy gần nhất.")
    p = command("order", order, "Sắp xếp danh sách ca lấy từ tệp, dùng cho trình chạy khác pytest.")
    p.add_argument("list", help="tệp có mỗi dòng một mã ca dạng classname::name; - để đọc từ đầu vào chuẩn")
    args = parser.parse_args(argv)
    try:
        args.run(args)
    except (UserError, BrokenStore, ValueError, OSError, sqlite3.Error) as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

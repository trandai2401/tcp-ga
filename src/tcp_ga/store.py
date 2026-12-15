"""Kho lịch sử: một tệp SQLite trong thư mục `.tcp`."""
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

DB_FILE = "history.sqlite"
VERSION = 1
KEEP_RUNS = 200       # chỉ giữ chừng này lần chạy gần nhất, để kho và thời gian đọc không tăng mãi
SCHEMA = """
CREATE TABLE runs (
    run_id INTEGER PRIMARY KEY, commit_sha TEXT, started_at TEXT NOT NULL, report_hash TEXT UNIQUE NOT NULL,
    ordered_by TEXT, weights_id INTEGER, not_run INTEGER, sort_seconds REAL, record_seconds REAL,
    first_failure_seconds REAL, status TEXT);
CREATE TABLE tests (test_id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE results (
    run_id INTEGER, test_id INTEGER, failed INTEGER NOT NULL, duration REAL NOT NULL,
    position INTEGER NOT NULL, default_position INTEGER NOT NULL, PRIMARY KEY (run_id, test_id)) WITHOUT ROWID;
CREATE TABLE weights (
    weights_id INTEGER PRIMARY KEY, run_id INTEGER NOT NULL, created_at TEXT NOT NULL,
    w1 REAL, w2 REAL, w3 REAL, w4 REAL, w5 REAL, w6 REAL, w7 REAL, fitness REAL, train_seconds REAL);
"""


class BrokenStore(Exception):
    """Tệp kho lịch sử bị hỏng hoặc thuộc phiên bản khác."""


@dataclass(frozen=True)
class PastRun:
    """Một lần chạy đã ghi; các ca xếp theo thứ tự mặc định."""
    run_id: int
    tests: list
    failed: np.ndarray
    duration: np.ndarray
    position: np.ndarray


class Store:
    def __init__(self, folder, create=False):
        """Mở kho. `create=False` chỉ đọc, báo FileNotFoundError nếu chưa có kho."""
        path = Path(folder) / DB_FILE
        new = not path.exists()
        if new and not create:
            raise FileNotFoundError(path)
        # as_uri() mã hóa các ký tự đặc biệt trong đường dẫn
        self.db = sqlite3.connect(path.resolve().as_uri() + ("?mode=rwc" if create else "?mode=ro"), uri=True,
                                  timeout=10 if create else 2)     # khi sắp xếp thì không chờ lâu kho đang bị khóa
        self.db.row_factory = sqlite3.Row
        try:
            if new:
                self.db.executescript(f"BEGIN; {SCHEMA} PRAGMA user_version = {VERSION}; COMMIT;")
            elif self.db.execute("PRAGMA user_version").fetchone()[0] != VERSION:
                raise BrokenStore("kho lịch sử không đúng phiên bản")
            elif create and (found := self.db.execute("PRAGMA quick_check(1)").fetchone()[0]) != "ok":
                raise BrokenStore(f"kho lịch sử bị hỏng ({found})")
        except sqlite3.OperationalError:            # đang bị khóa, không có quyền...: không phải kho hỏng
            self.db.close()
            raise
        except sqlite3.DatabaseError as e:
            self.db.close()
            raise BrokenStore(f"kho lịch sử bị hỏng ({e})") from e
        except BrokenStore:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.db.close()

    def has_report(self, report_hash):
        return self.db.execute("SELECT 1 FROM runs WHERE report_hash = ?", (report_hash,)).fetchone() is not None

    def add_run(self, info, results, default_position) -> int:
        """Ghi một lần chạy trong một giao dịch: hoặc ghi đủ, hoặc không ghi gì."""
        with self.db:
            columns = ", ".join(info)
            run_id = self.db.execute(f"INSERT INTO runs ({columns}) VALUES ({', '.join('?' * len(info))})",
                                     tuple(info.values())).lastrowid
            self.db.executemany("INSERT OR IGNORE INTO tests (name) VALUES (?)", [(r.name,) for r in results])
            self.db.executemany(
                "INSERT INTO results SELECT ?, test_id, ?, ?, ?, ? FROM tests WHERE name = ?",
                [(run_id, int(r.failed), r.duration, i, default_position[r.name], r.name) for i, r in enumerate(results)])
            for table in ("results", "runs"):
                self.db.execute(f"DELETE FROM {table} WHERE run_id <= ?", (run_id - KEEP_RUNS,))
            self.db.execute("DELETE FROM tests WHERE test_id NOT IN (SELECT test_id FROM results)")
        return run_id

    def set_record_seconds(self, run_id, seconds):
        with self.db:
            self.db.execute("UPDATE runs SET record_seconds = ? WHERE run_id = ?", (seconds, run_id))

    def past_runs(self):
        """Các lần chạy đã ghi, từ cũ đến mới."""
        names = dict(self.db.execute("SELECT test_id, name FROM tests").fetchall())
        out = []
        for (run_id,) in self.db.execute("SELECT run_id FROM runs ORDER BY run_id").fetchall():
            rows = self.db.execute("SELECT test_id, failed, duration, position FROM results WHERE run_id = ? "
                                   "ORDER BY default_position, position", (run_id,)).fetchall()
            ids, failed, duration, position = zip(*rows)
            out.append(PastRun(run_id, [names[i] for i in ids], np.array(failed, dtype=np.int8),
                               np.array(duration, dtype=float), np.array(position)))
        return out

    def run_info(self, run_id):
        return self.db.execute("SELECT * FROM runs WHERE run_id = ?", (run_id,)).fetchone()

    def weights(self, weights_id=None):
        """Một bộ trọng số; mặc định là bộ mới nhất. None nếu chưa học lần nào."""
        if weights_id is None:
            return self.db.execute("SELECT * FROM weights ORDER BY weights_id DESC LIMIT 1").fetchone()
        return self.db.execute("SELECT * FROM weights WHERE weights_id = ?", (weights_id,)).fetchone()

    def add_weights(self, run_id, values, fitness, seconds):
        with self.db:
            self.db.execute(f"INSERT INTO weights VALUES (NULL, {', '.join('?' * 11)})",
                            (run_id, now(), *map(float, values), fitness, seconds))


def weight_values(row) -> np.ndarray:
    return np.array([row[f"w{i}"] for i in range(1, 8)])


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def open_for_writing(folder, warn) -> Store:
    """Mở kho để ghi. Kho hỏng được đổi tên để giữ lại, rồi tạo kho mới."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    ignore = folder / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n")
    try:
        return Store(folder, create=True)
    except BrokenStore as e:
        path = folder / DB_FILE
        path.replace(folder / (DB_FILE + ".hong"))
        for extra in ("-journal", "-wal", "-shm"):
            (folder / (DB_FILE + extra)).unlink(missing_ok=True)
        warn(f"{e}. Đã đổi tên thành {DB_FILE}.hong và tạo kho mới.")
        return Store(folder, create=True)

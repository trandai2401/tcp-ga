"""Dùng chung cho cả ba cấu hình của thực nghiệm mức 2; đặt ở thư mục gốc của networkx.

- Đặt lại hạt ngẫu nhiên dùng chung trước mỗi ca, để kết quả của một ca không phụ thuộc các ca chạy trước nó.
- Ghi các mốc thời gian vào moc-thoi-gian.json. THU_TU=tron: trộn ngẫu nhiên (chỉ dùng khi lọc lỗi).
"""
import json
import os
import random
import time

import pytest

moc = {"nap_conftest": time.time(), "ca_that_bai": []}


@pytest.hookimpl(trylast=True)
def pytest_collection_modifyitems(items):
    if os.environ.get("THU_TU") == "tron":
        random.Random(int(os.environ.get("HAT_TRON", 2026))).shuffle(items)


def pytest_collection_finish(session):
    moc["xong_thu_thap"] = time.time()
    moc["so_ca"] = len(session.items)


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    import numpy as np

    random.seed(0)
    np.random.seed(0)


def pytest_runtest_logreport(report):
    if report.failed:
        moc.setdefault("that_bai_dau_tien", time.time())
        if report.nodeid not in moc["ca_that_bai"]:
            moc["ca_that_bai"].append(report.nodeid)


def pytest_sessionfinish(session, exitstatus):
    moc.update(ket_thuc=time.time(), ma_thoat=int(exitstatus), so_ca_da_chay=session.testscollected)
    with open("moc-thoi-gian.json", "w", encoding="utf-8") as f:
        json.dump(moc, f, ensure_ascii=False)

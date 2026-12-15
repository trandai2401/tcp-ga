# Đặt lại hạt ngẫu nhiên dùng chung trước mỗi ca, để kết quả của một ca không phụ thuộc các ca chạy trước nó.
import random

import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    import numpy as np

    random.seed(0)
    np.random.seed(0)

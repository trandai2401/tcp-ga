"""Ưu tiên ca kiểm thử từ lịch sử CI.

Các tên dưới đây chỉ được nạp khi dùng đến. Nhờ vậy pytest chạy không có `--tcp` không phải nạp NumPy.
"""
from importlib import import_module

_MODULES = {
    "features": ("FEATURES", "History"),
    "learner": ("HAND_WEIGHTS", "OnlineLearner", "Params"),
    "metrics": ("apfd", "apfdc", "ttff"),
    "ranking": ("rank", "score"),
    "search": ("Run", "fitness", "genetic_search", "random_search"),
}
_WHERE = {name: module for module, names in _MODULES.items() for name in names}
__all__ = list(_WHERE)


def __getattr__(name):
    if name not in _WHERE:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    return getattr(import_module(f".{_WHERE[name]}", __name__), name)

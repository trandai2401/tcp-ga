"""Chấm điểm và sắp xếp (công thức 2.3 trong báo cáo)."""
import numpy as np


def score(x, weights) -> np.ndarray:
    return np.asarray(x) @ np.asarray(weights, dtype=float)


def rank(scores) -> np.ndarray:
    """Thứ tự chạy theo điểm giảm dần; các ca bằng điểm giữ nguyên thứ tự mặc định."""
    return np.argsort(-np.asarray(scores, dtype=float), kind="stable")


def rank_grouped(scores, names, groups) -> np.ndarray:
    """Như `rank`, nhưng mỗi nhóm ca phụ thuộc nhau được xếp thành một khối liền nhau.

    Điểm của khối là điểm cao nhất trong nhóm; bên trong khối giữ nguyên thứ tự mặc định.
    Mỗi nhóm là danh sách phần đầu của mã ca kiểm thử: thư mục, tệp, lớp hoặc hàm.
    Ca thuộc nhiều nhóm được tính vào nhóm khai báo trước.
    """
    scores = np.array(scores, dtype=float)
    first = np.arange(len(scores))                 # vị trí mặc định của ca đứng đầu khối
    taken = set()
    for prefixes in groups:
        starts = [p.rstrip("/") for p in prefixes]
        members = [i for i, n in enumerate(names) if i not in taken
                   and any(n == p or n.startswith((p + "::", p + "[", p + "/")) for p in starts)]
        if members:
            taken.update(members)
            scores[members] = scores[members].max()
            first[members] = members[0]
    return np.lexsort((np.arange(len(scores)), first, -scores))

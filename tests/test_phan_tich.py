import pytest

from phan_tich import a12, holm


def test_a12():
    assert a12([1, 2, 3], [1, 2, 3]) == 0.5
    assert a12([4, 5], [1, 2]) == 1
    assert a12([1, 2], [2, 3]) == pytest.approx(0.125)


def test_holm():
    assert holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    assert holm([0.5, 0.9]).max() <= 1

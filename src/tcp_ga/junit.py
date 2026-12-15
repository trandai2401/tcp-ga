"""Đọc tệp kết quả JUnit XML và đổi mã ca kiểm thử của pytest sang mã dùng trong tệp đó."""
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass

# pytest làm tròn thời gian đến 1 ms. Ca ghi 0.000 được tính nửa mili giây, để tổng thời gian không bao giờ bằng 0.
MIN_DURATION = 0.0005
_ILLEGAL = re.compile("[^\t\n\r\x20-\x7e\x80-퟿-�\U00010000-\U0010ffff]")


@dataclass
class Result:
    name: str
    failed: bool
    duration: float


def junit_id(nodeid, prefix=None) -> str:
    """`tests/test_a.py::TestB::test_c[1]` thành `tests.test_a.TestB::test_c[1]` (classname::name trong XML)."""
    address, bracket, params = nodeid.partition("[")
    names = address.split("::")
    names[0] = names[0].replace("/", ".").removesuffix(".py")
    names[-1] += bracket + params
    if prefix:
        names.insert(0, prefix)
    text = ".".join(names[:-1]) + "::" + names[-1]
    text = _ILLEGAL.sub(lambda m: f"#x{ord(m[0]):02X}" if ord(m[0]) <= 0xFF else f"#x{ord(m[0]):04X}", text)
    return _normalize(text)


def _normalize(text):
    return re.sub(r"\r\n|[\t\r\n]", " ", text)      # bộ đọc XML đổi xuống dòng, tab trong thuộc tính thành dấu cách


def read_report(content: bytes):
    """Trả về (thời điểm bắt đầu hoặc None, các ca đã chạy theo đúng thứ tự chạy, số ca bị bỏ qua).

    Ca bị bỏ qua không được ghi là đạt hay thất bại. Ca gặp sự cố khi chuẩn bị môi trường được ghi là thất bại.
    Ca có nhiều dòng (thất bại rồi lỗi khi dọn dẹp) được gộp: thất bại nếu có một dòng thất bại, cộng thời gian.
    """
    root = ET.fromstring(content)
    results, skipped = {}, set()
    for case in root.iter("testcase"):
        problems = case.findall("failure") + case.findall("error")
        if any(p.get("message") == "collection failure" for p in problems):
            continue                                # không nạp được tệp kiểm thử: chưa có ca nào được chạy
        name = _normalize(f"{case.get('classname', '')}::{case.get('name', '')}")
        skip = case.find("skipped")
        if skip is not None and not problems and skip.get("type") != "pytest.xfail":
            skipped.add(name)
            continue
        duration = float((case.get("time") or "0").replace(",", ""))
        old = results.get(name)
        if old:
            old.failed, old.duration = old.failed or bool(problems), old.duration + duration
        else:
            results[name] = Result(name, bool(problems), duration)
    for r in results.values():
        r.duration = max(r.duration, MIN_DURATION)
    suite = next(root.iter("testsuite"), None)
    return (suite.get("timestamp") if suite is not None else None), list(results.values()), len(skipped - results.keys())

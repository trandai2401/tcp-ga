"""Đọc tệp cấu hình `tcp-ga.toml` (không bắt buộc) ở thư mục chạy lệnh."""
import tomllib
from dataclasses import dataclass, fields
from pathlib import Path

from .learner import Params

CONFIG_FILE = "tcp-ga.toml"


@dataclass(frozen=True)
class Config:
    params: Params = Params()
    groups: tuple = ()      # mỗi nhóm là một danh sách phần đầu của mã ca kiểm thử
    seed: int = 0


def load_config(folder) -> Config:
    path = Path(folder) / CONFIG_FILE
    if not path.exists():
        return Config()
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        raise ValueError(f"{CONFIG_FILE}: sai cú pháp ({e})") from e
    groups, seed = data.pop("groups", []), data.pop("seed", 0)
    types = {f.name: f.type for f in fields(Params)}
    for key, value in data.items():
        if key not in types:
            raise ValueError(f"{CONFIG_FILE}: không có tham số '{key}' (các tham số: {', '.join(types)}, groups, seed)")
        ok = isinstance(value, (int, float)) and 0 < value <= 1 if key == "decay" else type(value) is int and value > 0
        if not ok:
            raise ValueError(f"{CONFIG_FILE}: giá trị của '{key}' không hợp lệ: {value!r}")
    if type(seed) is not int or seed < 0:
        raise ValueError(f"{CONFIG_FILE}: 'seed' phải là số nguyên không âm")
    if not (isinstance(groups, list) and all(isinstance(g, list) and g and all(isinstance(p, str) and p for p in g)
                                             for g in groups)):
        raise ValueError(f"{CONFIG_FILE}: 'groups' phải là danh sách các nhóm, mỗi nhóm là danh sách chuỗi")
    return Config(Params(**data), tuple(map(tuple, groups)), seed)

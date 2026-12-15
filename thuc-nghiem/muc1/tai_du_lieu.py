"""Tải ba bộ dữ liệu từ kho RETECS (Git LFS) vào thư mục du-lieu/ và kiểm tra SHA-256."""
import hashlib
import json
import pathlib
import shutil
import urllib.request

FOLDER = pathlib.Path(__file__).resolve().parents[2] / "du-lieu"
LFS = "https://bitbucket.org/HelgeS/retecs.git/info/lfs/objects/batch"
FILES = {
    "paintcontrol.csv": ("7b2aa489f944177b8d0ac3c461dfa10846fad5465d66e1ffa0ab3c9fd88157b0", 13682258),
    "iofrol.csv": ("70e18e1525445f2b1193a9e2ec793365c13e61e7e44a67ce54d8fa03ea3d7022", 2482229),
    "gsdtsr.csv": ("b014a17baa867c650fdbee2bceb6a1bc79b1801292eac3e2a3b9dc065ffdaeaf", 796712018),
}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main():
    FOLDER.mkdir(exist_ok=True)
    for name, (oid, size) in FILES.items():
        path = FOLDER / name
        if not path.exists() or sha256(path) != oid:
            mime = "application/vnd.git-lfs+json"
            body = json.dumps({"operation": "download", "transfers": ["basic"],
                               "objects": [{"oid": oid, "size": size}]}).encode()
            request = urllib.request.Request(LFS, body, {"Accept": mime, "Content-Type": mime})
            answer = json.load(urllib.request.urlopen(request, timeout=60))
            url = answer["objects"][0]["actions"]["download"]["href"]
            with urllib.request.urlopen(url, timeout=60) as source, open(path, "wb") as target:
                shutil.copyfileobj(source, target)
            if sha256(path) != oid:
                raise SystemExit(f"{name}: SHA-256 không khớp, tệp tải về bị lỗi.")
        print(f"{name}: đúng SHA-256")


if __name__ == "__main__":
    main()

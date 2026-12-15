"""Gắn trạng thái vào commit qua REST API của GitHub."""
import json
import os
import urllib.error
import urllib.request

CONTEXT = "tcp-ga"
TIMEOUT = 10          # giây


def commit_sha():
    """Commit đang được kiểm thử. Với pull request, GITHUB_SHA là commit gộp tạm nên phải lấy commit đầu nhánh."""
    try:
        with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
            return json.load(f)["pull_request"]["head"]["sha"]
    except (KeyError, TypeError, OSError, ValueError):
        return os.environ.get("GITHUB_SHA")


class CommitStatus:
    def __init__(self):
        """Đọc biến môi trường ngay lúc khởi động, vì ca kiểm thử có thể sửa chúng."""
        env = os.environ
        self.on_github = env.get("GITHUB_ACTIONS") == "true"
        self.repo, self.sha, self.token = env.get("GITHUB_REPOSITORY"), commit_sha(), env.get("GITHUB_TOKEN")
        self.api = env.get("GITHUB_API_URL", "https://api.github.com")
        self.page = f"{env.get('GITHUB_SERVER_URL', 'https://github.com')}/{self.repo}/actions/runs/{env.get('GITHUB_RUN_ID')}"

    def send(self, state, description):
        """Trả về lời mô tả kết quả. Mọi lỗi đều được nuốt, vì báo sớm không được làm hỏng lần chạy."""
        if not self.on_github:
            return "không gửi (không chạy trên GitHub Actions)"
        if not (self.repo and self.sha and self.token):
            return "CẢNH BÁO: không gửi được trạng thái, thiếu biến môi trường GITHUB_TOKEN"
        body = {"state": state, "context": CONTEXT, "target_url": self.page,
                "description": description if len(description) <= 140 else description[:139] + "…"}
        request = urllib.request.Request(
            f"{self.api}/repos/{self.repo}/statuses/{self.sha}", json.dumps(body).encode(), method="POST",
            headers={"Authorization": f"Bearer {self.token}", "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json", "User-Agent": "tcp-ga"})
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                response.read()
            return "đã gửi"
        except urllib.error.HTTPError as e:
            hint = " (cần quyền statuses: write)" if e.code in (403, 404) else ""
            return f"CẢNH BÁO: GitHub API trả lời mã {e.code}{hint}"
        except Exception as e:
            return f"CẢNH BÁO: không gọi được GitHub API ({e})"

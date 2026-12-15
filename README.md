# tcp-ga

Ưu tiên ca kiểm thử hồi quy trong CI: chấm điểm mỗi ca bằng bảy đặc trưng lấy từ lịch sử kiểm thử, với bộ trọng số do giải thuật di truyền tìm và cập nhật định kỳ.

Gồm phần lõi, công cụ dòng lệnh, plugin pytest, thực nghiệm mức 1 (dữ liệu ABB, Google) và mức 2 (40 commit của networkx trên GitHub Actions).

## Dùng nhanh

```
pip install git+https://github.com/trandai2401/tcp-ga
pytest --tcp --junitxml=report.xml            # sắp xếp, chạy, báo ngay khi có ca thất bại đầu tiên
tcp-ga record report.xml                      # ghi kết quả vào kho; tự cập nhật trọng số khi đến lượt
tcp-ga report                                 # in bảng tóm tắt dạng Markdown
```

Lần đầu chưa có lịch sử nên các ca chạy theo thứ tự mặc định. Từ lần thứ hai, công cụ dùng bộ trọng số chọn tay. Sau 10 lần chạy, nếu ít nhất 5 lần có ca thất bại, giải thuật di truyền tìm bộ trọng số riêng cho dự án, rồi tìm lại sau mỗi 10 lần chạy.

| Lệnh | Công việc |
|---|---|
| `tcp-ga record TỆP` | Ghi tệp JUnit XML vào kho lịch sử; tự gọi `train` khi đến lượt |
| `tcp-ga train` | Tìm lại bộ trọng số ngay |
| `tcp-ga report` | Tóm tắt lần chạy gần nhất: ca thất bại, APFD, APFDc, so với thứ tự mặc định, thời gian tính thêm, trọng số |
| `tcp-ga order TỆP` | In lại danh sách ca (mỗi dòng một mã `classname::name`) theo thứ tự ưu tiên, cho trình chạy khác pytest |

Kho lịch sử nằm trong thư mục `.tcp` ở nơi chạy lệnh. Muốn đổi chỗ, dùng `pytest --tcp-dir` và `tcp-ga LỆNH --dir`.

## Cấu hình

Không bắt buộc. Tạo tệp `tcp-ga.toml` ở thư mục chạy lệnh; dưới đây là các giá trị mặc định:

```toml
window = 10            # W: số lần chạy gần nhất dùng để tính tỷ lệ thất bại
decay = 0.8            # lambda: hệ số giảm dần của các lần thất bại cũ
every = 10             # R: số lần chạy giữa hai lần cập nhật trọng số
memory = 20            # K: học trên tối đa chừng này lần chạy có ca thất bại
min_failed_runs = 5    # bắt đầu học khi có ít nhất chừng này lần chạy có ca thất bại
budget = 500           # B: số bộ trọng số được thử trong một lần cập nhật
seed = 0
groups = []            # ví dụ: [["tests/test_db.py"], ["tests/test_a.py::test_tao", "tests/test_a.py::test_xoa"]]
```

`groups` khai báo các ca phụ thuộc nhau. Mỗi nhóm được chạy liền nhau, giữ thứ tự mặc định bên trong; điểm của nhóm là điểm cao nhất trong nhóm.

## Dùng trên GitHub Actions

Quy trình cần quyền `statuses: write`, và bước chạy pytest cần biến `GITHUB_TOKEN`:

```yaml
permissions:
  contents: read
  statuses: write
# ... trong phần steps, sau khi cài dự án và tcp-ga:
- uses: actions/cache/restore@v6
  with:
    path: .tcp
    key: tcp-${{ github.run_id }}-${{ github.run_attempt }}
    restore-keys: tcp-
- run: pytest --tcp --junitxml=report.xml
  env:
    GITHUB_TOKEN: ${{ github.token }}
- if: ${{ !cancelled() }}
  continue-on-error: true
  run: tcp-ga record report.xml && tcp-ga report >> "$GITHUB_STEP_SUMMARY"
- if: ${{ !cancelled() }}
  uses: actions/cache/save@v6
  with:
    path: .tcp
    key: tcp-${{ github.run_id }}-${{ github.run_attempt }}
```

Tệp cấu hình đầy đủ đã chạy thật trên bản fork của networkx: `thuc-nghiem/thu-github/tcp.yml`. Kết quả: `ket-qua/thu-github/README.md`.

## Khi có sự cố

Lỗi của công cụ không làm hỏng lần kiểm thử. Nếu kho lịch sử mất hoặc hỏng, cấu hình sai, hoặc có lỗi khi chấm điểm, các ca chạy theo thứ tự mặc định và pytest in cảnh báo ở cuối. Kho hỏng được đổi tên thành `history.sqlite.hong`, rồi lệnh `record` tạo kho mới. Nếu không gọi được GitHub API, kiểm thử vẫn chạy tiếp.

## Giới hạn

- Chưa hỗ trợ chạy song song bằng `pytest-xdist`: các ca chạy theo thứ tự mặc định, có cảnh báo.
- Không dùng `--tcp` cùng `--ff` hay `pytest-randomly`: thứ tự chạy vẫn do `--tcp` quyết định, nhưng "thứ tự mặc định" trong báo cáo sẽ là thứ tự mà các tùy chọn kia tạo ra.
- Đổi thứ tự có thể làm hỏng những ca vốn phụ thuộc vào các ca chạy trước nó. Nếu các ca dùng chung bộ sinh số ngẫu nhiên, hãy đặt lại hạt trước mỗi ca như trong `thuc-nghiem/thu-github/conftest.py`; nếu chúng phụ thuộc nhau theo cách khác, khai báo trong `groups`.
- Ca bị bỏ qua (skip) không được ghi vào kho, nên luôn được coi là ca mới.
- Chỉ giữ 200 lần chạy gần nhất.

## Cấu trúc

| Thư mục, tệp | Nội dung |
|---|---|
| `src/tcp_ga/features.py` | Lịch sử kiểm thử và bảy đặc trưng |
| `src/tcp_ga/ranking.py` | Chấm điểm và sắp xếp, gồm cả nhóm ca phụ thuộc nhau |
| `src/tcp_ga/metrics.py` | APFD, APFDc, Time to First Failure |
| `src/tcp_ga/search.py` | Giải thuật di truyền, tìm kiếm ngẫu nhiên, hàm thích nghi |
| `src/tcp_ga/learner.py` | Cập nhật trọng số định kỳ, các tham số, trọng số chọn tay |
| `src/tcp_ga/config.py` | Đọc `tcp-ga.toml` |
| `src/tcp_ga/junit.py` | Đọc tệp JUnit XML |
| `src/tcp_ga/store.py` | Kho lịch sử SQLite |
| `src/tcp_ga/engine.py` | Nối kho lịch sử với phần lõi: sắp xếp, cập nhật trọng số |
| `src/tcp_ga/github.py` | Gắn trạng thái vào commit |
| `src/tcp_ga/pytest_plugin.py` | Plugin pytest |
| `src/tcp_ga/report.py` | Bảng tóm tắt |
| `src/tcp_ga/cli.py` | Các lệnh `record`, `train`, `report`, `order` |
| `thuc-nghiem/muc1/` | Bộ mô phỏng CI và các script thực nghiệm |
| `thuc-nghiem/muc1/QUY-TRINH.md` | Quy trình thực nghiệm, chốt trước khi chạy |
| `thuc-nghiem/muc2/` | Quy trình, script đưa lỗi, đẩy commit, phân tích mức 2 |
| `thuc-nghiem/thu-cong-cu/` | Script thử công cụ trên networkx trong Docker |
| `thuc-nghiem/thu-github/` | Cấu hình và script thử công cụ trên GitHub Actions |
| `tests/` | Kiểm thử tự động |
| `du-lieu/` | Dữ liệu tải về (không đưa vào Git, khoảng 813 MB) |
| `ket-qua/muc1/` | Tham số đã chọn, số liệu thô, bảng và hình |
| `ket-qua/muc2/` | Nhận xét, bảng số liệu, hình và kết quả thô của 40 commit |
| `ket-qua/thu-cong-cu/` | Kết quả lần thử công cụ trên networkx trong Docker |
| `ket-qua/thu-github/` | Kết quả lần thử công cụ trên GitHub Actions |

## Cài đặt để phát triển

Cần Python 3.11 trở lên và pytest 8 trở lên.

```
python3 -m venv .venv
.venv/bin/pip install -e ".[thuc-nghiem,test]"
.venv/bin/python -m pytest
```

## Chạy lại thực nghiệm mức 1

```
.venv/bin/python thuc-nghiem/muc1/tai_du_lieu.py       # tải và kiểm tra dữ liệu
.venv/bin/python thuc-nghiem/muc1/chon_tham_so.py      # chọn tham số trên 20% đầu
.venv/bin/python thuc-nghiem/muc1/chay.py              # chạy chính thức, 30 lần lặp
.venv/bin/python thuc-nghiem/muc1/chay.py --khong-gop  # phân tích độ nhạy
.venv/bin/python thuc-nghiem/muc1/phan_tich.py         # kiểm định, bảng, hình
```

Hạt ngẫu nhiên được cố định nên chạy lại cho cùng kết quả (trừ các số đo thời gian).

## Nguồn dữ liệu

Paint Control, IOF/ROL (ABB Robotics) và GSDTSR (Google), lấy từ kho RETECS: https://bitbucket.org/HelgeS/retecs (giấy phép MIT).

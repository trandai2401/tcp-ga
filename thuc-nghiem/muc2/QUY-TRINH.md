# Quy trình thực nghiệm mức 2

Chốt ngày 15/12/2026, trước khi chọn lỗi và trước khi chạy. Nếu phải đổi điều gì sau khi đã thấy kết quả, ghi vào mục cuối.

## Dự án

- networkx, commit gốc `c70ef2a` (14/12/2026), bản fork `trandai2401/networkx`, nhánh `thuc-nghiem`.
- Lệnh kiểm thử: `pytest --doctest-modules --pyargs networkx`, chạy tuần tự trên máy `ubuntu-latest`, Python 3.12.
- `conftest.py` ở thư mục gốc, dùng chung cho cả ba cấu hình: đặt lại hạt ngẫu nhiên trước mỗi ca (lý do: `ket-qua/thu-github/README.md`) và ghi các mốc thời gian.

## Chọn lỗi

- Ba dạng, mỗi dạng 3 lỗi: **điều kiện** (`==` ↔ `!=`, `and` ↔ `or`), **toán tử** (`+` ↔ `-`), **giá trị biên** (`<` ↔ `<=`, `>` ↔ `>=`).
- Liệt kê mọi vị trí có thể sửa trong mã nguồn networkx (không tính mã kiểm thử, `drawing`), trộn với hạt 2026, bỏ 20 vị trí đã dùng ở bản thử. Lấy các vị trí đầu danh sách của mỗi dạng làm ứng viên: 10 điều kiện, 10 toán tử, 16 biên.
- Mỗi ứng viên chạy hai lần trên GitHub: thứ tự mặc định và một thứ tự ngẫu nhiên. Nhận ứng viên nếu: cả hai lần chạy xong trong 8 phút; có từ 1 đến 50 ca thất bại; hai lần có cùng tập ca thất bại.
- Đi theo thứ tự đã trộn, lấy 3 ứng viên đạt đầu tiên của mỗi dạng; mỗi tệp mã nguồn chỉ lấy một lỗi. Thiếu thì lấy thêm ứng viên kế tiếp theo cùng quy tắc.
- Không xem vị trí hay thời gian của ca thất bại khi chọn.
- Đồng thời chạy mã gốc 6 lần (3 mặc định, 3 ngẫu nhiên) để tìm ca chập chờn.

## Chuỗi 40 commit

- 3 commit đầu không có lỗi.
- 9 lỗi xuất hiện lần lượt, thứ tự trộn với hạt 2026. Số commit mà lỗi tồn tại: ba lỗi 1 commit, ba lỗi 2 commit, ba lỗi 3 commit, trộn cùng hạt. Tổng cộng 18 commit có lỗi: 9 commit đầu tiên có lỗi, 9 commit lỗi chưa sửa.
- 19 commit không lỗi còn lại chia ngẫu nhiên vào sau mỗi lỗi, ít nhất một commit (commit sửa lỗi).
- Commit không đụng đến lỗi chỉ thêm một dòng chú thích vào cuối một tệp mã nguồn chọn ngẫu nhiên.

## Ba cấu hình

Chạy song song trên cùng commit, mỗi cấu hình có lịch sử riêng:

- **A:** thứ tự mặc định.
- **B:** `pytest --ff`, giữ `.pytest_cache` giữa các lần chạy.
- **C:** `pytest --tcp`, giữ `.tcp`. Tham số chỉnh trên GSDTSR ở mức 1 (bộ có số ca gần networkx nhất): W = 20, λ = 0,8, R = 10, K = 20, B = 500.

Chờ lần chạy trước xong mới đẩy commit sau. Nếu một cấu hình không tạo được tệp kết quả do sự cố hạ tầng thì chạy lại riêng cấu hình đó và ghi lại.

## Thước đo

Tách riêng commit đầu tiên có lỗi và commit lỗi chưa sửa.

- **Time to First Failure (TTFF):** tổng thời gian trong JUnit XML của các ca đứng trước và của chính ca thất bại đầu tiên. Đây là số chính.
- **TTFF quy đổi:** như trên, nhưng thời gian của mỗi ca là trung vị của ba cấu hình ở cùng commit. Dùng để loại khác biệt về tốc độ máy.
- **Time to Feedback:** từ lúc GitHub nhận commit (`created_at` của lượt chạy) đến lúc thấy được thất bại. A và B: lúc bước kiểm thử kết thúc. C: lúc trạng thái được gắn vào commit.
- **Tách hai nguồn cải thiện:** tính thêm Time to Feedback giả định của A và B nếu cũng báo ngay ở ca thất bại đầu tiên, dùng mốc thời gian ghi trong `conftest.py`.
- **APFD, APFDc:** tính theo lỗi; mỗi commit có một lỗi, được phát hiện ở ca thất bại đầu tiên. Chỉ để minh họa.
- **Chi phí:** thời gian sắp xếp, ghi kết quả, học trọng số; tổng thời gian các ca so với A.
- **Tính đầy đủ:** số ca thực thi của C so với A ở cùng commit.
- **Hoạt động đúng:** lần chạy của C có lịch sử nối tiếp đúng lần trước, có đúng một trạng thái và trạng thái đó đúng với kết quả.

Báo cáo trung vị và từng commit. Không kiểm định thống kê vì chỉ có 9 lỗi.

## Điều đã biết trước khi chốt

- Bản thử với 16 lỗi khác: ở commit đầu tiên có lỗi, chạy ca ngắn trước phát hiện lỗi sớm hơn thứ tự mặc định; `--ff` giống hệt thứ tự mặc định. Vì vậy phần hơn của C ở trường hợp này được dự đoán trước, chủ yếu nhờ đặc trưng thời gian chạy.
- Ở commit lỗi chưa sửa, B và C được dự đoán gần như bằng nhau.
- Tám lần chạy thử trên GitHub dùng hai lỗi không có trong thực nghiệm này.

## Thay đổi sau khi đã thấy kết quả

Không đổi quy tắc nào. Thêm một phân tích ngoài quy trình (`doi_chung.py`): so cách sắp xếp của công cụ với các cách đơn giản trên cùng lịch sử. Kết quả được ghi rõ là phân tích thêm. Kho lịch sử và `last-run.json` được nén lại sau khi tải về.

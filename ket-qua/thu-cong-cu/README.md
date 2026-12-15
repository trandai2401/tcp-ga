# Thử công cụ trên networkx, ngày 15/12/2026

Năm lần chạy liên tiếp trong Docker (Python 3.12, pytest 9.2.0) trên networkx tại commit `c70ef2a`: 11.095 ca, trong đó 11.010 ca được thực thi. Công cụ được cài từ gói đã đóng; GitHub API được thay bằng máy chủ giả lập. Đây là lần thử kỹ thuật, không phải thực nghiệm mức 2.

| Lần | Mã nguồn | Thứ tự | Ca thất bại đầu tiên, theo đồng hồ | Tổng thời gian chạy các ca đến lúc phát hiện lỗi | Ước tính theo thứ tự mặc định |
|---|---|---|---|---|---|
| 1 | Không lỗi | mặc định | – | – | – |
| 2 | Lỗi 1 xuất hiện | trọng số chọn tay | 33,1 giây | 26,4 giây | 45,4 giây |
| 3 | Lỗi 1 chưa sửa | trọng số chọn tay | 1,1 giây | 1 ms | 45,2 giây |
| 4 | Lỗi 2 xuất hiện | trọng số chọn tay | 1,5 giây | 0,4 giây | 2,3 giây |
| 5 | Lỗi 2 chưa sửa | trọng số học được | 1,2 giây | 1 ms | 2,3 giây |

- Cả năm lần, đủ 11.095 ca; kết quả đạt, thất bại đúng như dự kiến; mỗi lần gửi đúng một trạng thái.
- Thời gian tính thêm mỗi lần: sắp xếp 0,04–0,08 giây, ghi kết quả khoảng 0,07 giây, học trọng số 0,5 giây (một lần). Cả bộ chạy mất 55–60 giây.
- Ở lần 2, công cụ chưa biết gì về lỗi nên chỉ dựa vào thời gian chạy. Ca bị lỗi chạy lâu nên đứng gần cuối (vị trí 10.976, APFD 0,003), nhưng vẫn lộ sớm hơn 19 giây, vì 34 ca đứng sau nó là những ca lâu nhất của cả bộ.
- Ở lần 4, giải thuật di truyền học từ ba lần chạy và giữ nguyên bộ trọng số chọn tay vì không tìm được bộ nào tốt hơn.

Cách chạy: `thuc-nghiem/thu-cong-cu/chay-trong-docker.sh`, với networkx ở `/repo`, gói `.whl` ở `/wheel`, `github-gia.py` ở `/api.py`, kết quả ghi vào `/out`.

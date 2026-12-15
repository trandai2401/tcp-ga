# Mức 2: nhận xét kết quả

Số liệu đầy đủ: [bang-so-lieu.md](bang-so-lieu.md). Quy trình, chốt trước khi chạy: [QUY-TRINH.md](../../thuc-nghiem/muc2/QUY-TRINH.md). Hình: [Time to Feedback](hinh-4-4-phan-hoi.png).

40 commit trên bản fork networkx, 18 commit có lỗi (9 lỗi), mỗi commit chạy ba cấu hình: A thứ tự mặc định, B `pytest --ff`, C công cụ.

## Kết quả chính

| Trung vị, giây | A | B | C |
|---|---|---|---|
| Commit đầu tiên có lỗi: Time to First Failure | 48,4 | 56,1 | **1,5** |
| Commit đầu tiên có lỗi: Time to Feedback | 173 | 163 | **49** |
| Lỗi chưa sửa: Time to First Failure | 48,4 | dưới 0,1 | dưới 0,1 |
| Lỗi chưa sửa: Time to Feedback | 166 | 158 | **44** |

- Công cụ báo lỗi sớm hơn cả A và B ở 18/18 commit có lỗi. So với A, Time to Feedback giảm 70% ở lỗi mới và 75% ở lỗi chưa sửa (trung vị).
- Không báo nhầm ở 22 commit không có lỗi.

## Phần cải thiện đến từ đâu

Time to Feedback trung bình, giây:

| Trường hợp | A, báo khi chạy xong | A, nếu cũng báo sớm | C | Nhờ báo sớm | Nhờ đổi thứ tự |
|---|---|---|---|---|---|
| Commit đầu tiên có lỗi | 170 | 103 | 51 | 67 | 52 |
| Lỗi chưa sửa | 163 | 93 | 43 | 70 | 50 |

Hơn một nửa phần cải thiện đến từ việc báo ngay, không phải từ thứ tự. Ở lỗi chưa sửa, nếu `--ff` cũng báo sớm thì ngang công cụ (44 giây).

Khoảng 42 giây trong Time to Feedback của C là thời gian cài đặt môi trường và khởi động pytest, đổi thứ tự không giảm được.

## Vai trò của giải thuật di truyền

Phân tích này **không có trong quy trình chốt trước**; làm thêm sau khi đã thấy kết quả, để biết phần hơn đến từ đâu. Cách làm: phát lại lịch sử của C, ở mỗi commit sắp xếp bằng cách khác (`doi_chung.py`). Phát lại bằng trọng số của chính công cụ cho đúng vị trí đã chạy thật.

| TTFF quy đổi, giây: trung vị / trung bình | Lỗi mới | Lỗi chưa sửa |
|---|---|---|
| Công cụ (trọng số học được từ commit 11) | 1,57 / 3,57 | 0,00 / 0,01 |
| Trọng số chọn tay | 1,57 / 3,70 | 0,00 / 0,01 |
| Chỉ "ca ngắn chạy trước" | 1,53 / 3,48 | 1,26 / 5,72 |
| "Ca vừa thất bại" rồi đến "ca ngắn" | 1,53 / 3,48 | 0,00 / 0,01 |

- Ở lỗi mới, phần hơn `--ff` đến từ **đặc trưng thời gian chạy**: ca ngắn chạy trước. Giải thuật di truyền tự tìm ra quy tắc này (x5 đi từ −0,30 đến −0,96, x2 và x3 luôn dương), nhưng không tốt hơn quy tắc đặt tay.
- Kết luận này khớp với mức 1: giá trị của giải thuật di truyền là tự tìm được trọng số ngang người chọn tay, không phải tốt hơn.

## Chi phí, tích hợp, tính đầy đủ

- Sắp xếp và ghi kết quả: 0,68% tổng thời gian các ca; sắp xếp lâu nhất 0,97 giây. Học trọng số 1,7–4,5 giây, 10 lần chạy một lần.
- Tổng thời gian các ca của C so với A: trung vị 1,064, nhưng từng commit dao động từ 0,67 đến 1,84 và C lâu hơn ở 23/40 commit (Wilcoxon p = 0,745). Không thấy đổi thứ tự làm chậm bộ kiểm thử; khác biệt chủ yếu do tốc độ máy của GitHub.
- 40/40 lần chạy đúng: lịch sử nối tiếp, một trạng thái, trạng thái đúng. Ba cấu hình thực thi cùng 11.010 ca ở cả 40 commit.
- Không phải sửa tệp kiểm thử nào của networkx, nhưng phải thêm một `conftest.py` để đặt lại hạt ngẫu nhiên trước mỗi ca.

## Giới hạn

- Chỉ 9 lỗi, do script đưa vào, trên một dự án; không kiểm định thống kê.
- networkx có rất nhiều ca chạy dưới 1 mili giây, nên "ca ngắn chạy trước" đặc biệt có lợi. Dự án có thời gian các ca đồng đều sẽ được lợi ít hơn.
- Cải thiện theo số ca (APFD) ít hơn theo thời gian (APFDc): ở lỗi mới, trung vị 0,827 so với 0,584 và 0,987 so với 0,558. Với lỗi 1, 4 và 9, ca thất bại bị đẩy xuống vị trí sau so với mặc định; lỗi 9 còn bị phát hiện muộn hơn 0,25 giây.
- Chuỗi commit không có ca kiểm thử mới thật sự, nên chưa đánh giá được đặc trưng x7.

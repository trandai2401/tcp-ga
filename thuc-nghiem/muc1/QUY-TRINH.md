# Quy trình thực nghiệm mức 1

Chốt ngày 15/12/2026, trước khi chạy chính thức. Nếu phải đổi điều gì sau khi đã thấy kết quả, ghi vào mục cuối.

## Dữ liệu

- Ba bộ: Paint Control, IOF/ROL (ABB), GSDTSR (Google), lấy từ kho RETECS, có kiểm tra SHA-256.
- Một ca xuất hiện nhiều lần trong cùng một lần chạy CI được **gộp thành một**: thất bại nếu có ít nhất một lần thất bại, thời gian là trung bình, vị trí là lần xuất hiện đầu tiên.
- Thứ tự mặc định là thứ tự dòng trong tệp dữ liệu.

## Chia dữ liệu

- 20% lần chạy CI đầu tiên: chỉ để chọn tham số.
- 80% còn lại: chỉ để đánh giá. Trọng số vẫn được cập nhật định kỳ, chỉ dùng các lần chạy đã qua.
- Chỉ đánh giá (và chỉ học) trên lần chạy có từ 6 ca trở lên, có ca thất bại và có ca đạt. Số lần chạy bị loại được báo cáo.

## Chọn tham số (chỉ trên 20% đầu)

- Lưới: W ∈ {5, 10, 20}; λ ∈ {0,6; 0,8; 0,9}; R ∈ {5, 10, 20}; K ∈ {10, 20, 40}. Tổng cộng 81 tổ hợp, mỗi tổ hợp chạy 5 lần với hạt ngẫu nhiên khác nhau.
- Chọn tổ hợp có APFDc trung bình cao nhất. Nếu bằng nhau, chọn tổ hợp tính ít hơn (R lớn hơn, rồi K nhỏ hơn).
- B = 500 cho cả ba bộ. Bắt đầu học khi có ít nhất 5 lần chạy có ca thất bại.
- Hệ số α của Kim & Porter cũng được chọn trên 20% đầu, trong {0,1; 0,2; …; 0,9}, để so sánh công bằng.
- Trọng số chọn tay cố định trong mã nguồn (`learner.py`), không chỉnh.

## Các phương pháp

- Bốn phương pháp đơn giản: mặc định, ngẫu nhiên, ca vừa thất bại trước, Kim & Porter.
- Phương pháp đề xuất (GA); đối chứng cùng công thức: trọng số chọn tay, tìm kiếm ngẫu nhiên cùng ngân sách B.
- Hai mốc thêm, vì APFDc có tính thời gian chạy: ca ngắn chạy trước; ca ngắn kết hợp ca mới thất bại, trọng số bằng nhau.
- Thứ tự tối ưu (tham khảo): các ca thất bại trước, ca ngắn hơn trước.

## Phân tích

- Phương pháp có yếu tố ngẫu nhiên chạy 30 lần; với mỗi lần chạy CI lấy trung bình 30 lần.
- Thước đo chính: APFDc. Phụ: APFD, TTFF.
- So sánh chính: GA với phương pháp tốt nhất trong bốn phương pháp đơn giản, kiểm định Wilcoxon hai phía theo cặp lần chạy CI, hiệu chỉnh Holm cho ba bộ dữ liệu.
- So sánh phụ: GA với từng phương pháp còn lại, hiệu chỉnh Holm cho toàn bộ các phép so phụ.
- Độ lớn khác biệt: A12 và chênh lệch trung bình, kèm khoảng tin cậy 95% (bootstrap theo lần chạy CI).
- Phân tích độ nhạy: chạy lại không gộp dòng trùng, giữ nguyên tham số đã chọn.

## Điều đã biết trước khi chốt

Trước đó đã có một bản chạy thử với tham số đặt tay (W = 10, λ = 0,8, R = 10, K = 20, B = 500), có nhìn vào kết quả trên phần 80%. Kết quả thử: GA hơn mặc định, ngang tìm kiếm ngẫu nhiên và trọng số chọn tay. Quy trình trên không được điều chỉnh để thay đổi kết quả đó; hai mốc "ca ngắn" được thêm vào làm việc so sánh khó hơn cho GA.

## Thay đổi sau khi đã thấy kết quả

Chưa có.

## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 16, commit `6e9dffe52c`: 11010 ca đã chạy, **0 ca thất bại**. Thứ tự: trọng số học được.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 542 ms |
| Ghi kết quả (`record`) | 176 ms |
| Tổng thời gian của các ca kiểm thử | 114,3 giây |

### Trọng số đã dùng (học sau lần chạy thứ 10)

| Đặc trưng | Trọng số |
|---|---|
| x1 tỷ lệ thất bại gần đây | -0,66 |
| x2 độ gần của lần thất bại cuối | +0,88 |
| x3 vừa thất bại | +1,00 |
| x4 số lần thất bại có giảm dần | -0,28 |
| x5 thời gian chạy | -0,40 |
| x6 lâu chưa chạy | -0,81 |
| x7 ca mới | -0,90 |

Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau.

### 7 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 26 ms | 55,3 giây |
| APFD trung bình | 0,659 | 0,239 |
| APFDc trung bình | 0,914 | 0,235 |

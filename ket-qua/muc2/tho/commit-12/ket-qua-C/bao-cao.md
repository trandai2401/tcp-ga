## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 12, commit `c8f2d12ad8`: 11010 ca đã chạy, **0 ca thất bại**. Thứ tự: trọng số học được.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 486 ms |
| Ghi kết quả (`record`) | 180 ms |
| Tổng thời gian của các ca kiểm thử | 134,9 giây |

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

### 6 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 25 ms | 67,0 giây |
| APFD trung bình | 0,734 | 0,223 |
| APFDc trung bình | 0,941 | 0,215 |

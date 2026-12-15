## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 20, commit `f91e509113`: 11010 ca đã chạy, **0 ca thất bại**. Thứ tự: trọng số học được.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 511 ms |
| Ghi kết quả (`record`) | 152 ms |
| Cập nhật trọng số (`train`) | 2,2 giây |
| Tổng thời gian của các ca kiểm thử | 76,1 giây |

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
Từ lần chạy sau sẽ dùng bộ trọng số mới (APFDc trên dữ liệu học: 0,949).

### 9 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 26 ms | 52,6 giây |
| APFD trung bình | 0,700 | 0,386 |
| APFDc trung bình | 0,930 | 0,376 |

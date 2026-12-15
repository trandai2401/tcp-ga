## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 30, commit `f8a9315140`: 11010 ca đã chạy, **0 ca thất bại**. Thứ tự: trọng số học được.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 877 ms |
| Ghi kết quả (`record`) | 219 ms |
| Cập nhật trọng số (`train`) | 4,5 giây |
| Tổng thời gian của các ca kiểm thử | 118,1 giây |

### Trọng số đã dùng (học sau lần chạy thứ 20)

| Đặc trưng | Trọng số |
|---|---|
| x1 tỷ lệ thất bại gần đây | -0,82 |
| x2 độ gần của lần thất bại cuối | +0,91 |
| x3 vừa thất bại | +0,74 |
| x4 số lần thất bại có giảm dần | -0,05 |
| x5 thời gian chạy | -0,78 |
| x6 lâu chưa chạy | -0,56 |
| x7 ca mới | +0,80 |

Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau.
Từ lần chạy sau sẽ dùng bộ trọng số mới (APFDc trên dữ liệu học: 0,955).

### 13 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 807 ms | 52,6 giây |
| APFD trung bình | 0,698 | 0,407 |
| APFDc trung bình | 0,942 | 0,406 |

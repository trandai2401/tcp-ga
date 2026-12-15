## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 7, commit `75034eaf5d`: 11010 ca đã chạy, **0 ca thất bại**. Thứ tự: trọng số chọn tay.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 226 ms |
| Ghi kết quả (`record`) | 136 ms |
| Tổng thời gian của các ca kiểm thử | 113,6 giây |

### Trọng số đã dùng (trọng số chọn tay)

| Đặc trưng | Trọng số |
|---|---|
| x1 tỷ lệ thất bại gần đây | +0,50 |
| x2 độ gần của lần thất bại cuối | +0,80 |
| x3 vừa thất bại | +1,00 |
| x4 số lần thất bại có giảm dần | +0,50 |
| x5 thời gian chạy | -0,30 |
| x6 lâu chưa chạy | +0,10 |
| x7 ca mới | +0,50 |

Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau.

### 3 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 26 ms | 80,8 giây |
| APFD trung bình | 0,674 | 0,096 |
| APFDc trung bình | 0,915 | 0,034 |

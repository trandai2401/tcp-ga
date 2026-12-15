## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 31, commit `d60cc70c32`: 11010 ca đã chạy, **0 ca thất bại**. Thứ tự: trọng số học được.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 920 ms |
| Ghi kết quả (`record`) | 235 ms |
| Tổng thời gian của các ca kiểm thử | 119,1 giây |

### Trọng số đã dùng (học sau lần chạy thứ 30)

| Đặc trưng | Trọng số |
|---|---|
| x1 tỷ lệ thất bại gần đây | -0,82 |
| x2 độ gần của lần thất bại cuối | +1,00 |
| x3 vừa thất bại | +0,93 |
| x4 số lần thất bại có giảm dần | -0,07 |
| x5 thời gian chạy | -0,79 |
| x6 lâu chưa chạy | -0,57 |
| x7 ca mới | +0,86 |

Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau.

### 13 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 807 ms | 52,6 giây |
| APFD trung bình | 0,698 | 0,407 |
| APFDc trung bình | 0,942 | 0,406 |

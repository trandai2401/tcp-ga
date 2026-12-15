## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 4, commit `commit4`: 11010 ca đã chạy, **1 ca thất bại**. Thứ tự: trọng số chọn tay.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 404 ms | 2,3 giây |
| APFD | 0,991 | 0,986 |
| APFDc | 0,992 | 0,952 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 1,5 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.approximation.tests.test_traveling_salesman.TestSimulatedAnnealingTSP::test_failure_of_costs_too_high_when_iterations_low` | 104 | 155 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 69 ms |
| Ghi kết quả (`record`) | 69 ms |
| Cập nhật trọng số (`train`) | 483 ms |
| Tổng thời gian của các ca kiểm thử | 48,1 giây |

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
Từ lần chạy sau sẽ dùng bộ trọng số mới (APFDc trên dữ liệu học: 0,814).

### 3 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 404 ms | 45,2 giây |
| APFD trung bình | 0,665 | 0,401 |
| APFDc trung bình | 0,814 | 0,352 |

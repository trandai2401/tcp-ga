## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 5, commit `c33fc0b575`: 11010 ca đã chạy, **1 ca thất bại**. Thứ tự: trọng số chọn tay.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 26 ms | 82,7 giây |
| APFD | 1,000 | 0,096 |
| APFDc | 1,000 | 0,032 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 8,2 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.generators.tests.test_random_graphs.TestGeneratorsRandom::test_random_graph` | 1 | 9957 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 286 ms |
| Ghi kết quả (`record`) | 110 ms |
| Tổng thời gian của các ca kiểm thử | 85,5 giây |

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

### 2 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 10,7 giây | 81,7 giây |
| APFD trung bình | 0,511 | 0,096 |
| APFDc trung bình | 0,872 | 0,033 |

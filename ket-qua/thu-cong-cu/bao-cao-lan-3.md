## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 3, commit `commit3`: 11010 ca đã chạy, **1 ca thất bại**. Thứ tự: trọng số chọn tay.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 1,0 ms | 45,2 giây |
| APFD | 1,000 | 0,108 |
| APFDc | 1,000 | 0,051 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 1,1 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.generators.tests.test_joint_degree_seq::test_directed_joint_degree_graph` | 1 | 9819 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 63 ms |
| Ghi kết quả (`record`) | 64 ms |
| Tổng thời gian của các ca kiểm thử | 47,6 giây |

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
| Phát hiện lỗi đầu tiên, trung vị | 13,2 giây | 45,3 giây |
| APFD trung bình | 0,502 | 0,108 |
| APFDc trung bình | 0,725 | 0,052 |

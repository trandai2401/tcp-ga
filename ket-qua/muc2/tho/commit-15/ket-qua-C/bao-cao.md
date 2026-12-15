## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 15, commit `9ba62e7d1c`: 11010 ca đã chạy, **4 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 4,2 giây | 52,6 giây |
| APFD | 0,206 | 0,334 |
| APFDc | 0,754 | 0,351 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 24,2 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.tests.test_planar_drawing::test_graph1` | 4754 | 6740 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planar_drawing::test_grid_graph` | 9541 | 6743 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planar_drawing::test_graph2` | 9715 | 6741 | không có đặc trưng nào |
| `networkx.drawing.layout::networkx.drawing.layout.planar_layout` | 10972 | 9122 | độ gần của lần thất bại cuối (+0,22) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 323 ms |
| Ghi kết quả (`record`) | 146 ms |
| Tổng thời gian của các ca kiểm thử | 89,1 giây |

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

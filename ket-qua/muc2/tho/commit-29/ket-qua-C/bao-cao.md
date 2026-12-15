## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 29, commit `4b0df9dbd0`: 11010 ca đã chạy, **3 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 3,1 giây | 78,4 giây |
| APFD | 0,469 | 0,106 |
| APFDc | 0,939 | 0,049 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 15,0 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.generators.tests.test_lattice.TestTriangularLatticeGraph::test_lattice_points` | 4272 | 9838 | không có đặc trưng nào |
| `networkx.generators.tests.test_lattice.TestTriangularLatticeGraph::test_directed` | 4273 | 9839 | không có đặc trưng nào |
| `networkx.generators.tests.test_lattice.TestTriangularLatticeGraph::test_periodic` | 8999 | 9841 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 616 ms |
| Ghi kết quả (`record`) | 167 ms |
| Tổng thời gian của các ca kiểm thử | 82,5 giây |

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

### 13 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 807 ms | 52,6 giây |
| APFD trung bình | 0,698 | 0,407 |
| APFDc trung bình | 0,942 | 0,406 |

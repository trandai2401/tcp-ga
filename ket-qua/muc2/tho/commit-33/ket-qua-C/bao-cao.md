## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 33, commit `747b7888ef`: 11010 ca đã chạy, **4 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 3,0 ms | 48,0 giây |
| APFD | 1,000 | 0,545 |
| APFDc | 1,000 | 0,573 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 11,8 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.shortest_paths.tests.test_generic.TestGenericPath::test_all_shortest_paths` | 1 | 5153 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.shortest_paths.tests.test_generic.TestGenericPath::test_all_shortest_paths_raise` | 2 | 5155 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.shortest_paths.tests.test_generic.TestGenericPath::test_bad_method` | 3 | 5156 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.shortest_paths.generic::networkx.algorithms.shortest_paths.generic.all_shortest_paths` | 4 | 4584 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 906 ms |
| Ghi kết quả (`record`) | 232 ms |
| Tổng thời gian của các ca kiểm thử | 115,2 giây |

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

### 15 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 807 ms | 52,6 giây |
| APFD trung bình | 0,717 | 0,425 |
| APFDc trung bình | 0,947 | 0,430 |

## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 37, commit `00fab6aed6`: 11010 ca đã chạy, **11 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 513 ms | 37 ms |
| APFD | 0,171 | 0,992 |
| APFDc | 0,746 | 0,970 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 11,2 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.approximation.tests.test_kcomponents.TestAntiGraph::test_degree` | 106 | 100 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents.TestAntiGraph::test_degree_thingraph` | 5514 | 107 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents.TestAntiGraph::test_core_number` | 9308 | 101 | không có đặc trưng nào |
| `networkx.algorithms.approximation.kcomponents::networkx.algorithms.approximation.kcomponents.k_components` | 9639 | 15 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_karate_1` | 10470 | 95 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_karate_0` | 10669 | 92 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_highly_connected_gnp_graph` | 10826 | 94 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_two_icosahedra_with_connector_nodes` | 10892 | 93 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_torrents_and_ferraro_graph` | 10986 | 90 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_example_1_detail_3_and_4` | 10990 | 96 | không có đặc trưng nào |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_example_1` | 10991 | 91 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 737 ms |
| Ghi kết quả (`record`) | 182 ms |
| Tổng thời gian của các ca kiểm thử | 99,0 giây |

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

### 16 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 660 ms | 50,3 giây |
| APFD trung bình | 0,683 | 0,461 |
| APFDc trung bình | 0,935 | 0,463 |

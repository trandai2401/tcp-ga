## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 38, commit `723e8f3be3`: 11010 ca đã chạy, **11 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 7,0 ms | 40 ms |
| APFD | 1,000 | 0,992 |
| APFDc | 0,996 | 0,971 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 11,3 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.approximation.tests.test_kcomponents.TestAntiGraph::test_core_number` | 1 | 101 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents.TestAntiGraph::test_degree` | 2 | 100 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents.TestAntiGraph::test_degree_thingraph` | 3 | 107 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_highly_connected_gnp_graph` | 4 | 94 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.kcomponents::networkx.algorithms.approximation.kcomponents.k_components` | 5 | 15 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_karate_0` | 6 | 92 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_karate_1` | 7 | 95 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_two_icosahedra_with_connector_nodes` | 8 | 93 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_torrents_and_ferraro_graph` | 9 | 90 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_example_1` | 10 | 91 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |
| `networkx.algorithms.approximation.tests.test_kcomponents::test_example_1_detail_3_and_4` | 11 | 96 | độ gần của lần thất bại cuối (+1,00), vừa thất bại (+0,92) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 829 ms |
| Ghi kết quả (`record`) | 223 ms |
| Tổng thời gian của các ca kiểm thử | 109,3 giây |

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

### 17 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 513 ms | 48,0 giây |
| APFD trung bình | 0,702 | 0,492 |
| APFDc trung bình | 0,938 | 0,493 |

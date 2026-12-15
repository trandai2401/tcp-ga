## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 18, commit `55840f5e46`: 11010 ca đã chạy, **4 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 3,0 ms | 12,1 giây |
| APFD | 1,000 | 0,902 |
| APFDc | 1,000 | 0,892 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 11,9 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_undirected` | 1 | 1075 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,88) |
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_directed` | 2 | 1076 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,88) |
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_selfloops` | 3 | 1077 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,88) |
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_most_valuable_edge` | 4 | 1078 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,88) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 369 ms |
| Ghi kết quả (`record`) | 166 ms |
| Tổng thời gian của các ca kiểm thử | 112,2 giây |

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

### 9 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 26 ms | 52,6 giây |
| APFD trung bình | 0,700 | 0,386 |
| APFDc trung bình | 0,930 | 0,376 |

## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 17, commit `9549f40bae`: 11010 ca đã chạy, **4 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 2,9 giây | 14,7 giây |
| APFD | 0,692 | 0,902 |
| APFDc | 0,970 | 0,845 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 12,6 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_undirected` | 3391 | 1075 | không có đặc trưng nào |
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_directed` | 3392 | 1076 | không có đặc trưng nào |
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_selfloops` | 3393 | 1077 | không có đặc trưng nào |
| `networkx.algorithms.community.tests.test_centrality.TestGirvanNewman::test_most_valuable_edge` | 3394 | 1078 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 446 ms |
| Ghi kết quả (`record`) | 152 ms |
| Tổng thời gian của các ca kiểm thử | 95,1 giây |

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

### 8 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 759 ms | 53,9 giây |
| APFD trung bình | 0,663 | 0,322 |
| APFDc trung bình | 0,921 | 0,311 |

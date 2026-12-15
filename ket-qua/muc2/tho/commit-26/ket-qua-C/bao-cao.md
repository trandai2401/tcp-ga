## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 26, commit `1d8c77253c`: 11010 ca đã chạy, **11 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 3,0 ms | 54,7 giây |
| APFD | 1,000 | 0,398 |
| APFDc | 1,000 | 0,460 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 12,6 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.tests.test_richclub::test_richclub` | 1 | 6832 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_richclub_seed` | 2 | 6833 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_richclub_normalized` | 3 | 6834 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_richclub4` | 4 | 6838 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_rich_club_leq_3_nodes_unnormalized` | 5 | 6842 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_rich_club_leq_3_nodes_normalized` | 6 | 6843 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_rich_club_zero_division_error` | 7 | 6844 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_rich_club_invalid_n_samples` | 8 | 6835 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_richclub3` | 9 | 6837 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.richclub::networkx.algorithms.richclub.rich_club_coefficient` | 10 | 4577 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |
| `networkx.algorithms.tests.test_richclub::test_richclub2` | 11 | 6836 | độ gần của lần thất bại cuối (+0,91), vừa thất bại (+0,74) |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 761 ms |
| Ghi kết quả (`record`) | 228 ms |
| Tổng thời gian của các ca kiểm thử | 130,3 giây |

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

### 12 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 417 ms | 50,0 giây |
| APFD trung bình | 0,717 | 0,432 |
| APFDc trung bình | 0,942 | 0,436 |

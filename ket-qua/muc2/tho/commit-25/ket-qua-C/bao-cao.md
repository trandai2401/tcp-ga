## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 25, commit `90149f6515`: 11010 ca đã chạy, **11 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 807 ms | 42,4 giây |
| APFD | 0,549 | 0,398 |
| APFDc | 0,954 | 0,501 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 11,5 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.tests.test_richclub::test_rich_club_invalid_n_samples` | 906 | 6835 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_richclub4` | 907 | 6838 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_rich_club_leq_3_nodes_unnormalized` | 911 | 6842 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_richclub` | 5598 | 6832 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_richclub_seed` | 5599 | 6833 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_richclub_normalized` | 5600 | 6834 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_richclub3` | 5601 | 6837 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_rich_club_leq_3_nodes_normalized` | 5602 | 6843 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_rich_club_zero_division_error` | 5603 | 6844 | không có đặc trưng nào |
| `networkx.algorithms.richclub::networkx.algorithms.richclub.rich_club_coefficient` | 8411 | 4577 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_richclub::test_richclub2` | 9866 | 6836 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 628 ms |
| Ghi kết quả (`record`) | 187 ms |
| Tổng thời gian của các ca kiểm thử | 109,5 giây |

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

### 11 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 807 ms | 47,3 giây |
| APFD trung bình | 0,691 | 0,435 |
| APFDc trung bình | 0,937 | 0,434 |

## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 21, commit `406ebf5673`: 11010 ca đã chạy, **4 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 874 ms | 15,2 giây |
| APFD | 0,752 | 0,907 |
| APFDc | 0,977 | 0,889 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 14,4 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.coloring.tests.test_coloring.TestColoring::test_case_V_plus_not_in_A_cal` | 449 | 1026 | không có đặc trưng nào |
| `networkx.algorithms.coloring.tests.test_coloring.TestColoring::test_cast_no_solo` | 450 | 1027 | không có đặc trưng nào |
| `networkx.algorithms.coloring.tests.test_coloring.TestColoring::test_hard_prob` | 5017 | 1028 | không có đặc trưng nào |
| `networkx.algorithms.coloring.tests.test_coloring.TestColoring::test_hardest_prob` | 5018 | 1029 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 776 ms |
| Ghi kết quả (`record`) | 216 ms |
| Tổng thời gian của các ca kiểm thử | 135,9 giây |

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

### 10 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 450 ms | 50,0 giây |
| APFD trung bình | 0,706 | 0,438 |
| APFDc trung bình | 0,935 | 0,427 |

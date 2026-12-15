## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 32, commit `d06cfff848`: 11010 ca đã chạy, **4 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 1,4 giây | 53,5 giây |
| APFD | 0,689 | 0,545 |
| APFDc | 0,967 | 0,594 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 17,6 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.shortest_paths.tests.test_generic.TestGenericPath::test_all_shortest_paths_raise` | 516 | 5155 | không có đặc trưng nào |
| `networkx.algorithms.shortest_paths.tests.test_generic.TestGenericPath::test_bad_method` | 517 | 5156 | không có đặc trưng nào |
| `networkx.algorithms.shortest_paths.tests.test_generic.TestGenericPath::test_all_shortest_paths` | 4850 | 5153 | không có đặc trưng nào |
| `networkx.algorithms.shortest_paths.generic::networkx.algorithms.shortest_paths.generic.all_shortest_paths` | 7836 | 4584 | không có đặc trưng nào |

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 965 ms |
| Ghi kết quả (`record`) | 267 ms |
| Tổng thời gian của các ca kiểm thử | 136,1 giây |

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

### 14 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 841 ms | 53,0 giây |
| APFD trung bình | 0,697 | 0,417 |
| APFDc trung bình | 0,943 | 0,419 |

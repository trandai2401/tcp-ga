# Thử công cụ trên GitHub Actions, ngày 15/12/2026

Tám lần chạy liên tiếp trên bản fork [trandai2401/networkx](https://github.com/trandai2401/networkx/commits/thu-cong-cu/), nhánh `thu-cong-cu`, bắt đầu từ commit gốc `c70ef2a`. Máy chạy chuẩn `ubuntu-latest` (ubuntu-26.04), Python 3.12.16, pytest 9.2.0. Mỗi lần 11.087 ca, trong đó 11.010 ca được ghi vào kho (không tính ca bị bỏ qua). Đây là lần thử kỹ thuật, không phải thực nghiệm mức 2.

| Lần | Mã nguồn | Trạng thái gắn vào commit sau | Bước kiểm thử kết thúc sau | Tổng thời gian các ca đến lúc phát hiện lỗi | Ước tính theo thứ tự mặc định |
|---|---|---|---|---|---|
| [1](https://github.com/trandai2401/networkx/actions/runs/49576002915) | Mã gốc | đạt, khi chạy xong | 132 giây | – | – |
| [2](https://github.com/trandai2401/networkx/actions/runs/49579556218) | Lỗi 1 xuất hiện | 104 giây | 175 giây | 66,1 giây | 127,2 giây |
| [3](https://github.com/trandai2401/networkx/actions/runs/49580415934) | Lỗi 1 chưa sửa | 13 giây | 141 giây | 3 ms | 105,1 giây |
| [4](https://github.com/trandai2401/networkx/actions/runs/49581114346) | Sửa lỗi 1, lỗi 2 xuất hiện | 13 giây | 114 giây | 0,6 giây | 4,0 giây |
| [5](https://github.com/trandai2401/networkx/actions/runs/49581748598) | Sửa hết lỗi, nhưng một ca hỏng do thứ tự chạy | 40 giây | 141 giây | 10,6 giây | không áp dụng |
| [6](https://github.com/trandai2401/networkx/actions/runs/49587183870) | Mã gốc, đặt lại hạt ngẫu nhiên trước mỗi ca | đạt, khi chạy xong | 147 giây | – | – |
| [7](https://github.com/trandai2401/networkx/actions/runs/49588142486) | Lỗi 1 xuất hiện trở lại | 12 giây | 144 giây | 10 ms | 107,4 giây |
| [8](https://github.com/trandai2401/networkx/actions/runs/49588981869) | Lỗi 1 chưa sửa | 13 giây | 134 giây | 4 ms | 96,6 giây |

Hai cột thời gian giữa tính từ lúc bước kiểm thử bắt đầu, gồm khoảng 11 giây pytest khởi động.

- Mỗi lần gửi đúng một trạng thái. Lịch sử được lưu và đọc lại đúng qua cả tám lần.
- Thời gian tính thêm mỗi lần: sắp xếp 0,06–0,35 giây, ghi kết quả 0,11–0,45 giây; học trọng số 0,9 giây và 1,2 giây (sau lần 4 và lần 8).
- Bộ trọng số học được sau lần 4 trùng với bộ chọn tay, nên lần thử này không cho thấy lợi ích của việc học.
- Cùng một bộ kiểm thử nhưng bước chạy mất từ 114 đến 175 giây, do các máy chạy của GitHub nhanh chậm khác nhau.

## Ca hỏng ở lần 5

`test_infomap.py::test_isolated_nodes` hỏng dù mã giống hệt bản gốc. Ca này gọi thuật toán ngẫu nhiên mà không truyền hạt, nên dùng bộ sinh số chung của Python. Một số ca khác của networkx lại đặt hạt cho bộ sinh số chung đó (`random.seed(42)`), nên trạng thái mà ca này nhận được phụ thuộc vào các ca chạy trước nó.

| Phép thử trên mã gốc | Kết quả |
|---|---|
| Gọi riêng thuật toán với nhiều trạng thái ngẫu nhiên | Hỏng 6/20.000 lần trên máy GitHub (x86), 17/100.000 lần trên máy ARM |
| Chạy lại đúng thứ tự của lần 5 | Hỏng 8/8 lần |
| Đúng thứ tự đó, đặt lại hạt trước mỗi ca | Đạt 2/2 lần |
| Trộn ngẫu nhiên toàn bộ các ca, không đặt lại hạt | Đạt 4/4 lần |
| Trộn ngẫu nhiên toàn bộ các ca, có đặt lại hạt | Đạt 4/4 lần |

Cách xử lý: đặt lại hạt ngẫu nhiên trước mỗi ca (`thuc-nghiem/thu-github/conftest.py`). Dùng từ lần 6. Các lượt chẩn đoán: [chạy riêng trên x86](https://github.com/trandai2401/networkx/actions/runs/49583196647), [chạy lại 6 lần](https://github.com/trandai2401/networkx/actions/runs/49584411694), [13 phép so sánh](https://github.com/trandai2401/networkx/actions/runs/49584883950). Trong các lượt chạy lại thứ tự của lần 5 có thêm một dòng "1 error": đó là do script chẩn đoán quên đóng tệp, không phải lỗi của networkx hay của công cụ.

Cấu hình đã dùng: `thuc-nghiem/thu-github/tcp.yml`. Tệp kết quả JUnit XML của lần 1–8: `report-lan-*.xml.gz`.

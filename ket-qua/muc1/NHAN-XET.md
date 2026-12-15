# Mức 1: nhận xét kết quả

Số liệu đầy đủ: [bang-so-lieu.md](bang-so-lieu.md). Quy trình: [QUY-TRINH.md](../../thuc-nghiem/muc1/QUY-TRINH.md). Hình: [APFDc](hinh-4-2-apfdc.png), [trọng số](hinh-4-3-trong-so.png).

## Trả lời giả thuyết của đề cương

| Giả thuyết | Kết quả |
|---|---|
| Tốt hơn rõ rệt so với thứ tự mặc định | **Đúng trên cả ba bộ.** APFDc tăng 0,23 (Paint Control), 0,18 (IOF/ROL), 0,46 (GSDTSR); p < 0,001; mức khác biệt lớn |
| Ít nhất ngang phương pháp đơn giản tốt nhất (Kim & Porter) | **Đúng.** Hơn có ý nghĩa thống kê trên hai bộ ABB (+0,029 và +0,027) nhưng mức khác biệt không đáng kể; ngang nhau trên GSDTSR |

## Vai trò của giải thuật di truyền

- Trên dữ liệu học, GA tìm được bộ trọng số tốt hơn tìm kiếm ngẫu nhiên trong 93–99% số lần cập nhật.
- Trên các lần chạy sau đó, phần hơn này gần như mất: chênh lệch giữa hai cách không quá 0,004. Trên GSDTSR có ý nghĩa thống kê (p = 0,007) nhưng quá nhỏ để có ích.
- GA **ngang trọng số chọn tay** trên cả ba bộ: không có khác biệt có ý nghĩa thống kê sau hiệu chỉnh. Trên Paint Control, chọn tay cao hơn 0,014.
- Cách ghép đơn giản "ca ngắn + ca mới thất bại" cũng ngang GA trên hai bộ; GA hơn trên IOF/ROL (+0,025, p = 0,006, mức không đáng kể).

Kết luận nên viết: giá trị của GA là **tự tìm trọng số cho từng dự án mà không cần người chỉnh, và đạt chất lượng ngang người chọn tay**. Không nên viết GA tốt hơn các cách đặt trọng số khác.

## Ba điểm cần nói rõ trong báo cáo

1. **APFD và APFDc cho thứ hạng khác nhau.** Theo APFD, Kim & Porter cao hơn GA trên cả ba bộ (ví dụ 0,795 so với 0,758 ở Paint Control). Lý do: GA tối ưu APFDc, nên đưa ca ngắn lên trước, kể cả khi ca đó ít khả năng thất bại hơn. Phải nêu điều này, vì Phụ lục B sẽ cho người đọc thấy.
2. **Từng trọng số không ổn định.** Hình 4.3 cho thấy x1 đến x4 đổi dấu nhiều lần. Bốn đặc trưng này đo gần cùng một thứ nên thay thế được cho nhau. Chỉ nên nhận xét theo nhóm: nhóm "đã từng thất bại" được xếp trước, và ca chạy lâu (x5) thường bị xếp sau. Không nên hứa rằng nhìn một trọng số là biết ngay đặc trưng đó quan trọng.
3. **IOF/ROL mất nhiều lần chạy.** 58 trong 256 lần chạy ở phần đánh giá có mọi ca đều thất bại nên không phân biệt được thứ tự; chỉ 155 lần chạy được đánh giá.

## Tham số

- K ảnh hưởng nhiều nhất trên Paint Control (APFDc trên phần chọn tham số: 0,690 với K = 10; 0,749 với K = 40). Trên GSDTSR, 81 tổ hợp chỉ chênh nhau 0,011, tức phương pháp gần như không nhạy với tham số.
- Phần chọn tham số của hai bộ ABB nhỏ (38 và 26 lần chạy dùng được), nên tham số được chọn có thể chưa phải tốt nhất. Đây là hạn chế cần ghi.

## Thời gian tính toán

Sắp xếp một lần chạy CI mất khoảng 1 mili giây ở bộ lớn nhất. Một lần cập nhật trọng số mất trung bình 0,05 đến 1,1 giây. Chi phí này không đáng kể so với thời gian chạy kiểm thử.

Cột thời gian trong dữ liệu được hiểu là mili giây (theo độ lớn của số liệu; README của dữ liệu không ghi đơn vị). Đơn vị không ảnh hưởng đến APFD, APFDc hay thứ hạng.

## Độ nhạy: không gộp dòng trùng

Giữ nguyên các dòng trùng, kết luận không đổi: GA hơn rõ thứ tự mặc định, hơn nhẹ Kim & Porter trên hai bộ ABB, ngang trọng số chọn tay và tìm kiếm ngẫu nhiên trên cả ba bộ. Ở lượt này GSDTSR lặp 10 lần.

## Những chỗ phải sửa trong báo cáo cho khớp với thực nghiệm

| Mục trong `05-bao-cao.md` | Cần sửa |
|---|---|
| 2.5.1 | Bắt đầu học khi có **ít nhất 5** lần chạy có ca thất bại, học trên **tối đa** K lần (bản cũ: chờ đủ K lần) |
| 4.1.1 | Thêm cách gộp dòng trùng; điền Bảng 4.1 (số lượt thực thi trong tệp gốc: 25.594; 32.260; 1.260.618) |
| 4.1.2 | Thêm quy tắc chỉ học và đánh giá trên lần chạy có từ 6 ca, có ca thất bại và có ca đạt; nêu số lần bị loại |
| 4.1.3 | Thêm hai mốc "ca ngắn chạy trước" và "ca ngắn + ca mới thất bại"; Kim & Porter cũng được chỉnh α trên 20% đầu |
| 4.1.3 | Nói rõ Wilcoxon theo cặp lần chạy CI, lấy trung bình 30 lần lặp, hiệu chỉnh Holm |
| 4.2, Phụ lục B | Điền từ `bang-so-lieu.md`, chèn hai hình |

# Số liệu mức 1

Tệp do `phan_tich.py` sinh ra, không sửa tay.

## Dữ liệu sau khi gộp dòng trùng

| Bộ dữ liệu | Số ca | Số lần chạy CI | Số lượt thực thi sau khi gộp | Tỷ lệ thất bại | Lần chạy ở phần đánh giá | Đánh giá được | Loại: không có thất bại | Loại: mọi ca đều thất bại | Loại: dưới 6 ca |
|---|---|---|---|---|---|---|---|---|---|
| Paint Control | 89 | 352 | 22260 | 16,33% | 282 | 208 | 63 | 10 | 1 |
| IOF/ROL | 1941 | 320 | 27664 | 24,92% | 256 | 155 | 37 | 58 | 6 |
| GSDTSR | 5555 | 336 | 740984 | 0,27% | 269 | 217 | 52 | 0 | 0 |

## Bảng 4.4. Tham số được chọn

| Bộ dữ liệu | W | λ | R | K | B | α (Kim & Porter) | APFDc trên 20% đầu: thấp nhất / trung vị / cao nhất của 81 tổ hợp |
|---|---|---|---|---|---|---|---|
| Paint Control | 20 | 0,6 | 5 | 40 | 500 | 0,2 | 0,611 / 0,738 / 0,762 |
| IOF/ROL | 10 | 0,9 | 20 | 40 | 500 | 0,4 | 0,627 / 0,646 / 0,674 |
| GSDTSR | 20 | 0,8 | 10 | 20 | 500 | 0,1 | 0,903 / 0,910 / 0,914 |

## Bảng 4.5. APFDc trung bình

| Phương pháp | Paint Control | IOF/ROL | GSDTSR |
|---|---|---|---|
| Thứ tự mặc định | 0,586 | 0,495 | 0,477 |
| Thứ tự ngẫu nhiên | 0,499 | 0,502 | 0,500 |
| Ca vừa thất bại chạy trước | 0,750 | 0,595 | 0,780 |
| Phương pháp của Kim & Porter | 0,785 | 0,647 | 0,926 |
| Trọng số chọn tay | 0,828 | 0,673 | 0,937 |
| Tìm kiếm ngẫu nhiên | 0,817 | 0,675 | 0,932 |
| Ca ngắn chạy trước | 0,568 | 0,561 | 0,585 |
| Ca ngắn + ca mới thất bại | 0,818 | 0,648 | 0,931 |
| Phương pháp đề xuất (GA) | 0,814 | 0,673 | 0,935 |
| Thứ tự tối ưu (tham khảo) | 0,927 | 0,853 | 0,991 |

## Phụ lục B. APFD trung bình

| Phương pháp | Paint Control | IOF/ROL | GSDTSR |
|---|---|---|---|
| Thứ tự mặc định | 0,602 | 0,500 | 0,493 |
| Thứ tự ngẫu nhiên | 0,499 | 0,502 | 0,500 |
| Ca vừa thất bại chạy trước | 0,762 | 0,592 | 0,798 |
| Phương pháp của Kim & Porter | 0,795 | 0,647 | 0,960 |
| Trọng số chọn tay | 0,788 | 0,653 | 0,914 |
| Tìm kiếm ngẫu nhiên | 0,761 | 0,628 | 0,916 |
| Ca ngắn chạy trước | 0,407 | 0,494 | 0,138 |
| Ca ngắn + ca mới thất bại | 0,735 | 0,606 | 0,892 |
| Phương pháp đề xuất (GA) | 0,758 | 0,626 | 0,916 |
| Thứ tự tối ưu (tham khảo) | 0,900 | 0,814 | 0,997 |

## TTFF trung bình, tính theo phần của tổng thời gian chạy bộ kiểm thử

| Phương pháp | Paint Control | IOF/ROL | GSDTSR |
|---|---|---|---|
| Thứ tự mặc định | 0,217 | 0,114 | 0,230 |
| Thứ tự ngẫu nhiên | 0,273 | 0,101 | 0,194 |
| Ca vừa thất bại chạy trước | 0,081 | 0,078 | 0,018 |
| Phương pháp của Kim & Porter | 0,064 | 0,054 | 0,009 |
| Trọng số chọn tay | 0,046 | 0,046 | 0,008 |
| Tìm kiếm ngẫu nhiên | 0,051 | 0,051 | 0,009 |
| Ca ngắn chạy trước | 0,207 | 0,095 | 0,148 |
| Ca ngắn + ca mới thất bại | 0,044 | 0,070 | 0,007 |
| Phương pháp đề xuất (GA) | 0,054 | 0,054 | 0,008 |
| Thứ tự tối ưu (tham khảo) | 0,011 | 0,017 | 0,004 |

## Bảng 4.6. GA so với phương pháp đơn giản tốt nhất

| Bộ dữ liệu | So với | Chênh lệch APFDc trung bình [KTC 95%] | p (Wilcoxon, Holm) | A12 | Mức khác biệt | Thắng/hòa/thua |
|---|---|---|---|---|---|---|
| Paint Control | Phương pháp của Kim & Porter | 0,029 [0,006; 0,052] | 0,003 | 0,52 | không đáng kể | 104/28/76 |
| IOF/ROL | Phương pháp của Kim & Porter | 0,027 [0,004; 0,049] | 0,008 | 0,55 | không đáng kể | 89/4/62 |
| GSDTSR | Phương pháp của Kim & Porter | 0,008 [−0,0001; 0,017] | 0,567 | 0,50 | không đáng kể | 104/12/101 |

## GA so với các phương pháp còn lại

| Bộ dữ liệu | So với | Chênh lệch APFDc trung bình [KTC 95%] | p (Wilcoxon, Holm) | A12 | Mức khác biệt | Thắng/hòa/thua |
|---|---|---|---|---|---|---|
| Paint Control | Thứ tự mặc định | 0,227 [0,188; 0,267] | < 0,001 | 0,79 | lớn | 179/2/27 |
| Paint Control | Thứ tự ngẫu nhiên | 0,314 [0,288; 0,339] | < 0,001 | 0,95 | lớn | 198/0/10 |
| Paint Control | Ca vừa thất bại chạy trước | 0,064 [0,037; 0,092] | < 0,001 | 0,57 | nhỏ | 114/26/68 |
| Paint Control | Trọng số chọn tay | −0,014 [−0,028; −0,0004] | 0,085 | 0,47 | không đáng kể | 65/39/104 |
| Paint Control | Tìm kiếm ngẫu nhiên | −0,004 [−0,009; 0,001] | 1,000 | 0,50 | không đáng kể | 96/26/86 |
| Paint Control | Ca ngắn chạy trước | 0,246 [0,207; 0,284] | < 0,001 | 0,82 | lớn | 162/1/45 |
| Paint Control | Ca ngắn + ca mới thất bại | −0,004 [−0,018; 0,009] | 1,000 | 0,51 | không đáng kể | 109/10/89 |
| IOF/ROL | Thứ tự mặc định | 0,179 [0,145; 0,212] | < 0,001 | 0,78 | lớn | 125/2/28 |
| IOF/ROL | Thứ tự ngẫu nhiên | 0,171 [0,145; 0,198] | < 0,001 | 0,81 | lớn | 128/0/27 |
| IOF/ROL | Ca vừa thất bại chạy trước | 0,078 [0,052; 0,106] | < 0,001 | 0,63 | nhỏ | 109/3/43 |
| IOF/ROL | Trọng số chọn tay | 0,0004 [−0,016; 0,016] | 1,000 | 0,51 | không đáng kể | 68/6/81 |
| IOF/ROL | Tìm kiếm ngẫu nhiên | −0,001 [−0,008; 0,004] | 0,243 | 0,50 | không đáng kể | 89/4/62 |
| IOF/ROL | Ca ngắn chạy trước | 0,112 [0,083; 0,142] | < 0,001 | 0,69 | vừa | 109/3/43 |
| IOF/ROL | Ca ngắn + ca mới thất bại | 0,025 [0,007; 0,043] | 0,006 | 0,54 | không đáng kể | 89/4/62 |
| GSDTSR | Thứ tự mặc định | 0,458 [0,428; 0,487] | < 0,001 | 0,98 | lớn | 215/0/2 |
| GSDTSR | Thứ tự ngẫu nhiên | 0,435 [0,424; 0,445] | < 0,001 | 1,00 | lớn | 217/0/0 |
| GSDTSR | Ca vừa thất bại chạy trước | 0,155 [0,135; 0,175] | < 0,001 | 0,79 | lớn | 186/7/24 |
| GSDTSR | Trọng số chọn tay | −0,002 [−0,007; 0,002] | 1,000 | 0,50 | không đáng kể | 101/12/104 |
| GSDTSR | Tìm kiếm ngẫu nhiên | 0,002 [−0,001; 0,005] | 0,007 | 0,52 | không đáng kể | 124/6/87 |
| GSDTSR | Ca ngắn chạy trước | 0,350 [0,327; 0,373] | < 0,001 | 0,98 | lớn | 214/0/3 |
| GSDTSR | Ca ngắn + ca mới thất bại | 0,004 [−0,002; 0,010] | 1,000 | 0,51 | không đáng kể | 92/7/118 |

## Vai trò của GA: trên dữ liệu học và trên các lần chạy sau đó

| Bộ dữ liệu | Số lần cập nhật | Dữ liệu học: GA | Dữ liệu học: ngẫu nhiên | Số lần GA hơn khi học | Lần chạy sau: GA | Lần chạy sau: ngẫu nhiên | Độ lệch chuẩn giữa 30 lần lặp của GA |
|---|---|---|---|---|---|---|---|
| Paint Control | 69 | 0,8271 | 0,8209 | 94% | 0,8136 | 0,8174 | 0,0044 |
| IOF/ROL | 16 | 0,6966 | 0,6884 | 93% | 0,6732 | 0,6747 | 0,0038 |
| GSDTSR | 33 | 0,9409 | 0,9365 | 99% | 0,9347 | 0,9324 | 0,0012 |

## Bảng 4.7. Thời gian tính toán

| Bộ dữ liệu | Sắp xếp một lần chạy CI: trung bình / lớn nhất (mili giây) | Một lần cập nhật: trung bình / lớn nhất (giây) | Tổng thời gian các ca, trung bình mỗi lần chạy (đơn vị gốc của dữ liệu) |
|---|---|---|---|
| Paint Control | 0,04 / 0,05 | 0,05 / 0,20 | 1.684.180 |
| IOF/ROL | 0,05 / 0,61 | 0,11 / 0,14 | 7.758.534 |
| GSDTSR | 1,05 / 2,86 | 1,10 / 1,48 | 85.581.098 |

Máy: macOS-26.5.2-arm64-arm-64bit, 10 nhân, Python 3.12.14

## Trọng số trung bình do GA tìm được (đã chia cho trọng số lớn nhất)

| Bộ dữ liệu | x1 tỷ lệ thất bại | x2 độ gần thất bại | x3 vừa thất bại | x4 thất bại giảm dần | x5 thời gian chạy | x6 lâu chưa chạy | x7 ca mới |
|---|---|---|---|---|---|---|---|
| Paint Control | 0,10 | 0,28 | 0,19 | 0,58 | −0,50 | 0,01 | 0,35 |
| IOF/ROL | 0,51 | 0,24 | 0,14 | 0,48 | −0,68 | 0,0041 | 0,22 |
| GSDTSR | 0,76 | 0,74 | −0,28 | 0,01 | −0,37 | −0,03 | 0,08 |

## Độ nhạy: không gộp dòng trùng

Số lần lặp: 10 (GSDTSR).

| APFDc trung bình | Paint Control | IOF/ROL | GSDTSR |
|---|---|---|---|
| Thứ tự mặc định | 0,564 | 0,513 | 0,452 |
| Thứ tự ngẫu nhiên | 0,499 | 0,500 | 0,498 |
| Ca vừa thất bại chạy trước | 0,726 | 0,612 | 0,760 |
| Phương pháp của Kim & Porter | 0,784 | 0,648 | 0,937 |
| Trọng số chọn tay | 0,826 | 0,678 | 0,944 |
| Tìm kiếm ngẫu nhiên | 0,820 | 0,680 | 0,941 |
| Ca ngắn chạy trước | 0,574 | 0,572 | 0,551 |
| Ca ngắn + ca mới thất bại | 0,817 | 0,662 | 0,938 |
| Phương pháp đề xuất (GA) | 0,822 | 0,676 | 0,944 |
| Thứ tự tối ưu (tham khảo) | 0,927 | 0,845 | 0,991 |

| Bộ dữ liệu | So với | Chênh lệch APFDc trung bình [KTC 95%] | p (Wilcoxon, Holm) | A12 | Mức khác biệt | Thắng/hòa/thua |
|---|---|---|---|---|---|---|
| Paint Control | Phương pháp của Kim & Porter | 0,038 [0,016; 0,061] | < 0,001 | 0,53 | không đáng kể | 116/31/64 |
| Paint Control | Trọng số chọn tay | −0,004 [−0,016; 0,009] | 0,840 | 0,48 | không đáng kể | 71/41/99 |
| Paint Control | Tìm kiếm ngẫu nhiên | 0,002 [−0,002; 0,007] | 0,431 | 0,51 | không đáng kể | 107/30/74 |
| IOF/ROL | Phương pháp của Kim & Porter | 0,028 [0,010; 0,047] | 0,007 | 0,55 | không đáng kể | 96/8/63 |
| IOF/ROL | Trọng số chọn tay | −0,002 [−0,017; 0,012] | 0,938 | 0,50 | không đáng kể | 78/10/79 |
| IOF/ROL | Tìm kiếm ngẫu nhiên | −0,004 [−0,011; 0,002] | 0,840 | 0,49 | không đáng kể | 90/7/70 |
| GSDTSR | Phương pháp của Kim & Porter | 0,007 [−0,001; 0,015] | 0,840 | 0,50 | không đáng kể | 103/18/96 |
| GSDTSR | Trọng số chọn tay | −0,0004 [−0,007; 0,006] | 0,840 | 0,51 | không đáng kể | 104/22/91 |
| GSDTSR | Tìm kiếm ngẫu nhiên | 0,003 [−0,001; 0,007] | 0,443 | 0,52 | không đáng kể | 114/11/92 |

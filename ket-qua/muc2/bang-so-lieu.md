# Số liệu mức 2

Tệp do `phan_tich.py` sinh ra, không sửa tay.

## Bảng 4.8. Trung vị, giây

| Trường hợp | Số commit | Tiêu chí | A | B | C |
|---|---|---|---|---|---|
| đầu tiên | 9 | Time to First Failure | 48,4 | 56,1 | 1,5 |
| đầu tiên | 9 | TTFF quy đổi cùng tốc độ máy | 52,2 | 52,2 | 1,6 |
| đầu tiên | 9 | Time to Feedback | 173 | 163 | 49 |
| đầu tiên | 9 | Time to Feedback nếu cả ba đều báo sớm | 107 | 118 | 49 |
| đầu tiên | 9 | APFD | 0,584 | 0,584 | 0,827 |
| đầu tiên | 9 | APFDc | 0,558 | 0,557 | 0,987 |
| chưa sửa | 9 | Time to First Failure | 48,4 | 0,0 | 0,0 |
| chưa sửa | 9 | TTFF quy đổi cùng tốc độ máy | 45,1 | 0,0 | 0,0 |
| chưa sửa | 9 | Time to Feedback | 166 | 158 | 44 |
| chưa sửa | 9 | Time to Feedback nếu cả ba đều báo sớm | 106 | 45 | 44 |
| chưa sửa | 9 | APFD | 0,585 | 1,000 | 1,000 |
| chưa sửa | 9 | APFDc | 0,554 | 1,000 | 1,000 |

Trung bình:

| Trường hợp | Tiêu chí | A | B | C |
|---|---|---|---|---|
| đầu tiên | Time to First Failure | 49,0 | 48,0 | 4,1 |
| đầu tiên | TTFF quy đổi cùng tốc độ máy | 46,0 | 46,0 | 3,6 |
| đầu tiên | Time to Feedback | 170 | 166 | 51 |
| đầu tiên | Time to Feedback nếu cả ba đều báo sớm | 103 | 103 | 51 |
| đầu tiên | APFD | 0,572 | 0,572 | 0,727 |
| đầu tiên | APFDc | 0,545 | 0,542 | 0,954 |
| chưa sửa | Time to First Failure | 40,4 | 0,0 | 0,0 |
| chưa sửa | TTFF quy đổi cùng tốc độ máy | 40,6 | 0,0 | 0,0 |
| chưa sửa | Time to Feedback | 163 | 159 | 43 |
| chưa sửa | Time to Feedback nếu cả ba đều báo sớm | 93 | 44 | 44 |
| chưa sửa | APFD | 0,603 | 1,000 | 1,000 |
| chưa sửa | APFDc | 0,574 | 1,000 | 1,000 |

## Từng commit có lỗi

Mỗi ô: A / B / C.

| Commit | Lỗi | Trường hợp | Số ca thất bại | Vị trí | TTFF quy đổi (giây) | Time to Feedback (giây) |
|---|---|---|---|---|---|---|
| [4](https://github.com/trandai2401/networkx/actions/runs/49598187639) | 1 | đầu tiên | 1 | 9957 / 9957 / 10769 | 79,27 / 79,27 / 20,39 | 164 / 146 / 88 |
| [5](https://github.com/trandai2401/networkx/actions/runs/49598872287) | 1 | chưa sửa | 1 | 9957 / 1 / 1 | 83,11 / 0,03 / 0,03 | 136 / 170 / 31 |
| [6](https://github.com/trandai2401/networkx/actions/runs/49599564669) | 1 | chưa sửa | 1 | 9957 / 1 / 1 | 84,74 / 0,02 / 0,02 | 136 / 158 / 52 |
| [9](https://github.com/trandai2401/networkx/actions/runs/49601799142) | 2 | đầu tiên | 41 | 4572 / 4572 / 1903 | 54,63 / 54,63 / 1,57 | 198 / 189 / 49 |
| [10](https://github.com/trandai2401/networkx/actions/runs/49602616178) | 2 | chưa sửa | 41 | 4572 / 1 / 1 | 45,07 / 0,00 / 0,00 | 175 / 136 / 44 |
| [11](https://github.com/trandai2401/networkx/actions/runs/49603372120) | 2 | chưa sửa | 41 | 4572 / 1 / 1 | 40,60 / 0,00 / 0,00 | 166 / 130 / 48 |
| [15](https://github.com/trandai2401/networkx/actions/runs/49606498880) | 3 | đầu tiên | 4 | 6740 / 6740 / 4754 | 70,88 / 70,88 / 3,88 | 189 / 192 / 51 |
| [17](https://github.com/trandai2401/networkx/actions/runs/49608066314) | 4 | đầu tiên | 4 | 1075 / 1075 / 3391 | 14,44 / 14,44 / 1,95 | 191 / 134 / 37 |
| [18](https://github.com/trandai2401/networkx/actions/runs/49608782767) | 4 | chưa sửa | 4 | 1075 / 1 / 1 | 13,23 / 0,00 / 0,00 | 130 / 199 / 40 |
| [21](https://github.com/trandai2401/networkx/actions/runs/49611096902) | 5 | đầu tiên | 4 | 1026 / 1026 / 449 | 10,31 / 10,31 / 0,25 | 134 / 118 / 48 |
| [25](https://github.com/trandai2401/networkx/actions/runs/49614121837) | 6 | đầu tiên | 11 | 4577 / 4577 / 906 | 41,18 / 41,18 / 0,50 | 121 / 193 / 38 |
| [26](https://github.com/trandai2401/networkx/actions/runs/49614907865) | 6 | chưa sửa | 11 | 4577 / 1 / 1 | 52,78 / 0,00 / 0,00 | 194 / 146 / 47 |
| [29](https://github.com/trandai2401/networkx/actions/runs/49616956745) | 7 | đầu tiên | 3 | 9838 / 9838 / 4272 | 91,10 / 91,10 / 2,52 | 173 / 155 / 55 |
| [32](https://github.com/trandai2401/networkx/actions/runs/49619160880) | 8 | đầu tiên | 4 | 4584 / 4584 / 516 | 52,25 / 52,25 / 0,72 | 172 / 202 / 51 |
| [33](https://github.com/trandai2401/networkx/actions/runs/49619988032) | 8 | chưa sửa | 4 | 4584 / 1 / 1 | 46,12 / 0,00 / 0,00 | 170 / 152 / 40 |
| [37](https://github.com/trandai2401/networkx/actions/runs/49622777232) | 9 | đầu tiên | 11 | 15 / 15 / 106 | 0,04 / 0,04 / 0,29 | 188 / 163 / 39 |
| [38](https://github.com/trandai2401/networkx/actions/runs/49623492568) | 9 | chưa sửa | 11 | 15 / 1 / 1 | 0,05 / 0,01 / 0,00 | 196 / 168 / 40 |
| [39](https://github.com/trandai2401/networkx/actions/runs/49624220788) | 9 | chưa sửa | 11 | 15 / 1 / 1 | 0,05 / 0,01 / 0,01 | 160 / 170 / 48 |

## Lỗi đã đưa vào

| Lỗi | Dạng | Vị trí | Sửa | Số ca thất bại |
|---|---|---|---|---|
| 1 | biên | `networkx/generators/random_graphs.py:1062` | `< -> <=` | 1 |
| 2 | điều kiện | `networkx/algorithms/planarity.py:331` | `and -> or` | 41 |
| 3 | toán tử | `networkx/algorithms/planar_drawing.py:134` | `+ -> -` | 4 |
| 4 | biên | `networkx/algorithms/community/centrality.py:147` | `> -> >=` | 4 |
| 5 | điều kiện | `networkx/algorithms/coloring/equitable_coloring.py:96` | `== -> !=` | 4 |
| 6 | biên | `networkx/algorithms/richclub.py:95` | `> -> >=` | 11 |
| 7 | toán tử | `networkx/generators/lattice.py:274` | `+ -> -` | 3 |
| 8 | điều kiện | `networkx/algorithms/shortest_paths/generic.py:510` | `== -> !=` | 4 |
| 9 | toán tử | `networkx/algorithms/approximation/kcomponents.py:306` | `- -> +` | 11 |

## Chi phí và hoạt động

| Tiêu chí | Kết quả |
|---|---|
| Sắp xếp, trung vị / lớn nhất | 0,54 / 0,97 giây |
| Ghi kết quả, trung vị / lớn nhất | 0,17 / 0,27 giây |
| Hai bước trên so với tổng thời gian các ca | 0,68% |
| Cập nhật trọng số | 1,7, 2,2, 4,5, 3,7 giây, sau lần 10, 20, 30, 40 |
| Tổng thời gian các ca, trung vị A / B / C | 102 / 100 / 109 giây |
| Tỷ số tổng thời gian C / A cùng commit, trung vị | 1,064 |
| Commit mà A, B, C thực thi cùng một tập ca | 40/40 |
| Số ca mỗi lần | 11010–11010 |
| Commit không có vấn đề gì | 40/40 |
| Cấu hình phải chạy lại do hạ tầng | 0 |

## Trọng số qua từng lần cập nhật

| Sau lần chạy | x1 | x2 | x3 | x4 | x5 | x6 | x7 | APFDc trên dữ liệu học |
|---|---|---|---|---|---|---|---|---|
| 10 | -0,66 | 0,88 | 1,00 | -0,28 | -0,40 | -0,81 | -0,90 | 0,930 |
| 20 | -0,82 | 0,91 | 0,74 | -0,05 | -0,78 | -0,56 | 0,80 | 0,949 |
| 30 | -0,82 | 1,00 | 0,93 | -0,07 | -0,79 | -0,57 | 0,86 | 0,955 |
| 40 | -1,00 | 0,56 | 0,71 | 0,08 | -0,96 | -0,61 | 0,83 | 0,951 |

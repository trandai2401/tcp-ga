## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 9, commit `21805b1b0d`: 11010 ca đã chạy, **41 ca thất bại**. Thứ tự: trọng số chọn tay.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 1,5 giây | 43,1 giây |
| APFD | 0,388 | 0,351 |
| APFDc | 0,904 | 0,427 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 15,9 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_comp` | 1903 | 6761 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_multigraph` | 1904 | 6763 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_digraph` | 1905 | 6765 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_single_component` | 1906 | 6767 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph_planar_embedding_to_undirected[Graph]` | 1908 | 6774 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph_planar_embedding_to_undirected[MultiGraph]` | 1909 | 6775 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[True-False]` | 1910 | 6777 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[False-True]` | 1911 | 6778 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_cycle_graph_and_half_edge_partition` | 1924 | 6791 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_tree_has_single_face_walk_with_repeated_vertices` | 1925 | 6792 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_k4_match_euler_formula` | 1926 | 6793 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_isolated_nodes_have_no_faces` | 1927 | 6795 | không có đặc trưng nào |
| `networkx.drawing.tests.test_layout.TestLayout::test_center_parameter` | 3726 | 9174 | không có đặc trưng nào |
| `networkx.algorithms.planarity::networkx.algorithms.planarity.check_planarity` | 6798 | 4572 | không có đặc trưng nào |
| `networkx.algorithms.planarity::networkx.algorithms.planarity.is_planar` | 6799 | 4573 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_simple_planar_graph` | 7271 | 6752 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_with_selfloop` | 7272 | 6753 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_multiple_components_planar` | 7273 | 6756 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_loop` | 7274 | 6760 | không có đặc trưng nào |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_goldner_harary` | 7275 | 6762 | không có đặc trưng nào |

Còn 21 ca thất bại khác, xem tệp JUnit XML.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 437 ms |
| Ghi kết quả (`record`) | 202 ms |
| Tổng thời gian của các ca kiểm thử | 112,5 giây |

### Trọng số đã dùng (trọng số chọn tay)

| Đặc trưng | Trọng số |
|---|---|
| x1 tỷ lệ thất bại gần đây | +0,50 |
| x2 độ gần của lần thất bại cuối | +0,80 |
| x3 vừa thất bại | +1,00 |
| x4 số lần thất bại có giảm dần | +0,50 |
| x5 thời gian chạy | -0,30 |
| x6 lâu chưa chạy | +0,10 |
| x7 ca mới | +0,50 |

Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau.

### 4 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 759 ms | 79,7 giây |
| APFD trung bình | 0,602 | 0,160 |
| APFDc trung bình | 0,912 | 0,132 |

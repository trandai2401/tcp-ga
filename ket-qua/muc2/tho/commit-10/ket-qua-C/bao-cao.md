## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 10, commit `00568aec6f`: 11010 ca đã chạy, **41 ca thất bại**. Thứ tự: trọng số chọn tay.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 2,0 ms | 47,3 giây |
| APFD | 0,998 | 0,351 |
| APFDc | 1,000 | 0,384 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 12,1 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_counterexample_planar` | 1 | 6771 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_edge_removal_from_planar_embedding` | 2 | 6773 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph_planar_embedding_to_undirected[Graph]` | 3 | 6774 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[True-True]` | 4 | 6776 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_cycle_graph_and_half_edge_partition` | 5 | 6791 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_tree_has_single_face_walk_with_repeated_vertices` | 6 | 6792 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_k4_match_euler_formula` | 7 | 6793 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_isolated_nodes_have_no_faces` | 8 | 6795 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_with_selfloop` | 9 | 6753 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_multiple_components_planar` | 10 | 6756 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_loop` | 11 | 6760 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_comp` | 12 | 6761 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_multigraph` | 13 | 6763 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_digraph` | 14 | 6765 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_single_component` | 15 | 6767 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph1` | 16 | 6768 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph_planar_embedding_to_undirected[MultiGraph]` | 17 | 6775 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[True-False]` | 18 | 6777 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[False-True]` | 19 | 6778 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_disconnected_components_return_component_local_boundary_walks` | 20 | 6794 | vừa thất bại (+1,00), độ gần của lần thất bại cuối (+0,80) |

Còn 21 ca thất bại khác, xem tệp JUnit XML.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 476 ms |
| Ghi kết quả (`record`) | 156 ms |
| Cập nhật trọng số (`train`) | 1,7 giây |
| Tổng thời gian của các ca kiểm thử | 112,2 giây |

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
Từ lần chạy sau sẽ dùng bộ trọng số mới (APFDc trên dữ liệu học: 0,930).

### 5 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 26 ms | 78,7 giây |
| APFD trung bình | 0,682 | 0,198 |
| APFDc trung bình | 0,930 | 0,182 |

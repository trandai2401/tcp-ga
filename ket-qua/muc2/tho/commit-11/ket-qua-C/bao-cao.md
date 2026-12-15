## tcp-ga: ưu tiên ca kiểm thử

Lần chạy thứ 11, commit `862477d86b`: 11010 ca đã chạy, **41 ca thất bại**. Thứ tự: trọng số học được.

| | Thứ tự đã chạy | Ước tính nếu chạy theo thứ tự mặc định |
|---|---|---|
| Phát hiện lỗi đầu tiên sau | 2,0 ms | 55,3 giây |
| APFD | 0,998 | 0,351 |
| APFDc | 1,000 | 0,380 |

Thời gian trên là tổng thời gian chạy của các ca, không gồm thời gian khởi động và dọn dẹp của pytest.
Tính theo đồng hồ, ca thất bại đầu tiên xuất hiện 12,6 giây sau khi pytest khởi động. Trạng thái trên commit: đã gửi.

### Ca thất bại

| Ca kiểm thử | Vị trí chạy | Vị trí mặc định | Được đưa lên nhờ (điểm hơn mức trung bình) |
|---|---|---|---|
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_tree_has_single_face_walk_with_repeated_vertices` | 1 | 6792 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_multiple_components_planar` | 2 | 6756 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_loop` | 3 | 6760 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_comp` | 4 | 6761 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_multigraph` | 5 | 6763 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_digraph` | 6 | 6765 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_single_component` | 7 | 6767 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph1` | 8 | 6768 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_edge_removal_from_planar_embedding` | 9 | 6773 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph_planar_embedding_to_undirected[Graph]` | 10 | 6774 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_graph_planar_embedding_to_undirected[MultiGraph]` | 11 | 6775 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[True-True]` | 12 | 6776 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[True-False]` | 13 | 6777 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestLRPlanarity::test_planar_embedding_to_undirected_invalid_parameters[False-True]` | 14 | 6778 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_cycle_graph_and_half_edge_partition` | 15 | 6791 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_k4_match_euler_formula` | 16 | 6793 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_disconnected_components_return_component_local_boundary_walks` | 17 | 6794 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.tests.test_planarity.TestPlanarEmbeddingClass::test_faces_isolated_nodes_have_no_faces` | 18 | 6795 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.drawing.tests.test_layout.TestLayout::test_smoke_string` | 19 | 9155 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |
| `networkx.algorithms.planarity::networkx.algorithms.planarity.is_planar` | 20 | 4573 | vừa thất bại (+0,99), độ gần của lần thất bại cuối (+0,87) |

Còn 21 ca thất bại khác, xem tệp JUnit XML.

### Thời gian tính thêm

| Bước | Thời gian |
|---|---|
| Sắp xếp (plugin) | 360 ms |
| Ghi kết quả (`record`) | 175 ms |
| Tổng thời gian của các ca kiểm thử | 128,8 giây |

### Trọng số đã dùng (học sau lần chạy thứ 10)

| Đặc trưng | Trọng số |
|---|---|
| x1 tỷ lệ thất bại gần đây | -0,66 |
| x2 độ gần của lần thất bại cuối | +0,88 |
| x3 vừa thất bại | +1,00 |
| x4 số lần thất bại có giảm dần | -0,28 |
| x5 thời gian chạy | -0,40 |
| x6 lâu chưa chạy | -0,81 |
| x7 ca mới | -0,90 |

Trọng số dương đưa ca lên chạy trước, trọng số âm đẩy ca xuống sau.

### 6 lần chạy có ca thất bại trong kho

| | Thứ tự đã chạy | Thứ tự mặc định (ước tính) |
|---|---|---|
| Phát hiện lỗi đầu tiên, trung vị | 25 ms | 67,0 giây |
| APFD trung bình | 0,734 | 0,223 |
| APFDc trung bình | 0,941 | 0,215 |

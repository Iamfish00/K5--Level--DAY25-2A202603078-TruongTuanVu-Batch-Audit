# Pre-label có tiết kiệm công không · Nhóm <mã>

Frame Day 24 đã đo: <sSSfII> · bản CSV sau khi sửa: `<tệp>` · lệnh: `python scripts/prelabel.py cost …`

| So sánh                 | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| ----------------------- | ---------: | --: | --: | ---: | ------------------------------------: |
| pre-label → bản bạn sửa |          6 |   7 |   0 |    7 |                                  10.5 |
| pre-label → Day 24 v1   |            |     |     |      |                                       |
| bản bạn sửa → Day 24 v1 |            |     |     |      |                                       |

Vẽ mới toàn bộ tốn 1 × số box. Sửa pre-label tiết kiệm được: 0.475

Một lỗi `checks.py` bắt được: <…> · Một lỗi nó bỏ sót: <…>

## 3 box tôi tin

| Frame  | box_id (pp_id) | Class | pp_score | Vì sao tin                                         |
| ------ | -------------- | ----- | -------- | -------------------------------------------------- |
| s01f02 | 0              | Car   | 0.9705   | Score rất cao, npts = 1800, vị trí + kích thước ổn |
| s01f02 | 1              | Car   | 0.9338   | Score cao, vị trí rõ ràng                          |
| s01f02 | 3              | Car   | 0.9013   | Score cao, npts nhiều (1534)                       |

## 3 box tôi không tin

| Frame  | box_id (pp_id) | Class   | pp_score | Vì sao không tin                                        |
| ------ | -------------- | ------- | -------- | ------------------------------------------------------- |
| s01f02 | 10             | Car     | 0.7717   | Score thấp hơn, xa (x≈42), npts chỉ 70                  |
| s01f02 | 11             | Car     | 0.7660   | Score thấp, sau khi sửa bị thay đổi kích thước nhiều    |
| s01f02 | 12             | Cyclist | 0.7119   | Score thấp nhất, npts chỉ 42, dễ sai hướng / kích thước |

Tôi tin model ở **class Car khoảng cách gần–trung bình** vì phần lớn box Car có kích thước và độ cao đáy ổn định. Cần cẩn thận hơn với **Cyclist** (hướng yaw) và **Bus** (kích thước + độ cao)

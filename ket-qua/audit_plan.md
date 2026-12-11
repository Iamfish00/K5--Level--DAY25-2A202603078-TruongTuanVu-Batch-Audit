# Kế hoạch kiểm định · Nhóm 36

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

Kế hoạch lập từ số frame và số box theo class, chưa dùng kết quả soi box để kết luận. Mỗi lô có 6 frame, tổng 1.092 box. Các ngưỡng dưới đây dùng để chọn những trường hợp cần kiểm tra bằng LiDAR và camera.

- H1: Một trong lo1–lo6 có lỗi L-Z trên Car. Bác bỏ ứng viên nếu trung vị sai lệch đáy so với mặt đất địa phương không vượt 0,30 m, hoặc độ lệch so với trung vị Car của các lô còn lại không vượt 0,20 m. Thiếu điểm nền thì giữ chưa xác định.
- H2: Một trong lo1–lo6 có lỗi L-SIZE trên Car. Bác bỏ ứng viên nếu mọi trung vị dài/rộng/cao lệch không quá 15% so với trung vị tương ứng của các lô còn lại và ít nhất 80% Car nằm trong Bảng 4.3. Chỉ số vượt ngưỡng chỉ là cảnh báo; cần kiểm hình học trước khi sửa.
- H3: Một trong lo1–lo6 có lỗi L-YAW trên Cyclist. Xét Cyclist có Car gần nhất trong 8 m; bác bỏ ứng viên nếu tỷ lệ lệch yaw >135° không vượt 50% hoặc không cao hơn trung vị tỷ lệ của các lô còn lại ít nhất 25 điểm phần trăm. Cần ít nhất 10 cặp hợp lệ và 2 lần xem camera để xác nhận hướng; thiếu cặp thì chưa kết luận.
- H4: Một trong lo1–lo6 có lỗi L-XY trên Car. Bác bỏ ứng viên nếu trung vị độ lệch tâm theo mặt bằng không vượt 0,30 m hoặc không cao hơn trung vị các lô còn lại ít nhất 0,15 m. Tâm điểm bị lệch do che khuất có thể gây cảnh báo nhầm, phải xác minh.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box và sai lệch đáy so với ground_z | Từng class trong từng lô | Đáy tham chiếu README, nền địa phương, các lô còn lại | Sai lệch nền >0,30 m và lệch trung vị các lô khác >0,20 m |
| Trung vị dài, rộng, cao; tỷ lệ trong Bảng 4.3 | Từng class | Bảng 4.3 và các lô còn lại | Một chiều lệch >15% hoặc tỷ lệ hợp lý <80% |
| Trung vị độ lệch tâm box với tâm điểm | Từng class | Các lô còn lại và hình học LiDAR | >0,30 m và hơn nền đối chiếu >0,15 m |
| Tỷ lệ lệch yaw >135° so với Car gần nhất ≤8 m | Cyclist | Cyclist của các lô còn lại và camera | >50%, hơn đối chiếu ≥25 điểm phần trăm; ≥10 cặp |
| Tỷ lệ cờ theo mã E; số box hợp lệ và thiếu bằng chứng | Từng class | Các lô còn lại | Ghi số và mẫu số; không tự quy cờ lẻ thành lỗi cả lô |

Phân tích chính trên class có ít nhất 20 box/lô. Class ít box ghi riêng, không suy rộng tự động. Nếu không đủ lô đối chiếu hoặc nhiều lô cùng lệch, ghi nghi vấn lỗi model, không mặc định lỗi riêng từng lô.

| Lô | Car | Cyclist | Pedestrian | Truck | Bus | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 128 | 59 | 5 | 0 | 0 | 192 |

## 3. Ngân sách 40 lần mở box

**Đã xác nhận: T1 chỉ dùng frame Day 24, không mở box thuộc 6 lô Day 25.** Số lượt T1 tính vào ngân sách là 0; nhóm còn đủ 40 lượt. Bảng dưới chốt phân bổ 38 lượt kiểm/sửa và xác minh, cùng 2 lượt dự phòng. Tổng mọi lượt mở không vượt 40.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 0 | 6 |
| lo2 | 0 | 6 | 2 | 0 | 8 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| Quỹ chung | — | 0 | 0 | 2 | 2 |
| **Cộng** | **0** | **26** | **12** | **2** | **40** |

lo2 có thêm lượt vì có cả Truck và Bus với số lượng ít; đây là phân bổ theo thành phần lớp, không hàm ý lo2 bị lỗi.

Cách rút box: seed cố định 36; sắp ứng viên theo (frame, pp_id hoặc ID ổn định trong JSON) trước khi lấy ngẫu nhiên. Mỗi lô vòng 2 chọn 2 box có điểm cảnh báo cao nhất ở 2 frame khác nhau và 2 box ngẫu nhiên đối chứng (ưu tiên 1 Car, 1 Cyclist), không trùng. Nếu không có cờ, lấy ngẫu nhiên đủ lượt. Riêng lo2 thêm 1 Truck và 1 Bus. Mỗi lô cố gắng phủ ≥3 frame. Thiếu ứng viên thì dùng class/frame khác và ghi lý do.

Vòng 3: người khác kiểm lại 1 box đã dùng để quyết định sửa và 1 box chưa mở, ưu tiên frame khác. Mỗi lần mở lại vẫn tính lượt. Hai lượt dự phòng dành cho ca mâu thuẫn, ghi lô nhận và lý do trước khi dùng. P2 theo dõi tổng opened=Y, báo số lượt còn trước mỗi lần mở. QC T6 không tính vào 40 lượt.

## 4. Khi nào dừng, khi nào kết luận

- Mỗi lô dùng tối đa số lượt đã cấp; không tự vượt ngân sách. Đổi phân bổ phải ghi thời điểm, lý do và tổng còn lại.
- Script chỉ gắn cờ; trước sửa cả lô cần chỉ số vượt ngưỡng, lệch rõ so với các lô khác và cùng lỗi xác nhận trên ít nhất 2 box ở 2 frame khác nhau. Dùng view bên cho độ cao, camera ít nhất 2 lần cho hướng.
- Hai ca xác nhận không tự chứng minh lỗi cả lô: cần tỷ lệ/chỉ số trên toàn class đủ mẫu và đối chứng, kiểm ảnh hưởng của che khuất, nền dốc hoặc sai số chung của model.
- Không thấy dấu hiệu lỗi cả lô khi chỉ số không vượt ngưỡng và các box đối chứng không cho thấy cùng lỗi lặp. Đây là kết luận tạm trước QC, không khẳng định mọi box đúng.
- Chỉ sửa class/phạm vi có bằng chứng; lưu số trước/sau, tham số và lý do trong fix_log.csv. Không sửa chồng hoặc ghi đè đầu vào.
- Sau sửa chạy lại cùng chỉ số với cấu hình cố định và xác minh vòng 3. Nếu phép sửa làm xấu hơn, hoàn tác. Bằng chứng mơ hồ hoặc mẫu thiếu thì Hold; lỗi cả lô còn rõ sau sửa thì Rework; còn lại xét Release theo README và QC T6.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

Kế hoạch gốc đã được commit ở 2c2f117 (11/12/2026, 12:42:40 UTC+7). Thời gian commit không thay thế bằng chứng giờ push GitHub.

- thay đổi 16:21, 11/12/2026 (UTC+7), T3: điều kiện L-SIZE tỷ lệ trong Bảng 4.3 <80% chỉ tạo cảnh báo riêng lô nếu thấp hơn trung vị các lô đối chiếu >25 điểm phần trăm. Lý do: tỷ lệ thấp chung của model không đủ chứng minh lỗi riêng lô. Điều kiện này được bổ sung sau lần chạy đầu, không phải tiêu chí đã khóa ở T2; giữ bản T2 gốc trong lịch sử Git.
- Làm rõ phép đo: L-Z đối chiếu trung vị sai lệch đáy so với nền địa phương giữa các lô; L-XY dùng khoảng cách Euclid từ tâm box tới giữa percentil 2–98 của điểm trong box theo trục box. Mỗi phép đo cần ≥20 box hợp lệ/class và ≥2 lô đối chiếu; L-YAW cần ≥10 cặp hợp lệ và ≥20 Cyclist/class.
- T1 đã xác nhận chỉ dùng frame Day 24, không tiêu lượt của 6 lô Day 25. Việc kiểm tra trực tiếp các box sẽ thực hiện ở T4.

Các ngưỡng được đối chiếu với README và kiểm tra bằng dữ liệu giả lập. Kết luận về từng lô cần dựa thêm vào kiểm tra trực tiếp ở T4.


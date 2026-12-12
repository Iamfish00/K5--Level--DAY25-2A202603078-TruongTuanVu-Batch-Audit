# Báo cáo cá nhân - Hà Thanh Tùng

- Mã học viên: 2A202603036
- Mã vai: P4; nhóm 36 cyberVin, K5 Level 2.
- **Bản nháp hỗ trợ từ hồ sơ nhóm; chủ báo cáo chưa xác nhận.** Phần tự đánh giá cần thành viên tự đọc, sửa và xác nhận trước nộp.

## 1. Phân công và phần việc có bằng chứng

Phân công TEAM.md: Script và đối chiếu trước/sau; đọc lo5, kiểm/sửa lo4, xác minh lo3.

Nhật ký hiện có: 40 lượt T4 mang reviewer=P4, 60 dòng QC mang reviewer=P4. Nhật ký ghi 40 lượt kiểm tập trung và toàn bộ 60 lượt QC. Các dòng kiểm tập trung không thay người kiểm độc lập theo phân công.

Nguồn: [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [qc.csv](../../ket-qua/qc.csv). Số lượt phản ánh reviewer ghi trong hồ sơ, không đo toàn bộ đóng góp nhóm.

## 2. Kết quả và giới hạn

lo4 Car hết cảnh báo L-SIZE sau sửa, tỷ lệ trong Bảng 4.3 từ 0% lên 55,56%. lo6 Car có sai lệch đáy trung vị giảm từ 0,518 xuống 0,079 m. Cảnh báo Cyclist lo2/lo6 chưa phân xử. QC đủ 60 mẫu nhưng nhóm giữ Hold cho 6 lô do bằng chứng còn mơ hồ. Chưa có kết quả T1 đầy đủ hoặc phản biện T7–T8.

## 3. Exit ticket - gợi ý để thành viên tự xác nhận

**Câu 1. Lỗi cả lô khác lỗi một box thế nào?** Lỗi một box chỉ chứng minh vấn đề tại vật đó. Lỗi cả lô cần cùng dấu hiệu trên class đủ mẫu và đối chiếu lô khác. Ví dụ L-Z Car lo6: sai lệch đáy trung vị trước sửa 0,518 m trên 117 phép đo nền hợp lệ, cao hơn đối chiếu khoảng 0,439 m; kết hợp camera/LiDAR trên nhiều frame mới giữ phép hạ. Không suy cùng kết luận cho Cyclist.

**Câu 2. Khi nào giữ hoặc hoàn tác phép sửa?** Giữ khi chỉ số cải thiện và box khác xác minh hình học tốt hơn, không tạo lỗi mới. Car lo6 giảm sai lệch đáy trung vị 0,518 xuống 0,079 m. Hai mẫu khác pp81/pp336 có đáy gần nền hơn theo nhật ký. Nếu box không khớp vật hơn hoặc chỉ số xấu đi thì hoàn tác và ghi lý do. Không dùng số cờ giảm thay cho công sửa theo nhãn chuẩn.

**Câu 3. Lô chỉ còn 7 box đủ điều kiện QC?** Kiểm hết 7 box, chọn Hold, ghi qc_shortfall trong diagnosis.json và số thực tế trong decision.md; giữ Hold đến khi nộp theo hướng dẫn lab.

## 4. Tự đánh giá và phản biện

Qua phần đối chiếu trước và sau sửa, tôi nhận thấy không thể dùng số cờ giảm để kết luận lô đã đạt. Ban đầu tôi nghiêng về Release cả 6 lô sau khi các phép sửa cải thiện chỉ số. Khi tổng hợp QC và đọc lại các cảnh báo còn lại, tôi đổi sang Hold cả 6 lô vì vẫn còn những trường hợp chưa đủ căn cứ phân xử.

Ở lo4, tỷ lệ Car nằm trong Bảng 4.3 tăng từ 0% lên 55,56% sau sửa. Riêng pp726 được chỉnh tay để bao hai bên và đáy tốt hơn; đáy hộp thay đổi từ khoảng -1,585 m xuống -1,739 m. Ở lo6, sai lệch đáy trung vị của Car giảm từ 0,518 m xuống 0,079 m. Những kết quả này là căn cứ giữ các phép sửa đã kiểm, nhưng không chứng minh toàn bộ lô đã hết lỗi.

Phần tôi còn cần làm rõ là cảnh báo L-SIZE của Cyclist lo2, L-Z của Cyclist lo6 và lớp vật trong các mẫu bị che khuất. QC có 60 mẫu, gồm 8 OK, 30 lỗi chính và 22 lỗi nhẹ; đủ số lượng mẫu không có nghĩa là đủ căn cứ Release. Tôi giữ các trường hợp chưa rõ trong hồ sơ để tránh biến cảnh báo thành lỗi đã xác minh.

Bài học của tôi là phải đối chiếu số liệu với camera và LiDAR, ghi rõ phạm vi của từng kết luận và kiểm tra lại sau sửa. Khi phản biện, tôi sẽ dùng kết quả trước/sau và nhật ký làm căn cứ, đồng thời nói rõ phần chưa kiểm. Phần đối chiếu với đáp án Coach và kết quả phản biện thực tế sẽ bổ sung sau khi có kết quả.

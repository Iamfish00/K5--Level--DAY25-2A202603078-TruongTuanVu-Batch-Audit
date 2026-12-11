# Báo cáo cá nhân - Phạm Trọng Hiện

- Mã học viên: 2A202603218
- Mã vai: P2; nhóm 36 cyberVin, K5 Level 2.
- **Bản nháp hỗ trợ từ hồ sơ nhóm; chủ báo cáo chưa xác nhận.** Phần tự đánh giá cần thành viên tự đọc, sửa và xác nhận trước nộp.

## 1. Phân công và phần việc có bằng chứng

Phân công TEAM.md: Nhật ký, ngân sách và báo cáo lỗi; đọc lo3, kiểm lo1–lo2, xác minh lo6.

Nhật ký hiện có: 2 lượt T4 mang reviewer=P2, 0 dòng QC mang reviewer=P2. Hai lượt xác minh Car lo6: pp81 và pp336, ghi nhận phép hạ đáy tốt hơn.

Nguồn: [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [qc.csv](../../ket-qua/qc.csv). Số lượt phản ánh reviewer ghi trong hồ sơ, không đo toàn bộ đóng góp nhóm.

## 2. Kết quả và giới hạn

lo4 Car hết cảnh báo L-SIZE sau sửa, tỷ lệ trong Bảng 4.3 từ 0% lên 55,56%. lo6 Car có sai lệch đáy trung vị giảm từ 0,518 xuống 0,079 m. Cảnh báo Cyclist lo2/lo6 chưa phân xử. QC đủ 60 mẫu nhưng nhóm giữ Hold cho 6 lô do bằng chứng còn mơ hồ. Chưa có kết quả T1 đầy đủ hoặc phản biện T7–T8.

## 3. Exit ticket - gợi ý để thành viên tự xác nhận

**Câu 1. Lỗi cả lô khác lỗi một box thế nào?** Lỗi một box chỉ chứng minh vấn đề tại vật đó. Lỗi cả lô cần cùng dấu hiệu trên class đủ mẫu và đối chiếu lô khác. Ví dụ L-Z Car lo6: sai lệch đáy trung vị trước sửa 0,518 m trên 117 phép đo nền hợp lệ, cao hơn đối chiếu khoảng 0,439 m; kết hợp camera/LiDAR trên nhiều frame mới giữ phép hạ. Không suy cùng kết luận cho Cyclist.

**Câu 2. Khi nào giữ hoặc hoàn tác phép sửa?** Giữ khi chỉ số cải thiện và box khác xác minh hình học tốt hơn, không tạo lỗi mới. Car lo6 giảm sai lệch đáy trung vị 0,518 xuống 0,079 m. Hai mẫu khác pp81/pp336 có đáy gần nền hơn theo nhật ký. Nếu box không khớp vật hơn hoặc chỉ số xấu đi thì hoàn tác và ghi lý do. Không dùng số cờ giảm thay cho công sửa theo nhãn chuẩn.

**Câu 3. Lô chỉ còn 7 box đủ điều kiện QC?** Kiểm hết 7 box, chọn Hold, ghi qc_shortfall trong diagnosis.json và số thực tế trong decision.md; giữ Hold đến khi nộp theo hướng dẫn lab.

## 4. Tự đánh giá và phản biện

Tôi xác minh hai box Car lo6 pp81 và pp336 sau sửa. Cả hai có đáy gần mặt nền LiDAR hơn; sai lệch đáy trung vị Car giảm từ 0,518 m xuống 0,079 m. Kết quả này ủng hộ giữ phép hạ đáy cho Car, nhưng chưa đủ kết luận Cyclist lo6 hoặc toàn bộ lô đã đạt.

Khi phản biện, tôi sẽ nêu rõ Cyclist lo2 và lo6 còn điểm chưa phân xử; quyết định hiện tại là Hold cả 6 lô.

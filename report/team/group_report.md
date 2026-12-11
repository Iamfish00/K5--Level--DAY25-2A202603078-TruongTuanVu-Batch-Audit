# Báo cáo nhóm Day 25 - Nhóm 36 cyberVin

Lớp K5 Level 2. Tổng hợp từ hồ sơ đang có ngày 12/12/2026 (UTC+7). Báo cáo trước phản biện; chưa có đáp án Coach hoặc kết quả T7–T8 trong repo.

## 1. Phạm vi và phân công

Nhóm nhận 6 lô, mỗi lô 6 frame, tổng 1.092 box đầu vào. Script xét bán kính ngang không quá 50 m: 1.060 box trước sửa và 1.058 box sau sửa. Hai box bị xóa thuộc lo6. Phân công chính thức tại [TEAM.md](../../TEAM.md).

Nhật ký thể hiện thực tế kiểm tập trung: P4 có 40 lượt T4, P2 có 2 và P5 có 2. Toàn bộ 60 dòng QC ghi P4. Không quy các lượt này cho người được phân công nhưng chưa trực tiếp kiểm. Bảng phân công không phải bằng chứng hoàn thành.

## 2. Chẩn đoán, sửa và giới hạn

| Lô  | Tín hiệu ban đầu          | Phép sửa giữ lại                                      | Tín hiệu sau sửa                           | Quyết định hiện có |
| --- | ------------------------- | ----------------------------------------------------- | ------------------------------------------ | ------------------ |
| lo1 | Không có L-\* vượt ngưỡng | Giữ gốc                                               | Không có L-\* vượt ngưỡng, QC còn E6/E1/E2 | Hold               |
| lo2 | L-SIZE Cyclist            | Giữ gốc vì mẫu xa/che khuất chưa xác nhận             | L-SIZE Cyclist còn                         | Hold               |
| lo3 | Không có L-\* vượt ngưỡng | Giữ gốc                                               | QC có 5/10 mẫu E6                          | Hold               |
| lo4 | L-SIZE Car                | Nới 135 Car theo ba cạnh, giữ đáy; sửa riêng pp726    | Hết cảnh báo L-SIZE, QC còn E6             | Hold               |
| lo5 | Không có L-\* vượt ngưỡng | Giữ gốc                                               | QC có 5/8 mẫu E6                           | Hold               |
| lo6 | L-Z Car và Cyclist        | Hạ 128 Car 0,438630 m, hạ riêng pp99, xóa pp468/pp221 | Car cải thiện; L-Z Cyclist còn             | Hold               |

lo4 dùng scale_l=1,140827, scale_w=1,168472, scale_h=1,173809 và keep_base. Tỷ lệ Car trong Bảng 4.3 tăng từ 0% lên 55,56% ở bản cuối. Đây là chỉ số kích thước, chưa chứng minh toàn lô đạt.

lo6 Car có sai lệch đáy trung vị so nền giảm từ 0,518 xuống 0,079 m. Hai mẫu khác sau sửa pp81/pp336 được ghi nhận tốt hơn. Các Cyclist còn mơ hồ không nhận cùng phép hạ cả lớp.

Nguồn: [nhật ký sửa](../../ket-qua/fix_log.csv), [nhật ký mở box](../../ket-qua/audit_log.csv), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json). Bản cuối là lo4_fixed.json và lo6_fixed.json; các lô khác dùng gốc.

## 3. Ngân sách

Đã dùng 44 lượt: lo1=4, lo2=8, lo3=4, lo4=8, lo5=4, lo6=16. Kế hoạch ghi Coach đồng ý 4 lượt bổ sung ngoài 40 lượt gốc (mục 10–12). Công cụ vẫn cảnh báo vượt 4; giữ nguyên lịch sử và không tự cam kết miễn trừ điểm. QC là vòng riêng, không tính vào T4.

## 4. QC và quyết định

Seed: `random.seed("36")`. Kiểm tra lại bằng qc_sample.py summary xác nhận 60 dòng hợp lệ trên đúng tệp cuối, không trùng, mỗi lô ít nhất 8 và trong 50 m.

| Lô  | Mẫu QC |  OK | chinh | nhe | Quyết định |
| --- | -----: | --: | ----: | --: | ---------- |
| lo1 |     12 |   0 |     7 |   5 | Hold       |
| lo2 |      9 |   1 |     2 |   6 | Hold       |
| lo3 |     10 |   1 |     5 |   4 | Hold       |
| lo4 |     10 |   2 |     3 |   5 | Hold       |
| lo5 |      8 |   2 |     5 |   1 | Hold       |
| lo6 |     11 |   2 |     8 |   1 | Hold       |

Tổng: 8 OK, 30 chinh, 22 nhe và 0 nang. Mỗi dòng ghi một mã; đây là phân bố đánh giá mẫu, không phải tỷ lệ lỗi thật của toàn lô. Tổng theo mã: E6=22, E3=14, E8=9, E2=3, E1=2, E4=2 và OK=8. Chưa đo E5 bằng quét toàn cảnh.

Giữ quyết định Hold đã có trong [diagnosis.json](../../ket-qua/diagnosis.json), root_cause=quy trình, do bằng chứng phân xử giữa lỗi riêng lô và lỗi chung model chưa khép lại. Đủ hạn ngạch QC không tự quyết định Release. L-NONE không có nghĩa mọi box đúng. Lý do từng lô và việc khác gợi ý máy nằm trong [decision.md](../../ket-qua/decision.md).

## 5. Script và báo cáo lỗi model

Script có các quy tắc L-Z, L-SIZE, L-YAW và L-XY, đối chiếu theo class giữa các lô. Tổng lượt gắn mã giảm 516 xuống 406 (110 lượt, khoảng 21,3%). Không dùng mức giảm này để tính precision/recall hoặc công sửa theo nhãn chuẩn.

L-SIZE lo4 và L-Z Car lo6 có mẫu xác nhận. L-SIZE Cyclist lo2 và L-Z Cyclist lo6 vẫn là cảnh báo chưa phân xử; chưa gắn nhãn là báo nhầm đã xác nhận. Bộ quy tắc chưa đo thiếu box E5, dễ bị ảnh hưởng bởi cây/nền, che khuất và class ít mẫu. Xem [script_note.md](../../ket-qua/script_note.md).

Có 7 phiếu lỗi trong [tickets](../../ket-qua/tickets/) và bảng class × khoảng cách × lô trong [model_defect_report.md](../../ket-qua/model_defect_report.md). So với Day 24, trọng tâm là sai tâm E7 và sai đáy E2, đồng thời ghi rõ các mốc máy khác với thao tác người.

## 6. Phần chưa hoàn thành

- T1 chưa đủ dữ liệu để tính công sửa: còn thiếu bản sau sửa `local/t1_final.csv` và CSV Day 24 v1 do Coach chỉ định. Các phép so sánh và kết luận tiết kiệm công chưa được đo.
- Chưa có đáp án Coach hoặc kết quả phản biện T7–T8 trong hồ sơ hiện tại. Cập nhật kết luận và slide sau khi nhóm xác nhận thông tin thực tế; chỉ thêm `verdict_revised.json` nếu quyết định thay đổi.
- Các báo cáo cá nhân cần từng thành viên tự rà soát và xác nhận trước khi nộp.

## 7. Bài học từ bằng chứng hiện có

Nhận dạng đúng vật trước khi sửa hình học. Car thật của lo6 phù hợp phép hạ đáy, nhưng một số box Cyclist trùm cây/cột nên cùng phép hạ không giải quyết được. Kiểm tra sau sửa cần dùng box khác và đúng phiên bản cuối; mọi thay đổi nhãn sau rút QC phải rút và kiểm lại mẫu.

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


## 6. Tiến độ T4 · 17:10 ngày 11/12/2026 (UTC+7)

Đã mở đủ 26 box của mẫu vòng 2: lo1=4, lo2=6, lo3=4, lo4=4, lo5=4, lo6=4. Các lượt được ghi dưới P4 cho phiên kiểm tập trung; không coi đây là bằng chứng các thành viên khác đã trực tiếp kiểm. Nhật ký chưa có mã lỗi xác nhận, các ca đều còn cần đối chiếu biên vật/camera.

- Đã dùng 26/40 lượt; còn 14, gồm 12 lượt cho xác minh và 2 dự phòng.
- Chưa đủ căn cứ chọn tham số sửa cả lô. Chưa áp dụng phép sửa, fix_log.csv chỉ có tiêu đề và chưa có lo<n>_fixed.json.
- batch_report_sau_sua.json được chạy lại trên bộ gốc vì chưa có file sửa. Nội dung trùng batch_report.json, vẫn 516 cờ box và các ứng viên lo2 L-SIZE, lo4 L-SIZE, lo6 L-Z. Tên tệp theo khuôn hồ sơ, không phải xác nhận đã sửa.
- Checkpoint audit đạt về cấu trúc; chưa đồng nghĩa hoàn thành kiểm và xác minh T4.
- Cần người kiểm khác đối chiếu vật/camera để chốt ca còn mơ hồ. Nếu đủ bằng chứng thì đo tham số, sửa trong phạm vi được xác nhận, ghi fix_log rồi mở hai box khác để xác minh và chạy lại báo cáo.
- Đã chuẩn bị danh sách 12 box chưa mở trong local/t4_independent_pending.csv để bàn giao; chưa trừ lượt và chưa ghi pass=3 vào audit. Với lo3, cần người khác P4 thực hiện kiểm độc lập, có thể phân P2 thay P4 và ghi nhận khi nhóm chốt.

T4 còn mở; chưa chuyển T5, chưa chốt phán quyết chất lượng của 6 lô.

## 7. Đối chiếu và chốt phạm vi sửa T4 · 21:46 ngày 11/12/2026 (UTC+7)

Đã dùng calibration đi kèm từng sequence để chiếu hộp lên camera tương ứng; tọa độ theo metadata KITTI-like của gói, không áp phép đổi VF lần nữa. Các hình đối chiếu chỉ giữ local, không đưa vào bộ nộp public.

- lo4: xác nhận E3 trên Car pp580 (s04f07:p12, cam01) và pp532 (s02f06:p11, cam09). Nới 135 Car: dài ×1,140827; rộng ×1,168472; cao ×1,173809; giữ đáy. Tỷ lệ trong Bảng4.3 0% → 54,81%; sai lệch đáy so nền 0,091 → 0,092 m. Không kết luận mọi box đều đúng chỉ từ tỷ lệ này.
- lo6: xác nhận E2 ở Car pp9 (s02f34:p9, cam09) và pp153 (s04f47:p3, cam05). Hạ 128 Car 0,438630 m, giữ kích thước/yaw; sai lệch đáy trung vị 0,518 → 0,079 m. Cyclist pp99 (s01f43:p23, cam07) có người đi xe đạp rõ, chỉ hạ riêng box này cùng mức.
- lo6: bỏ đúng hai hộp ma Cyclist pp468 (s02f34:p10, trụ) và pp221 (s03f57:p3, cột biển). Các ID p phía sau trong hai frame được đánh lại; audit dùng ID đầu vào, QC phải dùng ID của JSON cuối. Mapping đầy đủ giữ tại local/t4_trials/lo6_id_mapping.csv.
- Không áp phép hạ cho toàn bộ Cyclist/Pedestrian lo6. pp51 còn mơ hồ ở bụi cây; pp612 chưa rõ biên người+xe. Cảnh báo L-Z của Cyclist vẫn còn và chưa giải quyết xong.
- lo2 giữ nhãn gốc: thử tăng chiều cao Cyclist chưa đủ bằng chứng hình học, vẫn còn L-SIZE. Không chỉnh tham số chỉ để mất cờ.

Chín lượt mới mở hình đối chiếu đồng thời gốc/bản thử của cùng box; mỗi phiên so sánh ghi một dòng opened=Y, có mô tả rõ trong audit. Tổng35/40: lo1=4, lo2=6, lo3=4, lo4=6, lo5=4, lo6=11. Điều chỉnh phân bổ để ưu tiên lo6: tổng hạn mức còn lại lo1=4, lo2=8, lo3=4, lo4=6, lo5=6, lo6=11, dự phòng chung=1 (tổng40). Việc điều chỉnh dùng các lượt chưa mở; không xóa hay sửa giảm số lượt đã thực hiện.

Hồ sơ hiện có audit_log.csv (35 lượt), fix_log.csv (5 phép sửa), lo4_fixed.json, lo6_fixed.json và batch_report_sau_sua.json. Báo cáo cuối: 406 cờ, còn lo2 L-SIZE và lo6 L-Z (Cyclist). Checkpoint audit đạt; kiểm phạm vi sửa/ID/hash đầu vào đạt. Nguồn và task CVAT gốc giữ nguyên, JSON trong ket-qua là bộ nhãn sau sửa để QC dùng.

Đây là đối chiếu tập trung P4, chưa có người khác ký kiểm độc lập. Chưa chốt nghiệm thu T4 theo quy trình nhóm và chưa chuyển T5. Lo2 và phần lo6 ngoài phạm vi đã xác minh vẫn chờ phân xử; không coi là Release.


## 8. Kiểm tiếp lo2 và Cyclist lo6 · 21:54 ngày 11/12/2026 (UTC+7)

Thay đổi phân bổ lúc 21:54: dùng 5 lượt còn lại cho 2 Cyclist lo2 và 3 Cyclist lo6 chưa kiểm, ưu tiên các hộp có đáy cao. Chuyển 2 lượt còn dự kiến cho lo5 và 1 lượt dự phòng sang lo6. Tổng thực tế 40/40: lo1=4, lo2=8, lo3=4, lo4=6, lo5=4, lo6=14; không còn lượt T4. Mỗi hình đối chiếu gốc/bản thử cùng box tính một lượt và ghi một dòng nhật ký. Đây vẫn là kiểm tập trung P4, không thay người xác minh vòng 3.

- lo2 s01f44:p25, cam01: có người/xe nhưng ở xa và bị cây che một phần. Hộp gốc cao 1,4991m; bản tăng 18,78% nhô lên trên đầu, chưa chứng minh bao vật tốt hơn. Không dùng mẫu này xác nhận sửa cả class.
- lo2 s01f05:p3, cam08: vùng hàng cây dưới biển che khuất, không thấy rõ người/xe. Chiều cao 1,1454m nhỏ nhưng chưa phân xử được sai kích thước, nhầm vật hay che khuất. Giữ nhãn gốc. lo2 vẫn có L-SIZE; phép tăng chiều cao chỉ nằm trong local, không đưa vào bộ nhãn sau sửa.
- lo6 s03f57:p35 (pp958), s01f56:p18 (pp350), s05f41:p10 (pp10), đều cam08: hình chiếu nằm ở cây/hàng rào, không nhận diện rõ người đi xe đạp. LiDAR có điểm nền/cây và các dải kéo ra ngoài hộp; bản hạ không đủ chứng minh đúng vật. Chưa xác nhận E2 hay E6 ở ba mẫu này, không xóa hoặc hạ hộp dựa trên sự vắng mặt của vật trong vùng bị che.

Đã ghi đủ 5 lượt vào audit_log.csv ngay sau từng phần kiểm. Không phát sinh phép sửa mới: giữ 5 dòng fix_log, lo4_fixed và lo6_fixed như mục7. Chạy lại báo cáo vẫn 406 cờ; L-SIZE lo2 và L-Z Cyclist lo6 còn tồn tại. L-Z là tín hiệu cần phân xử, chưa phải bằng chứng toàn bộ Cyclist bị lệch đáy vì các box chứa cây/nền có thể làm sai phép đo.

T4 còn thiếu: đổi người kiểm theo phân công vòng 3 và mở ít nhất hai box khác sau phép sửa cả lô theo mục T4 của tài liệu. Hai mẫu xác minh lo4 và hai Car lo6 đã xem là so sánh đồng thời gốc/bản thử, chưa thay được việc đổi người và kiểm hai box khác sau sửa. Ngân sách 40 lượt đã dùng hết, không tự mở thêm hoặc tính lượt đó sang QC để hợp thức. Cần báo Coach chốt cách xử lý phần xác minh còn thiếu. Những ca chưa rõ ở lo2/lo6 giữ trạng thái chưa xác minh, không kết luận Release. Chưa chuyển T5.


## 9. Người phụ trách xác minh theo TEAM

| Lô | Người được phân công vòng 3 | Trạng thái |
| --- | --- | --- |
| lo1 | P3 | Chưa có kết quả kiểm độc lập |
| lo2 | P3 | Chưa có kết quả kiểm độc lập; còn L-SIZE |
| lo3 | P4 | Chưa có lượt xác minh riêng theo vòng 3 |
| lo4 | P5 | Đã đồng ý giữ pp726 và pp31; JSON cuối đã gồm sửa tay pp726 |
| lo5 | P1 | Chưa có kết quả kiểm độc lập |
| lo6 | P2 | Đã đồng ý giữ Car pp81 và pp336; Cyclist còn L-Z chưa xác minh |

Cột assigned_reviewer trong audit_log.csv là người được giao theo TEAM cho vòng ghi ở pass. Cột reviewer ghi người kiểm theo kết quả đã có; bốn lượt bổ sung đã được cập nhật theo xác nhận của nhóm. Cột verification_owner trong fix_log.csv ghi P5 cho lo4, P2 cho lo6.

Hồ sơ T4 đã chốt ở mục12 với 44 lượt: 40 lượt ban đầu và 4 lượt bổ sung Coach đã đồng ý. P5 giữ pp726/pp31 của lo4; P2 giữ Car pp81/pp336 của lo6. Đã có hai mẫu khác sau sửa cho mỗi lô này và chạy lại báo cáo trên JSON cuối. Cảnh báo L-SIZE lo2 và L-Z Cyclist lo6 vẫn chưa đủ bằng chứng để sửa cả lớp; không coi các xác nhận Car là xác nhận hết lỗi Cyclist. Các lô chưa có kết quả kiểm độc lập vẫn ghi đúng trạng thái trong bảng.

## 10. Xác minh bổ sung theo chấp thuận của Coach

Người phụ trách báo Coach đã đồng ý thêm 4 lượt: P5 kiểm 2 Car lo4, P2 kiểm 2 Car lo6. Ngân sách được chấp thuận là 44 lượt, giữ nguyên 40 lượt trước, không tính lại hoặc xóa lịch sử. audit_report.py vẫn dùng mốc mặc định 40; phần bổ sung đối chiếu riêng với mục này, không thay code công cụ.

lo4 task54/job58 đã nạp 170 box từ JSON sau sửa. Mẫu bổ sung thứ nhất s02f06:p12, pp726 được mở và sửa tay trong cùng phiên, đã Save và xuất local/lo4_manual_v3.json. Đối chiếu cam03 và LiDAR thấy đáy gần nền hơn, hộp bao biên điểm bên tốt hơn, nóc còn dư. Chưa thay ket-qua/lo4_fixed.json; chờ mẫu thứ hai. Đã dùng 1/4 lượt bổ sung; còn 1 lượt lo4 và 2 lượt lo6. Kết quả này không xác nhận cả lô đạt.


Mẫu bổ sung thứ hai lo4 s03f52:p15, pp31: đối chiếu cam03 và LiDAR trên JSON đã sửa/bản manual_v3 (mẫu này không bị sửa tay). Hộp nới bao nóc và thân xe tốt hơn gốc, giữ đáy gần nền, chưa cần chỉnh thêm. Đã ghi một lượt mở vào audit. Đây là kết quả đối chiếu local; người được giao là P5, chưa ghi P5 đã trực tiếp xác minh khi chưa có xác nhận. Tổng 42/44 lượt, còn 2 lượt cho Car lo6. Bản sửa tay pp726 vẫn ở local, chưa thay JSON nộp.


lo6 mẫu bổ sung thứ nhất s01f43:p11, pp81: Car trắng rõ ở cam03. Sau hạ đáy từ -1,2081 xuống -1,6467m, sai lệch với nền khoảng -1,75m giảm từ khoảng 0,54 xuống 0,10m; bao các điểm thân/bánh tốt hơn. Không cần chỉnh thêm mẫu này. Đã ghi kết quả đối chiếu local, P2 vẫn là người được giao xác minh chứ chưa ghi đã trực tiếp kiểm. Tổng 43/44 lượt; còn một lượt Car lo6. Cảnh báo Cyclist không nằm trong kết luận mẫu này.


lo6 mẫu bổ sung thứ hai s01f56:p3, pp336: Car trắng rõ ở cam03. Đáy -1,3369 -> -1,7755m sát nền khoảng -1,78m; sai lệch giảm khoảng 0,44 -> 0,01m, bao các điểm thân/bánh tốt hơn và nóc gần biên điểm mái. Chưa cần sửa thêm. Đã ghi lượt cuối; tổng 44/44 theo ngân sách được Coach chấp thuận (40 gốc + 4 bổ sung), không mở thêm T4.

Rà cuối: đã có hai mẫu khác lo4 (pp726, pp31), hai mẫu khác lo6 (pp81, pp336); các đối chiếu local không thay lời xác nhận trực tiếp của P5/P2. lo6_fixed giữ nguyên vì hai Car xác minh đều tốt hơn sau hạ. lo4_manual_v3 chứa một sửa tay pp726; bản đó chưa thay lo4_fixed, chưa có dòng fix_log áp dụng sửa tay. Trước chốt cần thống nhất bộ JSON cuối của lo4, ghi phép sửa tay nếu dùng và chạy lại báo cáo từ đúng bộ cuối. lo2 L-SIZE và Cyclist lo6 L-Z còn chưa phân xử; ghi chưa xác minh, không coi là đã hết lỗi. Chưa thực hiện T5/T6 và chưa chốt Release.


## 11. Chốt sửa tay lo4 vào bộ nộp

Đã áp riêng hình học s02f06:p12, pp726 từ local/lo4_manual_v3.json vào ket-qua/lo4_fixed.json theo yêu cầu. Giữ nguyên score, pp_id, thuộc tính và toàn bộ 169 box khác; đủ 170 box/6 frame. Bản trước bước này giữ ở local/t4_trials/lo4_before_manual_promotion.json. Các ghi chú trước đây nói bản sửa tay chưa vào bộ nộp là trạng thái trước cập nhật này.

Đã thêm một dòng sửa riêng vào fix_log.csv (tổng6 phép), cập nhật dòng audit đã có của pp726; không tạo lượt mở mới. Báo cáo chạy lại từ đúng ket-qua: 406 cờ, còn lo2 L-SIZE và lo6 L-Z Cyclist; Car lo4 trong Bảng4.3 tăng từ 54,81% lên 55,56%. Các kiểm tra phạm vi thay đổi, đủ frame/box và hash đầu vào đạt; checkpoint audit đạt cấu trúc. Tổng lượt vẫn 44/44 theo Coach cho phép. Chưa push và chưa chuyển T5. Phần xác nhận trực tiếp của người được giao xác minh không thay đổi; chưa ghi thay kết quả của P5/P2.


## 12. Chốt hồ sơ T4 sau xác nhận của nhóm

Nhóm đã báo P5 đồng ý giữ bản sửa pp726 và pp31 của lo4; P2 đồng ý giữ bản sửa pp81 và pp336 của lo6. Đã cập nhật đúng reviewer ở bốn lượt xác minh đã có và phần rechecked của các phép sửa Car liên quan; không thêm lượt mở và không suy rộng xác nhận sang các Cyclist còn chưa rõ. Các ghi chú chờ xác nhận P5/P2 ở các mục trước là trạng thái tại thời điểm đó, được cập nhật bằng kết quả ở mục này.

Bộ JSON cuối: lo4_fixed.json đủ 170 box/6 frame, có sửa tay riêng pp726; lo6_fixed.json đủ 190 box/6 frame. Nhật ký có 44 lượt (40 gốc + 4 bổ sung Coach đã đồng ý) và fix_log có 6 phép sửa. audit_report.py vẫn cảnh báo vượt4 vì công cụ cố định ngân sách40; giữ nguyên cảnh báo và đối chiếu chấp thuận bổ sung tại mục10, không giảm số lượt hoặc sửa công cụ.

Đã chạy lại batch_checks.py từ bộ JSON cuối: 406 cờ, còn L-SIZE lo2 và L-Z Cyclist lo6. Các ca đó giữ trạng thái chưa xác minh, không thêm sửa khi thiếu bằng chứng. Kiểm đủ frame/box, kích thước dương, số hữu hạn, hash nguồn không đổi và checkpoint audit đều đạt. Chốt hồ sơ T4 với phạm vi sửa và phần chưa rõ đã ghi; chưa kết luận Release, chưa làm QC T6, chưa chuyển T5 và chưa push.

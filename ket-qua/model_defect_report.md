# Báo cáo lỗi model · Nhóm 36

## 1. Tóm tắt

lo4 có Car bị nhỏ (E3, mức chinh): hai mẫu camera/LiDAR xác nhận, nhóm nới 135 Car và sửa tay riêng pp726. lo6 có Car bị nâng đáy (E2) và Cyclist nhận nhầm trụ/cột (E6), đều ghi mức chinh trong nhật ký; đã hạ 128 Car, hạ riêng một Cyclist có vật thật và bỏ hai hộp ma. P5 đồng ý giữ pp726/pp31 của lo4; P2 đồng ý giữ pp81/pp336 của lo6. Tổng cờ của script giảm từ 516 xuống 406, nhưng còn L-SIZE của Cyclist lo2 và L-Z của Cyclist lo6 chưa đủ bằng chứng để sửa cả lớp. Các số đo dưới đây chủ yếu mô tả T4–T5. Cập nhật T6: đã có 60 mẫu QC hợp lệ, nhóm giữ Hold cả 6 lô; xem mục 6 và decision.md. Chưa có kết quả phản biện T7–T8.

## 2. Lỗi theo class × khoảng cách × batch

Bảng dưới ghi **số box có ít nhất một cờ / số box đầu vào**, không phải số lỗi đã xác minh. Một box có nhiều mã chỉ đếm một lần trong tử số; 0/0 nghĩa là không có box thuộc ô đó. Khoảng cách ngang là sqrt(x²+y²): <15m, 15≤d<30m, 30≤d≤50m. Dùng prelabel gốc, không lọc theo score, cùng phạm vi đọc của src/batch_checks.py. Nguồn là ket-qua/flags.csv và nhãn đầu vào tại máy; chỉ đưa số tổng hợp vào bài nộp.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
| --- | --- | ---: | ---: | ---: | --- |
| lo1 | Car | 10/29 | 22/55 | 24/57 | flags.csv + prelabel gốc |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | flags.csv + prelabel gốc |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | flags.csv + prelabel gốc |
| lo2 | Car | 1/17 | 3/17 | 4/27 | flags.csv + prelabel gốc |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | flags.csv + prelabel gốc |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | flags.csv + prelabel gốc |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | flags.csv + prelabel gốc |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | flags.csv + prelabel gốc |
| lo3 | Car | 4/31 | 6/43 | 23/64 | flags.csv + prelabel gốc |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | flags.csv + prelabel gốc |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | flags.csv + prelabel gốc |
| lo4 | Car | 17/28 | 24/51 | 24/56 | flags.csv + prelabel gốc |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | flags.csv + prelabel gốc |
| lo4 | Pedestrian | 0/0 | 0/2 | 2/3 | flags.csv + prelabel gốc |
| lo5 | Car | 8/29 | 17/36 | 16/58 | flags.csv + prelabel gốc |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | flags.csv + prelabel gốc |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | flags.csv + prelabel gốc |
| lo6 | Car | 29/32 | 32/51 | 32/45 | flags.csv + prelabel gốc |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | flags.csv + prelabel gốc |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | flags.csv + prelabel gốc |

Các lỗi đã xác nhận trong mẫu T4 được đếm riêng dưới đây. Mỗi cặp lô/frame/box chỉ tính một lần, kể cả có lượt mở lại; đây là số mẫu có lỗi trước khi sửa, không phải số lỗi còn lại sau sửa và không đại diện toàn bộ lô.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Mã và nguồn |
| --- | --- | ---: | ---: | ---: | --- |
| lo4 | Car | 1 | 2 | 0 | E3; audit_log.csv dòng28, 29, 42 |
| lo6 | Car | 3 | 1 | 0 | E2; audit_log.csv dòng30, 32, 44, 45 |
| lo6 | Cyclist | 2 | 1 | 0 | E2/E6; audit_log.csv dòng33, 34, 36 |

Tổng 10 box có mã lỗi xác nhận: 3 Car lo4, 4 Car lo6 và 3 Cyclist lo6. Các ô/lớp không xuất hiện trong bảng này chưa có lỗi được xác nhận trong nhật ký, không đồng nghĩa không có lỗi. Cả 10 ca đã có xử lý trong fix_log.csv; các phép sửa cả lớp tác động nhiều box hơn số mẫu xác nhận.

Đối chiếu trước/sau trên cùng phạm vi ≤50m, mỗi box có cờ chỉ tính một lần:

| Batch | Box có cờ / tổng trước sửa | Box có cờ / tổng sau sửa |
| --- | ---: | ---: |
| lo1 | 100/219 | 100/219 |
| lo2 | 21/114 | 21/114 |
| lo3 | 51/183 | 51/183 |
| lo4 | 81/170 | 54/170 |
| lo5 | 66/182 | 66/182 |
| lo6 | 137/192 | 81/190 |

Tổng phạm vi script: 1060 box trước sửa, 1058 box sau sửa. Tổng **lượt gắn mã** là 516 trước và 406 sau; khác số box duy nhất trong bảng. Hai hộp ma bị xóa làm thay đổi mẫu số lo6 và các ID p phía sau trong hai frame. Không dùng hiệu số cờ để tính precision/recall hoặc tỷ lệ lỗi thật; T4 là mẫu chọn có chủ đích với 44 lượt theo ngân sách bổ sung đã được Coach đồng ý.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
| --- | --- | --- |
| lo4 | Model — giả thuyết sai kích thước có hệ thống ở đầu ra; chưa kết luận nguyên nhân trong mạng | 135 Car có tỷ lệ trong Bảng4.3 ban đầu 0%; pp580 và pp532 bị nhỏ trên camera/LiDAR. Sau sửa, tỷ lệ 55,56%; P5 giữ pp726/pp31. Xem [TK-01](tickets/TK-01.md). |
| lo6 · Car | Model — giả thuyết lệch độ cao đầu ra; cần đội model kiểm đường chuyển đổi tọa độ và tham số | Sai lệch đáy trung vị so nền 0,518→0,079m sau dz=-0,438630m. pp9/pp153 xác nhận ban đầu; P2 giữ pp81/pp336. Xem [TK-02](tickets/TK-02.md). |
| lo6 · hai Cyclist | Model — nhận nhầm vật nền thành Cyclist tại hai vị trí cụ thể | pp468 trùm trụ ở s02f34, pp221 trùm cột biển ở s03f57; đã bỏ đúng hai box. Không suy rằng mọi Cyclist đều là hộp ma. Xem [TK-03](tickets/TK-03.md). |
| lo2 · Cyclist | Chưa chốt giữa model và thành phần vật; không quy lỗi cảm biến khi chưa có bằng chứng | 30 box trong phạm vi, median h=1,47595m, bằng 84,19% trung vị lô đối chiếu; chỉ 16/30 nằm trong Bảng4.3. Hai ca kiểm calibration còn xa/che khuất, không đủ chốt sửa toàn lớp. Xem [TK-04](tickets/TK-04.md). |
| lo6 · Cyclist còn lại | Chưa chốt; vật nền/che khuất có thể làm sai phép đo nền | 57 Cyclist còn lại, 54 có phép đo nền; median sai lệch 0,553m, cao hơn peer 0,437m. Các mẫu pp51, pp350, pp958 và pp10 chưa thấy người/xe rõ. Một Cyclist thật pp99 đã sửa riêng; chưa áp dz toàn lớp. Xem [TK-02](tickets/TK-02.md) và nhật ký; phần Car đã xác nhận, Cyclist vẫn là giới hạn chưa khép lại. |
| lo1, lo3, lo5 | Chưa đủ bằng chứng quy nguyên nhân | Không có tín hiệu riêng lô sau các điều kiện so sánh; vẫn có cờ box. Không đồng nhất L-NONE với không có lỗi. |

Các nguyên nhân model ở đây là chẩn đoán từ đầu ra và phép sửa có hiệu quả trên mẫu, chưa phải chứng minh lỗi huấn luyện, cảm biến hay biến đổi tọa độ. Chưa có đối chiếu nhãn chuẩn hoặc thử nghiệm can thiệp model; không tự ghi lỗi cảm biến.

## 4. So với Day 24

Đối chiếu hồ sơ Day24 tại commit `d75a04d` đã cập nhật từ origin/main. Bộ số mới gồm đo r0, hai cổng QC máy, audit và đánh giá script. Nguồn audit ghi `nguoi_kiem=MAY-do_nghiem`, `nguon_loi=PL`; chưa có các snapshot vòng1/vòng2 do người sửa T/K1/K2. Vì vậy dùng số này để nhận diện điểm yếu của công cụ và nhãn đầu vào, không quy thành lỗi của từng thành viên.

| Nội dung | Day24 đã ghi | Đối chiếu Day25 |
| --- | --- | --- |
| Kiểu lỗi nổi bật | Audit r1 có377 dòng: E7=171, E2=127, E5=30, E1=26, E8=20, E6=2, E4=1. Các dòng là kết quả đo, chưa phải toàn bộ đã xác minh camera. | Day25 đã xác nhận trên mẫu Car lo4 nhỏ, Car lo6 lệch đáy, hai Cyclist lo6 nhận nhầm trụ/cột. Lỗi đáy E2 xuất hiện ở cả hai ngày; chưa đủ bằng chứng quy E7 cả lô Day25. |
| Qua hai cổng QC tự động | Cờ theo checks.py: 347→174→138; trên354 box tương ứng khoảng9,8→4,9→3,9 cờ/10 box. Đây là ba mốc máy, không phải điểm cải thiện của người. | Cờ theo batch_checks.py: 516→406 trên phạm vi1060→1058 box. Không so trực tiếp tỷ lệ hai ngày vì khác luật, thành phần lớp và mẫu số. |
| Điểm yếu của phép đo đáy | Theo bảng2PP trong script_report.md, số mã E2 còn127→72→69 sau hai cổng; nền dốc/vỉa hè và ca một phương pháp cần đối chiếu thêm. | lo6 Car có camera/LiDAR và hai mẫu xác minh khác nên giữ phép hạ; Cyclist có cây/nền và che khuất nên chưa áp cùng dz cho cả lớp. |
| Đánh giá script | Cặp máy r0→gate1: recall306/347=0,882; precision cận dưới306/514=0,595. Cặp gate1→gate2: recall154/175=0,880; precision cận dưới154/297=0,519. | Day25 chưa có bộ chuẩn đầy đủ để tính precision/recall. Không lấy số cờ giảm làm precision hoặc coi các cờ chưa mở đều đúng. |
| Phần chưa khép lại | session.md ghi chưa có snapshot người và chữ ký T7; qc5-frames còn cụm nghi E5 chờ camera. decision.md có Rework trên bộ đo hiện có, không thay kết luận nghiệm thu bộ nhãn do người sửa. | T4 đã chốt phạm vi sửa và xác nhận P5/P2 trên bốn Car. T6 đủ 60 mẫu QC; lo2/Cyclist lo6 và một số vật còn mơ hồ nên nhóm giữ Hold, chưa có kết quả phản biện. |

Bài học giữ lại từ Day24: phép đo tâm và đáy hữu ích để chọn mẫu, nhưng cụm điểm không đầy đủ và nền địa phương có thể làm sai kết luận. Day25 bổ sung đối chiếu cùng lớp giữa các lô để tìm tín hiệu riêng lô; khi thấy vật thật mới sửa và giữ nguyên các ca còn mơ hồ. Không dùng cờ pre-label hoặc số đo máy để xếp hạng năng lực người kiểm.

Nguồn Day24 tại đúng phiên bản: [script_report.md](https://github.com/Iamfish00/K5-L2-DAY24-2A202603078-TruongTuanVu-CuboidChain/blob/d75a04d/ket-qua/script_report.md), [script_eval_r1.json](https://github.com/Iamfish00/K5-L2-DAY24-2A202603078-TruongTuanVu-CuboidChain/blob/d75a04d/ket-qua/script_eval_r1.json), [script_eval_r2.json](https://github.com/Iamfish00/K5-L2-DAY24-2A202603078-TruongTuanVu-CuboidChain/blob/d75a04d/ket-qua/script_eval_r2.json), [session.md](https://github.com/Iamfish00/K5-L2-DAY24-2A202603078-TruongTuanVu-CuboidChain/blob/d75a04d/ket-qua/session.md), [member_report_v1.md](https://github.com/Iamfish00/K5-L2-DAY24-2A202603078-TruongTuanVu-CuboidChain/blob/d75a04d/ket-qua/member_report_v1.md).

## 5. Chưa xem

- Chưa kiểm toàn bộ box trong từng ô khoảng cách; bảng ở mục2 là script quét, không phải toàn bộ đã mở camera. T4 có 44 lượt, gồm cả mở lại xác minh.
- Cyclist lo2: s01f44:p25 ở 43,16m và s01f05:p3 ở 22,40m chưa đủ rõ biên vật; chưa xác nhận lỗi kích thước toàn lớp, giữ nhãn gốc.
- Cyclist lo6: các ca trong audit còn mơ hồ giữ nguyên; hai hộp ma đã bỏ và một box đã hạ không đại diện cho 57 box còn lại. Chưa xác minh L-Z toàn lớp.
- Truck/Bus lo2 chỉ có 8/2 box trong phạm vi, Pedestrian từng lô dưới20; không đủ điều kiện suy lỗi riêng lô theo luật hiện tại. Các box trên50m không nằm trong bảng đánh giá này.
- Chưa quét toàn cảnh để đo E5 (vật thiếu box), chưa có bộ nhãn chuẩn đầy đủ để tính precision/recall. QC T6 đã hoàn thành hạn ngạch; quyết định hiện có là Hold cho cả 6 lô do bằng chứng phân xử chưa khép lại.

Bằng chứng: [báo cáo trước sửa](batch_report.json), [sau sửa](batch_report_sau_sua.json), [nhật ký kiểm](audit_log.csv), [nhật ký sửa](fix_log.csv), [phân bổ và thay đổi kế hoạch](audit_plan.md). Không đưa ảnh camera, LiDAR hay ảnh CVAT vào hồ sơ public.

## 6. Cập nhật sau QC T6

Đã kiểm lại 60 dòng hợp lệ trên đúng tệp cuối, seed `random.seed("36")`, mỗi lô ít nhất 8 mẫu: lo1=12, lo2=9, lo3=10, lo4=10, lo5=8, lo6=11. Tất cả dòng QC ghi reviewer=P4; không quy các lượt này cho người khác theo bảng phân công. Tổng kết: 8 OK, 30 chinh, 22 nhe, 0 nang.

| Mã ghi trong mẫu QC | Số mẫu | Diễn giải |
| --- | ---: | --- |
| E6 | 22 | Box ma trong mẫu đã chấm; chưa tự quy thành lỗi riêng toàn lô |
| E3 | 14 | Sai kích thước, mức lỗi theo từng dòng QC |
| E8 | 9 | Sai thuộc tính che khuất, có ca lớp vật còn chưa rõ |
| E2 | 3 | Sai độ cao đáy |
| E1 | 2 | Ngược hướng, chưa kết luận L-YAW cả lớp |
| E4 | 2 | Sai class trong mẫu |
| OK | 8 | Không ghi lỗi trong lượt QC này |

Mỗi dòng QC ghi một mã, không phải danh sách đầy đủ mọi thuộc tính sai của box. Không dùng tỷ lệ trong mẫu chọn để công bố tỷ lệ lỗi của toàn bộ dữ liệu. Phiếu TK-05 đến TK-07 bổ sung các vấn đề quan sát ở QC. Các mẫu chưa rõ định danh vật vẫn được mô tả đúng giới hạn trong decision.md.

Giữ phán quyết hiện có trong diagnosis.json: Hold cả 6 lô, root_cause=quy trình cho phần kiểm định/phân xử chưa đủ. Quyết định sau phản biện chưa có; chưa tạo verdict_revised.json. Không sửa nhãn hoặc đổi mẫu QC khi cập nhật báo cáo này.

# Quyết định cho 6 batch · Nhóm36

Seed QC: `random.seed("36")` · lệnh rút: `python scripts/qc_sample.py draw data --group 36 --fixed ket-qua --out ket-qua/qc.csv`.

## Phán quyết T6 theo số liệu hiện có

Nhóm chốt **Hold cho cả6 lô** trên đúng bộ nhãn sau sửa đã dùng rút QC. Quyết định này thay lựa chọn Release6/6 trước đó. Áp thứ tự README: bằng chứng mơ hồ hoặc mẫu phân xử chưa đủ thì Hold; không dùng riêng số mã lặp để kết luận lỗi cả lô khi chưa phân biệt với lỗi chung model.

QC đã đủ60/60 dòng hợp lệ, mỗi lô≥8, phạm vi ngang≤50m;8 OK,30 chinh,22 nhe,0 nang. Các dòng lỗi chỉ xác nhận mã ghi ở code, không chứng minh các thuộc tính còn lại đều đúng. Không đổi nhãn, seed, danh sách mẫu hay lot_sha256. Phiên kiểm ghi P4; QC không tính vào44 lượt T4.

| Lô | QC hợp lệ | Chinh | Nang | Gợi ý summary | Phán quyết nhóm | Nguyên nhân gốc của Hold |
| --- | ---: | ---: | ---: | --- | --- | --- |
| lo1 | 12 | 7 | 0 | Rework | Hold | quy trình |
| lo2 | 9 | 2 | 0 | Release | Hold | quy trình |
| lo3 | 10 | 5 | 0 | Rework | Hold | quy trình |
| lo4 | 10 | 3 | 0 | Release | Hold | quy trình |
| lo5 | 8 | 5 | 0 | Rework | Hold | quy trình |
| lo6 | 11 | 8 | 0 | Rework | Hold | quy trình |

## Căn cứ từng lô

- **lo1:** QC12 mẫu có E6 5/12, E1 pp447 và E2. E6 cũng có ở lô khác nhưng Cyclist chỉ3 mẫu (3 E6); chưa đủ phân biệt lỗi riêng lô với lỗi chung model.
- **lo2:** L-SIZE trên30 Cyclist: median h1,47595m thấp hơn peer15,81%; QC mới có1 Cyclist OK. Không đủ bác bỏ cảnh báo; Pedestrian s05f28:p12 mới chốt E8, lớp vật còn chưa rõ.
- **lo3:** E6 Car5/10 lặp trong QC dù script không có L-*. Các lô khác cũng có E6 nhưng chưa đủ xác nhận lỗi chung tương đương; chưa có căn cứ chốt Release hay lỗi riêng lô rõ hơn để Rework.
- **lo4:** Phép nới Car đã được xác nhận và hết L-SIZE, nhưng QC còn E6 Car3/8; pp950 chỉ xác nhận E8, lớp vật chưa rõ. Giữ Hold vì phần phân xử còn mơ hồ, không phải vì bản gốc từng lỗi kích thước.
- **lo5:** QC8 mẫu có E6 5/8; theo lớp là Cyclist3/4 và Pedestrian2/2. pp37 chỉ chốt E8, chưa nhận dạng vật; chưa đủ tách lỗi chung model và lỗi riêng lô.
- **lo6:** L-Z Cyclist còn:54 phép đo nền/57 box, median lệch0,553m và cao hơn peer0,437m. QC có Cyclist E2 và E6, Car còn E1/E2/E4; nhưng nhiều box Cyclist trùm nền/cây nên chưa xác nhận toàn lớp lệch z cùng nguyên nhân. Cần phân xử trước khi chốt Rework hoặc Release.

root_cause=quy trình là nguyên nhân giữ Hold: phần kiểm định/phân xử chưa đủ để phân loại chắc lỗi riêng lô hay lỗi model chung. Không dùng nó để khẳng định cảm biến hoặc model không có lỗi. Các giả thuyết nguyên nhân model của lỗi đã quan sát nằm trong model_defect_report.md và tickets/.

## Vì sao khác gợi ý summary

Công cụ dùng cùng mã lỗi lặp>30% để gợi ý Rework và Release khi không vượt ngưỡng. README còn yêu cầu xét bằng chứng mơ hồ trước, phân biệt lỗi model chung với lỗi riêng lô và đọc cảnh báo sau sửa. lo2 vẫn L-SIZE dù summary gợi ý Release; lo4 mới hết lỗi kích thước đã sửa nhưng chưa rõ các lỗi còn lại. Không kết luận các lô sạch lỗi chỉ từ đủ mẫu hoặc L-NONE.

## Bốn mẫu cuối đã chấm

- lo2/s05f28/p12: E8 nhe; 50/73 điểm bị bề mặt gần hơn che trên cam08; lớp vật sau hàng cây/trụ còn chưa rõ.
- lo4/s05f09/p18 pp950: E8 nhe; 8/14 điểm bị vật phía trước che trên cam05, khớp Car đỏ; chưa chốt người đi bộ hay người+xe.
- lo5/s01f40/p20 pp37: E8 nhe; cam05 bị che và cam06 có37/101 điểm bị bề mặt trước che; chưa nhận dạng vật phía sau cây tối.
- lo6/s05f41/p19 pp282: E4 chinh; điểm bám mặt Bus,22/24 điểm không có bề mặt gần hơn>0,5m trên cam05; nhãn đang là Car.

Kiểm che khuất dùng các điểm lân cận trong3px, chênh sâu>0,5m; không coi tỷ lệ điểm bị che là tỷ lệ diện tích vật. Chốt E8 không thay xác minh lớp hay sự tồn tại của vật sau vùng che. Hình đối chiếu chỉ giữ local.

Hồ sơ T6 đã có đủ qc.csv, decision.md và diagnosis.json với phán quyết Hold có căn cứ. Các ca mơ hồ là lý do của phán quyết này, không ghi thành lỗi đã xác minh. Nếu bổ sung bằng chứng hoặc sửa nhãn để đổi phán quyết, làm đúng quy trình phiên bản/mẫu QC của project. Chưa khóa lock-d25, chưa push và chưa chuyển T7.

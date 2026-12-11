# Ghi chú script · Nhóm 36 · T3

## 1. Quy tắc và ngưỡng

Phạm vi: bán kính ngang ≤50 m. Phân tích riêng từng class, tối thiểu 20 box và ít nhất 2 lô đối chiếu khác đủ mẫu; lô đang xét không nằm trong nền đối chiếu. Class thiếu mẫu được ghi insufficient_evidence, không suy ra đã đạt chất lượng.

| Luật | Điều kiện tạo ứng viên |
|---|---|
| L-Z | Trị tuyệt đối trung vị (đáy box − ground_z) >0,30 m và chênh với trung vị chỉ số đó ở các lô khác >0,20 m; ≥20 phép đo nền hợp lệ |
| L-SIZE | Một trung vị cạnh lệch >15% so với trung vị các lô khác; hoặc tỷ lệ nằm trong Bảng 4.3 <80% và thấp hơn đối chiếu >25 điểm phần trăm |
| L-YAW | Cyclist lệch >135° với Car gần nhất trong 8 m, tỷ lệ >50% và hơn đối chiếu ≥25 điểm phần trăm; ≥10 cặp hợp lệ/lô |
| L-XY | Trung vị khoảng cách tâm >0,30 m và cao hơn đối chiếu >0,15 m; ≥20 box có ít nhất 10 điểm bên trong |

Tâm điểm được ước lượng bằng giữa percentil 2–98 theo hai trục box, rồi tính độ dài vector lệch tâm. Góc yaw được gói về khoảng 0–180° để xử lý đúng ranh 0/360°. Điểm, nền và hàng xóm đều lấy đúng frame của box. Ba luật từng box E2/E3/E6 được giữ, kèm tỷ lệ cờ từng mã và mẫu số theo class trong diagnostics. Tỷ lệ không được làm tròn trước khi quyết định.

Điều kiện bổ sung L-SIZE và cách đo cụ thể được ghi ở mục 5 audit_plan.md; không sửa lùi lịch sử kế hoạch T2.

## 2. Kết quả đo trước mở box

| Lô | Kết quả script | Bằng chứng số |
|---|---|---|
| lo1 | Chưa có tín hiệu riêng lô vượt ngưỡng | Cyclist có 35 cặp hướng; tỷ lệ ngược 25,71% |
| lo2 | Ứng viên L-SIZE, Cyclist | 30 box; trung vị cao 1,47595 m, bằng 84,19% đối chiếu; tỷ lệ trong Bảng 4.3 là 53,33% so với 96,61% đối chiếu |
| lo3 | Chưa có tín hiệu riêng lô vượt ngưỡng | Cyclist có 17 cặp hướng; tỷ lệ ngược 41,18% |
| lo4 | Ứng viên L-SIZE, Car | 135 box; cạnh dài/rộng/cao bằng 87,66%/85,58%/85,19% đối chiếu; tỷ lệ trong Bảng 4.3 là 0% so với 57,45% đối chiếu |
| lo5 | Chưa có tín hiệu riêng lô vượt ngưỡng | Cyclist có 23 cặp hướng; tỷ lệ ngược 13,04% |
| lo6 | Ứng viên L-Z, Car và Cyclist | Car: 117 phép đo nền, sai lệch trung vị 0,518 m, hơn đối chiếu 0,439 m; Cyclist: 56 phép đo, sai lệch 0,555 m, hơn đối chiếu 0,439 m |

Tổng 516 dòng cờ box, không đồng nghĩa 516 box lỗi đã xác nhận; một box có thể có nhiều mã cờ. lo2 chỉ có 3 cặp Cyclist–Car nên L-YAW thiếu bằng chứng. Các lô L-NONE chưa được coi là Release. Số box trong báo cáo nhỏ hơn số đầu vào khi có box ngoài 50 m.

## 3. Cảnh báo nhầm, bỏ sót và cách bù

Chưa mở camera/CVAT ở T3: chưa có cảnh báo nhầm hay bỏ sót nào được xác nhận bằng mắt, chưa đo precision/recall trên dữ liệu thật. Không được điền các ứng viên phía trên thành lỗi đã xác minh.

- L-SIZE có thể báo nhầm vì thành phần loại xe/người đi xe khác nhau; riêng lo2 cần kiểm hình học trước kết luận. Điều kiện so giữa các lô giảm báo nhầm do sai số chung model.
- L-Z có thể sai do đường dốc, vỉa hè hoặc ring nền lấy nhầm điểm. Dùng view bên để kiểm ở T4.
- L-YAW có thể sai khi Car/Cyclist đi ngược chiều; cần camera ít nhất 2 lần. Thiếu Car gần thì bỏ phép đo, không đếm là hướng đúng.
- L-XY chỉ dùng điểm trong box nên có thể bỏ sót dịch lớn, hoặc sai do che khuất. Car ở nhiều lô đều có lệch tâm >0,30 m; vì vậy cần cả chênh lệch nền đối chiếu. Không có cờ L-XY không chứng minh không lệch tâm.
- Class <20 box không có kết luận cả lô. E5 thiếu box không được phát hiện bằng kiểm box đã có. Khi nhiều lô cùng lỗi, nền đối chiếu có thể che mất lỗi chung.

Bù bằng mẫu có cờ và mẫu ngẫu nhiên theo kế hoạch 40 lượt ở T4, rồi QC T6. Các bước đó chưa thực hiện trong T3. Script không tự sửa JSON, không ghi lên CVAT.

## 4. Kiểm thử và tái lập

Lệnh kiểm thử: `$env:PYTHONUTF8='1'; .\.venv\Scripts\python.exe -m pytest -q`. pytest là phụ thuộc kiểm thử, đã cài trong venv; môi trường chạy thường dùng requirements.txt.

Các ca mới kiểm lỗi nền, kích thước, hướng và tâm; dữ liệu thiếu mẫu/lô đối chiếu; sai số chung model; tách frame; yaw vòng 360°; phép đo tâm khi box xoay. Test tích hợp dựng 24 box/class, phát hiện duy nhất lô được nâng 0,6 m và xác nhận phép hạ 0,6 m trên dữ liệu tổng hợp xóa cảnh báo. Không sửa nhãn thật để chạy test này.

Test cũ dùng 12 box/class nên được cập nhật lên 24 để kiểm đúng điều kiện cỡ mẫu 20. Test riêng vẫn giữ yêu cầu thiếu mẫu phải trả insufficient_evidence. Tiến trình con được đặt UTF-8 để loại lỗi encoding Windows. Kết quả cuối: **64/64 test đạt**, checkpoint script đạt; đối chiếu độc lập số box, trung vị, tỷ số giữa lô và tỷ lệ cờ đều khớp dữ liệu nguồn. Hai lần chạy cho cùng đầu ra; 42 tệp nhãn/LiDAR đầu vào giữ nguyên hash. Test và ghi chú kiểm chứng riêng được giữ tại máy, không thuộc bộ tệp nộp.

Kiểm thử đã xác nhận các phép tính và điều kiện cảnh báo. Nhóm sẽ kiểm tra hình học trên CVAT ở T4 trước khi quyết định sửa lô.

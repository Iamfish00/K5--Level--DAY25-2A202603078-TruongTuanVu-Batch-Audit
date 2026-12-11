# T1 - Đo công sửa pre-label - Nhóm 36

**Trạng thái: chưa đủ bằng chứng hoàn thành T1.** Frame s01f02, 28 box trong local/t1_pp.json. Đã chuẩn bị ZIP một frame với 7 ảnh camera để tạo task CVAT và chuyển đủ 28 box sang local/t1_pre.csv theo các trường của prelabel.py to-csv. Chưa có local/t1_final.csv hoặc local/day24_v1.csv trong repo tại thời điểm tổng hợp.

| So sánh | Giữ | Sửa | Xóa | Thêm | Công sửa |
| --- | --- | --- | --- | --- | --- |
| Pre-label với bản sau sửa | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| Pre-label với Day24 v1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| Bản sau sửa với Day24 v1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |

Công sửa = 0,3 × số xóa + 1 × số thêm + 0,5 × số sửa. Chưa có cơ sở tính tiết kiệm so với vẽ mới. Các số 6 giữ/7 sửa/7 thêm và 10,5 công trong tệp templates/prelabel_report.md chưa có snapshot tương ứng để kiểm lại, nên không dùng làm kết quả nhóm.

## Cần bổ sung

1. Task ID/Job ID của task T1 có đúng frame s01f02 và đã Save thao tác trên 10 box đầu theo pp_id.
2. Xuất bản sau sửa bằng quality_3d.py fetch-job thành local/t1_final.csv.
3. Bản CSV Day24 v1 của đúng frame, do Coach chỉ định, lưu local/day24_v1.csv.
4. Dùng local/t1_pre.csv đã chuẩn bị; chạy ba phép cost theo ngay-25/lab-25.md và checks.py của Day24. Python hiện dùng thiếu scipy nên cần môi trường đã cài requirements.txt để chạy công cụ cost; việc chuyển CSV đã thực hiện bằng thư viện chuẩn, giữ nguyên nhãn và cách đánh ID p1–p28 của to-csv.
5. Điền ba box tin/cần kiểm cùng bằng chứng thực, một lỗi script bắt được và một lỗi bỏ sót. Score cao chỉ là dấu hiệu chọn mẫu, chưa xác nhận box đúng.

T1 theo kế hoạch chỉ dùng frame Day24 riêng nên chưa tính lượt vào ngân sách của 6 lô Day25. Dữ liệu ảnh và CSV gốc giữ local; chỉ công bố kết quả tổng hợp.

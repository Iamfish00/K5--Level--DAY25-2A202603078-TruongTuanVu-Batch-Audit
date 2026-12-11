# TEAM · Day 25 · Nhóm 36

- Mã nhóm: 36
- Tên nhóm: cyberVin
- Lớp: K5 · Level 2 · Ca sáng
- Thành viên: Võ Nguyễn Thành Phát (MHV: 2A202603195), Phạm Trọng Hiện (MHV: 2A202603218), Đặng Minh Huy (MHV: 2A202603162), Hà Thanh Tùng (MHV: 2A202603036), Trương Tuấn Vũ (MHV: 2A202603078).

Mỗi người dùng một mã vai P1–P5 trong mọi nhật ký. Phân công dưới đây là trách nhiệm cần thực hiện, không phải xác nhận đã hoàn thành. T4 có 3 vòng; mỗi lô được đọc báo cáo, mở kiểm/sửa và xác minh bởi ba người khác nhau.

## Thành viên

| MSSV        | Họ và tên            | Mã vai | Phần việc                                                                                                                                |
| ----------- | -------------------- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 2A202603195 | Võ Nguyễn Thành Phát | P1     | Điều phối nhóm; phụ trách kế hoạch, mã lỗi, luật quyết định và nguyên nhân gốc; đọc báo cáo lo1–lo2, mở kiểm/sửa lo6, xác minh lo5.      |
| 2A202603218 | Phạm Trọng Hiện      | P2     | Phụ trách nhật ký mở box và sửa, ngân sách 40 lượt, báo cáo lỗi model và phiếu lỗi; đọc báo cáo lo3, mở kiểm/sửa lo1–lo2, xác minh lo6.  |
| 2A202603162 | Đặng Minh Huy        | P3     | Theo dõi thời gian, nhắc đổi vòng, kiểm tên tệp và tổng hợp slide; đọc báo cáo lo4, mở kiểm/sửa lo3, xác minh lo1–lo2.                   |
| 2A202603036 | Hà Thanh Tùng        | P4     | Phụ trách script batch_checks.py và fix_lot.py; chạy và đối chiếu báo cáo trước/sau sửa; đọc báo cáo lo5, mở kiểm/sửa lo4, xác minh lo3. |
| 2A202603078 | Trương Tuấn Vũ       | P5     | Phụ trách QC ít nhất 60 box, qc.csv và decision.md; tổng hợp bằng chứng nghiệm thu; đọc báo cáo lo6, mở kiểm/sửa lo5, xác minh lo4.      |

## Chia vòng · Nhóm 5 nh

| Vòng                   | P1 · Phát | P2 · Hiện | P3 · Huy | P4 · Tùng | P5 · Vũ |
| ---------------------- | --------- | --------- | -------- | --------- | ------- |
| 1 · Đọc báo cáo script | lo1, lo2  | lo3       | lo4      | lo5       | lo6     |
| 2 · Mở box và sửa      | lo6       | lo1, lo2  | lo3      | lo4       | lo5     |
| 3 · Xác minh sau sửa   | lo5       | lo6       | lo1, lo2 | lo3       | lo4     |

| Vai trò                                                                           | Thành viên                |
| --------------------------------------------------------------------------------- | ------------------------- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc           | P1 · Võ Nguyễn Thành Phát |
| Phụ trách script: batch_checks.py, fix_lot.py                                     | P4 · Hà Thanh Tùng        |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P2 · Phạm Trọng Hiện      |
| Phụ trách QC: QC ≥ 60 box, qc.csv, decision.md                                    | P5 · Trương Tuấn Vũ       |
| Nhắc giờ, đổi vòng, tên tệp, slide                                                | P3 · Đặng Minh Huy        |

## Task CVAT và máy giữ

| Lô  | Tên task   | Task ID | Số cuboid nạp ban đầu | Máy giữ task  |
| --- | ---------- | ------- | --------------------- | ------------- |
| lo1 | D25-36-lo1 | 48      | 220                   | Máy Phát (P1) |
| lo2 | D25-36-lo2 | 49      | 145                   | Máy Phát (P1) |
| lo3 | D25-36-lo3 | 50      | 183                   | Máy Hiện (P2) |
| lo4 | D25-36-lo4 | 51      | 170                   | Máy Huy (P3)  |
| lo5 | D25-36-lo5 | 52      | 182                   | Máy Tùng (P4) |
| lo6 | D25-36-lo6 | 53      | 192                   | Máy Vũ (P5)   |

Máy giữ task được phân theo người đọc báo cáo ở vòng 1 và giữ cố định suốt 3 vòng. Người kiểm/sửa và người xác minh sang máy giữ task theo bảng chia vòng.

Phân công máy giữ lô trong bảng là phân công chính thức của nhóm. Task ID 48–53 là ID ở phiên chuẩn bị; mỗi người thiết lập lô được giao trên máy mình, xác nhận dữ liệu và cập nhật Task ID thực tế vào bảng trước khi bắt đầu kiểm. Tùng giữ bộ dữ liệu đủ 6 lô trên máy chung để chạy script, tổng hợp QC và nhận các tệp JSON sau sửa.

Tổng đã nạp: 1.092 cuboid; script báo bỏ qua 0 ở cả 6 lô. Đây là số liệu nạp đầu vào, chưa phải kết quả kiểm chất lượng.

## Quy tắc phối hợp

- Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô để chạy script, QC và nhận JSON đã sửa (xem [RULES](RULES.md)).
- Dùng mã P1–P5 trong mô tả lỗi và cột reviewer; không dùng tên thật trong mô tả lỗi.
- Cả nhóm có 40 lượt mở box; ghi mỗi lượt opened=Y vào audit_log.csv, kể cả mở lại để xác minh ở T4. QC ở T6 không tính vào ngân sách.
- Mỗi người ghi một quyết định mình đã đổi sau khi mở box để đưa vào slide 4.
- Mỗi thành viên tự viết báo cáo cá nhân trong report/team/ theo quy định nộp bài.

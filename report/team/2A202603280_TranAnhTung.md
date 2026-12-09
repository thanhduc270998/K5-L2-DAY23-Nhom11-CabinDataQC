# Báo cáo cá nhân · Day 23

- MSSV: 2A202603280
- Họ và tên: Trần Anh Tùng
- Tên nhóm: Nhóm 11 · vai trò TV5 (OMS Bài 4 Pose, chủ trì Ô 4)

## Phần việc và bằng chứng

**Code — `src/qc_oms_pose.py`** (nhánh `feat/oms-pose`, gọi từ `todo7_bai4_pose` và `tuychon_oms_nang_cao` trong `src/kiem_cabin.py`):

| Quy tắc | Nội dung | Lô luyện CAB-L01 | Lô chấm CAB-B01 |
|---|---|---|---|
| `thieu_pose` | person không có skeleton | không có lỗi loại này | 1 cờ (ảnh 31, ann 206) — lỗi thật |
| `pose_occ_out` | điểm vừa Occluded vừa Outside | không có lỗi loại này | 1 cờ (ảnh 26, ann 180) — lỗi thật |
| `pose_thieu_scope` | < 6 điểm Visible, còn mốc đầu, chưa ghi UNCERTAIN_SCOPE | 1/1 (ảnh 12, ann 69) | 1 cờ (ảnh 28, ann 194) — lỗi thật |
| `pose_dao_lr` | đảo L/R theo ảnh ở vai 6/7, hông 12/13 | 1/1 (ảnh 10, ann 54); không cờ ca khoanh tay ảnh 11 | 1 cờ (ảnh 23, ann 160) — lỗi thật |
| `seat_theo_hong` (+) | trung điểm hông nằm ở ghế khác seat | 1/1 (ảnh 3, ann 19) | 1 cờ (ảnh 38, ann 246) — lỗi thật |
| `belt_khong_can_cu` (+) | fastened mà hai vai khuất, không có mặt nạ dây | 1/1 (ảnh 13, ann 73); không cờ ca che chân ảnh 14 | 1 cờ (ảnh 33, ann 219) — lỗi thật |

Trên lô luyện, phần TV5 tăng recall bắt buộc của nhóm từ 30,8% lên 38,5% mà không thêm cờ nhầm; điểm cộng precision 100%.

**Kiểm tay:** mở 6 cờ Bài 4 / OMS theo pose và 2 ca bẫy hợp lệ trên CAB-B01, ảnh cắt trong `ket-qua/issue/oms_*.png`, dòng issue nháp `ket-qua/issue/TV5_issue_nhap.csv` (T5-01 … T5-08) gửi TV4.

**Ô 4:** lập khung `report/team/group_report.md`, điền số mục quét của lô CAB-B01 và phần rủi ro Bài 4.

## Điều rút ra

Cờ ảnh 26 (`pose_occ_out`, ann 180) là ca "cờ đúng nhưng phải mở ảnh mới biết sửa bên nào": điểm 14 (gối) ghi cả
`occluded=1` lẫn `outside=1`. Script chỉ biết hai trạng thái mâu thuẫn; mở ảnh mới thấy gối vẫn nằm trong khung hình,
bị lưng ghế trước che, nên sửa thành `outside=0` và giữ `occluded=1` (gối 15 bên cạnh đã gán đúng như vậy).

Lỗi có thể bỏ lọt: đảo L/R chỉ ở tay hoặc chân (vai, hông đúng). Nhóm cố ý không kiểm cổ tay vì khoanh tay là hợp lệ
(ảnh 24 lô chấm, ảnh 11 lô luyện), nên loại lỗi này chỉ bắt được khi mở ảnh — đã ghi vào mục Rủi ro của Ô 4.

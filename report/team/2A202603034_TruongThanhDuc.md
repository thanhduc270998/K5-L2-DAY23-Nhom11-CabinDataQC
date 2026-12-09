# Báo cáo cá nhân · Day 23

- MSSV: 2A202603034
- Họ và tên: Trương Thành Đức
- Tên nhóm: Nhóm 11 · K5-L2 (TV1)

## Phần việc và bằng chứng

- Tạo và quản lý fork public của nhóm, điền bảng phân công trong `TEAM.md` và `PHAN_VIEC.md`.
- Viết mảng kiểm tra Hồ sơ trong `src/qc_hoso.py` rồi nối vào `src/kiem_cabin.py` (đồng thời bỏ lời gọi `hoso_thieu_phieu_co_ban` cũ trong `main()`):
  - `TODO-1` (`todo1_hoso_phieu`): chỉ kiểm phiếu cho clip thật (`source=real`), bỏ qua `synth`; bắt đủ `thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi` và `phieu_khong_hop_le` (`da_rut`, thiếu 1 trong 6 ô tick, `nguoi_tick` không phải `nguoi_tham_gia`).
  - `TODO-2` (`todo2_hoso_chia_tap_ma_tran`): bắt ảnh `synth` nằm ở `test`, rò rỉ `person_id` giữa `train` và `test`, và đếm đủ 15 ô ma trận `phu_kien × light` (kể cả ô có 0 clip thật).
  - Danh tính cơ bản và nâng cao (`hoso_danh_tinh_co_ban`, `tuychon_danh_tinh_nang_cao`): sửa regex GPS để không báo nhầm `"GPS tắt"`, thêm kiểm tên chữ thường theo họ Việt Nam, tọa độ không có chữ GPS và biển số xe.
- Viết test trong `tests/test_qc_hoso.py` (12/12 test pass) và làm `ket-qua/prompt_ai.md` kèm bộ thử 5 ca sai / 5 ca đúng. Trên `luyen/CAB-L01`, phần Hồ sơ bắt đủ 11/11 lỗi, 0 cờ nhầm.
- Đối chiếu trực tiếp các bảng CSV của `lo/CAB-B01/hoso/`, ghi 10 dòng kiểm tay Hồ sơ (`I-001` đến `I-010`). Ở bước chốt bài, soát lại code ghép nhóm (phát hiện và nối lại `src/qc_dms_bai3.py` bị sót trong `kiem_cabin.py`), xuất `ket-qua/report_CAB-B01.csv` (73 cờ), mở kiểm lại ảnh OMS `oms_0033` và `oms_0036` để sửa nhầm trong `ket-qua/issue_list.csv`, và khớp số liệu với `report/team/group_report.md`.

## Điều rút ra

- Hai ca Hồ sơ đáng nhớ khi kiểm tay là `cab_2019.mp4` và cặp `cab_2033.mp4` / `cab_2275.mp4` trên `CAB-B01`. Với `cab_2019.mp4`, ghi chú có chữ `"GPS tắt khi thu"` — nếu chỉ dùng regex tìm chữ `GPS` như bản mẫu thì bị báo nhầm dù chẳng có tọa độ nào, nên phải đổi sang bắt chữ `GPS` đi kèm cặp số tọa độ thật. Ngược lại, `cab_2033.mp4` (`"phiếu gửi sau"`) và `cab_2275.mp4` (`"đã đồng ý miệng"`) tuy người thu có ghi chú nhưng `consent_id` trống, theo đúng quy tắc Ô 2 vẫn là lỗi thật và phải tạm giữ clip chứ không tin ghi chú tay.
- Ngoài ra, lúc soát bài cuối tôi mở lại ảnh `oms_0036.jpg` ở cờ mức thấp `ghe_tre_khong_tre` mới thấy bên trong ghế trẻ em S3 có hẳn một em bé nhưng thiếu box `person` (`I-040`). Điều này cho thấy mấy cờ mức thấp không nên bỏ qua, mà phần regex danh tính cũng còn có thể lọt tên 1 âm tiết hoặc viết dính liền nên sau khi làm sạch các clip rút đồng ý (`P021`) nhóm vẫn cần đếm lại ma trận phủ và kiểm tay thêm mẫu ngoài cờ.

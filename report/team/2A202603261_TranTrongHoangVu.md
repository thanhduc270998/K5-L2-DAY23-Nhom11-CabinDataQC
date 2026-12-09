# Báo cáo cá nhân · Day 23

- MSSV: 2A202603261
- Họ và tên: Trần Trọng Hoàng Vũ
- Tên nhóm: Nhóm 11

## Phần việc và bằng chứng

- Code `src/kiem_cabin.py`:
  - `TODO-3` (`todo3_dms_su_kien_vs_frame`): đối chiếu hai chiều giữa `events.csv` và nhãn từng frame (`su_kien_vs_frame`, `frame_thieu_su_kien` dùng `runs()` với ngưỡng `SO_FRAME_TOI_THIEU`), bắt nhãn ngoài `GIA_TRI` (`gia_tri_khong_hop_le`) gộp bằng `gop_frame()`, và phát hiện hai sự kiện cùng loại giao nhau (`chong_lan`). Tránh cờ đúp lên sự kiện `end < start` hoặc quá ngắn đã được `dms_bang_su_kien` bắt.
  - Điểm cộng `tuychon_dms_mar_kich_ban`: phát hiện `mar_vs_nhan` (MAR ≥ `max(0.60, 3.0 * median_closed)` liên tiếp ≥ 10 frame mà `mouth != "yawn"`) và đối chiếu số sự kiện theo `kich_ban.csv` (`lech_kich_ban`, cờ cấp clip với `vi_tri=""`).
- Kiểm chứng trên `luyen/CAB-L01`: bắt đúng các lỗi `ngap_lech` (`cab_9001` 56-113 và 156-213) và `nham_khong_su_kien` (`cab_9002` 80-123), đạt `100.0%` precision bắt buộc (`21/26` recall trước khi ghép TV3/TV4).
- Kết quả quét trên `lo/CAB-B01`: `cab_1001` (`226-288` `frame_thieu_su_kien`, `286-348` `su_kien_vs_frame`), `cab_1003` (`230-277` `frame_thieu_su_kien`, `lech_kich_ban`), `cab_1004` (`70-109` `su_kien_vs_frame`, `300-304` `gia_tri_khong_hop_le`), `cab_1005` (`lech_kich_ban`), `cab_1007` (`150-194` `chong_lan`, `156-194` `su_kien_vs_frame`, `lech_kich_ban`), và `cab_1008` (`126-173` `mar_vs_nhan`).

## Điều rút ra

Khi chạy `frame_thieu_su_kien` và `su_kien_vs_frame`, nếu không loại trừ các sự kiện lỗi cấu trúc (`end < start` như `cab_9003` 100-239 hay sự kiện quá ngắn 6 frame như `cab_9004` 48-53), cùng một đoạn lỗi sẽ bị gắn 2 cờ chồng nhau. Ngoài ra, ngưỡng `mar_vs_nhan` cần hiệu chỉnh theo mức `closed` của từng clip (kết hợp ngưỡng sàn `0.60`) để bắt được ca ngáp ghi nhầm `talk` (`cab_1008` 126-173) mà không cờ nhầm các đoạn nói chuyện bình thường.

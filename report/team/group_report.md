# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Trần Anh Tùng (TV5) & Nhóm 11 (K5-L2)   Ngày: 09/12/2026   Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

## 1. Máy quét gì

| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---|---:|---:|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest · 110 người · 56 phiếu · 354 dòng chia tập · 15 ô ma trận | 29 | 26 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2 880 frame · 11 sự kiện · 143 695 điểm Bài 3 | 23 | 19 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 nhãn (97 person, 10 child_seat, 7 item, 150 mặt nạ dây) · 1 632 điểm pose | 21 | 13 |
| Tổng cộng | Toàn bộ lô `lo/CAB-B01` | 73 | 58 |

- Kết quả lưu tại `ket-qua/report_CAB-B01.csv` (73 cờ, chạy lại từ `src/kiem_cabin.py` khớp hoàn toàn).
- Script chạy bản cơ bản (đã sửa regex GPS để không bắt nhầm `"GPS tắt"`, bỏ checker thiếu phiếu cũ trong `main()`), đủ TODO-1 đến TODO-7 và cả 4 nhóm quy tắc nâng cao. Mã quy tắc ghi theo `docs/ma-quy-tac.md`.
- Chạy chấm thử trên lô luyện `luyen/CAB-L01`: phần bắt buộc đạt recall 100,0% (26/26), precision 92,9% (40/40 điểm); phần điểm cộng bắt đủ 5/5 lỗi, không bỏ lọt lỗi nào.

## 2. Người xem gì

- Đã mở ảnh/video và đối chiếu bảng: **42 cờ** (chi tiết ở `ket-qua/issue_list.csv`, mã `I-001` đến `I-042`).
  - Cách chọn: mở hết 100% cờ OMS mức `cao` (13/13) cộng thêm toàn bộ 8 cờ OMS mức `tb`/`thap` còn lại, chọn thêm 11 cờ DMS (đủ các nhóm sự kiện, frame, EAR, Bài 3, MAR) và 10 cờ Hồ sơ đại diện đủ 10 lỗi trên lô. Ảnh cắt/chụp để trong `ket-qua/issue/`.
- Trong 42 cờ đã xem: **38 lỗi thật**, **4 hợp lệ** (`I-037`, `I-039`, `I-041`, `I-042` đều là ghế trẻ em trống thật) -> precision ước lượng = **90,5%** (38/42).
  - Nếu tính riêng 36 cờ mức `cao` và `tb` đã xem thì cả 36/36 đều là lỗi thật (có 3 cặp cờ cùng chỉ về một lỗi gốc là `I-025`/`I-038`, `I-033`/`I-035`, `I-034`/`I-036`).
  - Có 3 ca mở ảnh xong mới biết phải sửa khác với gợi ý ban đầu của cờ:
    - `I-017` (`cab_1003` frame 154–171, `ear_vs_nhan`): mở frame 160 thấy mắt trái mở bình thường, nhưng tròng kính bị lóa trắng làm tụt điểm `mattrai` (14–21) -> giữ `eye=open`, sửa lại điểm Bài 3.
    - `I-033` (`oms_0033` ann 219, `thieu_mat_na`): mở ảnh thấy vật đen che kín ngực, không nhìn thấy dây -> không vẽ mặt nạ mà sửa `belt=unknown`.
    - `I-034` (`oms_0038` ann 246, `thieu_mat_na`): người ngồi ở S3 (hông và dây đều ở S3), chỉ bị gán nhầm `seat=S4` -> sửa `seat=S3`, không vẽ thêm dây S4.
  - Với 6 cờ mức `thap` (`ghe_tre_khong_tre`), mở ảnh giúp loại 4 ghế trống hợp lệ, đồng thời phát hiện ra 1 lỗi sót trẻ rất rõ ở `oms_0036` (`I-040`: có trẻ ngồi trong ghế trẻ em S3 nhưng không có box `person`).
- Mẫu kiểm tay ngoài cờ (TV3 chọn 8 mục không bị cờ lúc mới chạy một phần script: 5 ảnh OMS `1, 5, 13, 21, 30` và 3 clip DMS `cab_1002, cab_1005, cab_1008`):
  - Lúc chưa ghép đủ `TODO-3`, `TODO-6` và `MAR`, kiểm tay thấy lọt 2/8 mẫu (`oms_0021` dây đè cổ tay 10; `cab_1008` frame 126–173 MAR ~1,0 nhưng gán `mouth=talk`) và ngoài mẫu thấy thêm `cab_1003` 230–277 thiếu sự kiện `eyes_closed`.
  - Sau khi ghép đủ toàn bộ script, cả 3 ca này đều đã được máy bắt (`I-028`, `I-021`, `I-014`). Trên 8 mẫu này hiện chưa thấy lỗi lọt thêm (0/8), nhưng số mẫu nhỏ nên chỉ mang tính tham khảo, đợt kiểm lại vẫn cần mở thêm mẫu ngoài cờ.

## 3. Rủi ro đã biết (nói thật phần còn lọt)

- Loại lỗi script không thấy được:
  - Box vẽ lỏng hoặc bó quá sát, hoặc thiếu hẳn box `person`/`item` ở ghế thường (không có `child_seat` để đối chiếu).
  - Bài 4: điểm đặt lệch vị trí nhưng vẫn đúng chiều trái/phải, hoặc chỉ đảo tay/chân (khuỷu, cổ tay, gối) trong khi vai 6/7 và hông 12/13 đúng. Nhóm cố tình không kiểm cổ tay vì người khoanh tay là hợp lệ (đối chứng ảnh 24, `ket-qua/issue/oms_0024_ann166.png`), nên lỗi kiểu này phải mở ảnh mới thấy.
  - Bài 3 / EAR: khi chỉ một mắt bị EAR thấp (lóa kính như `I-017` hoặc nháy một mắt), script không tự phân biệt được nhãn sai hay điểm landmark sai, buộc người phải mở video.
  - Hồ sơ: tên thật chỉ có 1 âm tiết, họ hiếm ngoài 30 họ phổ biến hoặc viết dính liền (`tranthibinh.mp4`) sẽ lọt qua regex. Ngoài ra ma trận phủ hiện đếm tất cả dòng `real` trong manifest, chưa trừ các clip bị rút hoặc thiếu phiếu nên sau khi lọc có thể còn thiếu thêm clip ở vài ô.
- Quy tắc còn báo nhầm nhiều / phát sinh cờ kèm:
  - `ghe_tre_khong_tre` (mức `thap`) báo cả ghế trẻ em trống (4/6 cờ trên `CAB-B01`), nhưng vẫn nên giữ vì giúp phát hiện ca bỏ sót trẻ ở `oms_0036` (`I-040`). Sau này có thể lọc bớt bằng cách kiểm tra xem vùng đầu trong box ghế có người hay không.
  - `thieu_mat_na` dễ báo thêm cờ khi người bị gán sai ghế (`I-034`) hoặc che ngực (`I-033`); cần đọc kèm `seat_theo_hong` (`I-036`) và `belt_khong_can_cu` (`I-035`) để sửa đúng chỗ.
  - `nhay_diem` bị kích cùng frame với `diem_ngoai_hop` (`cab_1007` frame 90) vì khi một điểm văng khỏi hộp mặt thì tâm skeleton cũng dịch quá 10% bề rộng mặt.
- Đối chứng và giới hạn 4 nhóm quy tắc nâng cao (+10 điểm cộng):

| Nhóm nâng cao | Lỗi tìm được trên CAB-B01 | Mẫu hợp lệ đối chứng (0 cờ nhầm) | Giới hạn |
|---|---|---|---|
| Danh tính nâng cao (`src/qc_hoso.py`) | `tran.thi.binh_dms03.mp4` (`I-002`), tọa độ không chữ GPS `cab_2078.mp4` (`I-003`), biển số `30A-512.34` ở `cab_2276.mp4` (`I-004`) | `cab_2019.mp4` (`"GPS tắt khi thu"`), `cab_2033.mp4` (`"phiếu gửi sau"`), `cab_2275.mp4` (`"đã đồng ý miệng"`) | Lọt tên 1 âm tiết, họ hiếm, tên viết liền không dấu cách, hoặc tọa độ chỉ có 1–2 chữ số thập phân |
| MAR & Kịch bản (`src/kiem_cabin.py`) | `cab_1008` 126–173 MAR cao 48 frame nhưng ghi `talk` (`I-021`); `lech_kich_ban` ở `cab_1003`, `cab_1005`, `cab_1007` | `cab_1005` (210 frame `mouth=talk` nói chuyện thật), `cab_1007` (360 frame đeo khẩu trang `mouth=occluded`) | Ngưỡng sàn MAR 0,60 có thể lọt các lần ngáp mở miệng nhỏ; `lech_kich_ban` chỉ báo cấp clip, không chỉ rõ frame lệch |
| OMS nâng cao (`src/qc_oms_mask.py`, `src/qc_oms_pose.py`) | `oms_0015` lệch ghế trẻ em (`I-025`), `oms_0033` che ngực vẫn ghi `fastened` (`I-035`), `oms_0038` `seat_theo_hong` (`I-036`), `oms_0036` sót nhãn trẻ (`I-040`) | `oms_0034` ann 223 (che chân nhưng thấy rõ vai và dây), `oms_0014`/`0025`/`0039` (trẻ trong ghế trẻ em đúng ghế), 4 ghế trống `oms_0010`/`18`/`37`/`39` | `ghe_tre_khong_tre` phải mở ảnh để loại ghế trống; `belt_khong_can_cu` chỉ kiểm có mặt nạ dây cùng ghế chứ chưa kiểm mặt nạ có nằm đúng lên thân người không |
| Vị trí Bài 3 (`src/qc_dms_bai3.py`) | `cab_1007` frame 90 (`diem_ngoai_hop`), `cab_1001` frame 180 (`nhay_diem` môi ngoài, `I-020`) | `cab_1006` (72 frame `head=up` ngẩng đầu nhìn trần camera táp-lô — bỏ qua `thu_tu_doc`, không báo nhầm) | Một điểm văng ra ngoài hộp mặt kéo theo cờ `nhay_diem` ở cùng frame; nếu nhãn `head=up` bị gán sai thì `thu_tu_doc` sẽ bị bỏ qua |

## 4. Quyết định lô: Release / Hold / Rework

- **Quyết định**: **Rework** (không Release; trả về sửa hồ sơ, chia tập và nhãn trước khi kiểm lại).
- **Lý do (dẫn mã issue)**:
  - Vướng trực tiếp phần đồng ý và danh tính: còn 5 clip của P021 đã rút đồng ý (`I-007`), 2 clip thật chưa có phiếu (`I-005` — `cab_2033`, `cab_2275`), 1 clip gắn nhầm phiếu người khác (`I-006` — `cab_2094`), 9 clip thuộc phiếu thiếu tick `rut_lai` (`C026`) hoặc nhân viên tick hộ (`C045`, ghi ở `I-007`), cùng 5 chỗ lộ tên thật, tọa độ, biển số (`I-001`–`I-004` và `cab_2252`).
  - Chia tập và độ phủ chưa đạt: 3 ảnh synthetic lọt sang tập `test` (`I-008`), người P002 nằm ở cả `train` lẫn `test` (`I-009`), và thiếu dữ liệu thật ở 3 ô đeo khẩu trang (`I-010`, trong đó `khau_trang|nang_gat` đang là 0/10).
  - Nhãn DMS và OMS còn quá nhiều lỗi mức cao (58 cờ cao cả lô): sự kiện đảo đầu cuối, quá ngắn, đặt lệch, trùng nhau hoặc trống nhãn `gaze` (`I-011`–`I-016`, `I-021`), sai nhãn mắt và sai/thiếu điểm Bài 3 (`I-017`–`I-020`), sai ghế/tuổi/thuộc tính và bỏ sót hẳn trẻ trong ghế trẻ em (`I-022`–`I-025`, `I-034`, `I-040`), sai mặt nạ dây (`I-026`–`I-028`, `I-033`) và lỗi pose (`I-029`–`I-032`).
- **Việc phải xong trước khi gửi khách**:
  1. Xóa sạch 5 clip và nhãn của P021 (`I-007`), ghi log và báo team model; giữ riêng các clip chưa đủ phiếu hợp lệ (`I-005`, `C026`, `C045`) chờ bổ sung phiếu; sửa lại `consent_id` cho `cab_2094` (`I-006`); đổi tên ẩn danh và xóa tọa độ, biển số (`I-001`–`I-004`, `cab_2252`).
  2. Đẩy 3 ảnh `syn_0001..0003.png` về `train` (`I-008`), gom hết 6 clip của P002 về chung một tập (`I-009`), thu bổ sung clip thật cho 3 ô `khau_trang` (`I-010`) rồi đếm lại cả 15 ô ma trận sau khi đã loại các clip vi phạm phiếu.
  3. Sửa hết lỗi nhãn DMS và OMS: chỉnh sự kiện/frame/MAR (`I-011`–`I-016`, `I-021`), sửa `eye` và điểm Bài 3 (`I-017`–`I-020` cùng các cờ Bài 3 còn lại), sửa `seat`/`age`/`belt` và gán thêm nhãn trẻ ở `oms_0036` (`I-022`–`I-025`, `I-033`–`I-036`, `I-040`), vẽ/cắt lại mặt nạ dây (`I-026`–`I-028`) và sửa/bổ sung pose (`I-029`–`I-032`).
  4. Chạy lại `python src/kiem_cabin.py lo/CAB-B01` cho đến khi hết sạch cờ mức `cao`, các cờ `ghe_tre_khong_tre` còn lại đều là ghế trống thật, và mở ngẫu nhiên thêm tối thiểu 10% ảnh/clip ngoài cờ trước khi chốt `Release`.

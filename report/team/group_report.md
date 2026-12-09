# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Trần Anh Tùng (TV5) · Nhóm 11   Ngày: ……   Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

<!-- BẢN NHÁP (TV5). Số mục quét đã đếm từ lô CAB-B01. Số cờ chỉ điền SAU KHI TV2 chốt
     ket-qua/report_CAB-B01.csv, bằng lệnh:
     python -c "import csv,collections as c;r=list(csv.DictReader(open('ket-qua/report_CAB-B01.csv')));print(c.Counter(x['phan'] for x in r));print(c.Counter(x['phan'] for x in r if x['muc']=='cao'))"
-->

## 1. Máy quét gì
| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---|---|---|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest · 110 người · 56 phiếu · 354 dòng chia tập | … | … |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2 880 frame · 11 sự kiện · 143 695 điểm Bài 3 | … | … |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 nhãn (97 person, 10 child_seat, 7 item, 150 mặt nạ dây) · 1 632 điểm pose | … | … |

Quy tắc đã chạy: bản cơ bản (danh tính, thiếu phiếu, bảng sự kiện, Bài 1) + TODO-1…7 + 4 nhóm tuỳ chọn.
Mã quy tắc theo `docs/ma-quy-tac.md`.

## 2. Người xem gì
- Đã mở ảnh/video: … cờ (cách chọn: **tất cả cờ OMS mức cao** + mẫu các phần còn lại — mỗi người mở cờ thuộc phần mình code; tổng ít nhất 20 cờ, xem `ket-qua/issue_list.csv`).
- Trong số đã mở: … lỗi thật, … hợp lệ  ->  precision ước lượng = … %.
  - Phần Bài 4 + OMS theo pose (TV5): 6/6 cờ là lỗi thật; thêm 2 ca bẫy hợp lệ đối chứng không bị cờ (ảnh 24 khoanh tay, ảnh 29 đã ghi UNCERTAIN_SCOPE).
- Mẫu kiểm tay ngoài cờ (ảnh/clip KHÔNG bị cờ): … mục, thấy … lỗi -> ước lượng lỗi lọt ≈ … (số liệu từ TV3).

## 3. Rủi ro đã biết (nói thật phần còn lọt)
- Loại lỗi script không thấy được:
  - Bài 4: điểm đặt lệch vị trí nhưng vẫn đúng bên trái/phải (ví dụ khuỷu đặt sai chỗ) — script chỉ kiểm thứ tự trái/phải ở vai và hông, không kiểm vị trí từng điểm.
  - Bài 4: đảo L/R chỉ ở tay/chân (khuỷu, cổ tay, gối) mà vai/hông đúng — cố ý không kiểm vì khoanh tay là hợp lệ, nên loại này phải mở ảnh.
  - …
- Quy tắc còn báo nhầm nhiều / giới hạn:
  - `seat_theo_hong` không cờ khi ghế đã có người khác cùng seat (để `trung_ghe` báo) hoặc khi hông nằm trong box ghế trẻ em (để `ghe_tre_lech` báo) — tránh hai cờ cho một lỗi.
  - `belt_khong_can_cu` coi "có mặt nạ dây của ghế" là đủ căn cứ, không kiểm mặt nạ có nằm trên người hay không.
  - …

## 4. Quyết định lô: Release / Hold / Rework
- Quyết định: …… (chờ cả nhóm chốt)
- Lý do (dẫn mã issue): ……
- Việc phải xong trước khi gửi khách: ……

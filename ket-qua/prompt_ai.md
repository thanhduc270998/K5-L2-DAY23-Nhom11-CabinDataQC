# Nhờ trợ lý AI viết quy tắc kiểm phiếu đồng ý (`TODO-1`, Ô 2)

Người làm: Trương Thành Đức (2A202603034 · TV1 · Nhóm 11 · K5-L2)  
Hàm áp dụng: `todo1_hoso_phieu` trong `src/qc_hoso.py`, gọi từ `src/kiem_cabin.py`.

Lưu ý: chỉ đưa tên tệp, tên cột và vài dòng ví dụ đã đổi tên giả danh vào AI; không gửi ảnh mặt, video hay thông tin cá nhân thật.

## 1. Prompt đủ 4 phần đã gửi AI

1. **Dữ liệu vào**:
   - `hoso/manifest.csv` gồm các cột `file, person_id, scenario, camera, light, source, consent_id, ghi_chu`. Cột `source` có giá trị `real` (người thật) hoặc `synth` (ảnh mô phỏng). Ví dụ giả danh:
     ```csv
     file,person_id,scenario,camera,light,source,consent_id,ghi_chu
     clip_001.mp4,P901,DMS-01,guong,ngay,real,C901,
     syn_001.png,SYN-901,OMS-05,tran,nang_xien,synth,,
     ```
   - `hoso/phieu_dong_y.csv` gồm các cột `consent_id, person_id, phien_ban, muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi, nguoi_tick, trang_thai, ngay_rut`. Ví dụ giả danh:
     ```csv
     consent_id,person_id,phien_ban,muc_dich,du_lieu,thoi_han,rut_lai,lien_he,don_vi,nguoi_tick,trang_thai,ngay_rut
     C901,P901,v2,1,1,1,1,1,1,nguoi_tham_gia,hieu_luc,
     ```
   - Hàm `nap_lo()` đã đọc sẵn `L["manifest"]` (list dict) và `L["phieu"]` (dict `consent_id -> row`).

2. **Quy tắc** (lấy từ guideline Day 23 · Ô 2 và `docs/ma-quy-tac.md`):
   - Chỉ kiểm các dòng `source == "real"`. Dữ liệu `synth` không có người thật nên `consent_id` trống là hợp lệ, bỏ qua.
   - Với từng dòng `real`, kiểm theo thứ tự để mỗi file lỗi báo 1 cờ đúng nguyên nhân gốc:
     - `consent_id` trống -> `thieu_phieu`.
     - `consent_id` không có trong `L["phieu"]` -> `phieu_khong_ton_tai`.
     - `person_id` trong phiếu khác `person_id` trong manifest -> `phieu_sai_nguoi`.
     - Nếu `trang_thai == "da_rut"` (hoặc khác `"hieu_luc"`), hoặc `nguoi_tick != "nguoi_tham_gia"`, hoặc có ít nhất 1 trong 6 ô (`muc_dich`, `du_lieu`, `thoi_han`, `rut_lai`, `lien_he`, `don_vi`) khác `"1"` -> gom hết lý do vào 1 cờ `phieu_khong_hop_le`.

3. **Kết quả ra**:
   - Gọi `flag("hoso", r["file"], "consent_id", quy_tac, "cao", "Ô 2", chi_tiet)` để ghi vào `ket-qua/report_CAB-B01.csv`.

4. **Ràng buộc**:
   - Chỉ dùng thư viện chuẩn Python, viết trong `src/qc_hoso.py` nhận tham số `(L, flag)` để không bị vòng lặp import với `src/kiem_cabin.py`.
   - Không đọc ảnh/video, không sửa tệp dữ liệu gốc. Sau khi gắn xong thì bỏ `hoso_thieu_phieu_co_ban` trong `main()`.

## 2. Kết quả thử trước khi tin (5 ca sai & 5 ca đúng)

Bộ thử này được viết thẳng thành test `test_prompt_ai_5_sai_5_dung` trong `tests/test_qc_hoso.py` để chạy kiểm lại bất cứ lúc nào:
```sh
python -m unittest tests.test_qc_hoso.HosoQCTest.test_prompt_ai_5_sai_5_dung -v
```

### 5 ca SAI cố ý (yêu cầu ra đủ 5 cờ)

| STT | Tệp | `person_id` | `source` | Tình huống thử | Kỳ vọng | Thực tế |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `clip_sai_01.mp4` | `P901` | `real` | `consent_id` trống, ghi chú `"đã đồng ý miệng"` | `thieu_phieu` | 1 cờ (`thieu_phieu`) |
| 2 | `clip_sai_02.mp4` | `P902` | `real` | `consent_id="C999"` không có trong bảng phiếu | `phieu_khong_ton_tai` | 1 cờ (`phieu_khong_ton_tai`) |
| 3 | `clip_sai_03.mp4` | `P903` | `real` | `consent_id="C901"` thuộc `P901` (sai người) | `phieu_sai_nguoi` | 1 cờ (`phieu_sai_nguoi`) |
| 4 | `clip_sai_04.mp4` | `P904` | `real` | `C904` có `trang_thai="da_rut"` | `phieu_khong_hop_le` | 1 cờ (`phieu_khong_hop_le`) |
| 5 | `clip_sai_05.mp4` | `P905` | `real` | `C905` có `nguoi_tick="nhan_vien"` và `lien_he="0"` | `phieu_khong_hop_le` | 1 cờ (`phieu_khong_hop_le`) |

Kết quả bộ sai: **5/5 cờ**, đúng hết mã quy tắc và cột `vi_tri="consent_id"`.

### 5 ca ĐÚNG (yêu cầu ra 0 cờ)

| STT | Tệp | `person_id` | `source` | Tình huống thử | Kỳ vọng | Thực tế |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `clip_dung_01.mp4` | `P901` | `real` | `C901` đủ 6 ô tick `1`, `nguoi_tham_gia`, `hieu_luc` | 0 cờ | 0 cờ |
| 2 | `clip_dung_02.mp4` | `P901` | `real` | Clip thứ hai của `P901` dùng chung phiếu `C901` hợp lệ | 0 cờ | 0 cờ |
| 3 | `clip_dung_03.mp4` | `P906` | `real` | Phiếu `C906` hợp lệ, `ghi_chu="GPS tắt khi thu"` | 0 cờ | 0 cờ |
| 4 | `syn_dung_04.png` | `SYN-901` | `synth` | Dữ liệu mô phỏng, `consent_id` trống | 0 cờ | 0 cờ |
| 5 | `syn_dung_05.png` | `SYN-902` | `synth` | Dữ liệu mô phỏng, `consent_id` trống | 0 cờ | 0 cờ |

Kết quả bộ đúng: **0/5 cờ** (không bị báo nhầm ca nào).

## 3. Chỗ phải sửa lại từ code AI viết

1. **AI đoán sai chữ `"synthetic"`**: ban đầu code viết `if r["source"] == "synthetic": continue`, nhưng mở `manifest.csv` thật ra xem thì cột này ghi là `"synth"`. Mình sửa thành `if r.get("source", "").strip() != "real": continue` cho chắc.
2. **Code AI bắn 2 cờ cùng lúc trên 1 dòng**: với ca số 5 (phiếu vừa bị nhân viên tick sẵn vừa thiếu ô `lien_he`), code cũ dùng mấy lệnh `if` rời nhau nên bắn 2 cờ `phieu_khong_hop_le` cho cùng 1 file. Mình gom các lý do vào một list `ly_do` rồi chỉ gọi `flag()` một lần, và thêm `continue` sau mấy lỗi ưu tiên trước (`thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`).
3. **Quên bỏ checker cũ trong `kiem_cabin.py`**: AI chỉ viết hàm mới mà không xóa `hoso_thieu_phieu_co_ban` ở `main()`, làm 21 dòng `synth` của lô luyện (và 54 dòng của lô chấm) vẫn bị báo thiếu phiếu. Sau khi bỏ lời gọi cũ và chạy lại trên `CAB-L01`, phần Hồ sơ bắt đủ 11/11 lỗi và 0 cờ nhầm.

## 4. Ghi chú thêm cho quy tắc nâng cao Danh tính (`tuychon_danh_tinh_nang_cao`)

- Trên `lo/CAB-B01`: bắt đúng 5/5 ca lộ thông tin gồm `Nguyen_Van_An_ngap.mp4`, `cab_2252.mp4` (cơ bản) và `tran.thi.binh_dms03.mp4`, `cab_2078.mp4` (tọa độ không có chữ GPS), `cab_2276.mp4` (biển số `30A-512.34`).
- Mẫu hợp lệ đối chứng (0 cờ nhầm): `cab_2019.mp4` (`"GPS tắt khi thu"`), `cab_2033.mp4` (`"phiếu gửi sau"`), `cab_2275.mp4` (`"đã đồng ý miệng"`), `cab_1001.mp4`, `syn_0001.png`.
- Giới hạn: regex chỉ dựa vào 30 họ Việt Nam phổ biến và ký tự phân tách (`.`, `_`, `-`, khoảng trắng), nên vẫn có thể lọt tên 1 âm tiết, họ hiếm hoặc tên viết dính liền không dấu cách, cũng như tọa độ chỉ ghi 1–2 số thập phân.

# Báo cáo cá nhân · Day 23

- **MSSV:** 2A202603293
- **Họ và tên:** Nguyễn Thái Đức
- **Tên nhóm:** Nhóm 11
- **Vai trò:** TV4 · OMS Bài 2, ghế trẻ em và issue list

## Phần việc và bằng chứng

- Hoàn thành TODO-6 trong `src/qc_oms_mask.py`: kiểm tra người được gán `belt=fastened` nhưng thiếu mask dây chéo cùng ghế (`thieu_mat_na`), cổ tay Visible nằm trong mask (`mat_na_phu_tay`), và hai mask dây chồng trên 30% diện tích mask nhỏ hơn (`mat_na_trung`).
- Làm hai quy tắc OMS nâng cao cho `child_seat`: người nằm trong box ghế trẻ em nhưng khác thuộc tính `seat` (`ghe_tre_lech`), và ghế trẻ em không có người `age=child` cùng ghế (`ghe_tre_khong_tre`). Các cờ ghế trống được để mức thấp để người kiểm mở ảnh.
- Mở ảnh OMS của các cờ, rà annotation và bổ sung bằng chứng/quyết định vào `ket-qua/issue_list.csv`. Ví dụ: I-104 là dây chéo nhìn thấy nhưng thiếu mask; I-105 là hai mask lap chồng nhau; I-106 là mask dây phủ cổ tay point 10; I-109 là person trong box child seat nhưng seat không khớp. Các cờ ghế trống hợp lệ được ghi tại I-110 và I-112–I-115.
- Gom issue list thành 29 dòng, gồm OMS, DMS và hồ sơ; ghi mã ảnh/annotation hoặc bảng/khóa dòng, quyết định và việc cần làm. Các trường bắt buộc và mã issue duy nhất đã được rà lại.

## Điều rút ra

Cờ I-106 cần mở ảnh: quy tắc chỉ nhìn tọa độ vẫn có thể nhầm giữa dây an toàn và bàn tay. Ở ảnh OMS 21, point 10 nhìn thấy nằm trong vùng polygon dây chéo, nên đây là lỗi thật của mask; cần chỉnh polygon để chỉ phủ pixel dây. Ngược lại, cờ `ghe_tre_khong_tre` không tự động có nghĩa phải thêm nhãn trẻ: ảnh OMS 10 cho thấy ghế trẻ em S3 đang trống và được xác nhận hợp lệ ở I-110.

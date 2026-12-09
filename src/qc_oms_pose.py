"""qc_oms_pose.py — TV5 (nhánh feat/oms-pose): TODO-7 (Bài 4 pose) + 1/2 OMS nâng cao theo pose.

Quy ước tích hợp cho mọi mô-đun src/qc_*.py của nhóm:
  - mỗi hàm nhận (L, flag): L là dict do kiem_cabin.nap_lo() trả về, flag là hàm flag() của kiem_cabin;
  - KHÔNG import kiem_cabin (chạy `python src/kiem_cabin.py` thì kiem_cabin là __main__,
    import lại sẽ tạo danh sách FLAGS thứ hai và cờ bị mất);
  - kiem_cabin.py giữ nguyên tên hàm TODO và chỉ gọi sang mô-đun.

Dữ liệu dùng:
  L["anh"][image_id]      -> list annotation COCO (box person / child_seat / item / seatbelt)
  L["ten_lop"][cat_id]    -> tên lớp
  L["pose"][ann_id][p]    -> dòng pose_points.csv của điểm p (1–17): x, y, occluded, outside, scope
  L["vung_ghe"][seat]     -> [x1, y1, x2, y2] trên ảnh camera trần (S1 bên phải ảnh)
"""
from cabin_chuan import MOC_DAU, NGUONG_POSE_VISIBLE


# ---------- tiện ích ----------
def cac_person(L):
    """Sinh (image_id, annotation) cho mọi box person."""
    for img, anns in L["anh"].items():
        for a in anns:
            if L["ten_lop"][a["category_id"]] == "person":
                yield img, a


def visible(p):
    """Điểm Visible: có toạ độ, không Occluded, không Outside."""
    return p["x"] != "" and p["occluded"] == "0" and p["outside"] == "0"


# ---------- TODO-7 ----------
def bai4_pose(L, flag):
    """TODO-7 (Bài 4, pose 17 điểm, L = trái ảnh = số lẻ).
    a) person không có skeleton nào                          -> thieu_pose
    b) điểm vừa occluded=1 vừa outside=1                     -> pose_occ_out
    c) < 6 điểm Visible, còn mốc đầu 1–5, scope != UNCERTAIN_SCOPE -> pose_thieu_scope
    d) L/R theo ảnh: x(7) < x(6) và x(13) < x(12); KHÔNG kiểm cổ tay -> pose_dao_lr
    """
    for img, a in cac_person(L):
        pid = a["id"]
        diem = L["pose"].get(pid)

        # a) person không có dòng pose nào -> không làm tiếp các kiểm khác
        if not diem:
            flag("oms", img, f"ann={pid}", "thieu_pose", "cao", "Bài 4",
                 f"person {a.get('attributes', {}).get('seat', '?')} không có skeleton pose")
            continue

        # b) điểm vừa Occluded vừa Outside: hai trạng thái loại trừ nhau, phải chọn một
        sai = sorted(p for p, r in diem.items() if r["occluded"] == "1" and r["outside"] == "1")
        if sai:
            flag("oms", img, f"ann={pid}", "pose_occ_out", "cao", "Bài 4",
                 f"điểm {sai} vừa occluded=1 vừa outside=1")

        # c) quá ít điểm Visible mà vẫn còn mốc đầu -> phải ghi UNCERTAIN_SCOPE cho người phụ trách chốt.
        #    scope ghi trên từng dòng điểm; một dòng có UNCERTAIN_SCOPE là đủ.
        so_vis = sum(visible(r) for r in diem.values())
        con_dau = any(p in diem and diem[p]["x"] != "" and diem[p]["outside"] == "0" for p in MOC_DAU)
        co_scope = any(r["scope"] == "UNCERTAIN_SCOPE" for r in diem.values())
        if so_vis < NGUONG_POSE_VISIBLE and con_dau and not co_scope:
            flag("oms", img, f"ann={pid}", "pose_thieu_scope", "cao", "Bài 4",
                 f"chỉ {so_vis}/17 điểm Visible, còn mốc đầu, scope chưa ghi UNCERTAIN_SCOPE")

        # d) L/R theo ảnh: L (số lẻ) nằm bên trái ảnh -> x(L) < x(R). Chỉ vai 6/7 và hông 12/13,
        #    chỉ khi cả hai điểm có toạ độ. KHÔNG kiểm cổ tay 10/11: khoanh tay là hợp lệ.
        def x(p):
            r = diem.get(p)
            return float(r["x"]) if r and r["x"] != "" and r["outside"] == "0" else None
        dao = [f"{ten} x({l})={x(l):.0f} >= x({r})={x(r):.0f}"
               for ten, r, l in (("vai", 6, 7), ("hông", 12, 13))
               if x(l) is not None and x(r) is not None and x(l) >= x(r)]
        if dao:
            flag("oms", img, f"ann={pid}", "pose_dao_lr", "cao", "Bài 4",
                 "đảo L/R theo ảnh: " + "; ".join(dao))


# ---------- 1/2 OMS nâng cao (phần dùng pose) ----------
def oms_nang_cao_pose(L, flag):
    """(+) seat_theo_hong: trung điểm hông 12–13 nằm trong vùng ghế khác attributes.seat;
    (+) belt_khong_can_cu: belt=fastened mà cả hai vai 6, 7 không Visible và không thấy dây.
    Phần ghe_tre_lech / ghe_tre_khong_tre do TV4 làm trong qc_oms_mask.py.
    """
    pass  # Bước 5

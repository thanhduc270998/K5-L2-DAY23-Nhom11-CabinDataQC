"""Quy tắc TV4 cho mask dây an toàn và box child_seat (Day 23)."""

import numpy as np
from PIL import Image, ImageDraw


def _rasterize(segmentation, width, height):
    """Rasterize mọi polygon trong segmentation COCO thành một mask nhị phân."""
    if not segmentation:
        return None
    mask = Image.new("1", (width, height), 0)
    draw = ImageDraw.Draw(mask)
    drew = False
    for poly in segmentation:
        if len(poly) < 6 or len(poly) % 2:
            continue
        draw.polygon(list(zip(poly[0::2], poly[1::2])), fill=1)
        drew = True
    if not drew:
        return None
    return np.asarray(mask, dtype=bool)


def todo6_bai2_mat_na(L, flag):
    """Kiểm tra dây chéo thiếu, dây phủ cổ tay và hai mask dây chồng nhau."""
    ten = L["ten_lop"]
    imgs = {int(x["id"]): x for x in L["coco"]["images"]}

    for img, anns in L["anh"].items():
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        belts = [a for a in anns if ten[a["category_id"]] == "seatbelt"]
        diagonal = [a for a in belts if a.get("attributes", {}).get("part") == "diagonal"]

        for p in persons:
            at = p.get("attributes", {})
            if at.get("belt") == "fastened" and not any(
                b.get("attributes", {}).get("seat") == at.get("seat") for b in diagonal
            ):
                flag("oms", img, f"ann={p['id']}", "thieu_mat_na", "cao", "Bài 2",
                     f"person ann={p['id']} belt=fastened, ghế {at.get('seat')} không có dây chéo")

            points = L["pose"].get(int(p["id"]), {})
            same_seat = [b for b in diagonal
                         if b.get("attributes", {}).get("seat") == at.get("seat")]
            for wrist in (10, 11):
                q = points.get(wrist)
                if not q or q.get("x", "") == "" or q.get("y", "") == "":
                    continue
                if q.get("occluded") != "0" or q.get("outside") != "0":
                    continue
                x, y = float(q["x"]), float(q["y"])
                for b in same_seat:
                    segs = b.get("segmentation") or []
                    if not segs:
                        continue
                    im = imgs[int(img)]
                    mask = _rasterize(segs, int(im["width"]), int(im["height"]))
                    xi, yi = int(round(x)), int(round(y))
                    if (mask is not None and 0 <= xi < mask.shape[1] and
                            0 <= yi < mask.shape[0] and mask[yi, xi]):
                        flag("oms", img, f"ann={b['id']};{p['id']}", "mat_na_phu_tay", "cao",
                             "Bài 2", f"cổ tay point={wrist} của person ann={p['id']} nằm trên dây ann={b['id']}")
                        break

        im = imgs[int(img)]
        rasters = []
        for b in belts:
            segs = b.get("segmentation") or []
            if not segs:
                continue
            mask = _rasterize(segs, int(im["width"]), int(im["height"]))
            if mask is not None and mask.any():
                rasters.append((b, mask))
        for i, (a1, m1) in enumerate(rasters):
            for a2, m2 in rasters[i + 1:]:
                n1, n2 = int(m1.sum()), int(m2.sum())
                intersection = int(np.logical_and(m1, m2).sum())
                if intersection / min(n1, n2) > 0.30:
                    flag("oms", img, f"ann={a1['id']};{a2['id']}", "mat_na_trung", "cao", "Bài 2",
                         f"giao {intersection} pixel, chiếm {intersection / min(n1, n2):.1%} mask nhỏ hơn")


def tuychon_oms_nang_cao(L, flag):
    """Kiểm tra person lệch child_seat và child_seat chưa có trẻ cùng ghế."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        child_seats = [a for a in anns if ten[a["category_id"]] == "child_seat"]
        for p in persons:
            x, y, w, h = map(float, p["bbox"])
            cx, cy = x + w / 2, y + h / 2
            for cs in child_seats:
                sx, sy, sw, sh = map(float, cs["bbox"])
                if (sx <= cx <= sx + sw and sy <= cy <= sy + sh and
                        p.get("attributes", {}).get("seat") != cs.get("attributes", {}).get("seat")):
                    flag("oms", img, f"ann={p['id']};{cs['id']}", "ghe_tre_lech", "cao", "Bài 1",
                         f"tâm person ann={p['id']} trong child_seat ann={cs['id']} nhưng seat khác")

        for cs in child_seats:
            seat = cs.get("attributes", {}).get("seat")
            has_child = any(p.get("attributes", {}).get("age") == "child" and
                            p.get("attributes", {}).get("seat") == seat for p in persons)
            if not has_child:
                flag("oms", img, f"ann={cs['id']}", "ghe_tre_khong_tre", "thap", "Bài 1",
                     f"child_seat ann={cs['id']} seat={seat} không có person age=child cùng ghế; cần mở ảnh")

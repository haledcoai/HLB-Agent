"""Ve so do kho 10 x 15 m cho bai den-chong-chay-no-80w (4 bo, 2 hang x 2 cot).
Chay: python anh/Bai_den-chong-chay-no-80w/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import luoi_bo_tri, luoi_san_pham, luu  # noqa: E402

if __name__ == "__main__":
    luu(luoi_bo_tri(15, 10, 2, 2, "Sơ đồ bố trí 4 bộ đèn chống cháy nổ 80W trong kho 10 x 15 m"),
        OUT, "so-do-4-bo-den-2-hang-kho-10x15m.jpg")

    G = os.path.join(OUT, "_goc")
    g = lambda *t: [os.path.join(G, x) for x in t]  # noqa: E731
    luu(luoi_san_pham(g("hlep1.jpg", "hlep1b.jpg")), OUT, "haledco-hlep1-80w-den-tron-anh-san-pham.jpg")
    luu(luoi_san_pham(g("hlep2.jpg", "hlep2d.jpg")), OUT, "haledco-hlep2-80-den-tron-anh-san-pham.jpg")
    luu(luoi_san_pham(g("pt1.jpg", "pt4.jpg")), OUT, "potech-ohbf8231-80-highbay-anh-san-pham.jpg")

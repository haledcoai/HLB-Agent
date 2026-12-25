"""Ve so do cho bai cach-chon-den-led-nha-xuong bang mau trong tools/mau_anh.py.
So lieu lay dung theo bai va Knowledge muc 6.
Chay: python anh/Bai_cach-chon-den-led-nha-xuong/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import luoi_bo_tri, luu  # noqa: E402

if __name__ == "__main__":
    luu(luoi_bo_tri(40, 30, 6, 5, "Sơ đồ bố trí 30 đèn LED nhà xưởng cho mặt bằng 1.200 m²"),
        OUT, "so-do-bo-tri-den-nha-xuong-1200m2.jpg")

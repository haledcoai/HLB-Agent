"""Ve so do bo tri 24 den 300W cho DM_den-led-nha-xuong-300w."""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import luoi_bo_tri, luu  # noqa: E402

if __name__ == "__main__":
    luu(luoi_bo_tri(60, 40, 6, 4, "Sơ đồ bố trí 24 đèn 300W cho xưởng 2.400 m²"),
        OUT, "den-led-nha-xuong-300w-bo-tri-luoi-nha-kho.jpg")

    g = os.path.join(OUT, "_goc")
    from mau_anh import luoi_san_pham  # noqa: E402
    luu(luoi_san_pham([os.path.join(g, "5189.jpg"), os.path.join(g, "5188.jpg")]),
        OUT, "den-led-highbay-300w-b11-300-choa-va-than.jpg")
    luu(luoi_san_pham([os.path.join(g, "5186.jpg"), os.path.join(g, "5187.jpg")]),
        OUT, "den-led-nha-xuong-300w-b11-300-mat-chip-cob.jpg")

"""Ghep anh that BUFO1-240 (website HLB) cho 3 cho anh cua DM_den-led-nha-xuong-240w."""
import os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import luoi_san_pham, luu
G = os.path.join(OUT, "_goc")
def g(n): return os.path.join(G, n)
CHIP = g("den-led-nha-xuong-BUFO1-240-su-dung-chip-led-smd.jpg")
KD = g("kieu-dang-cua-den-led-nha-xuong-BUFO1-240.jpg")
TN = g("tan-nhiet-cua-den-led-nha-xuong-BUFO1-240.jpg")
NG = g("den-led-nha-xuong-BUFO1-240.jpg")
G120 = g("goc120.jpg")
if __name__ == "__main__":
    luu(luoi_san_pham([CHIP, NG]), OUT, "den-led-nha-xuong-240w-bufo1-240-mat-choa.jpg")
    luu(luoi_san_pham([KD, TN]), OUT, "den-led-highbay-240w-bufo1-240-kieu-dang.jpg")
    luu(luoi_san_pham([TN, CHIP]), OUT, "den-led-nha-xuong-240w-bufo1-240-tan-nhiet.jpg")

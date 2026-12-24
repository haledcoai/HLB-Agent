"""Ve so do sut ap day 12V cho Bai_nguon-led-12v.md. Cong thuc bai: sut ap = 2 x I x 0,0175 x L / S.
I = 10A, S = 2,5 mm2: sut 0,14 V/m. Chay: python anh/Bai_nguon-led-12v/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import bieu_do_cot, luu  # noqa: E402

I, S = 10, 2.5
L = [0, 5, 10, 20]
V = [round(12 - 2 * I * 0.0175 * l / S, 1) for l in L]

if __name__ == "__main__":
    luu(bieu_do_cot(["Sát nguồn", "Cách 5 m", "Cách 10 m", "Cách 20 m"], V, "Điện áp tại tải (V)",
                    "Điện áp tại tải trên dây đồng 2,5 mm², dòng 10A, nguồn 12V", noi_bat=3, le=1),
        OUT, "so-do-sut-ap-day-12v-theo-chieu-dai.jpg")

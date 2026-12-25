"""Ve bieu do, so do cho bai den-cao-ap-chong-chay-no. So lieu theo bai."""
import os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import bieu_do_cot, luoi_bo_tri, luu

if __name__ == "__main__":
    luu(bieu_do_cot(["6 bộ metal halide 400W", "10 đèn LED 150W"], [702, 390], "kWh/tháng",
                    "Điện năng mỗi tháng: bộ cao áp và đèn LED chống nổ", noi_bat=1),
        OUT, "bieu-do-dien-nang-bo-cao-ap-va-den-led-chong-no.jpg")
    luu(luoi_bo_tri(30, 15, 5, 2, "Sơ đồ bố trí 10 đèn LED 150W trong kho 15 x 30 m"),
        OUT, "so-do-bo-tri-10-den-led-chong-no-kho-15x30m.jpg")

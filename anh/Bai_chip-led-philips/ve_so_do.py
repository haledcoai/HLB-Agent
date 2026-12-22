"""Ve so do lm/W cho bai chip-led-philips. Chay: python anh/Bai_chip-led-philips/ve_so_do.py"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import bieu_do_cot, luu  # noqa: E402

if __name__ == "__main__":
    luu(bieu_do_cot(["Chip LUXEON 3030 HE Plus", "Bộ đèn 150W", "Đèn sạch (hệ số 0,8)", "Bụi nhiều (hệ số 0,6)"],
                    [214, 130, 104, 78], "lm/W", "lm/W giảm từ chip xuống bộ đèn và sau khi bám bụi",
                    noi_bat=1),
        OUT, "so-do-lm-w-tu-chip-luxeon-den-bo-den-150w.jpg")

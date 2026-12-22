import os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import bieu_do_cot, luu
if __name__ == "__main__":
    luu(bieu_do_cot(["Chip", "Sau driver", "Sau quang học"], [160.4, 144.4, 129.9], "lm/W",
        "Hiệu suất giảm từ chip xuống bộ đèn (lm/W)", noi_bat=2, le=1),
        OUT, "so-do-chuoi-hieu-suat-chip-osram-160-lm-w-xuong-bo-den-130-lm-w.jpg")

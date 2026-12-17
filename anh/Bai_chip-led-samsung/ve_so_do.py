"""Ve so do 3 moc Samsung ngung dong LED chieu sang cho Bai_chip-led-samsung (so lieu theo bai).
Chay: python anh/Bai_chip-led-samsung/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import cac_buoc, luu  # noqa: E402

if __name__ == "__main__":
    luu(cac_buoc([("31/12/2024", "Ra thông báo ngừng sản xuất"),
                  ("30/06/2025", "Hạn đặt hàng cuối"),
                  ("31/12/2025", "Hạn giao hàng cuối")],
                 "Ba mốc Samsung ngừng dòng chip LED chiếu sáng"),
        OUT, "moc-thoi-gian-samsung-ngung-dong-led-chieu-sang.jpg")

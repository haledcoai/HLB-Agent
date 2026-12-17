"""Ve so do chuoi hieu suat cho Bai_chip-led-cree (161 -> 145 -> 131 lm/W, so trong bai) va chuan bi anh bai cu (phong len 820 px).
Chay: python anh/Bai_chip-led-cree/ve_so_do.py
"""
import os
import sys
from PIL import Image

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import bieu_do_cot, luu  # noqa: E402

G = os.path.join(OUT, "_goc")


def chuan_bi(ten, cat=None, cao=None, nen=(255, 255, 255)):
    im = Image.open(os.path.join(G, ten + ".jpg")).convert("RGB")
    if cat:
        im = im.crop(cat)
    h = cao or round(im.height * 820 / im.width)
    if cao is None:
        out = im.resize((820, h), Image.LANCZOS)
    else:
        w = round(im.width * cao / im.height)
        im = im.resize((w, cao), Image.LANCZOS)
        out = Image.new("RGB", (820, cao), nen)
        out.paste(im, ((820 - w) // 2, 0))
    out.save(os.path.join(G, ten + "_820.jpg"), quality=92)


if __name__ == "__main__":
    luu(bieu_do_cot(["Chip XHP70.2", "Sau driver 90%", "Sau chóa, kính 90%"], [161, 145, 131], "lm/W",
                    "Hiệu suất giảm từ chip xuống bộ đèn", noi_bat=2),
        OUT, "so-do-chuoi-hieu-suat-tu-chip-161-lm-w-xuong-bo-den-131-lm-w.jpg")
    chuan_bi("1787", cat=(0, 60, 600, 540))
    chuan_bi("1788", cat=(0, 90, 600, 570))
    chuan_bi("1790", cao=400)
    chuan_bi("1795")
    chuan_bi("1798", cao=780)
    chuan_bi("bufo4-50", cao=780)

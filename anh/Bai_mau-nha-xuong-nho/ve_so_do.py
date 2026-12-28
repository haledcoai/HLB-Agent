"""Ve 2 so do cho bai mau-nha-xuong-nho. So lieu lay dung theo bai.
Chay: python anh/Bai_mau-nha-xuong-nho/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import (AMBER, GRAY, LIGHT, NAVY, Circle, Rectangle, _mui_ten, hinh, luu, so_vn,  # noqa: E402
                     tieu_de)


def mat_bang():
    # Moi cot la mot dien tich; canh dai nam ngang, ve theo cung ty le.
    nhom = [("100m2", [(12.5, 8), (10, 10)]), ("200m2", [(20, 10), (25, 8), (16, 12.5)]),
            ("300m2", [(25, 12), (20, 15)]), ("500m2", [(25, 20)])]
    fig = hinh(4.6)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.84])
    cot_rong, khe = 25, 3
    tong_x = 4 * cot_rong + 3 * khe
    ax.set_xlim(-1, tong_x + 1)
    ax.set_ylim(-2, 36)
    ax.set_aspect("equal")
    ax.axis("off")
    for i, (ten, dsach) in enumerate(nhom):
        x0 = i * (cot_rong + khe)
        y = 33
        ax.text(x0 + cot_rong / 2, y + 1.2, ten, ha="center", va="bottom", fontsize=14, weight="bold", color=NAVY)
        for d, r in dsach:
            ax.add_patch(Rectangle((x0, y - r), d, r, fc=LIGHT, ec=NAVY, lw=1.6))
            nhan = "%s x %s" % (so_vn(d, 0 if d == int(d) else 1), so_vn(r, 0 if r == int(r) else 1))
            ax.text(x0 + d / 2, y - r / 2, nhan, ha="center", va="center", fontsize=13, color=NAVY)
            y -= r + 1.5
    tieu_de(fig, "Mặt bằng nhà xưởng nhỏ 100, 200, 300 và 500m2 vẽ theo cùng tỷ lệ (m)")
    return fig


def luoi_hai_loai():
    fig = hinh(7.4)
    h = fig.get_figheight()
    dai, rong = 20, 10
    for k, (cot, hang, ten) in enumerate([(7, 3, "Loại 1: 21 đèn (3 hàng x 7 đèn)"),
                                          (3, 2, "Loại 2: 6 đèn (2 hàng x 3 đèn)")]):
        top = 1 - (0.8 + k * 3.3) / h
        ax = fig.add_axes([0.12, top - 2.6 / h, 0.76, 2.2 / h])
        ax.set_xlim(-0.2, dai + 0.2)
        ax.set_ylim(-0.2, rong + 0.2)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.add_patch(Rectangle((0, 0), dai, rong, fc=LIGHT, ec=NAVY, lw=2))
        kd, kr = dai / cot, rong / hang
        for i in range(cot):
            for j in range(hang):
                x, y = kd / 2 + i * kd, kr / 2 + j * kr
                ax.add_patch(Circle((x, y), 0.9, fc=AMBER, ec=NAVY, lw=1))
        ax.text(dai / 2, rong + 0.5, ten, ha="center", va="bottom", fontsize=13, weight="bold", color=NAVY)
        ax.text(dai + 0.4, rong / 2, "10 m", ha="left", va="center", fontsize=12, color=GRAY, weight="bold")
        ax.text(dai / 2, -0.5, "20 m", ha="center", va="top", fontsize=12, color=GRAY, weight="bold")
    tieu_de(fig, "Lưới đèn trên mặt bằng xưởng 10 x 20 m")
    return fig


if __name__ == "__main__":
    luu(mat_bang(), OUT, "so-do-mat-bang-nha-xuong-nho.jpg")
    luu(luoi_hai_loai(), OUT, "so-do-luoi-den-xuong-10x20m-b2-50.jpg")


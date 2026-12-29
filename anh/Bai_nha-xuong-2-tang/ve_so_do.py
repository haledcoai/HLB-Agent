"""Ve hai so do cho bai nha-xuong-2-tang bang mau_anh.py (hinh, tieu_de, luu).
So lieu theo bai: nhip 7 + 8 + 7 m, tang 1 cao 5,3 m, tang 2 cao 5 m.
Chay: python anh/Bai_nha-xuong-2-tang/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import hinh, tieu_de, luu, NAVY, AMBER, GRAY, LIGHT, CHU, _mui_ten  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402


def mat_cat():
    fig = hinh(5.0)
    tieu_de(fig, "Mặt cắt khung thép nhà xưởng 2 tầng, ba nhịp 7 + 8 + 7 m")
    ax = fig.add_axes([0.04, 0.03, 0.92, 0.80])
    ax.set_xlim(-2.5, 25.5)
    ax.set_ylim(-2.2, 14.2)
    ax.axis("off")
    ax.set_aspect("auto")
    xs = [0, 7, 15, 22]
    h1, h2 = 5.3, 5.0
    # nen dat
    ax.plot([-1, 23], [0, 0], color=GRAY, lw=2)
    # san tang 2 (dam)
    ax.add_patch(Rectangle((0, h1 - 0.35), 22, 0.35, color=AMBER, zorder=3))
    # cot
    for x in xs:
        ax.add_patch(Rectangle((x - 0.18, 0), 0.36, h1 + h2, color=NAVY, zorder=4))
    # mai
    ax.add_patch(Polygon([(-0.8, h1 + h2), (11, h1 + h2 + 1.6), (22.8, h1 + h2)], closed=False, fill=False,
                         edgecolor=NAVY, lw=3, zorder=4))
    # kich thuoc nhip
    for a, b, t in ((0, 7, "7 m"), (7, 15, "8 m"), (15, 22, "7 m")):
        _mui_ten(ax, (a, -1.0), (b, -1.0))
        ax.text((a + b) / 2, -1.9, t, ha="center", va="center", fontsize=12, color=CHU)
    # kich thuoc tang
    _mui_ten(ax, (-1.2, 0), (-1.2, h1))
    ax.text(-1.5, h1 / 2, "Tầng 1\n5,3 m", ha="right", va="center", fontsize=12, color=CHU)
    _mui_ten(ax, (-1.2, h1), (-1.2, h1 + h2))
    ax.text(-1.5, h1 + h2 / 2, "Tầng 2\n5 m", ha="right", va="center", fontsize=12, color=CHU)
    ax.text(11, h1 + 0.9, "Sàn tầng 2", ha="center", va="bottom", fontsize=12, color=AMBER, weight="bold")
    luu(fig, OUT, "mat-cat-khung-thep-nha-xuong-2-tang.jpg")


def vung_khuat():
    fig = hinh(5.0)
    tieu_de(fig, "Dầm sàn che sáng ở hai bên, đèn nên đặt giữa hai dầm")
    ax = fig.add_axes([0.04, 0.03, 0.92, 0.80])
    ax.set_xlim(0, 20)
    ax.set_ylim(-1.0, 9.4)
    ax.axis("off")
    ax.set_aspect("auto")
    top, dam_d, lx = 7.5, 1.8, 10.0
    bottom = top - dam_d
    # san tang 2 va hai dam
    ax.add_patch(Rectangle((0, top), 20, 0.5, color=GRAY, zorder=3))
    for x in (7.0, 13.0):
        ax.add_patch(Rectangle((x - 0.6, bottom), 1.2, dam_d, color=NAVY, zorder=3))
        ax.text(x, top + 1.0, "Dầm sàn", ha="center", va="bottom", fontsize=12, color=NAVY)
    ax.plot([0, 20], [0, 0], color=GRAY, lw=2)
    # chum sang bi dam chan (huong toi mep duoi dam)
    k = 2.4 / dam_d
    ax.add_patch(Polygon([(lx, top), (lx - k * top, 0), (lx + k * top, 0)], color=AMBER, alpha=0.30, zorder=1))
    ax.plot([lx, lx - k * top], [top, 0], color=AMBER, lw=1.5)
    ax.plot([lx, lx + k * top], [top, 0], color=AMBER, lw=1.5)
    # phan chum sang goc 120 do bi dam che
    kn = 1.732
    for s in (-1, 1):
        xe = lx + s * 10
        yn = top - 10 / kn
        ax.add_patch(Polygon([(lx, top), (xe, 0), (xe, yn)], color=GRAY, alpha=0.55, zorder=2))
    ax.text(lx, 3.3, "Chùm sáng còn lại", ha="center", va="center", fontsize=12, color="#b5770a", weight="bold")
    ax.text(3.2, 6.0, "Vùng bị\ndầm che sáng", ha="center", va="center", fontsize=12, color=GRAY)
    ax.text(16.8, 6.0, "Vùng bị\ndầm che sáng", ha="center", va="center", fontsize=12, color=GRAY)
    # den
    ax.add_patch(Polygon([(lx - 0.7, top), (lx + 0.7, top), (lx + 0.4, top - 0.5), (lx - 0.4, top - 0.5)], color=AMBER, zorder=5))
    ax.text(lx, top + 1.0, "Đèn giữa hai dầm", ha="center", va="bottom", fontsize=12, color="#b5770a", weight="bold")
    luu(fig, OUT, "so-do-vung-khuat-sang-duoi-dam-tang-1.jpg")

AMBER_D = "#b5770a"

if __name__ == "__main__":
    mat_cat()
    vung_khuat()


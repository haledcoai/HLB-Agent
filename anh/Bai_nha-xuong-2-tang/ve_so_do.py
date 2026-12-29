"""Ve hai so do cho bai nha-xuong-2-tang bang mau_anh.py (hinh, tieu_de, nen_dat, luu).
So lieu theo bai: nhip 7 + 8 + 7 m, tang 1 cao 5,3 m, tang 2 cao 5 m.
Mau theo bang mau chot 29/12/2026: xanh HLB cho doi tuong chinh, vang chi cho anh sang, con lai xam.
Chay: python anh/Bai_nha-xuong-2-tang/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import CHU, NET, NHAT, THEP, VANG, XANH, _mui_ten, hinh, luu, nen_dat, tieu_de  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402


def khung(chu):
    fig = hinh(5.0)
    tieu_de(fig, chu)
    ax = fig.add_axes([0.04, 0.03, 0.92, 0.80])
    ax.axis("off")
    return fig, ax


def mat_cat():
    fig, ax = khung("Mặt cắt khung thép nhà xưởng 2 tầng, ba nhịp 7 + 8 + 7 m")
    ax.set_xlim(-2.5, 25.5)
    ax.set_ylim(-2.6, 13.4)
    h1, cao = 5.3, 10.3

    def mai(x):
        return cao + 1.6 * (1 - abs(x - 11) / 11)

    nen_dat(ax, -1, 23)
    for x in (0, 7, 15, 22):  # cot cham mai
        ax.add_patch(Polygon([(x - 0.2, 0), (x + 0.2, 0), (x + 0.2, mai(x + 0.2)), (x - 0.2, mai(x - 0.2))],
                             fc=THEP, ec=NET, lw=1, zorder=3))
    ax.add_patch(Polygon([(-0.8, mai(-0.8)), (11, mai(11)), (22.8, mai(22.8)),
                          (22.8, mai(22.8) + 0.35), (11, mai(11) + 0.35), (-0.8, mai(-0.8) + 0.35)],
                         fc=THEP, ec=NET, lw=1, zorder=4))
    ax.add_patch(Rectangle((-0.2, h1 - 0.45), 22.4, 0.45, fc=XANH, ec="none", zorder=5))
    ax.text(11, h1 + 0.35, "Sàn tầng 2", ha="center", va="bottom", fontsize=12, weight="bold", color=XANH)
    for a, b, t in ((0, 7, "7 m"), (7, 15, "8 m"), (15, 22, "7 m")):
        _mui_ten(ax, (a, -1.1), (b, -1.1), NET)
        ax.text((a + b) / 2, -1.95, t, ha="center", va="center", fontsize=12, color=CHU)
    for a, b, t in ((0, h1, "Tầng 1\n5,3 m"), (h1, cao, "Tầng 2\n5 m")):
        _mui_ten(ax, (-1.2, a), (-1.2, b), NET)
        ax.text(-1.5, (a + b) / 2, t, ha="right", va="center", fontsize=12, color=CHU)
    luu(fig, OUT, "mat-cat-khung-thep-nha-xuong-2-tang.jpg")


def vung_khuat():
    fig, ax = khung("Dầm sàn che sáng ở hai bên, đèn nên đặt giữa hai dầm")
    ax.set_xlim(0, 20)
    ax.set_ylim(-1.0, 9.4)
    tran, giua = 7.5, 10.0
    nen_dat(ax, 0, 20)
    ax.add_patch(Rectangle((0, tran), 20, 0.5, fc=NHAT, ec=NET, lw=1, zorder=3))
    # chum sang con lai: huong toi mep duoi trong cua dam (lech 2,4, sau 1,8)
    ax.add_patch(Polygon([(giua, tran), (0, 0), (20, 0)], fc=VANG, alpha=0.45, ec="none", zorder=1))
    for s in (-1, 1):
        # phan chum sang 120 do bi dam chan, bat dau tu day dam
        ax.add_patch(Polygon([(giua + s * 2.4, tran - 1.8), (giua + s * 3.12, tran - 1.8),
                              (giua + s * 10, tran - 10 / 1.732), (giua + s * 10, 0)], fc="#d3d6d9", ec="none", zorder=2))
        x = giua + s * 3
        for a, b, rong, sau in ((x - 0.6, tran - 0.22, 1.2, 0.22), (x - 0.6, tran - 1.8, 1.2, 0.22), (x - 0.12, tran - 1.8, 0.24, 1.8)):
            ax.add_patch(Rectangle((a, b), rong, sau, fc=XANH, ec="none", zorder=4))
        ax.text(x, tran + 0.8, "Dầm sàn", ha="center", va="bottom", fontsize=12, weight="bold", color=XANH)
        ax.text(giua + s * 7.2, 5.6, "Vùng bị\ndầm che sáng", ha="center", va="center", fontsize=12, color=CHU)
        ax.plot([giua + s * 7.2] * 2, [4.8, 3.0], color=NET, lw=1, zorder=5)
    ax.add_patch(Polygon([(giua - 0.45, tran), (giua + 0.45, tran), (giua + 0.75, tran - 0.38), (giua - 0.75, tran - 0.38)],
                         fc=NET, ec="none", zorder=5))
    ax.add_patch(Rectangle((giua - 0.75, tran - 0.5), 1.5, 0.12, fc=VANG, ec="none", zorder=5))
    ax.text(giua, tran + 0.8, "Đèn", ha="center", va="bottom", fontsize=12, weight="bold", color=CHU)
    ax.text(giua, 2.8, "Chùm sáng còn lại", ha="center", va="center", fontsize=12, weight="bold", color=CHU)
    luu(fig, OUT, "so-do-vung-khuat-sang-duoi-dam-tang-1.jpg")


if __name__ == "__main__":
    mat_cat()
    vung_khuat()

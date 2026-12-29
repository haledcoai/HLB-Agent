"""Ve so do mat cat khoang cau truc cho bai nha-xuong-co-cau-truc (khong co so lieu, chi quan he vi tri).
Chay: python anh/Bai_nha-xuong-co-cau-truc/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import AMBER, AMBER_DAM, GRAY, NAVY, hinh, luu, tieu_de, _mui_ten  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402


def ve():
    fig = hinh(5.4)
    h = fig.get_figheight()
    ax = fig.add_axes([0.03, 0.15 / h, 0.94, 1 - 1.0 / h])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    ax.axis("off")
    # Day keo (mai) va san
    ax.plot([2, 50, 98], [55, 59, 55], color=GRAY, lw=3)
    ax.text(50, 52.5, "Đáy kèo", ha="center", fontsize=12, color=GRAY, weight="bold")
    ax.plot([2, 98], [2, 2], color=NAVY, lw=3)
    ax.text(50, -1.2, "Sàn xưởng", ha="center", fontsize=12, color=NAVY, weight="bold")
    # Dam cau truc
    ax.add_patch(Rectangle((8, 28), 84, 5, fc=AMBER, ec=AMBER_DAM, lw=1.5))
    ax.text(50, 30.5, "Dầm cầu trục", ha="center", va="center", fontsize=12.5, weight="bold", color=NAVY)
    # Moc hang va hang nang
    ax.plot([84, 84], [28, 14], color=GRAY, lw=2)
    ax.add_patch(Polygon([(81, 14), (87, 14), (84, 10.5)], closed=True, fc=GRAY, ec="none"))
    ax.text(84, 6.5, "Móc hàng", ha="center", va="center", fontsize=12, color=GRAY, weight="bold")
    # Den treo tren dam
    ax.plot([25, 25], [45, 56.5], color=GRAY, lw=2)
    ax.add_patch(Polygon([(18, 45), (32, 45), (28, 41), (22, 41)], closed=True, fc=NAVY, ec="none"))
    ax.text(25, 37.3, "Đèn cao hơn dầm", ha="center", fontsize=12, weight="bold", color=NAVY)
    # Den treo duoi dam
    ax.plot([42, 42], [28, 24], color=GRAY, lw=2)
    ax.add_patch(Polygon([(35, 24), (49, 24), (45, 20), (39, 20)], closed=True, fc=NAVY, ec="none"))
    ax.text(42, 16.3, "Đèn thấp hơn dầm", ha="center", fontsize=12, weight="bold", color=NAVY)
    # Khoang ho giua day den duoi dam va diem cao nhat cua moc
    _mui_ten(ax, (58, 20), (58, 14), AMBER_DAM)
    ax.text(60, 17, "Khoảng hở", ha="left", va="center", fontsize=12, weight="bold", color=AMBER_DAM)
    ax.plot([49, 58], [20, 20], color=AMBER_DAM, lw=1, ls="--")
    ax.plot([58, 84], [14, 14], color=AMBER_DAM, lw=1, ls="--")
    tieu_de(fig, "Mặt cắt khoang cầu trục: hai vị trí treo đèn")
    return fig


if __name__ == "__main__":
    luu(ve(), OUT, "so-do-mat-cat-den-treo-tren-duoi-dam-cau-truc.jpg")



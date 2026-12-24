"""Ve anh cho bai xich-treo-den: so do chieu dai xich + luoi 2 anh B3-150.
So lieu theo bai: xa gong 10 m, day den 8,5 m, den cao 0,8 m, xich 0,8 m.
Chay: python anh/Bai_xich-treo-den/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from matplotlib.patches import Polygon, Rectangle  # noqa: E402
from mau_anh import GRAY, NAVY, AMBER, AMBER_DAM, _mui_ten, hinh, luoi_san_pham, luu, tieu_de  # noqa: E402


def so_do():
    fig = hinh(5.0)
    h = fig.get_figheight()
    ax = fig.add_axes([0.04, 0.3 / h, 0.92, 1 - 1.4 / h])
    ax.set_xlim(-6, 6)
    ax.set_ylim(7.6, 10.6)
    ax.axis("off")
    # xa gong
    ax.add_patch(Rectangle((-3.2, 10.0), 6.4, 0.14, fc=NAVY, ec="none"))
    ax.text(3.5, 10.07, "Xà gồ, cao 10 m", va="center", fontsize=12, weight="bold", color=NAVY)
    # xich
    ax.plot([0, 0], [10.0, 9.3], color=GRAY, lw=4, ls=(0, (1.2, 0.8)))
    # den
    ax.add_patch(Polygon([(-0.35, 9.3), (0.35, 9.3), (1.4, 8.5), (-1.4, 8.5)], closed=True, fc="#c8ced6", ec=NAVY, lw=2))
    ax.plot([-1.4, 1.4], [8.5, 8.5], color=AMBER, lw=5, solid_capstyle="butt")
    ax.plot([-5.5, 3.3], [8.5, 8.5], color=GRAY, lw=1, ls="--")
    ax.text(3.5, 8.5, "Đáy đèn, cao 8,5 m", va="center", fontsize=12, weight="bold", color=AMBER_DAM)
    # mui ten
    _mui_ten(ax, (-2.2, 10.0), (-2.2, 9.3), NAVY)
    ax.text(-2.5, 9.65, "Xích 0,8 m", ha="right", va="center", fontsize=12, weight="bold", color=NAVY)
    _mui_ten(ax, (-2.2, 9.3), (-2.2, 8.5), GRAY)
    ax.text(-2.5, 8.9, "Đèn cao 0,8 m", ha="right", va="center", fontsize=12, weight="bold", color=GRAY)
    tieu_de(fig, "Chiều dài xích từ xà gồ đến đỉnh đèn khi trần 10 m")
    return fig


if __name__ == "__main__":
    luu(so_do(), OUT, "so-do-chieu-dai-xich-treo-den.jpg")
    luu(luoi_san_pham([os.path.join(OUT, "_goc", "b3.jpg"), os.path.join(OUT, "_goc", "b3-canh.jpg")]),
        OUT, "den-led-highbay-b3-150-nha-xuong.jpg")

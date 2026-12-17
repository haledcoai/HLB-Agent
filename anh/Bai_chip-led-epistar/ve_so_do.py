"""Ve so do 4 thanh phan cua den nha xuong cho bai chip-led-epistar (khong so lieu).
Chay: python anh/Bai_chip-led-epistar/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import AMBER, GRAY, LIGHT, NAVY, RONG_IN, hinh, luu, tieu_de  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402


def ve():
    fig = hinh(4.4)
    h = fig.get_figheight()
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, RONG_IN)
    ax.set_ylim(0, h)
    ax.axis("off")
    ten = ["Chip", "Driver (bộ nguồn)", "Tản nhiệt", "Thấu kính, chóa"]
    rong, cach, x0 = 1.75, 0.2, 0.3
    for i, t in enumerate(ten):
        x = x0 + i * (rong + cach)
        ax.add_patch(FancyBboxPatch((x, 1.9), rong, 1.2, boxstyle="round,pad=0,rounding_size=0.1",
                                    fc=NAVY if i == 0 else LIGHT, ec="none"))
        ax.text(x + rong / 2, 2.5, t, ha="center", va="center", fontsize=12.5, weight="bold",
                color="white" if i == 0 else NAVY)
        ax.annotate("", (x + rong / 2, 1.35), (x + rong / 2, 1.85),
                    arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.5))
    ax.add_patch(FancyBboxPatch((x0, 0.45), 4 * rong + 3 * cach, 0.85, boxstyle="round,pad=0,rounding_size=0.1",
                                fc=AMBER, ec="none"))
    ax.text(RONG_IN / 2, 0.875, "Độ bền của cả đèn nhà xưởng", ha="center", va="center", fontsize=13,
            weight="bold", color="#222222")
    tieu_de(fig, "Bốn thành phần quyết định độ bền đèn LED nhà xưởng")
    return fig


if __name__ == "__main__":
    luu(ve(), OUT, "so-do-bon-thanh-phan-cua-den-nha-xuong.jpg")

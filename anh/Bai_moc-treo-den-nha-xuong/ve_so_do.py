"""Ve so do luc keo thang va keo lech len bu long mat M10 (bai moc-treo-den-nha-xuong).
So lieu: 230 kg keo thang, khoang 115 kg keo ngang 90 do (theo bai).
Chay: python anh/Bai_moc-treo-den-nha-xuong/ve_so_do.py
"""
import os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import hinh, tieu_de, luu, NAVY, AMBER, GRAY, LIGHT, CHU  # noqa: E402
from matplotlib.patches import Rectangle, Circle, FancyArrow

fig = hinh(5.0)
tieu_de(fig, "Tải làm việc bu lông mắt M10 theo hướng kéo")
ax = fig.add_axes([0, 0, 1, 0.88]); ax.set_xlim(0, 8.2); ax.set_ylim(0, 4.4); ax.axis("off")

def panel(cx, ngang, nhan, so):
    ax.add_patch(Rectangle((cx - 1.6, 3.9), 3.2, 0.3, color=GRAY))      # tran
    ax.add_patch(Rectangle((cx - 0.08, 3.1), 0.16, 0.8, color=NAVY))     # than ren
    ax.add_patch(Circle((cx, 2.75), 0.38, fill=False, ec=NAVY, lw=5))    # mat bu long
    if ngang:
        ax.add_patch(FancyArrow(cx + 0.45, 2.75, 1.5, 0, width=0.09, head_width=0.3, head_length=0.3, color=AMBER, length_includes_head=True))
        ax.text(cx, 0.65, so, ha="center", va="center", fontsize=17, weight="bold", color=CHU)
    else:
        ax.add_patch(FancyArrow(cx, 2.3, 0, -1.2, width=0.09, head_width=0.3, head_length=0.3, color=AMBER, length_includes_head=True))
        ax.text(cx, 0.65, so, ha="center", va="center", fontsize=17, weight="bold", color=CHU)
    ax.text(cx, 0.2, nhan, ha="center", va="center", fontsize=14, color=NAVY)

panel(2.1, False, "Kéo thẳng theo trục", "230 kg")
panel(6.0, True, "Kéo ngang 90 độ", "khoảng 115 kg")
luu(fig, OUT, "so-do-luc-keo-thang-keo-lech-len-moc.jpg")


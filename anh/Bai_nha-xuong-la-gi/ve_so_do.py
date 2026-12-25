import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from mau_anh import *
from mau_anh import _mui_ten
OUT = os.path.dirname(os.path.abspath(__file__))
fig = hinh(6.6)
h = fig.get_figheight()
tieu_de(fig, "Ba số trên bản vẽ xưởng: khẩu độ, bước cột, cao độ")
# Mat cat
ax = fig.add_axes([0.05, 3.25 / h, 0.9, 2.7 / h]); ax.axis("off")
ax.set_xlim(-4, 28); ax.set_ylim(-1.5, 11)
ax.plot([0, 24], [0, 0], color=NAVY, lw=3)
ax.plot([0, 0], [0, 8], color=NAVY, lw=4); ax.plot([24, 24], [0, 8], color=NAVY, lw=4)
ax.plot([0, 12, 24], [8, 10, 8], color=NAVY, lw=4)
for x in (6, 12, 18):
    ax.plot([x, x], [8 + (x if x < 12 else 24 - x) / 6 if x != 12 else 10, 7.4], color=GRAY, lw=1)
    ax.add_patch(Rectangle((x - 0.6, 6.7), 1.2, 0.7, fc=AMBER, ec="none"))
_mui_ten(ax, (0, -0.9), (24, -0.9), AMBER_DAM)
ax.text(12, -1.6, "Khẩu độ 24 m", ha="center", fontsize=12, weight="bold", color=AMBER_DAM)
_mui_ten(ax, (-1.2, 0), (-1.2, 8), NAVY)
ax.text(-2.4, 4, "Cao độ 8 m", rotation=90, ha="center", va="center", fontsize=12, weight="bold", color=NAVY)
ax.text(12, 5.2, "Mặt cắt ngang", ha="center", fontsize=11, color=GRAY)
# Mat bang
ax2 = fig.add_axes([0.05, 0.25 / h, 0.9, 2.6 / h]); ax2.axis("off")
ax2.set_xlim(-4, 28); ax2.set_ylim(-3.6, 9)
ax2.add_patch(Rectangle((0, 0), 24, 8, fc=LIGHT, ec=NAVY, lw=2.5))
for i in range(5):
    for y in (0, 8):
        ax2.add_patch(Rectangle((i * 6 - 0.3, y - 0.3), 0.6, 0.6, fc=NAVY, ec="none"))
for i in range(4):
    pass
_mui_ten(ax2, (0, -0.9), (6, -0.9), AMBER_DAM)
ax2.text(3, -2.2, "Bước cột 6 m", ha="center", fontsize=12, weight="bold", color=AMBER_DAM)
for i in range(1, 4):
    ax2.plot([i * 6, i * 6], [0, 8], color=GRAY, lw=0.8, ls="--")
ax2.text(12, 4, "Mặt bằng", ha="center", va="center", fontsize=11, color=GRAY)
_mui_ten(ax2, (25.2, 0), (25.2, 8), NAVY)
ax2.text(26.6, 4, "24 m", rotation=90, ha="center", va="center", fontsize=12, weight="bold", color=NAVY)
luu(fig, OUT, "so-do-khau-do-buoc-cot-cao-do-nha-xuong.jpg")



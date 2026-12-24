import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import mau_anh as m
from matplotlib.patches import FancyBboxPatch

OUT = os.path.dirname(os.path.abspath(__file__))

hang = [
    ("Zone 0", "Khí nổ có mặt liên tục hoặc trong thời gian dài", "Ga", "#c0392b"),
    ("Zone 1", "Khí có thể xuất hiện khi vận hành bình thường", "Gb", m.AMBER_TIEU_DE),
    ("Zone 2", "Khí chỉ xuất hiện khi có sự cố, kéo dài ngắn", "Gc", "#d9b44a"),
]

fig = m.hinh(4.6)
h = fig.get_figheight()
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, m.RONG_IN)
ax.set_ylim(0, h)
ax.axis("off")
m.tieu_de(fig, "Ba vùng khí nổ và cấp thiết bị tương ứng")
ax.text(1.0, h - 1.0, "Vùng nguy hiểm", ha="center", fontsize=11, color=m.GRAY, weight="bold")
ax.text(4.1, h - 1.0, "Khí nổ có mặt", ha="center", fontsize=11, color=m.GRAY, weight="bold")
ax.text(7.05, h - 1.0, "Cấp thiết bị", ha="center", fontsize=11, color=m.GRAY, weight="bold")
y = h - 1.2
for z, mo_ta, cap, mau in hang:
    c = 0.82
    ax.add_patch(FancyBboxPatch((0.4, y - c), 7.4, c, boxstyle="round,pad=0,rounding_size=0.08", fc=m.LIGHT, ec="none"))
    ax.add_patch(FancyBboxPatch((0.4, y - c), 1.2, c, boxstyle="round,pad=0,rounding_size=0.08", fc=mau, ec="none"))
    ax.text(1.0, y - c / 2, z, ha="center", va="center", fontsize=13, weight="bold", color="white")
    ax.text(1.8, y - c / 2, m.xuong_dong(mo_ta, 4.5, 11.5), va="center", fontsize=11.5, color=m.CHU, linespacing=1.25)
    ax.text(7.05, y - c / 2, cap, ha="center", va="center", fontsize=16, weight="bold", color=m.NAVY)
    y -= c + 0.14
m.luu(fig, OUT, "so-do-zone-0-1-2-cap-thiet-bi-ga-gb-gc.jpg")

"""Ve so do chieu dai xich treo den exit tran 6 m cho bai day-xich-treo-den-exit.
So lieu theo bai: tran 6 m, mep duoi bien 2,4 m, bien cao 0,23 m, xich 3,4 m moi soi.
Chay: python anh/Bai_day-xich-treo-den-exit/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
import mau_anh as m  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

fig = m.hinh(5.4)
h = fig.get_figheight()
m.tieu_de(fig, "Tính chiều dài xích treo đèn exit cho trần 6 m")
ax = fig.add_axes([0.03, 0.3 / h, 0.94, 1 - 1.1 / h])
ax.set_xlim(0, 10)
ax.set_ylim(-0.4, 6.5)
ax.axis("off")
# san va tran
ax.plot([0.5, 9.5], [0, 0], color=m.GRAY, lw=2.5)
ax.add_patch(Rectangle((2.6, 6.0), 4.8, 0.22, color=m.NAVY))
# dai 2-2,7 m
ax.add_patch(Rectangle((2.6, 2.0), 4.8, 0.7, color="#DCEBDD", zorder=0))
ax.text(9.8, 1.6, "Dải 2-2,7 m", ha="right", va="center", fontsize=13, color="#2E7D32")
# xich
for x in (3.3, 6.7):
    ax.plot([x, x], [2.63, 6.0], color=m.GRAY, lw=2, ls=(0, (1, 1.2)))
# bien
ax.add_patch(Rectangle((3.0, 2.4), 4.0, 0.23, color="#2E7D32"))
# kich thuoc
def dim(x, a, b, chu, ha="right", dx=-0.15):
    ax.annotate("", (x, a), (x, b), arrowprops=dict(arrowstyle="<->", color=m.NAVY, lw=1.3))
    ax.text(x + dx, (a + b) / 2, chu, ha=ha, va="center", fontsize=13, color=m.NAVY, weight="bold")
dim(1.8, 0, 6.0, "Trần 6 m")
dim(2.3, 0, 2.4, "2,4 m", ha="left", dx=0.15)
dim(7.9, 2.4, 2.63, "0,23 m", ha="left", dx=0.15)
dim(7.9, 2.63, 6.0, "Xích 3,4 m mỗi sợi", ha="left", dx=0.15)
ax.text(5.0, 6.45, "Xà gồ", ha="center", va="center", fontsize=13, color=m.NAVY)
m.luu(fig, OUT, "so-do-chieu-dai-xich-treo-den-exit-tran-6m.jpg")


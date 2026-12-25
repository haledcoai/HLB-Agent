"""Ve bieu do cho Bai_den-huynh-quang-chong-chay-no.md. So lay tu bang trong bai (2.000 dong/kWh, TL3-18 gia 1.137.345-2.067.900 dong)."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402
import matplotlib.ticker as tk  # noqa: E402

TM = os.path.dirname(os.path.abspath(__file__))
fig = m.hinh(4.8)
h = fig.get_figheight()
ax = fig.add_axes([0.13, 0.95 / h, 0.83, 1 - 1.9 / h])
nam = [0, 16]
ax.plot(nam, [0, 129600 * 16], color=m.NAVY, lw=2.5, label="Tiền điện tiết kiệm, chạy 12 giờ/ngày")
ax.plot(nam, [0, 315360 * 16], color=m.AMBER, lw=2.5, label="Tiền điện tiết kiệm, chạy 24 giờ/ngày")
ax.axhline(1137345, color=m.GRAY, lw=1.4, ls="--", label="Giá bộ TL3-18 mức thấp (1.137.345 đồng)")
ax.axhline(2067900, color=m.GRAY, lw=1.4, ls=":", label="Giá bộ TL3-18 mức cao (2.067.900 đồng)")
ax.set_xlim(0, 16)
ax.set_ylim(0, 2300000)
ax.set_xticks(range(0, 17, 2))
ax.set_xlabel("Số năm sử dụng", fontsize=10.5, color=m.GRAY)
ax.set_ylabel("đồng", fontsize=10.5, color=m.GRAY)
ax.yaxis.set_major_formatter(tk.FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", ".")))
ax.tick_params(labelsize=10, colors=m.GRAY)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(color="#e3e8ef", lw=0.8)
ax.legend(loc="lower right", fontsize=9.5, frameon=False)
m.tieu_de(fig, "Tiền điện tiết kiệm tích lũy so với giá bộ LED 18W")
m.luu(fig, TM, "bieu-do-chi-phi-giu-hay-thay-bo-36w-theo-nam.jpg")

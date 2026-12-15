"""Ve 2 so do va dat 3 anh bai cu len nen trang cho Bai_den-chong-chay-no-philips.md.
Chay: python anh/Bai_den-chong-chay-no-philips/ve_so_do.py
"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
import mau_anh as m  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle  # noqa: E402

GRAY_FILL = "#d9dde3"


def so_do_zone():
    fig = m.hinh(4.6)
    h = fig.get_figheight()
    ax = fig.add_axes([0.03, 0.5 / h, 0.94, 1 - 1.4 / h])
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 8.4)
    ax.set_aspect("equal")
    ax.axis("off")
    # Khi, hoi: Zone 2 (vong ngoai), Zone 1 (vong trong)
    ax.add_patch(Circle((5, 4.6), 3.4, fc=m.AMBER, alpha=0.35, ec=m.NAVY, lw=2))
    ax.add_patch(Circle((5, 4.6), 1.7, fc=GRAY_FILL, ec=m.NAVY, lw=2))
    ax.text(5, 4.6, "Zone 1", ha="center", va="center", fontsize=13, weight="bold", color=m.NAVY)
    ax.text(5, 2.45, "Zone 2", ha="center", va="center", fontsize=13, weight="bold", color=m.NAVY)
    ax.text(5, 0.5, "Khí, hơi cháy", ha="center", va="center", fontsize=12, color=m.GRAY, weight="bold")
    # Bui: Zone 22
    ax.add_patch(Ellipse((15, 4.2), 5.6, 5.6, fc=m.AMBER, alpha=0.35, ec=m.NAVY, lw=2))
    ax.text(15, 4.2, "Zone 22", ha="center", va="center", fontsize=13, weight="bold", color=m.NAVY)
    ax.text(15, 0.5, "Bụi cháy", ha="center", va="center", fontsize=12, color=m.GRAY, weight="bold")
    # Chu giai
    ax.add_patch(Rectangle((8.8, 7.4), 0.7, 0.6, fc=m.AMBER, alpha=0.5, ec=m.NAVY))
    ax.text(9.7, 7.7, "Có đèn ATEX 2/22", va="center", fontsize=11.5, color=m.CHU)
    ax.add_patch(Rectangle((14.0, 7.4), 0.7, 0.6, fc=GRAY_FILL, ec=m.NAVY))
    ax.text(14.9, 7.7, "Cần hãng khác", va="center", fontsize=11.5, color=m.CHU)
    m.tieu_de(fig, "Zone 1, 2 và 22: phần đèn ATEX 2/22 phủ")
    m.luu(fig, OUT, "so-do-zone-1-2-22-phan-philips-atex-phu.jpg")


def so_do_mat_bang():
    dai, rong = 10.0, 6.0
    u = 0.25
    fig = m.hinh(4.6)
    h = fig.get_figheight()
    ax = fig.add_axes([0.05, 0.3 / h, 0.9, 1 - 1.2 / h])
    ax.set_xlim(-2.2, dai + 1.2)
    ax.set_ylim(-1.6, rong + 0.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), dai, rong, fc=m.LIGHT, ec=m.NAVY, lw=2))
    x0 = (dai - 3.6) / 2
    for y in (rong * 0.25, rong * 0.75):
        for i in range(2):
            ax.add_patch(FancyBboxPatch((x0 + i * 1.8 + 0.05, y - 0.15), 1.7, 0.3,
                                        boxstyle="round,pad=0,rounding_size=0.08", fc=m.AMBER, ec=m.NAVY, lw=1.4))
    m._mui_ten(ax, (x0, rong * 0.75 + 0.55), (x0 + 1.8, rong * 0.75 + 0.55), m.NAVY)
    ax.text(x0 + 0.9, rong * 0.75 + 0.8, "1,8 m", ha="center", fontsize=11.5, color=m.NAVY, weight="bold")
    m._mui_ten(ax, (0, -0.5), (dai, -0.5))
    ax.text(dai / 2, -1.2, "10 m", ha="center", fontsize=12, color=m.GRAY, weight="bold")
    m._mui_ten(ax, (-0.5, 0), (-0.5, rong))
    ax.text(-1.2, rong / 2, "6 m", va="center", rotation=90, fontsize=12, color=m.GRAY, weight="bold")
    m.tieu_de(fig, "Mặt bằng kho 10 x 6 m với 4 bộ đèn xếp 2 hàng")
    m.luu(fig, OUT, "so-do-mat-bang-kho-10x6m-4-bo-wt492c.jpg")


def dat_nen_trang(goc, ten, rong=820):
    """Dat anh bai cu (rong < 800 px) giua mot nen trang 820 px, giu nguyen kich thuoc anh, khong phong to."""
    from PIL import Image
    im = Image.open(os.path.join(OUT, "_goc", goc)).convert("RGB")
    cao = max(im.height, 420)
    nen = Image.new("RGB", (rong, cao), "white")
    nen.paste(im, ((rong - im.width) // 2, (cao - im.height) // 2))
    tam = os.path.join(OUT, "_goc", "nen_" + ten)
    nen.save(tam, quality=95)
    import subprocess
    subprocess.run([sys.executable, os.path.join(m.ROOT, "tools", "tao_anh.py"), "chuan-hoa", tam,
                    os.path.join(OUT, ten)], check=True)


if __name__ == "__main__":
    so_do_zone()
    so_do_mat_bang()
    dat_nen_trang("3872.jpg", "bo-den-chong-no-tuyp-dai-long-bao-ve-hop-noi-hai-dau.jpg")
    dat_nen_trang("3868.jpg", "den-pha-chong-no-than-vang-tron-mot-nguon-sang.jpg")
    dat_nen_trang("3870.jpg", "den-highbay-tron-than-vang-bon-nguon-sang.jpg")


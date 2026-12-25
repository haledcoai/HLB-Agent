"""Ghep anh that cho Bai_bong-den-led-chong-chay-no.md (anh nguon tu anh/Bai_den-chong-chay-no-20w/_goc, khong nhan trong anh)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m
TM = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(ROOT, "anh", "Bai_den-chong-chay-no-20w", "_goc")
RD, HL, HS, PG, ZA = (os.path.join(G, f) for f in ("rd.jpg", "hl3.jpg", "hs1.jpg", "pg_c.jpg", "za1.jpg"))

def mot_sp(anh, cao, ten, cat=None):
    fig = m.hinh(cao)
    ax, h = m._truc_nen(fig)
    im = m._doc_anh(anh)
    if cat:
        im = im.crop(cat)
    im = m._cat_vien_trang(m._lam_trang_nen(im), 0.03)
    m._dat_anh(fig, im, 0.3, 0.3, m.RONG_IN - 0.6, h - 0.6, vua=True)
    m.luu(fig, TM, ten)

def dau_cap(ten):
    from PIL import Image
    from matplotlib.patches import FancyBboxPatch
    fig = m.hinh(4.1)
    ax, h = m._truc_nen(fig)
    im = Image.open(HL).convert("RGB")
    zoom = im.crop((50, 215, 250, 335))
    rl = 3.3
    m._dat_anh(fig, m._cat_vien_trang(m._lam_trang_nen(im), 0.03), 0.3, 0.3, rl, h - 0.6, vua=True)
    x2 = 0.3 + rl + 0.3
    rr = m.RONG_IN - 0.3 - x2
    ax.add_patch(FancyBboxPatch((x2, 0.3), rr, h - 0.6, boxstyle="round,pad=0,rounding_size=0.06", fc="white", ec=m.NAVY, lw=1.4))
    m._dat_anh(fig, zoom, x2 + 0.08, 0.38, rr - 0.16, h - 0.76, vua=True)
    m.luu(fig, TM, ten)

if __name__ == "__main__":
    m.luu(m.luoi_san_pham([RD, HL, HS, PG, ZA], khung=True), TM, "anh-ghep-cac-mau-den-chong-chay-no-20w.jpg")
    m.luu(m.luoi_san_pham([RD, HL, ZA], khung=True), TM, "ba-dang-den-chong-no-20w-dat-canh-nhau.jpg")
    mot_sp(ZA, 4.4, "ba-chup-chong-no-xanh-long-luoi-bulb-e27.jpg")
    mot_sp(RD, 4.2, "bo-den-chong-no-thang-rang-dong-cn01.jpg", (30, 215, 690, 615))
    mot_sp(HL, 4.6, "den-tron-haledco-hlep1-20w-nen-trang.jpg")
    mot_sp(HS, 4.6, "den-chong-chay-no-hasoco-bat95g-20-vo-vang.jpg")
    mot_sp(PG, 4.6, "chup-kinh-long-day-thep-den-paragon-bcd-200.jpg")
    dau_cap("den-haledco-hlep1-20w-dau-cap-phong-to.jpg")
    fig = m.doc_ky_hieu([("Ex", "Đánh dấu thiết bị dùng ở khu có khí, hơi, bụi cháy nổ"),
        ("d", "Loại bảo vệ: vỏ chịu được nổ bên trong"),
        ("IIB", "Nhóm khí của khu, cần khớp với chất có trong khu"),
        ("T4", "Nhiệt độ bề mặt tối đa 135°C, thấp hơn nhiệt tự cháy"),
        ("IP66", "Số đầu: chống bụi kín. Số sau: chống tia nước mạnh")], "Cách đọc nhãn Ex d IIB T4 Gb và IP66")
    m.luu(fig, TM, "nhan-den-chong-no-ky-hieu-ex-ip-chu-thich.jpg")

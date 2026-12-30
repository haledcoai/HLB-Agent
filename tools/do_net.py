"""Do do mo cua anh va lam net anh mo nhe (nguoi dung chot 30/12/2026).

  python tools/do_net.py <anh> [<anh 2>...]      # in chi so mo o co 820 px

Chi so mo = do nhoe (px) tai cac canh manh nhat khi anh rong 820 px, nen tuong tron, nen trang khong bi bao mo nham.
Do tren 245 anh nguoi dung da duyet: tu 1,0 tro xuong. Lam mo nhan tao roi lam net lai: mo nhe gan bang anh goc,
mo nang (tren 1,5) thi chi tiet da mat, lam net chi gat vien. Khong dung AI lam net vi AI tu ve them chi tiet.
"""
import sys

MO_NHE = 1.05   # tren muc nay: chuan-hoa tu lam net
MO_NANG = 1.5   # tren muc nay: bo anh
RUNG = 1.1      # mo theo mot huong (rung tay): chi canh bao; anh da duyet cao nhat 1,01


def chi_so(img):
    """(mo, mo theo huong mo nhat) cua anh PIL. Khong du canh de do (anh gan nhu tron) thi (None, None)."""
    import cv2
    import numpy as np
    img = img.convert("L")
    if img.width != 820:
        img = img.resize((820, max(1, round(img.height * 820 / img.width))))
    a = cv2.GaussianBlur(np.asarray(img, np.float32), (0, 0), 0.6)

    def dao_ham(x):
        return cv2.Sobel(x, cv2.CV_32F, 1, 0), cv2.Sobel(x, cv2.CV_32F, 0, 1)
    gx, gy = dao_ham(a)
    g, b = np.hypot(gx, gy), np.hypot(*dao_ham(cv2.GaussianBlur(a, (0, 0), 1)))
    m = (g >= cv2.dilate(g, np.ones((3, 3))) - 1e-3) & (g >= max(40, np.percentile(g, 90)))
    if m.sum() < 150:
        return None, None
    s = 1 / np.sqrt(np.maximum(g[m] / np.maximum(b[m], 1e-3), 1.0001) ** 2 - 1)
    huong = (np.degrees(np.arctan2(gy[m], gx[m])) + 22.5) % 180 // 45
    v = [float(np.percentile(s[huong == k], 25)) for k in range(4) if (huong == k).sum() >= 100]
    mo = float(np.percentile(s, 25))
    return mo, max(v + [mo])


def lam_net(img):
    """Lam net nhe bang unsharp mask, khong them chi tiet moi."""
    from PIL import ImageFilter
    return img.filter(ImageFilter.UnsharpMask(radius=1, percent=100, threshold=2))


def nhan_xet(mo, rung):
    if mo is None:
        return "không đủ cạnh rõ để đo, xem bằng mắt"
    if mo > MO_NANG:
        return "MỜ NẶNG, chọn ảnh khác"
    if rung > max(RUNG, mo * 1.15):
        return "nghi rung tay hoặc nhòe theo một hướng, xem kỹ bằng mắt"
    return "mờ nhẹ" if mo > MO_NHE else "đủ nét"


if __name__ == "__main__":
    from PIL import Image
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for f in sys.argv[1:]:
        mo, rung = chi_so(Image.open(f))
        print("%s: %s (%s)" % (f, nhan_xet(mo, rung), "-" if mo is None else "chỉ số mờ %.2f, theo hướng %.2f" % (mo, rung)))

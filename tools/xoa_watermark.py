"""Go watermark "DENLEDNHAXUONGCAOCAP" tren anh cu cua chinh website HLB ma khong lam nhoe (nguoi dung chot 24/12/2026).

Watermark nay co dinh co chu, nam giua anh va trong suot mot phan: anh_thay = s * anh_goc + b. Bang s, b tung diem anh
(tools/watermark_hlb.npz) uoc luong tu 118 anh cu tren website, nen tinh nguoc lai duoc anh goc thay vi boi lap bang mau xung quanh.
Chi dung cho watermark cua HLB, tren anh goc tai tu website (chua doi kich thuoc, chua cat). Watermark ben khac: khong dung.

Cach dung:
  python tools/xoa_watermark.py <anh goc> <file_ra.jpg|png> [--vung x,y,rong,cao] [--khung 820x615] [--so-sanh <file.png>]
    --vung      cat vung (px tren anh goc) sau khi go
    --khung     phong vua khung, them nen trang cho du, luu JPG toi da 200 KB
    --so-sanh   luu anh truoc | sau vung watermark phong 2 lan, de xem bang Read

Can: python -m pip install opencv-python-headless numpy pillow
"""
import argparse
import functools
import os
import sys

try:
    import cv2
    import numpy as np
except ImportError:
    sys.exit("Thiếu thư viện: python -m pip install opencv-python-headless numpy pillow")

BANG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "watermark_hlb.npz")
MAX_KB = 200
CHUA_CO = 0.93  # do gon sau khi go / truoc khi go; anh co watermark 0,47-0,86, anh khong co thi tren 1


def doc(path):
    img = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR)  # duong dan co dau tieng Viet
    if img is None:
        sys.exit("Không đọc được ảnh: " + path)
    return img


def luu(path, img):
    from PIL import Image
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    im = Image.fromarray(img[..., ::-1])
    if not path.lower().endswith((".jpg", ".jpeg")):
        im.save(path)
        return
    for q in range(90, 39, -4):
        im.save(path, "JPEG", quality=q, optimize=True, progressive=True)
        if os.path.getsize(path) // 1024 <= MAX_KB:
            return
    sys.exit("Ảnh vẫn quá %d KB, chọn vùng nhỏ hơn" % MAX_KB)


@functools.lru_cache(maxsize=1)
def bang_watermark():
    with np.load(BANG) as z:
        return z["s"].astype(np.float32), z["b"].astype(np.float32)


def lop(h, w, dx, dy):
    s, b = bang_watermark()
    m = np.float32([[1, 0, w // 2 - s.shape[1] // 2 + dx], [0, 1, h // 2 - s.shape[0] // 2 + dy]])
    return (cv2.warpAffine(s, m, (w, h), flags=cv2.INTER_LINEAR, borderValue=1),
            cv2.warpAffine(b, m, (w, h), flags=cv2.INTER_LINEAR, borderValue=0))


def nguoc(o, s, b):
    return np.clip((o - b[..., None]) / np.maximum(s, 0.18)[..., None], 0, 255)


def do_gon(img, h):
    g = img[max(0, h // 2 - 20):h // 2 + 20].mean(2)
    return float(np.minimum(np.abs(cv2.Laplacian(g, cv2.CV_32F)), 60).mean())


def go(img):
    """Tra ve (anh da go, ty le do gon). Ty le tren CHUA_CO: khong thay watermark HLB, khong dung ket qua."""
    h, w = img.shape[:2]
    o = img.astype(np.float32)
    # Anh rong/cao le: watermark lech toi 1 px so voi tam, do lai vi tri
    diem, dx, dy = min((do_gon(nguoc(o, *lop(h, w, x, y)), h), x, y) for x in range(-3, 4) for y in range(-3, 4))
    s, b = lop(h, w, dx, dy)
    r = nguoc(o, s, b).astype(np.uint8)
    r = cv2.inpaint(r, (s < 0.24).astype(np.uint8), 2, cv2.INPAINT_TELEA)  # vai diem gan nhu duc
    mem = cv2.fastNlMeansDenoisingColored(cv2.medianBlur(r, 3), None, 6, 12, 3, 15)
    a = cv2.GaussianBlur(np.clip((1 - s) * 1.5, 0, 1), (0, 0), 0.8)[..., None]
    r = r * (1 - a) + mem * a
    # Nen trang tinh: con bong chu rat mo, dua ve dung mau nen
    vung = cv2.dilate((s < 0.98).astype(np.uint8), np.ones((5, 5), np.uint8))[..., None] > 0
    nen = cv2.medianBlur(r.astype(np.uint8), 31).astype(np.float32)
    phang = (nen.min(2) >= 244) & (np.abs(r - nen).max(2) < 16)
    r = np.where(vung & phang[..., None], nen, r)
    return r.astype(np.uint8), diem / max(do_gon(o, h), 1e-3)


def vao_khung(img, rong, cao):
    h, w = img.shape[:2]
    f = min(rong / w, cao / h)
    n = cv2.resize(img, (round(w * f), round(h * f)), interpolation=cv2.INTER_LANCZOS4 if f > 1 else cv2.INTER_AREA)
    ra = np.full((cao, rong, 3), 255, np.uint8)
    y, x = (cao - n.shape[0]) // 2, (rong - n.shape[1]) // 2
    ra[y:y + n.shape[0], x:x + n.shape[1]] = n
    return ra, f


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("src")
    p.add_argument("out")
    p.add_argument("--vung")
    p.add_argument("--khung")
    p.add_argument("--so-sanh")
    a = p.parse_args()
    goc = doc(a.src)
    h, w = goc.shape[:2]
    sach, ty_le = go(goc)
    if ty_le > CHUA_CO:
        sys.exit("Không thấy watermark HLB giữa ảnh (tỷ lệ %.2f). Cần đúng ảnh gốc tải từ website, chưa cắt, chưa đổi kích thước." % ty_le)
    if a.so_sanh:
        y, x = slice(max(0, h // 2 - 70), h // 2 + 70), slice(max(0, w // 2 - 210), w // 2 + 210)
        luu(a.so_sanh, cv2.resize(np.vstack([goc[y, x], sach[y, x]]), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
    if a.vung:
        x, y, r, c = (int(v) for v in a.vung.split(","))
        if min(x, y) < 0 or min(r, c) < 1 or x + r > w or y + c > h:
            sys.exit("Vùng cắt %s vượt ảnh gốc %d x %d" % (a.vung, w, h))
        sach = sach[y:y + c, x:x + r]
    if a.khung:
        rong, cao = (int(v) for v in a.khung.lower().split("x"))
        sach, f = vao_khung(sach, rong, cao)
        if f > 1:
            print("Phóng %.2f lần: ảnh hơi mềm, ghi vào --ghi-chu-duoi-anh nếu thấy rõ" % f)
    luu(a.out, sach)
    print("Đã gỡ watermark: %s (%d x %d, %d KB)" % (a.out, sach.shape[1], sach.shape[0], os.path.getsize(a.out) // 1024))


if __name__ == "__main__":
    main()

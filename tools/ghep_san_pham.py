"""Xoa nen anh san pham that roi ghep de len anh khong gian that (nguoi dung chot 25/12/2026, mau: den pha 200W + san pickleball).

Nen giu net, khung 820 x 615, den rong khoang 1/3 anh o goc duoi trong nhat. Day la anh minh hoa "goi y dung cho", khong phai
anh lap dat: khong dat den len tran, cot, tuong cho giong da lap.

Cach dung:
  python tools/ghep_san_pham.py <anh san pham> <anh nen> <file_ra.jpg> [--vung x,y,rong,cao] [--vi-tri tu-dong|trai|phai|x,y]
                                [--rong 0.33] [--nguong 14] [--lo x,y ...] [--xem-tach <file.png>]
    --vung      vung lay tren anh nen (px anh goc); khong truyen thi tu cat 4:3, lay lech ve phia tren mot chut
    --vi-tri    goc dat den; tu-dong chon goc duoi it chi tiet hon. x,y: goc trai tren cua den tren anh 820 x 615
    --rong      be rong den so voi be rong anh (0.2-0.45)
    --nguong    do khac mau voi nen de tinh la san pham (tang khi con bong do, giam khi den trang bi khuyet)
    --lo        diem (px anh san pham goc) nam trong khe kin con nen, vi du giua quai treo; truyen duoc nhieu diem
    --xem-tach  luu anh goc | anh da tach tren nen xanh, de xem bang Read

Anh san pham: PNG trong suot dung luon; JPG, PNG, WebP nen tron mot mau (trang, xam) thi tu tach. Nen phuc tap: bao loi.
Can: python -m pip install opencv-python-headless numpy pillow
"""
import argparse
import os
import sys

import xoa_watermark  # doc, luu anh; tu bao khi thieu thu vien
import cv2
import numpy as np

for luong in (sys.stdout, sys.stderr):
    luong.reconfigure(encoding="utf-8", errors="replace")

RONG, CAO = 820, 615
LE = 16           # khoang cach tu den toi mep anh
CAO_TOI_DA = 0.45  # chieu cao den so voi anh


def so_nguyen(chuoi, n, ten):
    try:
        v = [int(x) for x in chuoi.split(",")]
    except ValueError:
        v = []
    if len(v) != n:
        sys.exit("%s phải là %d số nguyên, cách nhau bằng dấu phẩy" % (ten, n))
    return v


def doc_san_pham(path):
    """Tra ve (mau BGR float, alpha 0-1 hoac None khi anh khong trong suot)."""
    img = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_UNCHANGED)
    if img is None:
        sys.exit("Không đọc được ảnh: " + path)
    if img.dtype == np.uint16:
        img = (img // 257).astype(np.uint8)
    if img.ndim == 3 and img.shape[2] == 4 and (img[..., 3] < 250).mean() > 0.02:
        return img[..., :3].astype(np.float32), img[..., 3].astype(np.float32) / 255
    return xoa_watermark.doc(path).astype(np.float32), None


def tach_nen(img, nguong, lo):
    h, w = img.shape[:2]
    vien = np.concatenate([img[:3].reshape(-1, 3), img[-3:].reshape(-1, 3), img[:, :3].reshape(-1, 3), img[:, -3:].reshape(-1, 3)])
    nen = np.median(vien, axis=0)
    if (np.abs(vien - nen).max(1) > nguong).mean() > 0.1:
        sys.exit("Nền ảnh sản phẩm không trơn một màu, không tách được sạch. Chọn ảnh nền trắng hoặc PNG trong suốt")
    kc = np.abs(img - nen).max(2)
    giong = (kc <= nguong).astype(np.uint8)
    _, nhan = cv2.connectedComponents(giong, connectivity=4)
    giu = set(np.unique(np.concatenate([nhan[0], nhan[-1], nhan[:, 0], nhan[:, -1]])))
    for x, y in lo:
        if not (0 <= x < w and 0 <= y < h) or not giong[y, x]:
            sys.exit("--lo %d,%d không nằm trên màu nền" % (x, y))
        giu.add(nhan[y, x])
    giu.discard(0)
    vat = (~np.isin(nhan, list(giu))).astype(np.uint8)
    # vung kin trung mau nen: co the la khe giua quai treo, cung co the la chi tiet trang tren den, de nguoi xem quyet dinh
    n, nhan_kin, tk, _ = cv2.connectedComponentsWithStats(((kc <= 4) & (vat > 0)).astype(np.uint8), connectivity=4)
    kin = sorted((i for i in range(1, n) if tk[i, cv2.CC_STAT_AREA] >= 0.0006 * h * w), key=lambda i: -tk[i, cv2.CC_STAT_AREA])
    for i in kin[:8]:
        y, x = np.unravel_index(cv2.distanceTransform((nhan_kin == i).astype(np.uint8), cv2.DIST_L2, 5).argmax(), (h, w))
        print("Vùng kín cùng màu nền, %d px. Nếu là khe hở (quai treo, móc) thì chạy lại thêm --lo %d,%d" % (tk[i, cv2.CC_STAT_AREA], x, y))
    vat = cv2.morphologyEx(vat, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, nhan, tk, _ = cv2.connectedComponentsWithStats(vat)
    if n < 2:
        sys.exit("Không thấy sản phẩm trên nền, giảm --nguong")
    to = tk[1:, cv2.CC_STAT_AREA].max()
    vat = np.isin(nhan, [i for i in range(1, n) if tk[i, cv2.CC_STAT_AREA] >= 0.01 * to]).astype(np.uint8)
    # vien: mau pha giua den va nen, tinh nguoc do phu tu mau trong than den de khong con vien trang
    loi = cv2.erode(vat, np.ones((3, 3), np.uint8), iterations=2)
    if not loi.any():
        sys.exit("Sản phẩm quá nhỏ trong ảnh, chọn ảnh lớn hơn")
    _, gan = cv2.distanceTransformWithLabels(1 - loi, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.nonzero(loi)
    bang = np.zeros((gan.max() + 1, 3), np.float32)
    bang[gan[ys, xs]] = img[ys, xs]
    trong = bang[gan]
    kc_trong = np.abs(trong - nen).max(2)
    phu = np.where(kc_trong > 60, np.clip(kc / np.maximum(kc_trong, 1), 0, 1), 1.0)
    mem = cv2.GaussianBlur(vat.astype(np.float32), (0, 0), 0.7)
    alpha = np.where(loi > 0, 1.0, np.minimum(phu, mem) * vat).astype(np.float32)
    mau = np.where(loi[..., None] > 0, img, trong)
    return mau, alpha


def cat_nen(img, vung):
    h, w = img.shape[:2]
    if vung:
        x, y, rw, rh = so_nguyen(vung, 4, "--vung")
        if x < 0 or y < 0 or rw <= 0 or rh <= 0 or x + rw > w or y + rh > h:
            sys.exit("--vung vượt ảnh nền %d x %d" % (w, h))
        img = img[y:y + rh, x:x + rw]
        h, w = img.shape[:2]
    if w * CAO > h * RONG:
        rw = round(h * RONG / CAO)
        img = img[:, (w - rw) // 2:(w - rw) // 2 + rw]
    else:
        rh = round(w * CAO / RONG)
        y = round((h - rh) * 0.4)
        img = img[y:y + rh]
    if img.shape[1] < 800:
        sys.exit("Vùng nền chỉ rộng %d px sau khi cắt 4:3, cần từ 800 px. Chọn ảnh nền lớn hơn" % img.shape[1])
    return cv2.resize(img, (RONG, CAO), interpolation=cv2.INTER_AREA)


def chon_goc(nen, w, h):
    """Goc duoi it chi tiet hon (it vat the, nguoi bi che hon)."""
    canh = cv2.Canny(nen, 60, 160)
    y = CAO - h - LE
    diem = {ten: canh[y:y + h, x:x + w].mean() for ten, x in (("trái", LE), ("phải", RONG - w - LE))}
    ten = min(diem, key=diem.get)
    print("Góc dưới bên %s trống hơn (mật độ chi tiết trái %.0f, phải %.0f)" % (ten, diem["trái"], diem["phải"]))
    return (LE if ten == "trái" else RONG - w - LE), y


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("san_pham")
    p.add_argument("nen")
    p.add_argument("ra")
    p.add_argument("--vung")
    p.add_argument("--vi-tri", default="tu-dong")
    p.add_argument("--rong", type=float, default=0.33)
    p.add_argument("--nguong", type=int, default=14)
    p.add_argument("--lo", action="append", default=[])
    p.add_argument("--xem-tach")
    a = p.parse_args()
    if not a.ra.lower().endswith(".jpg"):
        sys.exit("File ra phải có đuôi .jpg")
    if not 0.2 <= a.rong <= 0.45:
        sys.exit("--rong từ 0.2 đến 0.45")

    goc, alpha = doc_san_pham(a.san_pham)
    if alpha is None:
        mau, alpha = tach_nen(goc, a.nguong, [so_nguyen(v, 2, "--lo") for v in a.lo])
    else:
        mau = goc
    ys, xs = np.nonzero(alpha > 0.05)
    if not len(ys):
        sys.exit("Ảnh sản phẩm trong suốt hoàn toàn")
    if a.xem_tach:
        al = alpha[..., None]
        xanh = np.full_like(mau, (90, 150, 40))
        cv2.imencode(".png", np.hstack([goc, mau * al + xanh * (1 - al)]).astype(np.uint8))[1].tofile(a.xem_tach)
    mep = {"trên": alpha[0], "dưới": alpha[-1], "trái": alpha[:, 0], "phải": alpha[:, -1]}
    cham = ["%s (%d px)" % (k, (v > 0.5).sum()) for k, v in mep.items() if (v > 0.5).sum() >= 3]
    if cham:
        print("CẢNH BÁO: sản phẩm chạm mép ảnh gốc ở phía %s, dây hoặc thân đèn có thể bị cắt cụt. Xem ảnh gốc: "
              "bị cụt thì chọn ảnh khác" % ", ".join(cham))
    o = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    mau, alpha = mau[o], alpha[o]
    h, w = alpha.shape
    ty = min(a.rong * RONG / w, CAO_TOI_DA * CAO / h)
    if ty > 1.5:
        sys.exit("Sản phẩm trong ảnh gốc chỉ %d x %d px, phải phóng %.1f lần sẽ mờ. Chọn ảnh sản phẩm lớn hơn" % (w, h, ty))
    if ty > 1:
        print("LƯU Ý: ảnh sản phẩm nhỏ (%d x %d px), phóng %.2f lần nên hơi mềm" % (w, h, ty))
    kt = (max(1, round(w * ty)), max(1, round(h * ty)))
    noi_suy = cv2.INTER_AREA if ty < 1 else cv2.INTER_CUBIC
    al = np.clip(cv2.resize(alpha, kt, interpolation=noi_suy), 0, 1)
    nhan = np.clip(cv2.resize(mau * alpha[..., None], kt, interpolation=noi_suy), 0, 255)  # nhan alpha truoc de vien khong lem

    nen = cat_nen(xoa_watermark.doc(a.nen), a.vung)
    if a.vi_tri == "tu-dong":
        x, y = chon_goc(nen, *kt)
    elif a.vi_tri in ("trai", "phai"):
        x, y = (LE if a.vi_tri == "trai" else RONG - kt[0] - LE), CAO - kt[1] - LE
    else:
        x, y = so_nguyen(a.vi_tri, 2, "--vi-tri")
        if x < 0 or y < 0 or x + kt[0] > RONG or y + kt[1] > CAO:
            sys.exit("--vi-tri làm đèn (%d x %d px) tràn khỏi ảnh" % kt)
    nen = nen.astype(np.float32)
    lop_al = np.zeros((CAO, RONG), np.float32)
    lop_mau = np.zeros((CAO, RONG, 3), np.float32)
    lop_al[y:y + kt[1], x:x + kt[0]] = al
    lop_mau[y:y + kt[1], x:x + kt[0]] = nhan
    bong = cv2.GaussianBlur(cv2.warpAffine(lop_al, np.float32([[1, 0, 7], [0, 1, 8]]), (RONG, CAO)), (0, 0), 9)[..., None]
    lop_al = lop_al[..., None]
    lop_mau = lop_mau * 0.97 + nen.mean((0, 1)) * lop_al * 0.03  # am rat nhe mau khong gian, khong doi mau san pham
    ra = nen * (1 - 0.45 * bong) * (1 - lop_al) + lop_mau
    xoa_watermark.luu(a.ra, np.clip(ra, 0, 255).astype(np.uint8))
    print("Đã lưu %s: %d x %d, %d KB, đèn %d x %d px tại %d,%d" % (a.ra, RONG, CAO, os.path.getsize(a.ra) // 1024, *kt, x, y))


if __name__ == "__main__":
    main()

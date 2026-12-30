"""Lay anh dang cong khai tren cac trang Facebook nguoi dung chon (nguoi dung chot 30/12/2026).
Chi dung trang co trong anh/trang_facebook.json; khong tim rong tren Facebook.

Cach dung:
  python tools/anh_facebook.py trang
        # in danh sach trang duoc dung
  python tools/anh_facebook.py them-trang <link trang> --ten "<ten trang>" --quyen hlb|da-xin-phep --ghi-chu "<ai xac nhan, ngay>"
        # chi chay khi nguoi dung da chon trang do trong chat hoac tren bang. hlb: trang cua HLB, HALEDCO (chu thich khong ghi nguon)
  python tools/anh_facebook.py tim "<tu khoa>" [--trang <trang>] [--so 10]
        # Google Hinh anh (SerpApi, SERPAPI_KEY) trong cac trang do; in link bai dang, video, so anh ngang du lon
  python tools/anh_facebook.py lay <link bai dang | link trang> [<link 2>...] --bai <file_bai.md> [--so 24] [--ca-doc]
        # tai anh co goc rong tu 800 px; mac dinh chi anh ngang, --ca-doc lay ca anh vuong, doc.
        # xuat bang-xem.jpg va anh.json trong anh/<ten bai>/_goc/facebook-<id>/

Bai dang tra ve ca anh cua vai bai khac cung trang. Video tren trang: anh_video.py khung <link video>.
Chon anh xong: tao_anh.py chuan-hoa, roi tao_anh.py ghi ... --nguon facebook --url-nguon <link bai dang> --nganh <ma>.
Chi doc noi dung cong khai, khong dang nhap, khong dung cookie cua nguoi dung. Facebook doi dang nhap thi bo qua.
"""
import argparse
import html
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tien_ich  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DANH_SACH = os.path.join(ROOT, "anh", "trang_facebook.json")
QUYEN = {"hlb": "trang của HLB, HALEDCO", "da-xin-phep": "chủ trang đã đồng ý"}
RONG_MIN = 800
NGANG = 1.15  # rong / cao tu muc nay la anh ngang
KHONG_PHAI_TRANG = {"watch", "reel", "reels", "groups", "photo", "photo.php", "permalink.php", "story.php", "share", "events",
                    "marketplace", "profile.php", "pages", "people", "login", "hashtag", "media", "videos", "posts"}
# Facebook chi tra trang day du cho trinh duyet
TRINH_DUYET = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def doc_trang():
    if not os.path.isfile(DANH_SACH):
        return []
    with open(DANH_SACH, encoding="utf-8") as f:
        return json.load(f)["trang"]


def ma_trang(link):
    """Ten trang trong link Facebook (hoac ten tran); link khong chua ten trang thi "". """
    link = link.strip()
    if re.fullmatch(r"[\w.-]+", link):
        return link.lower()
    p = urllib.parse.urlparse(link)
    if not re.fullmatch(r"(?:[\w-]+\.)?facebook\.com", (p.netloc or "").lower()):
        return ""
    dau = p.path.strip("/").split("/")[0].lower()
    return "" if dau in KHONG_PHAI_TRANG else dau


def trang_cua(link):
    """Muc trong danh sach ung voi link, None neu trang chua duoc chon."""
    ma = ma_trang(link)
    return next((t for t in doc_trang() if ma and t["trang"].lower() == ma), None)


def bat_buoc_trang(link):
    t = trang_cua(link)
    if not t:
        sys.exit("Trang của link %s chưa có trong danh sách người dùng chọn (anh_facebook.py trang). Chỉ lấy từ link có dạng "
                 "https://www.facebook.com/<trang>/..., trang mới phải do người dùng chọn" % link)
    return t


def tim_google(tu_khoa, trang):
    """Google Hinh anh, moi trang mot luot tim (gop nhieu site: bang OR thi Google bo sot trang)."""
    from concurrent.futures import ThreadPoolExecutor
    key = tien_ich.bien_moi_truong("SERPAPI_KEY")
    if not key:
        sys.exit("Thiếu biến môi trường SERPAPI_KEY")

    def mot_trang(t):
        url = "https://serpapi.com/search.json?" + urllib.parse.urlencode({
            "engine": "google_images", "q": "site:facebook.com/%s %s" % (t, tu_khoa), "hl": "vi", "gl": "vn", "api_key": key})
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "HLB-anh/1.0"}), timeout=60) as r:
                data = json.loads(r.read())
        except OSError as e:
            return t, [], str(e)
        loi = data.get("error") or ""
        return t, data.get("images_results", []), "" if "hasn't returned any results" in loi else loi
    ra, hong = [], 0
    with ThreadPoolExecutor(5) as pool:
        for t, ds, loi in pool.map(mot_trang, trang):
            ra += ds
            if loi:
                hong += 1
                print("CẢNH BÁO: tìm trên trang %s lỗi: %s" % (t, loi))
    if hong == len(trang):
        sys.exit("SerpApi lỗi ở mọi trang")
    return ra


def gom(ket_qua, trang):
    """Gom anh theo bai dang: [{link, tieu_de, video, tong, ngang, lon}], bai nhieu anh ngang len dau."""
    ds = {}
    for x in ket_qua:
        link = (x.get("link") or "").split("?")[0]
        if ma_trang(link) not in trang:
            continue
        b = ds.setdefault(link, {"link": link, "tieu_de": x.get("title") or "", "video": "/videos/" in link, "tong": 0,
                                 "ngang": 0, "lon": ""})
        w, h = x.get("original_width") or 0, x.get("original_height") or 0
        b["tong"] += 1
        if w >= RONG_MIN and h and w / h >= NGANG:
            b["ngang"] += 1
            if not b["lon"] or w > int(b["lon"].split("x")[0]):
                b["lon"] = "%dx%d" % (w, h)
    return sorted(ds.values(), key=lambda b: (-b["ngang"], -b["tong"]))


def cac_trang(chon=None):
    ds = [bat_buoc_trang(chon)] if chon else doc_trang()
    if not ds:
        sys.exit("Chưa có trang Facebook nào trong danh sách. Hỏi người dùng link trang được phép dùng")
    return [t["trang"].lower() for t in ds]


def tim(args):
    trang = cac_trang(args.trang)
    ds = gom(tim_google(args.tu_khoa, trang), trang)
    if not ds:
        sys.exit("Google không thấy ảnh cho \"%s\" trên %d trang đã chọn. Đổi từ khóa, hoặc lay thẳng link trang: %s"
                 % (args.tu_khoa, len(trang), ", ".join("https://www.facebook.com/%s" % t for t in trang)))
    for i, b in enumerate(ds[:args.so], 1):
        print("%d. [%s] %s\n   %d ảnh, %d ảnh ngang từ %d px%s\n   %s" % (
            i, "video" if b["video"] else "ảnh", b["tieu_de"], b["tong"], b["ngang"], RONG_MIN,
            ", lớn nhất %s" % b["lon"] if b["lon"] else "", b["link"]))


def link_anh(trang_html):
    """Link anh bai dang trong ma trang, moi anh mot link co lon nhat. Bo anh dai dien, bieu tuong."""
    s = trang_html.replace("\\/", "/")
    lon = {}
    for m in re.finditer(r'https://scontent[^"\s\\]+?/t(?:39\.30808|51\.[\d-]+)-6/(?:[^"\s\\]|\\u[0-9a-fA-F]{4})+', s):
        u = html.unescape(re.sub(r"\\u([0-9a-fA-F]{4})", lambda k: chr(int(k[1], 16)), m[0]))
        ctp = re.search(r"[?&_]ctp=[ps](\d+)", u) or re.search(r"[?&_=][ps](\d{2,4})x\d+", u)
        co = int(ctp[1]) if ctp else 99999  # khong co ctp: anh co goc
        ten = u.split("?")[0].rsplit("/", 1)[-1]
        if ten not in lon or co > lon[ten][0]:
            lon[ten] = (co, u)
    return [u for _, u in lon.values()]


def doc_bai_dang(link, lan=3):
    """Facebook co luc chi tra khung trang rong: doc lai vai lan, giu ban nhieu anh nhat."""
    ra = []
    for i in range(lan):
        q = urllib.request.Request(link, headers={"User-Agent": TRINH_DUYET, "Accept": "text/html", "Accept-Language": "vi",
                                                  "Sec-Fetch-Mode": "navigate"})
        with urllib.request.urlopen(q, timeout=30) as r:
            moi = link_anh(r.read().decode("utf-8", "replace"))
        ra = max(ra, moi, key=len)
        if len(ra) >= 3:
            break
        time.sleep(2)
    return ra


def lay(args):
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image
    import anh_video
    for link in args.link:
        bat_buoc_trang(link)
    loi = 0
    for link in args.link:
        t = trang_cua(link)
        try:
            ds = doc_bai_dang(link)
        except OSError as e:
            print("Không mở được %s: %s" % (link, e))
            loi += 1
            continue
        ma = re.findall(r"\d{8,}", link)
        out = os.path.join(anh_video.thu_muc_bai(args.bai), "_goc", "facebook-" + (ma[-1] if ma else t["trang"]))
        os.makedirs(out, exist_ok=True)

        def tai(u):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": TRINH_DUYET}), timeout=30) as r:
                    im = Image.open(io.BytesIO(r.read())).convert("RGB")
                return im, u
            except (OSError, ValueError) as e:
                return None, e
        giu, bo = [], {"lỗi tải": 0, "nhỏ": 0, "không ngang": 0, "trùng": 0}
        with ThreadPoolExecutor(6) as pool:
            for im, u in pool.map(tai, ds[:args.so * 3]):
                if im is None:
                    bo["lỗi tải"] += 1
                elif im.width < RONG_MIN:
                    bo["nhỏ"] += 1
                elif im.width / im.height < NGANG and not args.ca_doc:
                    bo["không ngang"] += 1
                elif len(giu) < args.so:
                    f = os.path.join(out, "anh-%02d.jpg" % (len(giu) + 1))
                    im.save(f, quality=95)
                    h = anh_video.dhash(f)
                    if any(anh_video.khoang_cach(h, g["hash"]) <= 4 for g in giu):
                        bo["trùng"] += 1
                        os.remove(f)
                        continue
                    giu.append({"so": len(giu) + 1, "file": os.path.relpath(f, ROOT).replace("\\", "/"), "t": 0, "rong": im.width,
                                "cao": im.height, "hash": h})
        ly_do = ", ".join("%s %d" % kv for kv in bo.items() if kv[1]) or "không"
        if not giu:
            print("%s: không có ảnh dùng được (thấy %d ảnh, bỏ: %s)" % (link, len(ds), ly_do))
            loi += 1
            continue
        anh_video.bang_xem(giu, os.path.join(out, "bang-xem.jpg"))
        with open(os.path.join(out, "anh.json"), "w", encoding="utf-8") as f:
            json.dump({"nguon": link, "trang": t["trang"], "ten_trang": t["ten"], "quyen": t["quyen"],
                       "anh": [{k: g[k] for k in ("so", "file", "rong", "cao")} for g in giu]}, f, ensure_ascii=False, indent=2)
        print("%s (%s): giữ %d ảnh, bỏ: %s\n   Bảng xem: %s (Read để chọn)" % (
            t["ten"], QUYEN[t["quyen"]], len(giu), ly_do, os.path.relpath(os.path.join(out, "bang-xem.jpg"), ROOT)))
    if loi == len(args.link):
        sys.exit(1)


def in_trang(_args):
    ds = doc_trang()
    for t in ds:
        print("- %s: https://www.facebook.com/%s (%s; %s)" % (t["ten"], t["trang"], QUYEN[t["quyen"]], t["ghi_chu"]))
    if not ds:
        print("Chưa có trang nào")


def them_trang(args):
    ma = ma_trang(args.link)
    if not ma:
        sys.exit("Không đọc được tên trang trong link %s (cần dạng https://www.facebook.com/<trang>)" % args.link)
    if not args.ten.strip() or not args.ghi_chu.strip():
        sys.exit("--ten và --ghi-chu không được trống")
    ds = [t for t in doc_trang() if t["trang"].lower() != ma]
    ds.append({"trang": ma, "ten": args.ten.strip(), "quyen": args.quyen, "ghi_chu": args.ghi_chu.strip()})
    with open(DANH_SACH, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"trang": ds}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("Đã thêm trang %s (%d trang)" % (ma, len(ds)))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("trang").set_defaults(func=in_trang)
    p = sub.add_parser("them-trang"); p.add_argument("link"); p.add_argument("--ten", required=True)
    p.add_argument("--quyen", choices=tuple(QUYEN), required=True); p.add_argument("--ghi-chu", required=True)
    p.set_defaults(func=them_trang)
    p = sub.add_parser("tim"); p.add_argument("tu_khoa"); p.add_argument("--trang"); p.add_argument("--so", type=int, default=10)
    p.set_defaults(func=tim)
    p = sub.add_parser("lay"); p.add_argument("link", nargs="+"); p.add_argument("--bai", required=True)
    p.add_argument("--so", type=int, default=24); p.add_argument("--ca-doc", action="store_true"); p.set_defaults(func=lay)
    for _sp in sub.choices.values():
        _sp.allow_abbrev = False
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

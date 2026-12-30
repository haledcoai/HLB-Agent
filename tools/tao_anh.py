"""Quan ly anh cho bai viet: doc cac cho [ANH: ...] trong bai kem ngu canh doan van, tai anh san pham that,
chuan hoa anh, ghi danh sach anh de wp_draft.py chen vao ban nhap.

Cach dung:
  python tools/tao_anh.py liet-ke <file_bai.md>                  # cac cho [ANH], ngu canh, trang thai
  python tools/tao_anh.py phan-loai <file_bai.md>                # goi y nguon cho tung cho [ANH], doi chieu CSV san pham
  python tools/tao_anh.py san-pham <slug>                        # anh that cua san pham tren website
  python tools/tao_anh.py anh-bai-cu <file_bai.md | DM_<slug>.md | ID bai>  # anh trong bai cu, noi dung cu danh muc (chon o outline)
  python tools/tao_anh.py tai <url> <file_ra>                    # tai mot anh ve may
  python tools/tao_anh.py chuan-hoa <file_vao> <file_ra.jpg> [--cat] [--vung x,y,rong,cao]
                                                                 # --vung: cat vung (px tren anh goc) truoc khi doi ve 820 px
  python tools/tao_anh.py ghi <file_bai.md> --ten <ten file trong [ANH]> --file <anh.jpg> --nguon python|website|nguoi-dung|video|facebook|nha-san-xuat
                         [--kieu so-do|ghep-anh-that]                 # bat buoc voi anh python
                         --alt "..." --chu-thich "..." --khop-ngu-canh "<doan van can gi, anh cho thay gi>" --mo-ta-media "..."
                         [--url-website URL] [--media-id ID] [--dai-dien] [--ghi-chu "..."] [--tac-gia "..."]
                                                                 # alt, chu thich, mo ta Media do agent viet theo noi dung anh that
                                                                 # va ngu canh doan van (nguoi dung chot 01/12/2026)
                         [--url-nguon <link video co moc thoi gian> --kenh "<ten kenh>" --nen youtube|tiktok|facebook|instagram]
                                                                 # anh video bat buoc --url-nguon, --kenh, --nen (tools/anh_video.py)
                         [--nganh <ma nganh>]                    # bat buoc voi anh video canh nha xuong (lenh nganh)
                         [--ma-san-pham "<ma>"]                  # cho dung lai anh dung ma san pham da co o bai khac
                         [--da-thu-video "<tu khoa; ket qua>"]   # cho canh khong gian, lap dat ma lay anh cu, anh Media
  python tools/tao_anh.py nganh [--bai <file_bai.md>]            # nganh nao it bai dung nhat, tu khoa tim video tung nganh
  python tools/tao_anh.py sua-chu <file_bai.md> --ten <ten> --alt "..." --chu-thich "..."   # chi sua chu, giu trang thai duyet
  python tools/tao_anh.py kiem <file_bai.md> [--khong-web]       # du anh, dung chuan, alt hop le, ten anh khong trung slug
  python tools/tao_anh.py duyet <file_bai.md> --ten <ten file> --trang-thai duyet|lam_lai|loai_bo|cho_duyet [--ghi-chu "..."]
                                                                 # chep quyet dinh tu trang Duyet anh HLB vao anh.json

wp_draft.py chi chen anh co trang_thai "duyet"; anh chua duyet duoc xu ly nhu anh thieu.
Anh "loai_bo" (nguoi dung bam Loai bo anh tren bang, chot 25/11/2026): giu dong [ANH] trong bai (phieu duyet con hieu luc),
wp_draft.py bo han cho anh do va chu thich khi dang nhap, kiem tinh la da xu ly, liet-ke/phan-loai bo qua, khong tao anh thay the.

Chuan anh tao ra (nguoi dung chot 21/10/2026): JPG, rong 800-850 px (mac dinh 820), cao 400-800 px,
toi da 200 KB (chot 16/11/2026), ten file dung nhu goi y trong [ANH].
Ten anh (bo .jpg) khong duoc trung slug cua bai dang viet, cung khong trung slug bai, trang, san pham, danh muc
hay anh da co tren website. WordPress tao trang dinh kem (attachment) theo ten file; trung slug thi link bai
co the bi chuyen huong sang trang anh hoac file anh. Anh nguon website dung lai URL co san tren website, khong ap chuan nay.
Anh luu o anh/<ten bai>/, danh sach o anh/<ten bai>/anh.json. File bai .md khong bi sua,
nen phieu duyet khong mat hieu luc khi them anh. Script nay khong tai gi len website.
"""
import argparse
import glob
import json
import os
import re
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duong_dan  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://denlednhaxuongcaocap.com"
IMAGE = re.compile(r"\[ẢNH:([^\]]*)\]")
NGUON = ("python", "website", "nguoi-dung", "video", "facebook", "nha-san-xuat")
# Anh san pham tu trang chinh hang (nguoi dung chot 01/12/2026): duoc lay, cat ghep bo het logo, watermark, so dien thoai,
# website cua ben trung gian (nha phan phoi, dai ly, cua hang). Logo chinh hang tren than den giu duoc. Bat buoc --url-nguon, --tac-gia (ten hang).
# Python chi ve bieu do, so do, nhan thong so, cach doc IP, Ex (KIEU "so-do"; nguoi dung chot 25/12/2026, bo anh bang) hoac ghep tu anh that (KIEU "ghep-anh-that":
# luoi_san_pham, san_pham_va_khong_gian). Khong ve Python thay anh san pham hay canh that (nguoi dung chot 01/12/2026).
KIEU_PYTHON = ("so-do", "ghep-anh-that")
# Cho anh noi ve san pham: goi y nguon nha-san-xuat khi website HLB khong co model
SAN_PHAM = re.compile(r"model|mẫu đèn|HALEDCO|Rạng Đông|Philips|Điện Quang|Paragon|bóng|bộ đèn|máng đèn|đèn tròn|đèn thẳng|chụp|đầu cáp", re.I)
# Cho anh Python duoc ve (siet lai 25/12/2026): chu "nhan", "ky hieu", "quy trinh" dung mot minh chua du, vi "nhan hieu Philips",
# "nhan tren than den", "quy trinh lap den" can anh that. Nhan chi ve khi mo ta la nhan mau de giai thich.
CHO_SO_DO = re.compile(r"sơ đồ|biểu đồ|cách đọc|(?:ý nghĩa|giải thích|chú thích)[^.|]*(?:ký hiệu|nhãn|\bIP|\bEx\b|thông số)", re.I)
NHAN_MAU = re.compile(r"^\s*(?:ảnh )?(?:tem )?nhãn (?:mẫu|thông số|đèn|Ex\b|ký hiệu)", re.I)
ANH_CHUP = re.compile(r"trên thân|in trên|dán|gắn|chụp|cận cảnh", re.I)
CHO_BANG = re.compile(r"^\s*(?:ảnh )?bảng\b", re.I)  # bang viet thanh bang chu trong bai, khong lam anh (25/12/2026)
# Nguoi dung chot 30/11/2026: bo han lay anh kho (Unsplash, Pixabay, Pexels). Nguon "kho-anh" chi con o anh.json cu,
# kiem va wp_draft.py van doc duoc; khong ghi anh kho moi, khong dung lai anh kho cu.
# Anh cat tu video (tools/anh_video.py, chot 30/11/2026): chu thich ghi nguon anh (kenh, nen tang, link video)
NEN = {"youtube": "YouTube", "tiktok": "TikTok", "facebook": "Facebook", "instagram": "Instagram"}
RONG, MIN_RONG, MAX_RONG = 820, 800, 850
MIN_CAO, MAX_CAO = 400, 800
MAX_KB = 200  # nguoi dung chot 16/11/2026
# Anh ghep co o hoac nen cat tu video: bat buoc --nguon-video de chu thich ghi ten kenh nhu anh video (nguoi dung chot 25/12/2026)
CO_VIDEO = re.compile(r"youtu\.?be|tiktok\.com|facebook\.com|fb\.watch|instagram\.com|(?:khung|từ|nền) video", re.I)
GACH = re.compile("[\u2013\u2014]")


def co_nguon_ngoai(text):
    """Anh ghep co phan lay tu video hay Facebook cua ben khac (phai ghi nguon duoi anh); trang cua HLB, HALEDCO thi khong."""
    import anh_facebook
    return bool(CO_VIDEO.search(re.sub(r"https://(?:[\w-]+\.)?facebook\.com/\S+",
                                       lambda m: "" if anh_facebook.trang_hlb(m[0]) else m[0], text)))


MAX_ALT = 100  # nguoi dung chot 23/12/2026, truoc do 125
# Chu thich, alt (nguoi dung chot 23/12/2026, file 1 muc 7.3): chi CANH BAO, agent xem ngoai le trong quy_trinh/anh.md
MAX_TU_CHU_THICH = 20
TA_GOC_CHUP = re.compile(r"ô (?:bên )?(?:trái|phải)|bên (?:trái|phải) là|(?:nhìn|chụp) (?:nghiêng|thẳng|ngang|chéo|chếch|chính diện|"
                         r"từ)|góc (?:nhìn|chụp)|nền (?:trắng|xám)|hình dáng", re.I)
TU_TUYET_DOI = re.compile(r"100%|duy nhất|số 1(?![\d.,])|hoàn hảo|tốt nhất|rẻ nhất|hot nhất|hàng đầu|vượt trội|siêu sáng|"
                          r"đứng đầu|an toàn tuyệt đối", re.I)
# Anh khong trung giua cac bai (nguoi dung chot 30/12/2026): anh da dung o bai khac thi ghi bao loi, tru anh dung ma san pham
# (--ma-san-pham). So bang media, link nguon va dau van tay 256 bit: <= NGUONG_TRUNG la cung mot anh, <= NGUONG_GIONG chi nhac.
NGUONG_TRUNG, NGUONG_GIONG = 8, 16
GIAY_CUNG_CANH = 5  # hai khung cua cung mot video cach nhau khong qua ngan nay giay la cung canh
# Boi canh theo nganh (nguoi dung chot 30/12/2026): bai sau chon nganh it dung nhat. ma: (ten, tu khoa Viet, tu khoa Anh)
NGANH = {
    "co-khi": ("Cơ khí, gia công kim loại", "xưởng cơ khí gia công", "metal fabrication workshop"),
    "may": ("May mặc, dệt, da giày", "xưởng may công nghiệp", "garment factory sewing line"),
    "go": ("Gỗ, nội thất", "xưởng gỗ nội thất", "furniture woodworking factory"),
    "thuc-pham": ("Thực phẩm, đồ uống", "nhà máy chế biến thực phẩm", "food processing plant"),
    "kho-lanh": ("Kho lạnh, thủy sản", "kho lạnh công nghiệp", "cold storage warehouse"),
    "kho-hang": ("Kho hàng, logistics", "kho hàng kệ cao", "warehouse racking logistics"),
    "dien-tu": ("Điện tử, phòng sạch", "nhà máy lắp ráp điện tử", "electronics assembly factory"),
    "nhua-bao-bi": ("Nhựa, bao bì, in ấn", "nhà máy nhựa bao bì", "plastic packaging factory"),
    "o-to": ("Ô tô, xe máy, sửa chữa", "xưởng sửa chữa ô tô", "automotive workshop"),
    "vat-lieu": ("Vật liệu xây dựng, gạch, kính", "nhà máy gạch vật liệu xây dựng", "brick tile factory"),
    "hoa-chat": ("Hóa chất, sơn, xăng dầu", "nhà máy hóa chất sơn", "chemical paint plant"),
    "nong-san": ("Nông sản, thức ăn chăn nuôi", "nhà máy nông sản xay xát", "grain feed mill"),
    "ket-cau-thep": ("Dựng nhà xưởng, kết cấu thép", "thi công nhà xưởng khung thép", "steel structure building erection"),
}
# Cho anh canh that (khong gian, lap dat): thu video truoc, khong lay ngay anh cu
CANH = re.compile(r"toàn cảnh|không gian|bên trong|lắp đặt|thi công|đang lắp|đang sáng|nhà xưởng|nhà kho|kho hàng|nhà máy|xưởng", re.I)
ANH_CU = re.compile(r"bài cũ|media website|trong media|\bmedia (?:id )?\d+", re.I)
# Goi y nguon theo mo ta, thu tu uu tien tu tren xuong
GOI_Y = (("nguoi-dung", re.compile(r"công trình|dự án|thực tế|khách hàng|lắp đặt tại|đội thi công", re.I)),
         # Canh that: khung video (anh_video.py, chot 30/11/2026)
         ("facebook, video", CANH))


TEN_HOP_LE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.jpg$")
# Cac loai noi dung tren website co slug co the dung voi trang dinh kem cua anh
LOAI_SLUG = (("bài viết", "wp/v2/posts"), ("trang", "wp/v2/pages"), ("sản phẩm", "wp/v2/product"),
             ("ảnh", "wp/v2/media"), ("chuyên mục", "wp/v2/categories"), ("danh mục sản phẩm", "wp/v2/product_cat"))


def thu_muc(article):
    return os.path.join(ROOT, "anh", os.path.splitext(os.path.basename(article))[0])


def manifest_path(article):
    return os.path.join(thu_muc(article), "anh.json")


def doc_cho_anh(article):
    """Cac cho [ANH: noi dung | alt: ... | ten file: ...] trong phan B, theo thu tu, kem ngu canh:
    heading gan nhat va doan van ngay truoc, ngay sau cho anh."""
    with open(article, encoding="utf-8") as f:
        lines = f.read().splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("# B.")), 0)
    end = next((i for i, l in enumerate(lines) if l.startswith("# C.")), len(lines))
    out, heading = [], ""

    def doan(rng):
        for j in rng:
            s = lines[j].strip()
            if s and not s.startswith(("#", "[", "|", "---")):
                return IMAGE.sub("", s)
        return ""

    for i in range(start, end):
        line = lines[i]
        if re.match(r"^#{1,4} ", line) and not line.startswith("# B."):
            heading = line.lstrip("#").strip()
        for m in IMAGE.finditer(line):
            parts = [p.strip() for p in m.group(1).split("|")]
            item = {"mo_ta": parts[0], "alt": "", "ten": "", "heading": heading,
                    "doan_truoc": doan(range(i - 1, start, -1)), "doan_sau": doan(range(i + 1, end))}
            for p in parts[1:]:
                k, _, v = p.partition(":")
                if k.strip().lower() == "alt":
                    item["alt"] = v.strip()
                elif k.strip().lower() == "tên file":
                    item["ten"] = v.strip()
            out.append(item)
    return out


def slug_bai(article):
    """Slug cua bai, lay o dong '| Slug | ... |' trong phan A."""
    with open(article, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^\|\s*Slug\s*\|\s*([^|(]+)", line, re.I)
            if m:
                return m.group(1).strip().strip("`/").split("/")[-1]
            # File danh muc (DM_*.md) khong co dong Slug: lay slug tu dong '| Link danh muc | ... |'
            m = re.match(r"^\|\s*Link danh mục\s*\|\s*(\S+)", line, re.I)
            if m and m.group(1).startswith("http"):
                return m.group(1).strip().strip("`").rstrip("/").split("/")[-1]
    return ""


def bo_hau_to(slug):
    """WordPress them -2, -3 khi trung; so sanh ca ban da bo hau to so."""
    return re.sub(r"-\d+$", "", slug)


def tra_slug(goc, loai):
    """Noi dung loai (nhan, duong dan REST) co slug dung bang goc. None khi khong kiem tra duoc."""
    nhan, duong = loai
    try:
        data = json.loads(get("%s/wp-json/%s?slug=%s&_fields=id,slug,link" % (SITE, duong, urllib.parse.quote(goc)),
                              timeout=20))
    except Exception:
        return None
    return ["%s %s (ID %s)" % (nhan, d.get("link", ""), d.get("id")) for d in data if isinstance(d, dict)]


def slug_trung_website(ds_goc):
    """{goc: (danh sach trung, danh sach loai khong kiem tra duoc)} cho nhieu ten anh.
    Goi song song 4 luong (lan luot mat hon 2 phut cho 10 anh; nhieu luong hon thi website tu choi)."""
    from concurrent.futures import ThreadPoolExecutor
    cap = [(g, l) for g in ds_goc for l in LOAI_SLUG]
    with ThreadPoolExecutor(4) as ex:
        kq = list(ex.map(lambda x: tra_slug(*x), cap))
    out = {g: ([], []) for g in ds_goc}
    for (g, (nhan, _)), r in zip(cap, kq):
        if r is None:
            out[g][1].append(nhan)
        else:
            out[g][0].extend(r)
    return out


def doc_csv():
    """(ten san pham, url, ma model) tu file du_lieu_san_pham_*.csv moi nhat."""
    import csv
    import glob
    # sap theo ngay trong ten file (dd-mm-yyyy), sap theo chu thi 01-11 dung truoc 21-10
    found = sorted(glob.glob(os.path.join(ROOT, "du_lieu_san_pham_*.csv")), key=lambda f: re.findall(r"(\d{2})-(\d{2})-(\d{4})", f)[-1][::-1] if re.findall(r"(\d{2})-(\d{2})-(\d{4})", f) else ())
    if not found:
        return []
    with open(found[-1], encoding="utf-8-sig") as f:
        out = []
        for r in csv.DictReader(f):
            ma = r["name"].split()[-1] if r.get("name") else ""
            out.append((r.get("name", ""), r.get("url", ""), ma))
        return out


def doc_manifest(article):
    try:
        with open(manifest_path(article), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"bai": os.path.basename(article), "anh": []}


def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "HLB-anh/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def loi_chuan(path):
    """Danh sach loi so voi chuan anh tao ra."""
    from PIL import Image
    loi = []
    if not path.lower().endswith(".jpg"):
        loi.append("phải là file .jpg")
    with Image.open(path) as im:
        if im.format != "JPEG":
            loi.append("định dạng thật là %s, cần JPEG" % im.format)
        if not MIN_RONG <= im.width <= MAX_RONG:
            loi.append("rộng %d px, cần %d-%d px" % (im.width, MIN_RONG, MAX_RONG))
        if not MIN_CAO <= im.height <= MAX_CAO:
            loi.append("cao %d px, cần %d-%d px" % (im.height, MIN_CAO, MAX_CAO))
    if os.path.getsize(path) // 1024 > MAX_KB:
        loi.append("nặng %d KB, tối đa %d KB" % (os.path.getsize(path) // 1024, MAX_KB))
    return loi


# ---------- Lenh ----------

def da_loai_bo(article):
    """Ten file cac anh nguoi dung da loai bo tren bang (trang_thai loai_bo)."""
    return {a["ten"] for a in doc_manifest(article)["anh"] if a.get("trang_thai") == "loai_bo"}


def cho_can_anh(article):
    """Cac cho [ANH] con can anh: bo cho nguoi dung da loai bo."""
    bo = da_loai_bo(article)
    return [c for c in doc_cho_anh(article) if c["ten"] not in bo]


def link_media(media_id):
    """Link xem anh tren website (trang dinh kem): bang dieu phoi khong hien duoc anh ngoai nen dua link."""
    return "%s/?attachment_id=%s" % (SITE, media_id)


NGUON_DU_KIEN = re.compile(r"`?([a-z0-9][a-z0-9-]*\.jpg)`?\s*=\s*([^;\n]+)")


def nguon_du_kien(article):
    """Nguon anh nguoi viet ghi o phan C (Knowledge 9.5, chot 15/12/2026): `<ten file>.jpg = <nguon>`, moi cho mot dong
    (nhieu cho tren mot dong thi cach bang dau cham phay). Tra {ten: {"nguon", "media_id", "hang_khac", "kho"}}."""
    with open(article, encoding="utf-8") as f:
        text = f.read()
    i = text.find("\n# C.")
    out = {}
    for m in NGUON_DU_KIEN.finditer(text[i:] if i >= 0 else ""):
        ten, nguon = m.group(1), m.group(2).strip().rstrip(".")
        media = re.search(r"ảnh bài cũ media (\d+)", nguon, re.I)
        out.setdefault(ten, {"nguon": nguon, "media_id": media.group(1) if media else "",
                             "hang_khac": bool(re.search(r"hãng khác", nguon, re.I)),
                             "kho": bool(re.search(r"khó có ảnh thật", nguon, re.I))})
    return out


def liet_ke(args):
    m = {a["ten"]: a for a in doc_manifest(args.article)["anh"]}
    bo = da_loai_bo(args.article)
    if bo:
        print("Bỏ qua %d chỗ ảnh người dùng đã loại bỏ, không tạo ảnh thay thế: %s\n" % (len(bo), ", ".join(sorted(bo))))
    for i, c in enumerate(cho_can_anh(args.article), 1):
        a = m.get(c["ten"])
        status = "CHƯA CÓ" if not a else "%s (%s)" % (a.get("file"), a["nguon"])
        if a and a.get("anh_goc"):
            status += "\n   ảnh gốc đã ghép: " + "; ".join(a["anh_goc"])
        print("%d. %s\n   alt: %s\n   tên file: %s\n   thuộc mục: %s\n   đoạn trước: %s\n   đoạn sau: %s\n   trạng thái: %s"
              % (i, c["mo_ta"], c["alt"], c["ten"], c["heading"], c["doan_truoc"], c["doan_sau"], status))


def la_anh_bang(c):
    """Anh bang so sanh, bang tra. Hinh cach doc IP, Ex, nhan thong so van duoc ve."""
    return bool(CHO_BANG.search(c["mo_ta"])) and not re.search(r"cách đọc|đọc nhãn|cấp bảo vệ IP", c["mo_ta"], re.I)


def la_cho_so_do(c):
    """Cho [ANH] duoc ve bang Python: so do, bieu do, nhan thong so, cach doc IP, Ex; khong phai bang."""
    if la_anh_bang(c):
        return False
    chu = c["mo_ta"] + " | " + c["alt"]
    return bool(CHO_SO_DO.search(chu) or (NHAN_MAU.search(c["mo_ta"]) and not ANH_CHUP.search(chu)))


def la_canh(mo_ta):
    """Mo ta canh that (khong gian, lap dat). "Den LED nha xuong B7-200" la ten san pham, khong phai canh."""
    chu = re.sub(r"đèn (?:led )?(?:highbay |công nghiệp |chiếu sáng )?(?:nhà xưởng|nhà kho|nhà máy)", "đèn", mo_ta, flags=re.I)
    return bool(CANH.search(chu))


def phan_loai(args):
    sp = [x for x in doc_csv() if re.search(r"\d", x[2])]  # chi ma model co so, vd BUFO4-150
    for i, c in enumerate(cho_can_anh(args.article), 1):
        chu = " ".join((c["mo_ta"], c["alt"]))
        khop = [x for x in sp if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(x[2]), chu, re.I)]
        if la_anh_bang(c):
            nguon, ly_do = "để trống", "ảnh bảng: không vẽ, đề nghị bỏ dòng [ẢNH] và dùng bảng chữ trong bài"
        elif khop:
            nguon, ly_do = "website", "có model %s trong CSV" % ", ".join(sorted({x[2] for x in khop}))
        elif la_cho_so_do(c):
            nguon, ly_do = "python", "sơ đồ, biểu đồ, nhãn mẫu hoặc cách đọc ký hiệu"
        elif re.search(r"toàn cảnh|không gian|bên trong|đang lắp|thi công|đang sáng", c["mo_ta"], re.I):
            nguon, ly_do = "facebook, video", "cảnh thật: thử Facebook, rồi video, trước ảnh cũ"
        elif SAN_PHAM.search(chu):
            nguon, ly_do = "nha-san-xuat", "nói về sản phẩm, website HLB không có: lấy ảnh trang hãng, cắt bỏ logo bên trung gian"
        else:
            nguon, ly_do = "facebook, video", "không khớp mẫu nào, mặc định ảnh không gian chung"
            if not la_canh(chu) and re.search(r"\bđèn\b", chu, re.I):
                nguon, ly_do = "website", "nói về đèn, không phải cảnh: lấy ảnh sản phẩm, không có thì trang hãng"
            for n, mau in GOI_Y if la_canh(chu) else ():
                m = mau.search(chu)
                if m:
                    nguon, ly_do = n, "mô tả có \"%s\"" % m.group(0)
                    break
        print("%d. %s\n   gợi ý nguồn: %s (%s)" % (i, c["ten"], nguon, ly_do))
        for ten, url, _ in khop[:3]:
            slug = url.rstrip("/").split("/")[-1]
            print("   sản phẩm: %s, lấy ảnh: python tools/tao_anh.py san-pham %s" % (ten, slug))
        if nguon == "nguoi-dung":
            print("   chưa có ảnh của người dùng thì làm ảnh theo thứ tự nguồn, hết nguồn ảnh thật thì để trống")
    print("\nĐây chỉ là gợi ý theo từ khóa. Đọc ngữ cảnh đoạn văn (lệnh liet-ke) trước khi chốt nguồn.")


def san_pham(args):
    data = json.loads(get(SITE + "/wp-json/wc/store/v1/products?slug=" + urllib.parse.quote(args.slug)))
    if not data:
        sys.exit("Không thấy sản phẩm slug %s" % args.slug)
    seen = set()
    print("Sản phẩm:", data[0]["name"])
    for img in data[0].get("images", []):
        if img["src"] in seen:
            continue
        seen.add(img["src"])
        print("- media %s: %s\n  alt trên website: %s" % (img.get("id"), img["src"], img.get("alt")))


def anh_bai_cu(args):
    """Anh dang co trong bai cu tren website (hoac noi dung cu cua danh muc), kem heading gan nhat, de chon o buoc
    outline (nguoi dung chot 15/12/2026) va dung lai khi tao anh (nguon website)."""
    import html as h
    ten = os.path.basename(args.bai)
    if ten.startswith("DM_"):
        # Danh muc: noi dung cu doc tu nghien_cuu/DM_<slug>/danh_muc.json (danh_muc.py doc)
        f = os.path.join(ROOT, "nghien_cuu", os.path.splitext(ten)[0], "danh_muc.json")
        if not os.path.isfile(f):
            sys.exit("Chưa có %s: chạy python tools/danh_muc.py doc <slug> trước" % os.path.relpath(f, ROOT))
        with open(f, encoding="utf-8") as fh:
            dm = json.load(fh)
        data = [{"id": dm.get("id"), "link": dm.get("link", ""), "featured_media": None,
                 "content": {"rendered": (dm.get("khoi_tren_html") or "") + (dm.get("khoi_duoi_html") or "")}}]
    elif args.bai.isdigit():
        data = [json.loads(get("%s/wp-json/wp/v2/posts/%s?_fields=id,link,content,featured_media" % (SITE, args.bai)))]
    else:
        slug = slug_bai(args.bai) if args.bai.endswith(".md") else args.bai
        if not slug:
            sys.exit("Không đọc được slug bài ở phần A")
        data = json.loads(get("%s/wp-json/wp/v2/posts?slug=%s&_fields=id,link,content,featured_media"
                              % (SITE, urllib.parse.quote(slug))))
        if not data:
            sys.exit("Website chưa có bài slug %s (bài mới, không có ảnh cũ)" % slug)
    bai = data[0]
    noi_dung = bai["content"]["rendered"]
    print("Bài cũ ID %s: %s (ảnh đại diện: media %s)" % (bai["id"], bai["link"], bai.get("featured_media")))
    da_dung = {}
    slug_cu = bai["link"].rstrip("/").split("/")[-1]
    for b, a in anh_bai_khac(args.bai):
        f = os.path.join(ROOT, "bai_viet", b + ".md")
        if os.path.isfile(f) and slug_bai(f) == slug_cu:  # ban viet lai cua chinh bai nay
            continue
        for x in media_goc(a):
            da_dung.setdefault(x, set()).add(b)
    heading, n = "", 0
    for m in re.finditer(r"<h[2-4][^>]*>(.*?)</h[2-4]>|<img[^>]*>", noi_dung, re.S):
        if m.group(1) is not None:
            heading = h.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            continue
        tag = m.group(0)
        thuoc_tinh = dict(re.findall(r'(\w+)="([^"]*)"', tag))
        mid = re.search(r"wp-image-(\d+)", tag)
        n += 1
        print("%d. media %s, %sx%s: %s\n   xem ảnh: %s\n   alt: %s\n   thuộc mục: %s" % (
            n, mid.group(1) if mid else "?", thuoc_tinh.get("width", "?"), thuoc_tinh.get("height", "?"),
            thuoc_tinh.get("src", ""), link_media(mid.group(1)) if mid else thuoc_tinh.get("src", ""),
            h.unescape(thuoc_tinh.get("alt", "")), heading))
        if mid and da_dung.get(mid.group(1)):
            print("   ĐÃ DÙNG Ở BÀI KHÁC, chỉ chọn khi là ảnh đúng mã sản phẩm: %s" % ", ".join(sorted(da_dung[mid.group(1)])))
    if not n:
        print("Bài cũ không có ảnh trong nội dung.")
    print("\nChọn ở outline (mục Ảnh): ảnh nào dùng ở heading nào, ảnh nào bỏ. Khi tạo ảnh: ghi ... --nguon website "
          "--url-website <src> --media-id <media>. Chỉ chọn ảnh khớp ngữ cảnh đoạn văn mới.")


def tai(args):
    if not args.url.startswith("https://"):
        sys.exit("Chỉ tải qua https")
    data = get(args.url)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "wb") as f:
        f.write(data)
    print("Đã tải %d KB: %s" % (len(data) // 1024, args.out))


def chuan_hoa(args):
    """Doi ve JPG rong 820 px, nen ve toi da 200 KB. Cao vuot 800 px: --cat thi cat giua (anh chup), khong thi bao loi (so do phai ve lai)."""
    from PIL import Image
    if not args.out.lower().endswith(".jpg"):
        sys.exit("File ra phải có đuôi .jpg")
    img = Image.open(args.src).convert("RGB")
    if args.vung:
        try:
            x, y, w, h = (int(v) for v in args.vung.split(","))
        except ValueError:
            sys.exit("--vung phải là x,y,rong,cao (số nguyên, px trên ảnh gốc)")
        if x < 0 or y < 0 or x + w > img.width or y + h > img.height:
            sys.exit("Vùng cắt %s vượt ảnh gốc %d x %d" % (args.vung, img.width, img.height))
        img = img.crop((x, y, x + w, y + h))
    if img.width < MIN_RONG:
        sys.exit("Ảnh gốc rộng %d px, nhỏ hơn %d px. Không phóng to ảnh nhỏ, cần ảnh gốc lớn hơn." % (img.width, MIN_RONG))
    img = img.resize((RONG, round(img.height * RONG / img.width)), Image.LANCZOS)
    if img.height > MAX_CAO:
        if not args.cat:
            sys.exit("Sau khi đổi về rộng %d px, ảnh cao %d px, vượt %d px. Vẽ lại với tỷ lệ thấp hơn, hoặc thêm --cat để cắt giữa."
                     % (RONG, img.height, MAX_CAO))
        top = (img.height - MAX_CAO) // 2
        img = img.crop((0, top, RONG, top + MAX_CAO))
    if img.height < MIN_CAO:
        sys.exit("Ảnh cao %d px, thấp hơn %d px. Tạo hoặc vẽ lại với tỷ lệ cao hơn (16:9 cho ra 461 px)." % (img.height, MIN_CAO))
    import do_net
    mo, rung = do_net.chi_so(img)
    if mo is not None and do_net.MO_NHE < mo <= do_net.MO_NANG:
        img = do_net.lam_net(img)
        mo_moi, rung = do_net.chi_so(img)
        print("Ảnh mờ nhẹ, đã làm nét: chỉ số mờ %.2f còn %.2f. Read lại, thấy viền gắt, hạt thì chọn ảnh khác" % (mo, mo_moi))
        mo = mo_moi
    print("Độ nét: %s" % do_net.nhan_xet(mo, rung))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    quality = 88
    while True:
        img.save(args.out, "JPEG", quality=quality, optimize=True, progressive=True)  # khong giu EXIF
        kb = os.path.getsize(args.out) // 1024
        if kb <= MAX_KB or quality <= 40:
            break
        quality -= 4
    if kb > MAX_KB:
        os.remove(args.out)
        sys.exit("Ảnh vẫn nặng %d KB ở chất lượng %d, vượt %d KB. Giảm chi tiết, bớt nhiễu hoặc chọn ảnh gốc khác." % (kb, quality, MAX_KB))
    print("Đã lưu %s: %d x %d, %d KB, chất lượng %d" % (args.out, img.width, img.height, kb, quality))


def ghi(args):
    cho = {c["ten"]: c for c in doc_cho_anh(args.article)}
    if args.ten not in cho:
        sys.exit("Bài không có chỗ [ẢNH] với tên file %s. Các tên có: %s" % (args.ten, ", ".join(cho)))
    path = os.path.abspath(args.file)
    if not os.path.isfile(path):
        sys.exit("Không thấy file ảnh %s" % args.file)
    kiem_chu(args)
    ghi_chu = args.ghi_chu or ""
    if args.nguon == "video":
        if not (args.url_nguon and args.url_nguon.startswith("https://") and args.kenh and args.nen):
            sys.exit("Ảnh video phải có --url-nguon (link https tới video, kèm mốc thời gian), --kenh, --nen")
        if not args.nganh:
            sys.exit("Ảnh video phải có --nganh (xem lệnh nganh; cảnh không thuộc ngành nào thì ghi khac)")
        args.tac_gia = "%s trên %s" % (args.kenh.strip(), NEN[args.nen])
        if "cắt từ video" not in ghi_chu.lower():
            ghi_chu = ("Ảnh cắt từ video, không phải công trình HLB. " + ghi_chu).strip()
    if args.nguon == "facebook":  # anh bai dang cong khai, moi trang (chot 30/12/2026)
        import anh_facebook
        if not args.url_nguon:
            sys.exit("Ảnh Facebook phải có --url-nguon (link bài đăng, dạng https://www.facebook.com/<trang>/...)")
        anh_facebook.bat_buoc_link(args.url_nguon)
        hlb = anh_facebook.trang_hlb(args.url_nguon)
        if not hlb and not (args.kenh or "").strip():
            sys.exit("Ảnh Facebook không phải trang của HLB, HALEDCO phải có --kenh \"<tên trang>\" để ghi nguồn dưới ảnh")
        if not args.nganh:
            sys.exit("Ảnh Facebook phải có --nganh (xem lệnh nganh; cảnh không thuộc ngành nào thì ghi khac)")
        # Trang cua HLB: khong ghi nguon duoi anh
        args.tac_gia = "" if hlb else "%s trên Facebook" % args.kenh.strip()
        if "từ trang facebook" not in ghi_chu.lower():
            ghi_chu = ("Ảnh từ trang Facebook %s. " % (hlb["ten"] if hlb else args.kenh.strip() + ", không phải công trình HLB") + ghi_chu).strip()
    if args.nguon == "nha-san-xuat":
        if not (args.url_nguon and args.url_nguon.startswith("https://") and args.tac_gia):
            sys.exit("Ảnh trang nhà sản xuất phải có --url-nguon (link https trang sản phẩm của hãng) và --tac-gia (tên hãng)")
        if "trung gian" not in ghi_chu.lower():
            ghi_chu = ("Ảnh từ trang hãng %s, đã cắt bỏ logo, chữ của bên trung gian. " % args.tac_gia.strip() + ghi_chu).strip()
    if args.nguon == "python":
        if args.kieu not in KIEU_PYTHON:
            sys.exit("Ảnh Python phải ghi --kieu so-do (sơ đồ, biểu đồ, nhãn thông số, cách đọc IP, Ex) hoặc --kieu ghep-anh-that "
                     "(ghep_san_pham.py, luoi_san_pham, san_pham_va_khong_gian từ ảnh thật). Không vẽ Python thay ảnh sản phẩm hay cảnh thật")
        if args.kieu == "so-do" and not la_cho_so_do(cho[args.ten]):
            sys.exit("Chỗ ảnh %s không phải sơ đồ, biểu đồ, nhãn thông số, cách đọc IP, Ex (Python chỉ vẽ các loại này; bảng viết thành bảng chữ trong bài): cần ảnh thật (website, trang hãng, video, thư viện, "
                     "ghép ảnh thật). Hết nguồn thì để trống, ghi vào \"Cần người dùng làm\"" % args.ten)
    if args.kieu != "so-do" and os.path.isfile(args.file or ""):  # anh mo (nguoi dung chot 30/12/2026)
        import do_net
        from PIL import Image
        mo, rung = do_net.chi_so(Image.open(args.file))
        if mo is not None and mo > do_net.MO_NANG:
            tb = "Ảnh %s mờ nặng (chỉ số %.2f, tối đa %.1f), làm nét không cứu được" % (args.ten, mo, do_net.MO_NANG)
            if args.nguon in ("facebook", "video", "nha-san-xuat"):
                sys.exit(tb + ". Chọn ảnh khác, hết nguồn thì để trống")
            print("CẢNH BÁO: %s. Ghi vào --ghi-chu-duoi-anh để người dùng quyết" % tb)
        elif mo is not None and do_net.nhan_xet(mo, rung).startswith("nghi rung"):
            print("CẢNH BÁO: ảnh %s nghi rung tay, nhòe theo một hướng: Read lại, nhòe thấy rõ thì chọn ảnh khác" % args.ten)
    nguon_video = []
    for v in args.nguon_video or []:
        url, _, kenh = (x.strip() for x in v.partition("|"))
        if not (url.startswith("https://") and kenh):
            sys.exit("--nguon-video phải là \"<link https tới video, kèm mốc thời gian>|<tên kênh>\"")
        nguon_video.append({"url": url, "kenh": kenh})
    if nguon_video and args.kieu != "ghep-anh-that":
        sys.exit("--nguon-video chỉ dùng cho ảnh ghép (--kieu ghep-anh-that); ảnh cắt từ một video dùng --nguon video")
    if args.kieu == "ghep-anh-that" and not nguon_video \
            and co_nguon_ngoai(" ".join([ghi_chu, args.ghi_chu_duoi_anh or ""] + (args.anh_goc or []))):
        sys.exit("Ảnh ghép có phần lấy từ video, Facebook phải ghi --nguon-video \"<link>|<tên kênh, tên trang>\" (mỗi nguồn một lần) "
                 "để dưới ảnh có tên kênh")
    anh_goc = [x.strip() for x in args.anh_goc or [] if x.strip()]
    if args.kieu == "ghep-anh-that":  # _goc/ bi xoa khi du anh: giu link de lam lai dung anh cu (nguoi dung chot 25/12/2026)
        sai = [x for x in anh_goc if not re.match(r"https://\S+|media \d+$|nguoi-dung-\d+", x)]
        if sai or not anh_goc:
            sys.exit("Ảnh ghép phải ghi --anh-goc cho từng ảnh gốc: link https (ảnh, trang hãng, video kèm mốc thời gian), "
                     "\"media <ID>\" hoặc \"nguoi-dung-<số>\"%s" % (". Sai: " + ", ".join(sai) if sai else ""))
    ly_do_doi_ten = (args.ly_do_doi_ten or "").strip()
    if args.nguon != "website" and os.path.basename(path) != args.ten:
        # Ten goi y trong bai ta dieu anh khong the hien (vi du "lap-kin-dung-cach", "than-mang" khi anh la than tron):
        # dat ten moi theo noi dung anh that, ghi ly do (nguoi dung chot 02/12/2026). Khong sua dong [ANH] trong bai.
        if not ly_do_doi_ten:
            sys.exit("Tên file ảnh phải đúng như gợi ý trong bài: %s (đang là %s). Nếu tên gợi ý tả điều ảnh không có, "
                     "đặt tên mới theo nội dung ảnh và ghi --ly-do-doi-ten" % (args.ten, os.path.basename(path)))
        if not TEN_HOP_LE.match(os.path.basename(path)):
            sys.exit("Tên file mới phải là chữ thường không dấu, số, nối bằng hyphen, đuôi .jpg: %s" % os.path.basename(path))
    c = cho[args.ten]
    ma = kiem_ma_san_pham(args.ma_san_pham, c) if args.ma_san_pham else ""
    anh_cu = args.nguon == "website" or (args.nguon == "nguoi-dung" and ANH_CU.search(ghi_chu))
    # Anh cu nguoi dung da chon o outline (phan C) thi khong hoi lai
    if anh_cu and not ma and la_canh(c["mo_ta"]) and not (args.da_thu_video or "").strip() \
            and not (nguon_du_kien(args.article).get(args.ten) or {}).get("media_id"):
        sys.exit("Chỗ ảnh %s là cảnh không gian, lắp đặt: thử Facebook (anh_facebook.py tim, lay), rồi video (anh_video.py tim, khung). Không có ảnh hợp thì ghi "
                 "--da-thu-video \"<từ khóa đã tìm; vì sao không dùng được>\". Ảnh đúng mã sản phẩm thì ghi --ma-san-pham" % args.ten)
    trung, giong = tim_trung({"nguon": args.nguon, "kieu": args.kieu or "", "media_id": args.media_id, "ghi_chu": ghi_chu,
                              "url_nguon": args.url_nguon or "", "file": os.path.relpath(path, ROOT)}, anh_bai_khac(args.article))
    if trung and not ma:
        sys.exit("Ảnh đã dùng ở bài khác: %s. Chọn ảnh khác. Chỉ ảnh đúng mã sản phẩm đoạn văn nói tới mới được dùng lại: "
                 "ghi --ma-san-pham \"<mã>\"" % "; ".join(trung))
    if giong:
        print("CẢNH BÁO %s: khá giống ảnh ở bài khác, xem lại bằng Read: %s" % (args.ten, ", ".join(giong)))
    m = doc_manifest(args.article)
    m["anh"] = [a for a in m["anh"] if a["ten"] != args.ten]  # anh moi hoac lam lai: quay ve cho duyet
    if args.dai_dien:
        for a in m["anh"]:
            a["dai_dien"] = False
    m["anh"].append({
        "ten": args.ten,
        "file": os.path.relpath(path, ROOT).replace("\\", "/"),
        "nguon": args.nguon,
        "alt": args.alt.strip(),
        "chu_thich": args.chu_thich.strip(),
        "mo_ta_media": (args.mo_ta_media or "").strip(),
        "ghi_chu_duoi_anh": (args.ghi_chu_duoi_anh or "").strip(),
        "mo_ta": cho[args.ten]["mo_ta"],
        "url_website": args.url_website,
        "media_id": args.media_id,
        "dai_dien": bool(args.dai_dien),
        "ghi_chu": ghi_chu,
        "prompt": args.prompt or "",
        "tac_gia": args.tac_gia or "",
        "url_nguon": args.url_nguon or "",
        "nguon_video": nguon_video,
        "anh_goc": anh_goc,
        "kieu": args.kieu or "",
        "nganh": args.nganh or "",
        "ma_san_pham": ma,
        "da_thu_video": (args.da_thu_video or "").strip(),
        "ly_do_doi_ten": ly_do_doi_ten,
        "khop_ngu_canh": args.khop_ngu_canh.strip(),
        "trang_thai": "cho_duyet",
    })
    os.makedirs(thu_muc(args.article), exist_ok=True)
    with open(manifest_path(args.article), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    print("Đã ghi ảnh %s (%s) vào %s" % (args.ten, args.nguon, manifest_path(args.article)))


def canh_bao_chu(alt, chu_thich):
    """Cac canh bao ve cach viet alt, chu thich (file 1 muc 7.3). Khong chan."""
    ra = []
    so_tu = len(chu_thich.split())
    if so_tu > MAX_TU_CHU_THICH:
        ra.append("chú thích %d từ, nên tối đa %d" % (so_tu, MAX_TU_CHU_THICH))
    for ten, chu in (("alt", alt), ("chú thích", chu_thich)):
        for mau, ly_do in ((TA_GOC_CHUP, "tả góc chụp, hình dáng"), (TU_TUYET_DOI, "từ tuyệt đối")):
            m = mau.search(chu)
            if m:
                ra.append("%s có \"%s\" (%s)" % (ten, m.group(0), ly_do))
    return ra


def in_canh_bao(ten, alt, chu_thich):
    for x in canh_bao_chu(alt, chu_thich):
        print("CẢNH BÁO %s: %s. Xem file 1 mục 7.3, sửa nếu không thuộc ngoại lệ" % (ten, x))


def sua_chu(args):
    """Sua alt, chu thich cua anh da ghi, giu file anh, media va trang thai duyet (nguoi dung chot 23/12/2026)."""
    m = doc_manifest(args.article)
    a = next((x for x in m["anh"] if x["ten"] == args.ten), None)
    if not a or not a.get("file"):
        sys.exit("Danh sách ảnh chưa có %s" % args.ten)
    args.khop_ngu_canh = a.get("khop_ngu_canh") or "ảnh cũ"
    kiem_chu(args)
    a["alt"], a["chu_thich"] = args.alt.strip(), args.chu_thich.strip()
    a.pop("bo_sung_media_da_ghi", None)  # lan day nhap sau ghi lai chu thich trong Media
    a.pop("chu_thich_da_ghi", None)  # ca khi chi sua alt
    with open(manifest_path(args.article), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    print("Đã sửa alt, chú thích của %s (trạng thái: %s)" % (args.ten, a.get("trang_thai")))


def kiem_chu(args):
    """Alt, chu thich, mo ta Media do agent viet theo noi dung anh that va ngu canh doan van (chot 01/12/2026)."""
    for ten, gia_tri in (("--alt", args.alt), ("--chu-thich", args.chu_thich),
                         ("--mo-ta-media", getattr(args, "mo_ta_media", None)),
                         ("--ghi-chu-duoi-anh", getattr(args, "ghi_chu_duoi_anh", None))):
        if gia_tri and GACH.search(gia_tri):
            sys.exit("%s có em dash hoặc en dash, chỉ dùng hyphen" % ten)
    if not args.alt.strip() or len(args.alt.strip()) > MAX_ALT:
        sys.exit("--alt trống hoặc quá %d ký tự" % MAX_ALT)
    if not args.chu_thich.strip():
        sys.exit("--chu-thich trống")
    if hasattr(args, "mo_ta_media"):  # lenh ghi: Media phai du ten, alt, chu thich, mo ta (nguoi dung chot 25/12/2026)
        mo_ta = args.mo_ta_media.strip().rstrip(".")
        if not mo_ta or mo_ta == args.chu_thich.strip().rstrip("."):
            sys.exit("--mo-ta-media trống hoặc chép y chú thích: viết 1-2 câu tả ảnh chi tiết hơn chú thích")
    if not (getattr(args, "khop_ngu_canh", None) or "").strip():
        sys.exit("--khop-ngu-canh phải nói đoạn văn cần gì và ảnh thật cho thấy gì (người dùng chốt 08/12/2026: ảnh phải "
                 "đúng ngữ cảnh). Ảnh không đúng ý đoạn văn thì không ghi, để trống chỗ ảnh và báo người dùng")
    in_canh_bao(args.ten, args.alt.strip(), args.chu_thich.strip())


def duyet(args):
    m = doc_manifest(args.article)
    a = next((x for x in m["anh"] if x["ten"] == args.ten), None)
    if not a and args.trang_thai == "loai_bo" and any(c["ten"] == args.ten for c in doc_cho_anh(args.article)):
        # Bỏ chỗ ảnh chưa từng ghi (người dùng bỏ khi duyệt bài, 15/12/2026): tạo mục tối giản
        a = {"ten": args.ten, "nguon": "website", "dai_dien": False}
        m["anh"].append(a)
    if not a:
        sys.exit("Danh sách ảnh chưa có %s" % args.ten)
    a["trang_thai"] = args.trang_thai
    a["ghi_chu_duyet"] = args.ghi_chu or ""
    if args.trang_thai == "loai_bo":  # ghi muc chua anh de kiem_tra_bai.py khong bao thieu anh o muc nay
        a["muc"] = next((c["heading"] for c in doc_cho_anh(args.article) if c["ten"] == args.ten), a.get("muc", ""))
        a["dai_dien"] = False
    with open(manifest_path(args.article), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    print("%s: %s" % (args.ten, args.trang_thai))


# ---------- Anh trung giua cac bai, nganh ----------

def dau_van_tay(path):
    """dHash 16 x 16 (256 bit)."""
    from PIL import Image
    with Image.open(path) as im:
        px = im.convert("L").resize((17, 16), Image.LANCZOS).tobytes()
    return sum(1 << (r * 16 + c) for r in range(16) for c in range(16) if px[r * 17 + c] > px[r * 17 + c + 1])


def video_moc(url):
    """(id video, giay) cua link video; khong doc duoc thi (link bo tham so, None)."""
    m = re.search(r"(?:[?&]v=|youtu\.be/|shorts/|/video/|/reel/|/videos/(?:[^/]+/)?(?=\d))([\w-]+)", url or "")
    t = re.search(r"[?&]t=(\d+)", url or "")
    return (m.group(1) if m else (url or "").split("?")[0]), (int(t.group(1)) if t else None)


def anh_bai_khac(article):
    """[(ten bai, muc anh)] cua moi bai khac, bo anh nguoi dung da loai bo."""
    minh = os.path.basename(thu_muc(article))
    ds = []
    for mf in sorted(glob.glob(os.path.join(ROOT, "anh", "*", "anh.json"))):
        bai = os.path.basename(os.path.dirname(mf))
        if bai == minh:
            continue
        with open(mf, encoding="utf-8") as f:
            ds += [(bai, a) for a in json.load(f).get("anh", []) if a.get("trang_thai") != "loai_bo"]
    return ds


def la_so_do(a):
    return a.get("kieu") == "so-do" or (a.get("nguon") == "python" and a.get("kieu") != "ghep-anh-that")


def media_goc(a):
    """Cac media website ma anh nay chinh la (khong tinh nguyen lieu cua anh ghep, so do)."""
    if a.get("kieu") or a.get("nguon") == "python":
        return set()
    ra = {str(a["media_id"])} if a.get("media_id") else set()
    if a.get("nguon") == "nguoi-dung":  # anh cu da go watermark: ID goc nam trong ghi chu
        ra |= set(re.findall(r"media (?:ID )?(\d+)", a.get("ghi_chu") or "", re.I))
    return ra


def tim_trung(a, ds, nho={}):
    """So muc anh a voi anh bai khac. Tra (trung, giong): danh sach "<bai>--<ten> (<ly do>)"."""
    def van_tay(x):
        f = os.path.join(ROOT, x.get("file") or "")
        if f not in nho:
            try:
                nho[f] = dau_van_tay(f) if os.path.isfile(f) else None
            except OSError as e:
                print("CẢNH BÁO: không đọc được %s (%s), chưa so trùng với ảnh này" % (x.get("file"), e))
                nho[f] = None
        return nho[f]
    trung, giong = [], []
    h, media = van_tay(a), media_goc(a)
    for bai, b in ds:
        ten = "%s--%s" % (bai, b.get("ten"))
        chung = media & media_goc(b)
        if chung:
            trung.append("%s (cùng media %s)" % (ten, ", ".join(sorted(chung))))
            continue
        if a.get("nguon") == b.get("nguon") == "video":
            (va, ta), (vb, tb) = video_moc(a.get("url_nguon")), video_moc(b.get("url_nguon"))
            if va and va == vb and (ta is None or tb is None or abs(ta - tb) <= GIAY_CUNG_CANH):
                trung.append("%s (cùng cảnh của một video)" % ten)
                continue
        k = van_tay(b)
        if h is None or k is None:
            continue
        d = bin(h ^ k).count("1")
        if la_so_do(a) or la_so_do(b):  # so do cung mau, khac so lieu trong rat giong nhau: chi chan khi y het
            if d <= 1:
                trung.append("%s (cùng một sơ đồ)" % ten)
            continue
        if d <= NGUONG_TRUNG:
            trung.append("%s (cùng một hình)" % ten)
        elif d <= NGUONG_GIONG:
            giong.append(ten)
    return trung, giong


def kiem_ma_san_pham(ma, c):
    """--ma-san-pham chi nhan ma that (co chu va so) dang duoc nhac o cho anh hoac doan van quanh no."""
    ma = ma.strip()
    chu = " ".join(str(c.get(k) or "") for k in ("mo_ta", "alt", "heading", "doan_truoc", "doan_sau"))
    if not (re.search(r"\d", ma) and re.search(r"[A-Za-z]", ma) and len(ma) >= 4):
        sys.exit("--ma-san-pham phải là mã model có chữ và số, ví dụ BUFO4-50")
    if not re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(ma), chu, re.I):
        sys.exit("Chỗ ảnh và đoạn văn quanh nó không nhắc mã %s: không dùng ngoại lệ ảnh đúng mã sản phẩm" % ma)
    return ma


def dem_nganh(article=None):
    """{ma nganh: tap ten bai da dung}, khong tinh chinh bai nay."""
    ds = {k: set() for k in NGANH}
    for bai, a in anh_bai_khac(article or "-"):
        if a.get("nganh") in ds:
            ds[a["nganh"]].add(bai)
    return ds


def nganh(args):
    dem = dem_nganh(args.article)
    print("Ngành xếp từ ít bài dùng nhất. Bài viết riêng về một ngành thì giữ đúng ngành đó; bài chung chọn ngành ở đầu "
          "danh sách mà vẫn khớp đoạn văn.")
    for k in sorted(NGANH, key=lambda k: len(dem[k])):
        ten, vi, en = NGANH[k]
        print("- %s: %s | %d bài%s\n  tìm video: \"%s\", \"%s\"" % (
            k, ten, len(dem[k]), " (%s)" % ", ".join(sorted(dem[k])) if dem[k] else "", vi, en))


def kiem(args):
    m = {a["ten"]: a for a in doc_manifest(args.article)["anh"]}
    loi = []
    cho = doc_cho_anh(args.article)
    bo = [c["ten"] for c in cho if (m.get(c["ten"]) or {}).get("trang_thai") == "loai_bo"]
    cho = [c for c in cho if c["ten"] not in bo]  # nguoi dung da loai bo: khong can anh, khong kiem
    m = {t: a for t, a in m.items() if t not in bo}
    co = sum(1 for c in cho if c["ten"] in m)
    def ten_file(c):  # ten file se tai len: ten that cua file anh (co the da doi theo --ly-do-doi-ten), chua co thi ten goi y
        a = m.get(c["ten"])
        return os.path.basename(a["file"]) if a and a.get("nguon") != "website" and a.get("file") else c["ten"]
    slug = slug_bai(args.article)
    if not slug:
        loi.append("Không đọc được slug bài ở phần A (dòng | Slug | ... |), chưa so được tên ảnh với slug bài")
    can_tra = [] if args.khong_web else [ten_file(c)[:-4] if ten_file(c).lower().endswith(".jpg") else ten_file(c)
                                         for c in cho if not (m.get(c["ten"]) or {}).get("url_da_tai")]
    ket_qua_web = slug_trung_website(can_tra)  # anh da tai len thi khong so voi chinh no
    ten_da_gap = set()
    for c in cho:
        tf = ten_file(c)
        goc = tf[:-4] if tf.lower().endswith(".jpg") else tf
        if not TEN_HOP_LE.match(tf):
            loi.append("Tên file phải là chữ thường không dấu, số, nối bằng hyphen, đuôi .jpg: %s" % tf)
        if tf in ten_da_gap:
            loi.append("Tên file bị lặp trong bài: %s" % tf)
        ten_da_gap.add(tf)
        if slug and bo_hau_to(goc) == bo_hau_to(slug):
            loi.append("Tên ảnh %s trùng slug bài (%s). Thêm từ mô tả nội dung ảnh, ví dụ %s-so-do.jpg"
                       % (c["ten"], slug, slug))
        if goc in ket_qua_web:
            trung, khong_kiem = ket_qua_web[goc]
            loi += ["Tên ảnh %s trùng slug đã có trên website: %s" % (c["ten"], t) for t in trung]
            if khong_kiem:
                print("Chưa kiểm tra được slug %s với: %s" % (goc, ", ".join(khong_kiem)))
        a = m.get(c["ten"])
        if not a:
            loi.append("Chưa có ảnh cho %s" % c["ten"])
            continue
        f = os.path.join(ROOT, a["file"])
        if not os.path.isfile(f):
            loi.append("Mất file %s" % a["file"])
        elif a["nguon"] != "website":
            loi += ["%s: %s" % (a["file"], x) for x in loi_chuan(f)]
        if not a["alt"] or len(a["alt"]) > MAX_ALT:
            loi.append("Alt của %s trống hoặc quá %d ký tự" % (c["ten"], MAX_ALT))
        if GACH.search(a["alt"] + a.get("chu_thich", "") + a.get("mo_ta_media", "") + a.get("ghi_chu_duoi_anh", "")):
            loi.append("Alt, chú thích hoặc mô tả Media của %s có em dash hoặc en dash, chỉ dùng hyphen" % c["ten"])
        if a["nguon"] == "video" and not (a.get("url_nguon") and a.get("tac_gia")):
            loi.append("%s là ảnh cắt từ video nhưng thiếu link video hoặc tên kênh (ghi lại với --url-nguon, --kenh, --nen)"
                       % c["ten"])
        if a.get("kieu") == "ghep-anh-that" and not a.get("nguon_video") \
                and co_nguon_ngoai(a.get("ghi_chu", "") + " " + a.get("ghi_chu_duoi_anh", "")):
            loi.append("%s là ảnh ghép có phần lấy từ video, Facebook nhưng thiếu tên kênh, tên trang (ghi lại với --nguon-video)" % c["ten"])
        if a["nguon"] == "facebook" and not a.get("url_nguon"):
            loi.append("%s là ảnh Facebook nhưng thiếu link bài đăng (--url-nguon)" % c["ten"])
        if a["nguon"] == "nha-san-xuat" and not (a.get("url_nguon") and a.get("tac_gia")):
            loi.append("%s là ảnh trang nhà sản xuất nhưng thiếu link trang hãng hoặc tên hãng (--url-nguon, --tac-gia)" % c["ten"])
        if a["nguon"] == "python" and a.get("kieu") != "ghep-anh-that" and a.get("trang_thai") != "duyet" \
                and not la_cho_so_do(c):  # anh da duyet truoc 25/12/2026 giu nguyen
            loi.append("%s vẽ bằng Python nhưng chỗ ảnh này không phải sơ đồ, biểu đồ, nhãn thông số, cách đọc IP, Ex. Lấy từ website, trang hãng, "
                       "video, hoặc ghép ảnh thật; hết nguồn thì để trống và ghi \"Cần người dùng làm\"" % c["ten"])
        if a["nguon"] == "website" and not a.get("url_website"):
            loi.append("%s nguồn website nhưng thiếu url_website" % c["ten"])
    khac = anh_bai_khac(args.article)
    for t, a in m.items():
        if a.get("ma_san_pham"):
            continue
        trung = tim_trung(a, khac)[0]
        if trung and a.get("trang_thai") == "duyet":  # anh nguoi dung da duyet giu nguyen, chi nhac
            print("Nhắc: %s (đã duyệt) trùng ảnh bài khác: %s" % (t, "; ".join(trung)))
        elif trung:
            loi.append("%s đã dùng ở bài khác: %s. Chọn ảnh khác, hoặc ghi lại với --ma-san-pham nếu là ảnh đúng mã" % (t, "; ".join(trung)))
    if sum(1 for a in m.values() if a.get("dai_dien")) > 1:
        loi.append("Có hơn một ảnh đại diện")
    for t, a in m.items():  # anh da duyet giu nguyen, chi nhac anh con cho duyet
        if a.get("trang_thai") != "duyet":
            in_canh_bao(t, a.get("alt", ""), a.get("chu_thich", ""))
    chua = [t for t, a in m.items() if not a.get("khop_ngu_canh")]
    if chua:  # anh ghi truoc 08/12/2026: chi nhac, khong chan
        print("Chưa ghi đối chiếu ngữ cảnh (--khop-ngu-canh), xem lại ảnh có đúng ý đoạn văn: " + ", ".join(chua))
    if loi:
        print("CHƯA ĐỦ ẢNH: %d/%d chỗ [ẢNH] đã có ảnh" % (co, len(cho)))
        for x in loi:
            print("- " + x)
        sys.exit(1)
    print("Đủ ảnh: %d/%d, đúng chuẩn JPG %d-%d x %d-%d px, alt hợp lệ, tên ảnh không trùng slug.%s"
          % (co, len(cho), MIN_RONG, MAX_RONG, MIN_CAO, MAX_CAO,
             " Người dùng đã loại bỏ %d ảnh: %s." % (len(bo), ", ".join(bo)) if bo else ""))
    don_goc(args.article, m)


def don_goc(article, m):
    """Đủ ảnh thì xóa thư mục làm việc _goc/ (ảnh gốc khổ lớn, bản xem trước), không lưu lại."""
    goc = os.path.join(os.path.dirname(manifest_path(article)), "_goc")
    if not os.path.isdir(goc):
        return
    goc_rel = os.path.relpath(goc, ROOT).replace("\\", "/") + "/"
    if any(a["file"].startswith(goc_rel) for a in m.values()):
        print("Giữ %s vì danh sách ảnh còn trỏ vào đây" % goc_rel)
        return
    import shutil
    shutil.rmtree(goc)
    print("Đã xóa ảnh gốc trong %s (không cần lưu)" % goc_rel)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("liet-ke"); p.add_argument("article"); p.set_defaults(func=liet_ke)
    p = sub.add_parser("phan-loai"); p.add_argument("article"); p.set_defaults(func=phan_loai)
    p = sub.add_parser("san-pham"); p.add_argument("slug"); p.set_defaults(func=san_pham)
    p = sub.add_parser("anh-bai-cu"); p.add_argument("bai"); p.set_defaults(func=anh_bai_cu)
    p = sub.add_parser("tai"); p.add_argument("url"); p.add_argument("out"); p.set_defaults(func=tai)
    p = sub.add_parser("chuan-hoa"); p.add_argument("src"); p.add_argument("out")
    p.add_argument("--cat", action="store_true", help="cat giua khi anh qua cao (chi dung cho anh chup)")
    p.add_argument("--vung", help="x,y,rong,cao: cat vung tren anh goc truoc khi doi kich thuoc (khung video)")
    p.set_defaults(func=chuan_hoa)
    p = sub.add_parser("ghi"); p.add_argument("article"); p.add_argument("--ten", required=True)
    p.add_argument("--file", required=True); p.add_argument("--nguon", required=True, choices=NGUON)
    p.add_argument("--url-website"); p.add_argument("--media-id", type=int)
    p.add_argument("--alt", required=True, help="alt theo noi dung anh that va doan van, toi da 100 ky tu")
    p.add_argument("--chu-thich", required=True, help="chu thich hien duoi anh, dung noi dung anh va ngu canh doan van")
    p.add_argument("--mo-ta-media", required=True, help="mo ta trong thu vien Media, 1-2 cau chi tiet hon chu thich "
                   "(bat buoc tu 25/12/2026: Media phai du ten, alt, chu thich, mo ta)")
    p.add_argument("--anh-goc", action="append", help="bat buoc voi anh ghep, moi anh goc mot lan: link https, \"media <ID>\" "
                   "hoac \"nguoi-dung-<so>\"")
    p.add_argument("--nguon-video", action="append", help="anh ghep co phan cat tu video: \"<link>|<ten kenh>\", moi video mot lan")
    p.add_argument("--ghi-chu-duoi-anh", help="luu y cho nguoi dung ve anh (nguon, ngay lay so lieu, nghi van). Khong vao "
                   "ban nhap: wp_draft in o muc LUU Y truoc khi dang (chot 08/12/2026). Khong viet ghi chu vao trong anh")
    p.add_argument("--khop-ngu-canh", required=True, help="doi chieu: doan van chua anh noi gi, anh that cho thay gi, vi sao "
                   "khop. Anh khong dung y doan van (khac model, khac canh) thi khong ghi, de trong va bao nguoi dung")
    p.add_argument("--ly-do-doi-ten", help="ten goi y trong bai ta dieu anh khong the hien: dat ten file moi theo noi dung "
                   "anh, ghi ly do o day")
    p.add_argument("--dai-dien", action="store_true"); p.add_argument("--ghi-chu"); p.add_argument("--prompt")
    p.add_argument("--tac-gia", help="ten tac gia anh (nguoi-dung); anh video tu ghi tu --kenh, --nen")
    p.add_argument("--url-nguon", help="anh video: link video co moc thoi gian; anh nha-san-xuat: link trang san pham cua hang")
    p.add_argument("--kieu", choices=KIEU_PYTHON, help="anh python: so-do (so do, bieu do, nhan thong so, cach doc IP, Ex) hoac ghep-anh-that")
    p.add_argument("--kenh", help="anh video: ten kenh, tai khoan dang video")
    p.add_argument("--nen", choices=tuple(NEN), help="anh video: nen tang")
    p.add_argument("--nganh", choices=tuple(NGANH) + ("khac",), help="nganh cua canh trong anh (lenh nganh); bat buoc voi anh video, "
                   "canh khong thuoc nganh nao thi ghi khac")
    p.add_argument("--ma-san-pham", help="anh dung ma san pham duoc dung lai o bai khac: ghi ma model doan van nhac")
    p.add_argument("--da-thu-video", help="canh khong gian, lap dat lay anh cu hoac anh Media: tu khoa da tim va vi sao khong dung duoc")
    p.set_defaults(func=ghi)
    p = sub.add_parser("nganh"); p.add_argument("--bai", dest="article"); p.set_defaults(func=nganh)
    p = sub.add_parser("sua-chu"); p.add_argument("article"); p.add_argument("--ten", required=True)
    p.add_argument("--alt", required=True); p.add_argument("--chu-thich", required=True); p.set_defaults(func=sua_chu)
    p = sub.add_parser("kiem"); p.add_argument("article")
    p.add_argument("--khong-web", action="store_true", help="bo qua so ten anh voi slug tren website (khi khong co mang)")
    p.set_defaults(func=kiem)
    p = sub.add_parser("duyet"); p.add_argument("article"); p.add_argument("--ten", required=True)
    p.add_argument("--trang-thai", required=True, choices=("duyet", "lam_lai", "loai_bo", "cho_duyet")); p.add_argument("--ghi-chu")
    p.set_defaults(func=duyet)
    for _sp in sub.choices.values():  # lenh con khong ke thua allow_abbrev: chan viet tat --pos, --bo...
        _sp.allow_abbrev = False
    args = ap.parse_args()
    if getattr(args, "article", None):
        args.article = duong_dan.tim_bai(args.article)
    args.func(args)


if __name__ == "__main__":
    main()

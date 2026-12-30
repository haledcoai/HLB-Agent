"""Dang ban nhap bai viet len denlednhaxuongcaocap.com qua WordPress REST API.

Cach dung:
  python tools/wp_draft.py <file_bai.md> --new                 # bai moi, chi tao file xem truoc
  python tools/wp_draft.py <file_bai.md> --update 2323         # viet lai bai cu ID 2323, chi xem truoc
  them --post de gui len website (luon o trang thai draft, khong bao gio dang cong khai)
  them --khong-anh de bo qua anh trong anh/<ten bai>/anh.json (bo cac cho [ANH: ...] khoi ban nhap)
  --post chi chay khi bai co phieu DAT khop noi dung (tools/phieu_duyet.py kiem)
  Bai chua DAT ma nguoi dung bao dang tam nhap (trong chat hoac tren Bang dieu phoi, chot 08/12/2026):
  --bo-qua-phieu --nguoi-dung-cho-phep "<nguyen van loi nguoi dung>", script ghi vao .danh_gia/dang_tam.jsonl

Neu co anh/<ten bai>/anh.json (do tools/tao_anh.py ghi): xem truoc chen anh trong may;
--post tai anh len thu vien Media (anh nguon website thi dung lai URL co san), dien alt,
chen vao dung cho [ANH] va dat anh dai dien. Anh da tai luu media_id vao anh.json de khong tai lai.

Ban nhap chi co noi dung bai (nguoi dung chot 08/12/2026): HTML thuong cho trinh soan thao Classic (16/12/2026),
anh chen bang [caption] can giua kem chu thich; moi luu y (anh thieu, placeholder, ghi chu ve anh) in o muc LUU Y de bao nguoi dung truoc khi --post.

Thong tin dang nhap doc tu bien moi truong WP_USER va WP_APP_PASSWORD
(Application Password tao trong wp-admin > Nguoi dung > Ho so).
"""
import argparse
import base64
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tien_ich  # noqa: E402

SITE = "https://denlednhaxuongcaocap.com"
API = SITE + "/wp-json"

PLACEHOLDER = re.compile(r"\[(?:CẦN BỔ SUNG|CẦN KIỂM TRA|CHỜ XÁC NHẬN|LINK|ẢNH|Ghi chú)[^\]]*\]")
IMAGE_LINE = re.compile(r"^(?:\*\*)?\[ẢNH:[^\]]*\|\s*tên file:\s*([^\]|]+?)\s*\](?:\*\*)?$")  # dong [ANH] co the in dam **...**
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
BOLD = re.compile(r"\*\*(.+?)\*\*")


# ---------- Markdown -> HTML (chi cac the duoc phep o file Knowledge muc 10) ----------

def inline(text):
    out = html.escape(text, quote=False)
    out = out.replace("`", "")
    # Cat URL ra truoc khi in dam: URL co ** khong bi chen <strong> vao href (22/12/2026)
    url = []

    def cat_url(m):
        url.append(m.group(2))
        # Link ngoai mo tab moi (nguoi dung chot 24/12/2026, Knowledge 9.3)
        trong = re.match(r"https?://(?:www\.)?denlednhaxuongcaocap\.com(?:[/?#:]|$)", m.group(2))
        return '<a href="\0%d\0"%s>%s</a>' % (len(url) - 1, "" if trong else ' target="_blank" rel="noopener"', m.group(1))
    out = LINK.sub(cat_url, out)
    out = BOLD.sub(r"<strong>\1</strong>", out)
    # Placeholder da nam trong doan in dam thi khong boc them <strong>
    out = re.sub(r"<strong>.*?</strong>|" + PLACEHOLDER.pattern,
                 lambda m: m.group(0) if m.group(0).startswith("<strong>") else "<strong>%s</strong>" % m.group(0), out)
    return re.sub("\0(\\d+)\0", lambda m: url[int(m.group(1))], out)


# Video YouTube trong bai blog (nguoi dung chot 24/12/2026, Knowledge 9.8)
VIDEO = re.compile(r"^\[VIDEO:\s*([^|\]]+?)\s*\|\s*link:\s*https://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})[^|\]]*"
                   r"\|\s*kênh:\s*([^|\]]+?)\s*\]$")


def md_to_html(lines, headings=True, danh_so_h=False):
    """Markdown phan B -> HTML thuong (bai blog va danh muc; trinh soan thao cua website la Classic, 16/12/2026).
    headings=False: bien heading thanh doan in dam (khoi ghi chu cua Trang nhap danh muc).
    danh_so_h=True: danh so H2, H3 bai blog va khoi duoi danh muc."""
    out, para, items, list_tag, table, quote = [], [], [], None, [], []
    dem = {"h2": 0, "h3": 0, "faq": False}  # danh so H2, H3 bai blog (nguoi dung chot 16/12/2026)

    def danh_so(level, text):
        if not danh_so_h or level > 3 or re.match(r"^\d+\.\d+", text) or (level == 2 and re.match(r"^\d+\. ", text)):
            return text
        if level == 3:
            text = re.sub(r"^\d+\. ", "", text)  # H3 da co so thu tu rieng (vi du 1. Ten san pham): danh lai theo H2
        if level == 2:
            dem["faq"] = bool(re.match(r"(?i)^(câu hỏi thường gặp|faq)", text))
            if dem["faq"]:
                return text
            dem["h2"] += 1
            dem["h3"] = 0
            return "%d. %s" % (dem["h2"], text)
        if dem["faq"] or not dem["h2"]:
            return text
        dem["h3"] += 1
        return "%d.%d. %s" % (dem["h2"], dem["h3"], text)

    def flush():
        nonlocal para, items, list_tag, table, quote
        if quote:
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(quote)))
            quote = []
        if para:
            text = " ".join(para)
            out.append("<p>%s</p>" % inline(text))
            para = []
        if items:
            out.append("<%s>%s</%s>" % (list_tag, "".join("<li>%s</li>" % inline(i) for i in items), list_tag))
            items, list_tag = [], None
        if table:
            rows = [r for r in table if not re.fullmatch(r"\|[\s:|-]+\|", r)]
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            head = "".join("<th>%s</th>" % inline(c) for c in cells[0])
            body = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in cells[1:])
            t = "<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (head, body)
            out.append(t)
            table = []

    for raw in lines:
        line = raw.rstrip()
        m = re.match(r"^(#{2,4}) (.+)$", line)
        video = VIDEO.match(line.strip())
        if quote and not line.startswith(">"):
            flush()
        if video:
            flush()
            out.append("[embed]https://www.youtube.com/watch?v=%s[/embed]" % video.group(2))
            out.append('<p style="text-align: center;"><em>%s (Video: kênh %s)</em></p>'
                       % (html.escape(video.group(1), quote=False), html.escape(video.group(3), quote=False)))
        elif line.startswith(">"):
            if not quote:
                flush()
            if line[1:].strip():
                quote.append(line[1:].strip())
        elif not line.strip() or line.strip() == "---":
            flush()
        elif m:
            flush()
            level = len(m.group(1))
            m = re.match(r"^(#{2,4}) (.+)$", "%s %s" % (m.group(1), danh_so(level, m.group(2))))
            if not headings:
                out.append("<p><strong>%s</strong></p>" % inline(m.group(2)))
            else:
                out.append("<h%d>%s</h%d>" % (level, inline(m.group(2)), level))
        elif line.startswith("|"):
            if para or items:
                flush()
            table.append(line.strip())
        elif re.match(r"^- ", line):
            if para or table or list_tag == "ol":
                flush()
            list_tag = "ul"
            items.append(line[2:])
        elif re.match(r"^\d+\. ", line):
            if para or table or list_tag == "ul":
                flush()
            list_tag = "ol"
            items.append(re.sub(r"^\d+\. ", "", line))
        else:
            if items or table:
                flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


# ---------- Doc file bai viet (phan A, B, C) ----------

def parse_article(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    sections, current = {}, None
    for line in lines:
        m = re.match(r"^# ([ABC])\.", line)
        if m:
            current = m.group(1)
            sections[current] = []
        elif current:
            sections[current].append(line)
    for key in "ABC":
        if key not in sections:
            sys.exit("Thieu phan %s trong file %s" % (key, path))

    seo = {}
    for line in sections["A"]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] not in ("Trường", "") and not set(cells[0]) <= set("-: "):
            seo[cells[0]] = cells[1]

    body = sections["B"]
    title_idx = next(i for i, l in enumerate(body) if l.startswith("# "))
    title = body[title_idx][2:].strip()
    return seo, title, body[title_idx + 1:], sections["C"]


# ---------- REST API ----------

def credentials():
    user, pwd = tien_ich.bien_moi_truong("WP_USER"), tien_ich.bien_moi_truong("WP_APP_PASSWORD")
    if not user or not pwd:
        sys.exit("Chua co WP_USER va WP_APP_PASSWORD. Xem huong dan trong tools/HUONG_DAN_DANG_NHAP.md")
    return base64.b64encode(("%s:%s" % (user, pwd)).encode()).decode()


def call(method, path, data=None, auth=None):
    req = urllib.request.Request(API + path, method=method)
    req.add_header("User-Agent", "HLB-draft-agent/1.0")
    if auth:
        req.add_header("Authorization", "Basic " + auth)
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        req.add_header("Content-Type", "application/json; charset=utf-8")
    return gui(req, body, method, path)


def gui(req, body, method, path, timeout=60):
    # Thu lai loi tam thoi, cho tang dan 2, 5, 10 giay (theo Retry-After neu co). GET thu lai moi loi tam thoi;
    # POST, PUT chi thu lai 429, 503 (may chu tu choi truoc khi xu ly), de khong tao trung ban nhap.
    cho = [2, 5, 10]
    for lan in range(len(cho) + 1):
        try:
            with urllib.request.urlopen(req, body, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            tam_thoi = e.code in (429, 503) or (method == "GET" and e.code in (500, 502, 504))
            if not tam_thoi or lan == len(cho):
                detail = e.read().decode("utf-8", "replace")[:500]
                raise RuntimeError("%s %s -> HTTP %s: %s" % (method, path, e.code, detail))
            doi = (e.headers.get("Retry-After") if e.headers else None) or ""
            giay = int(doi) if doi.isdigit() and int(doi) <= 60 else cho[lan]
            e.close()
        except OSError as e:  # URLError, va het gio hay dut ket noi luc doc tra loi (TimeoutError, ConnectionError)
            if method != "GET" or lan == len(cho):
                raise RuntimeError("%s %s -> lỗi mạng: %s" % (method, path, getattr(e, "reason", e)))
            giay = cho[lan]
        print("  %s %s lỗi tạm thời, thử lại sau %d giây (lần %d/%d)" % (method, path, giay, lan + 1, len(cho)))
        time.sleep(giay)


def category_id(name):
    slug = re.sub(r"\s+", "-", name.strip().lower())
    known = {"tư-vấn": "tu-van", "tin-tức": "tin-tuc", "công-nghệ": "cong-nghe", "dự-án": "du-an"}
    slug = known.get(slug, slug)
    res = call("GET", "/wp/v2/categories?slug=%s&_fields=id" % urllib.parse.quote(slug))
    return [res[0]["id"]] if res else []


def gui_anh(path, auth):
    """Tai mot file anh len thu vien Media (chua dien Alt, Tieu de, Mo ta); tra ve (id, source_url)."""
    name = os.path.basename(path)
    req = urllib.request.Request(API + "/wp/v2/media", method="POST")
    req.add_header("User-Agent", "HLB-draft-agent/1.0")
    req.add_header("Authorization", "Basic " + auth)
    req.add_header("Content-Type", "image/webp" if name.endswith(".webp") else "image/jpeg")
    req.add_header("Content-Disposition", 'attachment; filename="%s"' % name)
    with open(path, "rb") as f:
        body = f.read()
    media = gui(req, body, "POST", "/wp/v2/media", timeout=120)
    return media["id"], media["source_url"]


def tai_anh_bai(a, auth, luu):
    """Tai anh `a` (muc trong anh.json) len Media neu chua tai hoac file da doi, roi dien Alt, Tieu de, Mo ta.
    luu() ghi anh.json ngay sau moi buoc: buoc sau loi thi lan chay lai dung media_id da co, khong tai trung (22/12/2026)."""
    import hashlib
    path = os.path.join(ROOT, a["file"])
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if a.get("media_id") and a.get("url_da_tai") and a.get("sha_da_tai") == digest:
        print("Dùng lại ảnh đã tải:", a["url_da_tai"])
    else:
        a["media_id"], a["url_da_tai"] = gui_anh(path, auth)
        a["sha_da_tai"], a["chua_ghi_mo_ta"] = digest, True
        a.pop("chu_thich_da_ghi", None)  # media moi chua co chu thich
        luu()
        print("Đã tải ảnh lên Media ID %d: %s" % (a["media_id"], a["url_da_tai"]))
    if a.get("chua_ghi_mo_ta"):
        call("POST", "/wp/v2/media/%d" % a["media_id"], {
            "alt_text": hoa_dau(a["alt"]), "title": hoa_dau(a["alt"]), "description": media_description(a)}, auth=auth)
        del a["chua_ghi_mo_ta"]
        luu()


def hoa_dau(text):
    """Viet hoa chu dau (mo ta, alt trong dong [ANH] co the viet thuong, vi du bai 8524), giu nguyen phan con lai."""
    text = text.strip()
    return text[:1].upper() + text[1:]


def media_description(a):
    """Mo ta anh trong thu vien Media: tao_anh ghi theo noi dung anh that va ngu canh doan van (chot 01/12/2026);
    anh.json cu chua co thi lay chu thich, roi mo ta trong [ANH]."""
    desc = hoa_dau(a.get("mo_ta_media") or a.get("chu_thich") or a["mo_ta"]).rstrip(".") + "."
    if a["nguon"] == "video" and a.get("url_nguon"):
        desc += " Ảnh cắt từ video của %s: %s." % (a.get("tac_gia") or "?", a["url_nguon"])
    elif a.get("nguon_video"):
        desc += " Ảnh ghép, có phần cắt từ video của %s." % "; ".join("%s: %s" % (v["kenh"], v["url"]) for v in a["nguon_video"])
    elif a.get("tac_gia"):
        desc += " Ảnh: %s." % a["tac_gia"]
    elif a["nguon"] == "python" and a.get("kieu") != "ghep-anh-that":
        desc += " Hình minh họa theo số liệu trong bài."
    return desc


# ---------- Anh trong bai ----------

def manifest_path(article):
    return os.path.join(ROOT, "anh", os.path.splitext(os.path.basename(article))[0], "anh.json")


def load_images(article):
    try:
        with open(manifest_path(article), encoding="utf-8") as f:
            return {a["ten"]: a for a in json.load(f)["anh"]}
    except (OSError, ValueError):
        return {}


def bo_anh_loai(body_lines, images):
    """Bo han dong [ANH] cua anh nguoi dung da loai bo tren Bang dieu phoi (trang_thai loai_bo, chot 25/11/2026):
    khong chen anh, khong chu thich, khong tinh la anh thieu. File bai .md giu nguyen dong nay."""
    bo = {t for t, a in images.items() if a.get("trang_thai") == "loai_bo"}
    if not bo:
        return body_lines
    return [l for l in body_lines if not ((m := IMAGE_LINE.match(l.strip())) and m.group(1) in bo)]


def mark_images(body_lines, images):
    """Thay dong [ANH: ... | ten file: x] co anh trong danh sach bang token @@ANH:x@@."""
    out = []
    for line in body_lines:
        m = IMAGE_LINE.match(line.strip())
        if m and m.group(1) not in images:
            continue  # 08/12/2026: cho anh con thieu khong dua vao ban nhap (chi giu noi dung bai), script in danh sach thieu
        out.append("@@ANH:%s@@" % m.group(1) if m else line)
    return out


def image_caption(a):
    """Chu thich hien duoi anh: tao_anh ghi theo noi dung anh that va ngu canh doan van (chot 01/12/2026, bo hau to
    "(anh minh hoa)"); anh.json cu chua co chu_thich thi lay mo ta trong [ANH]."""
    return hoa_dau(a.get("chu_thich") or a["mo_ta"]).rstrip(".")


def caption_html(a):
    cap = html.escape(image_caption(a), quote=False)
    # Anh cat tu video: chu thich ghi nguon anh, link toi video (nguoi dung chot 30/11/2026); anh ghep co phan tu
    # video cung ghi, moi kenh mot link (25/12/2026)
    nguon = [(v["url"], v["kenh"]) for v in a.get("nguon_video") or []]
    if a["nguon"] in ("video", "facebook") and a.get("url_nguon") and a.get("tac_gia"):
        nguon = [(a["url_nguon"], a["tac_gia"])]
    if nguon:
        cap += " (Nguồn ảnh: %s)" % ", ".join('<a href="%s" target="_blank" rel="nofollow noopener">%s</a>' % (
            html.escape(u), html.escape(k, quote=False)) for u, k in nguon)
    return cap


KICH_THUOC_URL = {}  # url -> (rong, cao), moi anh chi tai mot lan


def kich_thuoc_url(url):
    """Kich thuoc that cua anh tren website, doc tu chinh file anh; None, None neu khong doc duoc."""
    if url not in KICH_THUOC_URL:
        from PIL import Image
        try:
            req = urllib.request.Request(urllib.parse.quote(url, safe=":/?&=%"),
                                         headers={"User-Agent": "HLB-draft-agent/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r, Image.open(io.BytesIO(r.read())) as im:
                KICH_THUOC_URL[url] = im.size
        except (OSError, ValueError):
            return None, None
    return KICH_THUOC_URL[url]


def image_size(a):
    if a["nguon"] != "website":
        try:
            from PIL import Image
            with Image.open(os.path.join(ROOT, a["file"])) as im:
                return im.size
        except OSError:
            pass
    url = a.get("url_website") if a["nguon"] == "website" else a.get("url_da_tai")
    return kich_thuoc_url(url) if url else (None, None)


def insert_images(content, images, src_of, preview=False):
    """Chen anh can giua kem chu thich ta anh ben duoi, khong gi khac: ghi chu cho nguoi dung (ghi_chu_duoi_anh,
    nghi van ve anh) khong vao ban nhap, wp_draft in o phan LUU Y truoc khi dang (nguoi dung chot 08/12/2026,
    thay quy tac 02/12/2026 in "Ghi chu: ..." duoi anh).
    Kieu [caption] (theme co CSS .aligncenter, .wp-caption), dung cho bai blog va danh muc; preview doi sang <figure>."""
    def repl(m):
        a = images[m.group(1)]
        alt = html.escape(hoa_dau(a["alt"]))
        cap = caption_html(a)
        mid = a.get("media_id")
        w, h = image_size(a)
        size = ' width="%d" height="%d"' % (w, h) if w else ""
        if preview:
            return ('<figure class="aligncenter"><img src="%s" alt="%s"%s><figcaption>%s</figcaption></figure>'
                    % (html.escape(src_of(a)), alt, size, cap))
        # Trinh soan thao Classic xoa [caption] khi luu hoac copy neu the <img> thieu width hoac chu thich trong
        # (plugin wpeditimage), nen thieu thi dung, khong day len (25/12/2026)
        if not w or not cap.strip():
            sys.exit("Anh %s %s: WordPress se xoa chu thich khi luu bai. Chua ghi noi dung len website; "
                     "kiem tra anh.json, link anh roi chay lai."
                     % (m.group(1), "khong doc duoc kich thuoc" if not w else "chua co chu thich"))
        img = '<img class="size-full%s" src="%s" alt="%s"%s>' % (
            " wp-image-%d" % mid if mid else "", html.escape(src_of(a)), alt, size)
        return '[caption id="%s" align="aligncenter" width="%d"]%s %s[/caption]' % (
            "attachment_%d" % mid if mid else "", w, img, cap)
    return re.sub(r"(?:<p>)?@@ANH:([^@]+)@@(?:</p>)?", repl, content)


def split_images(images, body_lines):
    """Tach anh dung duoc va cac cho [ANH] con thieu (khong co anh, chua duoc duyet tren trang Duyet anh HLB,
    hoac anh sai chuan JPG 800-850 x 400-800, toi da 200 KB)."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from tao_anh import loi_chuan
    valid, missing = {}, []
    for ten, a in images.items():
        if a.get("trang_thai") != "duyet":
            ok = False
        elif a["nguon"] == "website":
            ok = bool(a.get("url_website"))
        else:
            path = os.path.join(ROOT, a["file"])
            ok = os.path.isfile(path) and not loi_chuan(path)
        if ok:
            valid[ten] = a
    for line in body_lines:
        m = IMAGE_LINE.match(line.strip())
        if m and m.group(1) not in valid:
            missing.append(m.group(1))
    if valid and not any(a.get("dai_dien") for a in valid.values()):
        next(iter(valid.values()))["dai_dien"] = True  # anh dai dien thieu thi lay anh dau tien co san
    return valid, missing


# ---------- Luu y cho nguoi dung truoc khi dang ----------

def luu_y(body_lines, images, missing):
    """Nhung dieu nguoi dung can biet truoc khi len nhap (nguoi dung chot 08/12/2026): agent de xuat truoc,
    ban nhap chi co noi dung bai. Gom cho [ANH] thieu, placeholder con trong phan B, ghi chu ve tung anh
    (nguon, nghi van, doi ten), anh chua ghi doi chieu ngu canh."""
    ds = []
    if missing:
        ds.append("Cho [ẢNH] chua co anh da duyet, khong dua vao nhap: " + ", ".join(missing))
    for l in body_lines:
        if PLACEHOLDER.search(l) and not IMAGE_LINE.match(l.strip()):
            ds.append("Phan B con cho can bo sung (se in dam trong nhap): " + l.strip()[:160])
    chua_doi_chieu = []
    for ten, a in images.items():
        if a.get("ghi_chu_duoi_anh"):
            ds.append("Anh %s: %s" % (ten, a["ghi_chu_duoi_anh"]))
        if a.get("ly_do_doi_ten"):
            ds.append("Anh %s khac goi y trong bai: %s" % (ten, a["ly_do_doi_ten"]))
        if not a.get("khop_ngu_canh"):
            chua_doi_chieu.append(ten)
    if chua_doi_chieu:
        ds.append("Anh chua ghi doi chieu ngu canh (tao_anh.py ghi --khop-ngu-canh), xem lai anh co dung y doan van: "
                  + ", ".join(chua_doi_chieu))
    return ds


def bo_sung_media_website(a, auth):
    """Anh lay tu thu vien Media co san cua website: dien truong con trong (alt, chu thich, mo ta) va doi tieu de
    dang ten file (khong co dau cach) thanh alt, de anh nao trong bai cung du ten, alt, chu thich, mo ta.
    Alt, mo ta khong ghi de truong da co vi media co the dang dung o bai khac; chu thich thi ghi de."""
    mid = a.get("media_id")
    if not mid or a.get("bo_sung_media_da_ghi"):
        return
    m = call("GET", "/wp/v2/media/%d?context=edit&_fields=title,alt_text,caption,description" % mid, auth=auth)
    moi = {}
    if " " not in m["title"]["raw"].strip():
        moi["title"] = hoa_dau(a["alt"])
    if not m["alt_text"].strip():
        moi["alt_text"] = hoa_dau(a["alt"])
    # Chu thich: luon ghi dung chu thich dang hien duoi anh trong bai (nguoi dung chot 16/12/2026), de truong "Chu thich"
    # trong thu vien Media khop voi bai, khong de chu thich cu cua bai khac
    if m["caption"]["raw"].strip() != image_caption(a):
        moi["caption"] = image_caption(a)
    if not re.sub(r"<[^>]+>", "", m["description"]["raw"]).strip():
        moi["description"] = media_description(a)
    if moi:
        call("POST", "/wp/v2/media/%d" % mid, moi, auth=auth)
        print("Bo sung Media %d: %s" % (mid, ", ".join(moi)))
    a["bo_sung_media_da_ghi"] = True


def len_media(a, auth, luu):
    """Dua mot anh len Media (hoac dung lai) va ghi alt, chu thich khop voi bai. Dung chung cho blog va danh muc."""
    if a["nguon"] == "website":
        bo_sung_media_website(a, auth)
        return
    tai_anh_bai(a, auth, luu)
    # Anh dung lai tu bai khac: media dung chung, khong ghi de chu thich cua bai goc
    if not a.get("dung_lai_tu") and a.get("chu_thich_da_ghi") != image_caption(a):
        call("POST", "/wp/v2/media/%d" % a["media_id"], {
            "caption": image_caption(a), "alt_text": hoa_dau(a["alt"]), "title": hoa_dau(a["alt"]),
            "description": media_description(a)}, auth=auth)
        a["chu_thich_da_ghi"] = image_caption(a)


# ---------- Ghep noi dung ban nhap ----------

def build(seo, title, body_lines, notes_lines, mode, original):
    """Noi dung ban nhap chi gom phan B (nguoi dung chot 08/12/2026: bo khoi ghi chu bien tap phia tren,
    chi giu noi dung bai dang). SEO title, meta, focus keyword da dien vao Rank Math; phan C o file bai va Bang dieu phoi.
    Xuat HTML thuong (khong comment khoi <!-- wp:... -->, nguoi dung chot 16/12/2026: trinh soan thao la Classic nen
    comment khoi hien thanh ma thua); anh chen sau bang [caption] can giua."""
    return md_to_html(body_lines, danh_so_h=True)


def fill_rank_math(post_id, seo, auth):
    """Dien focus keyword, SEO title, meta description vao Rank Math (ca khi tao moi lan ghi de ban nhap)."""
    meta = {
        "rank_math_focus_keyword": seo.get("Focus keyword", ""),
        "rank_math_title": seo.get("SEO title", ""),
        "rank_math_description": seo.get("Meta description", ""),
    }
    try:
        call("POST", "/rankmath/v1/updateMeta",
             {"objectType": "post", "objectID": post_id, "meta": meta}, auth=auth)
        print("Da dien SEO title, meta description, focus keyword vao Rank Math.")
    except RuntimeError as e:
        print("Chua dien duoc Rank Math tu dong, dien tay SEO title, meta description, focus keyword (phan A cua file bai):", e)


def ban_nhap_trung(slug, draft_title, title, auth):
    """ID ban nhap da co cua bai nay. Tim theo slug truoc (khong doi khi sua tieu de), roi theo dung tieu de."""
    dau = "/wp/v2/posts?status=draft&context=edit&_fields=id,title&"
    theo_slug = call("GET", dau + "slug=" + urllib.parse.quote(slug), auth=auth) if slug else []
    trung = theo_slug or [p for p in call("GET", dau + "search=" + urllib.parse.quote(title[:60]), auth=auth)
                          if p["title"]["raw"] == draft_title]
    return trung[0]["id"] if trung else None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("article")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--new", action="store_true", help="chu de moi")
    group.add_argument("--update", type=int, metavar="POST_ID", help="viet lai bai da co")
    ap.add_argument("--post", action="store_true", help="gui len website (mac dinh chi tao file xem truoc)")
    ap.add_argument("--force", action="store_true", help="van tao du da co ban nhap trung tieu de")
    ap.add_argument("--draft-id", type=int, help="ghi de noi dung len ban nhap da tao (chi ap dung cho ban nhap)")
    ap.add_argument("--khong-anh", action="store_true", help="bo qua anh trong anh/<ten bai>/anh.json")
    ap.add_argument("--bo-qua-phieu", action="store_true",
                    help="dang tam nhap khi bai chua co phieu DAT; agent chi dung khi nguoi dung bao, kem --nguoi-dung-cho-phep")
    ap.add_argument("--nguoi-dung-cho-phep", metavar="LOI_NGUOI_DUNG",
                    help="nguyen van loi nguoi dung bao dang tam nhap (chat hoac Bang dieu phoi), bat buoc voi --bo-qua-phieu")
    args = ap.parse_args()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import duong_dan
    args.article = duong_dan.tim_bai(args.article)

    if args.bo_qua_phieu and args.post:
        # Nguoi dung chot 08/12/2026: bai het 2 vong chua DAT, nguoi dung bao dang tam nhap thi agent lam theo.
        # Ghi lai loi cho phep va ly do chua dat de truy lai; van chi la ban nhap.
        loi = (args.nguoi_dung_cho_phep or "").strip()
        if len(loi) < 5:
            sys.exit("--bo-qua-phieu can --nguoi-dung-cho-phep \"<nguyen van loi nguoi dung bao dang tam nhap>\"")
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import phieu_duyet
        chua_dat = phieu_duyet.kiem(os.path.abspath(args.article))
        os.makedirs(os.path.join(ROOT, ".danh_gia"), exist_ok=True)
        with open(os.path.join(ROOT, ".danh_gia", "dang_tam.jsonl"), "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"bai": os.path.basename(args.article), "luc": tien_ich.bay_gio().isoformat(timespec="seconds"),
                                "nguoi_dung_cho_phep": loi, "ly_do_chua_dat": chua_dat}, ensure_ascii=False) + "\n")
        print("DANG TAM NHAP theo loi nguoi dung: %s" % loi)
        for r in chua_dat:
            print("- Chua dat: " + r)

    if args.post and not args.bo_qua_phieu:
        # Kiem tra ngay trong script, khong chi dua vao hook PreToolUse: phien cloud co the khong nap hook
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import phieu_duyet
        reasons = phieu_duyet.kiem(os.path.abspath(args.article))
        if reasons:
            print("Chua duoc dang ban nhap:", file=sys.stderr)
            for r in reasons:
                print("- " + r, file=sys.stderr)
            sys.exit("Lam theo vong duyet trong CLAUDE.md. Het 2 vong chua dat: bao nguoi dung ly do; nguoi dung bao dang tam "
                     "thi chay lai voi --bo-qua-phieu --nguoi-dung-cho-phep \"<loi nguoi dung>\".")

    seo, title, body, notes = parse_article(args.article)
    images = {} if args.khong_anh else load_images(args.article)
    all_images = images
    body = bo_anh_loai(body, images)
    images, missing = split_images(images, body) if images else ({}, [])
    if not images:  # bai chua co anh.json: moi cho [ANH] deu thieu
        missing = [m.group(1) for l in body if (m := IMAGE_LINE.match(l.strip()))]
    can_luu_y = luu_y(body, images, missing)
    body = mark_images(body, images)
    mode = "update" if args.update else "new"

    original = None
    if mode == "update":
        o = call("GET", "/wp/v2/posts/%d?_fields=id,link,title,status" % args.update)
        original = {"id": o["id"], "link": o["link"], "title": html.unescape(o["title"]["rendered"])}
        draft_title = "[CẬP NHẬT #%d] %s" % (o["id"], title)
        draft_slug = "ban-nhap-cap-nhat-%d" % o["id"]
    else:
        slug = seo.get("Slug", "").split(" ")[0]
        if slug and call("GET", "/wp/v2/posts?slug=%s&_fields=id,link" % urllib.parse.quote(slug)):
            sys.exit("Slug '%s' da co bai cong khai tren website. Day la bai cu, hay dung --update." % slug)
        draft_title = "[MỚI] " + title
        draft_slug = slug

    # 08/12/2026: ban nhap chi co noi dung bai; cho [ANH] thieu, ghi chu ve anh in o LUU Y ben duoi
    content = build(seo, title, body, notes, mode, original)
    preview = os.path.splitext(args.article)[0] + ".preview.html"
    preview_dir = os.path.dirname(os.path.abspath(preview))

    def local_src(a):
        if a["nguon"] == "website":
            return a["url_website"]
        return os.path.relpath(os.path.join(ROOT, a["file"]), preview_dir).replace("\\", "/")

    with open(preview, "w", encoding="utf-8", newline="\n") as f:
        f.write("<!doctype html><meta charset=utf-8><title>%s</title>"
                "<style>img{max-width:100%%;height:auto}.aligncenter{display:block;margin:1em auto;text-align:center}"
                "figure.aligncenter{display:table}figcaption{font-size:14px;color:#555;margin-top:6px;text-align:center}"
                "</style><h1>%s</h1>\n%s"
                % (html.escape(draft_title), html.escape(draft_title),
                   insert_images(content, images, local_src, preview=True)))
    print("Tieu de ban nhap:", draft_title)
    print("File xem truoc:", preview)
    if all_images:
        print("Anh: chen %d anh tu %s" % (len(images), os.path.relpath(manifest_path(args.article), ROOT)))
    if can_luu_y:
        print("\nLUU Y CHO NGUOI DUNG (bao truoc khi --post, KHONG nam trong ban nhap):")
        for i, x in enumerate(can_luu_y, 1):
            print("%d. %s" % (i, x))

    if not args.post:
        print("Chua gui len website. Them --post de tao ban nhap.")
        return

    auth = credentials()

    # Kiem ban nhap truoc khi tai anh (29/12/2026): anh len Media la cong khai ngay, dung sau buoc do thi da muon
    if args.draft_id:
        cur = call("GET", "/wp/v2/posts/%d?context=edit&_fields=id,status" % args.draft_id, auth=auth)
        if cur["status"] != "draft":
            sys.exit("Bai ID %d khong phai ban nhap (status=%s). Khong ghi de." % (args.draft_id, cur["status"]))
    elif not args.force:
        dup = ban_nhap_trung(draft_slug, draft_title, title, auth)
        if dup:
            sys.exit("Bai nay da co ban nhap (ID %s). Them --draft-id %s de ghi de ban nhap do, hoac --force neu van muon tao them."
                     % (dup, dup))

    # Tai anh len thu vien Media; anh nguon website dung lai URL co san; anh da tai va chua doi thi khong tai lai
    featured = None
    if images:
        def luu():
            with open(manifest_path(args.article), encoding="utf-8") as f:
                manifest = json.load(f)
            manifest["anh"] = [images.get(t, a) for t, a in all_images.items()]
            tien_ich.ghi_json(manifest_path(args.article), manifest)

        for a in images.values():
            len_media(a, auth, luu)
            if a.get("dai_dien"):
                featured = a.get("media_id")
        luu()
        content = insert_images(content, images, lambda a: a.get("url_da_tai") or a["url_website"])

    if args.draft_id:
        # Phan A co the da doi sau lan tao ban nhap: cap nhat ca excerpt va Rank Math, khong chi noi dung
        update = {"title": draft_title, "content": content, "excerpt": seo.get("Excerpt", "")}
        if featured:
            update["featured_media"] = featured
        call("POST", "/wp/v2/posts/%d" % args.draft_id, update, auth=auth)
        print("Da cap nhat ban nhap ID", args.draft_id)
        fill_rank_math(args.draft_id, seo, auth)
        print("Mo de duyet:", "%s/wp-admin/post.php?post=%d&action=edit" % (SITE, args.draft_id))
        return

    new_post = {
        "title": draft_title,
        "content": content,
        "status": "draft",
        "slug": draft_slug,
        "excerpt": seo.get("Excerpt", ""),
        "categories": category_id(seo.get("Category", "Tư vấn")),
    }
    if featured:
        new_post["featured_media"] = featured
    post = call("POST", "/wp/v2/posts", new_post, auth=auth)
    print("Da tao ban nhap ID", post["id"])
    print("Mo de duyet:", "%s/wp-admin/post.php?post=%d&action=edit" % (SITE, post["id"]))

    fill_rank_math(post["id"], seo, auth)


if __name__ == "__main__":
    main()

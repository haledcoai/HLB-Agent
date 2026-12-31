"""Kiem tra loi co hoc cua bai viet (file .md co phan A, B, C) truoc khi dua ban nhap len website.

Cach dung:
  python tools/kiem_tra_bai.py <file_bai.md>
  python tools/kiem_tra_bai.py <file_bai.md> --gon      # chi in LOI, CANH BAO va mot dong tom tat (agent danh gia dung)
  python tools/kiem_tra_bai.py <file_bai.md> --csv du_lieu_san_pham_HLB_26-10-2026.csv
  python tools/kiem_tra_bai.py <file_bai.md> --truoc-cham   # nhu --gon, va thoat ma 1 khi con cho PHAI SUA TRUOC KHI CHAM
  python tools/kiem_tra_bai.py --tra 16.500             # tra CSV: model, quang thong, gia, cong suat; dem so dong khop
  python tools/kiem_tra_bai.py --cap-nhat-quy-tac       # ghi lai ma file goc vao cham_chung.md sau khi da cap nhat file nay
  python tools/kiem_tra_bai.py --cap-nhat-quy-tac --danh-muc   # tuong tu cho cham_danh_muc.md

Chi bat loi may kiem tra duoc: dau gach, emoji, tu cam, link, do dai SEO, dinh dang so,
doi chieu so lieu voi file CSV san pham, ma tieu chuan voi tieu_chuan_da_kiem.csv,
heading voi outline da chot va doan trung voi bai top SERP (tools/nghien_cuu.py). Chat luong noi dung do agent danh-gia-noi-dung-blog (bai blog) hoac danh-gia-danh-muc (DM_*.md) danh gia.
Ma thoat: 0 = khong co LOI, 1 = co LOI can sua, 2 = file sai cau truc.

File DM_<slug>.md (noi dung danh muc, Agent Danh muc, viet_danh_muc.md) kiem theo che do danh muc: khong co H1,
phan B chia [KHỐI TRÊN] / [KHỐI DƯỚI], khoi tren 60-110 tu co tu khoa chinh, model nhac trong bai phai thuoc danh muc
(nghien_cuu/DM_<slug>/san_pham.json do tools/danh_muc.py doc ghi), link noi bo 2-6, khong link ve chinh danh muc.
"""
import argparse
import csv
import datetime
import glob
import hashlib
import json
import os
import re
import sys
import time
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duong_dan  # noqa: E402
import tien_ich  # noqa: E402
import nghien_cuu  # noqa: E402
import wp_draft  # mau VIDEO
import tieu_de  # noqa: E402
import trung_noi_bo  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUY_TAC = os.path.join(ROOT, "cham_chung.md")
# Tu 08/12/2026 file 1 la quy tac chung (blog va danh muc), viet_blog/ chi phan rieng cua blog
NGUON_QUY_TAC = ("1_Project_Instructions_HLB.md", "viet_blog/nghien_cuu.md", "viet_blog/viet.md",
                 "2_Knowledge_Du_lieu_tham_chieu_HLB.md")
# Tu 08/12/2026 quy_tac_cham_danh_muc.md gop vao cham_danh_muc.md
QUY_TAC_DM = os.path.join(ROOT, "cham_danh_muc.md")
NGUON_QUY_TAC_DM = ("1_Project_Instructions_HLB.md", "viet_danh_muc.md", "2_Knowledge_Du_lieu_tham_chieu_HLB.md")
DA_KIEM = os.path.join(ROOT, ".danh_gia", "_da_kiem.json")
LINK_DA_MO = os.path.join(ROOT, ".danh_gia", "_link_da_mo.json")
HAN_LINK = 2 * 3600  # giay, bang han cua lan kiem tra co hoc (phieu_duyet.HAN_DA_KIEM)
SITE_HOST = "denlednhaxuongcaocap.com"
HOTLINES = {"0967569588", "02437918122"}

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
KHOI_TREN, KHOI_DUOI = "[KHỐI TRÊN]", "[KHỐI DƯỚI]"
DM = False  # file DM_*.md: che do danh muc (dat trong main)
LOAI_BO = {}  # anh nguoi dung bam "Loai bo anh" tren bang (anh/<bai>/anh.json, trang_thai loai_bo): ten file -> muc
PLACEHOLDER = re.compile(r"\[(CẦN BỔ SUNG|CẦN KIỂM TRA|CHỜ XÁC NHẬN|LINK|ẢNH)[^\]]*\]")
IMAGE = re.compile(r"\[ẢNH:([^\]]*)\]")
BAO_NGUON = re.compile(r"\btrang (?:sản phẩm |hãng |bán hàng )?(?:ghi|không ghi|cho biết|đăng|không đăng)\b|\b(?:theo|trên) trang (?:sản phẩm|hãng|bán hàng|nhà cung cấp|của|là)|\bhãng (?:chưa|không) công bố\b")
# Hang khac HLB hay gap trong bai so sanh, toplist (bao hanh cua ho khong theo chinh sach 2 nam cua HLB)
HANG_KHAC = re.compile(r"\b(philips|rạng đông|điện quang|duhal|mpe|paragon|potech|benwei|athaco|polyled|crown extra|kingled|nanoco|hasoco|osram|panasonic|opple)\b")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍]")

# Khong link toi cac domain nay (file 1 muc 3, muc 5; Knowledge 9.3)
BANNED_DOMAINS = ("haledco.com", "philips.", "signify.com", "rangdong", "dienquang",
                  "shopee.", "lazada.", "tiki.vn", "sendo.vn")
GENERIC_ANCHOR = ("tại đây", "xem thêm", "click", "bấm vào", "link này")

# Tu tuyet doi (file 1 muc 6.3, Knowledge 8.4)
ABSOLUTE = ["100%", "duy nhất", r"số 1(?![\d.,])", "hoàn hảo", "tốt nhất", "rẻ nhất", "hot nhất",
            "hàng đầu", "vượt trội", "siêu sáng", "đứng đầu"]

# Cam ket khong lam duoc (nguoi dung chot 24/12/2026, file 1 muc 6.3)
CAM_KET = re.compile(r"bảo hành (?:trọn đời|vĩnh viễn)|không bao giờ (?:bị )?(?:hỏng|hư|cháy)")

# Cum van mau kieu AI (Knowledge 8.4)
AI_PHRASES = [
    "trong thời đại công nghệ", r"(^|[.!?]\s+)ngày nay", r"hiện nay,.*ngày càng phổ biến",
    "không còn xa lạ", "bạn đang băn khoăn", "bài viết dưới đây sẽ giúp",
    "trong bài viết này", "đóng vai trò quan trọng", "không thể phủ nhận", "có thể nói",
    "đáng chú ý là", "một cách hiệu quả", "đáp ứng mọi nhu cầu", "giải pháp tối ưu",
    "lựa chọn hàng đầu", "nâng tầm", "trải nghiệm tuyệt vời", "xu hướng tất yếu", "chìa khóa",
    "bí quyết", "khám phá", "tất tần tật",
]

# Bo giong van 01/12/2026 (1_Project_Instructions_HLB.md muc 6): LOI chan dang, CANH BAO de agent cham xem ngu canh
GIONG_LOI = {
    r"quý khách": "Không gọi \"quý khách\", dùng \"bạn\" hoặc \"khách hàng\"",
    r"hlb chúng tôi": "Không viết \"HLB chúng tôi\", chọn \"HLB\" hoặc \"chúng tôi\"",
    r"chắc chắn rồi": "Không mở câu trả lời bằng \"Chắc chắn rồi\", dùng \"Có. ...\" hoặc \"Không. ...\"",
    r"trong thời đại ngày nay": "Câu mở sáo rỗng, vào thẳng nhu cầu hoặc định nghĩa",
}
GIONG_CANH_BAO = {
    r"khá tốt|tương đối (tốt|bền|ổn|sáng|cao)": "Từ làm yếu sản phẩm, nêu thông số đạt được",
    r"nổi trội": "Tính từ quảng cáo, gắn với thông số hoặc căn cứ, hoặc bỏ",
    # 31/12/2026 (nguoi dung chot): duoc goi "den cao cap HLB", nhung khong di cung "gia re", "gia mem" trong mot doan
    r"cao cấp.*giá (rẻ|mềm)|giá (rẻ|mềm).*cao cấp": "\"cao cấp\" đi cùng \"giá rẻ\", \"giá mềm\" trong một đoạn, đổi thành \"giá tốt\"",
    # 31/12/2026 (nguoi dung chot, file 1 muc 6.2): khong bao cao so dem mau, so hang
    r"danh mục (hiện |đang )?(có|gồm)( hơn| tới)? \d+ (mẫu|model|thương hiệu|hãng)|(cả|toàn bộ) \d+ (mẫu|model)|\d+ (mẫu|model)( đạt)? ip\d\d": "Đếm số mẫu không giúp khách chọn đèn, gọi bằng tên dòng, tên hãng hoặc \"các mẫu\" (file 1 mục 6.2)",
    r"(trên|dưới|từ|hơn)\s*[<>≤≥]": "Lặp ký hiệu với chữ, viết \"trên 35.000 giờ\" (Knowledge 8.3)",
}

# Cau quang cao chua kiem chung tren website (Knowledge muc 5)
UNVERIFIED = {
    r"70\s*%.{0,20}điện(?![^.\n]{0,80}so với)": "\"tiết kiệm 70% điện\" phải ghi kèm so với đèn nào (ví dụ đèn cao áp, huỳnh quang cùng độ sáng)",
    r"làm mát.{0,20}30\s*%": "\"tăng hiệu quả làm mát 30%\" không có nguồn",
    r"chiếu sáng liên tục quá 10": "câu \"không nên chiếu sáng quá 10 tiếng\" mâu thuẫn thực tế",
    r"trong vòng tuần": "\"đổi trả trong vòng tuần\" thiếu số ngày",
    # Hang OEM mang ten model rieng (nguoi dung chot 22/12/2026): khong ghi "theo cong bo cua HALEDCO"
    r"^(?!.*theo dây chuyền sản xuất của haledco).*(graphene|tcplus)|(graphene|tcplus).*theo công bố của haledco|theo công bố của haledco.*(graphene|tcplus)":
        "Graphene, TCPlus 5s phải ghi \"theo dây chuyền sản xuất của HALEDCO\", không ghi \"theo công bố của HALEDCO\"",
    r"(graphene|tcplus).*\d\s*(%|°\s?c|độ c\b)|\d\s*(%|°\s?c|độ c\b).*(graphene|tcplus)":
        "Graphene, TCPlus 5s chỉ mô tả công nghệ, không nêu số liệu hiệu quả tản nhiệt (người dùng chốt 22/12/2026)",
}

# Vai tro thuong hieu (Knowledge muc 1)
BRAND_ROLE = {
    r"hlb\s+(tự\s+)?(sản xuất|lắp ráp)": "HLB phân phối đèn LED nhiều thương hiệu, không viết \"HLB sản xuất\"",
    r"(hlb|chúng tôi)\s+là\s+(nhà|đơn vị|công ty|hãng)\s+sản xuất": "HLB là đơn vị phân phối, không phải nhà sản xuất",
    r"(do|của)\s+(hlb|chúng tôi)\s+(tự\s+)?(sản xuất|lắp ráp)": "HLB là đơn vị phân phối, không sản xuất, không lắp ráp",
    r"(xưởng|nhà máy)\s+(sản xuất\s+)?(của|thuộc)\s+(hlb|chúng tôi)": "HLB là đơn vị phân phối, không có xưởng, nhà máy",
    r"hlb.{0,40}(trực thuộc|công ty con|chi nhánh).{0,20}haledco":
        "thông tin nội bộ, chỉ nói \"HLB đặt nhà máy HALEDCO lắp ráp\" (người dùng chốt 31/12/2026)",
    r"nhà máy của (chúng tôi|hlb)": "HLB là đơn vị phân phối, không có nhà máy",
    r"chúng tôi (tự\s+)?(sản xuất|lắp ráp)": "HLB là đơn vị phân phối, không sản xuất, không lắp ráp",
    r"hlb.{0,40}(từ|năm|thành lập|ra đời)\s*(năm\s*)?2011": "mốc 2011 là của HALEDCO, HLB phân phối từ 2018",
    r"\d+\s+năm kinh nghiệm": "không tự tính số năm kinh nghiệm, ghi năm bắt đầu",
    r"haledco\.com": "không nhắc hoặc link haledco.com",
}

# HALEDCO la don vi san xuat va phan phoi (nhac lai 26/10/2026): "den do HALEDCO san xuat" la dung.
# 31/12/2026: bo lenh cam "dong cao cap" (11/11/2026), chi con cam ghi nhu ten hang. 08/12/2026: model chi co ten dong la den HLB phan phoi, lap rap tai nha may HALEDCO.
BRAND_ROLE_WARN = {
    r"(hãng|thương hiệu)(\s+sản xuất)?\s*[:|]?\s*đèn led nhà xưởng cao cấp":
        "\"Đèn led nhà xưởng cao cấp\" không phải tên hãng, ghi \"HLB\" (HLB đặt nhà máy HALEDCO lắp ráp)",
}

# Thuat ngu thong nhat (Knowledge muc 7)
TERMS = {
    "cos phi": "hệ số công suất (PF)", "rửa sáng": "chiếu sáng phủ đều", "mạnh mẽ": "chiếu sáng mạnh",
    # 07/12/2026 (nguoi dung chot): thuat ngu chuan cho lm/W la "hieu suat phat quang"
    "hiệu suất chiếu sáng": "hiệu suất phát quang", "hiệu quả phát sáng": "hiệu suất phát quang",
    "cường độ sáng": "độ rọi", "nguồn led": "driver (bộ nguồn)", "nguồn đèn": "driver (bộ nguồn)",
    "góc mở": "góc chiếu", "độ trung thực màu": "chỉ số hoàn màu (Ra)",
    "chỉ số chống nước": "cấp bảo vệ IP",
}

# Cau noi toi da 2 lan moi kieu (file 1 muc 6.3)
CONNECTORS = {
    "Điều này": r"\bđiều này\b", "Ngoài ra": r"\bngoài ra\b", "Bên cạnh đó": r"\bbên cạnh đó\b",
    "Không chỉ... mà còn": r"\bkhông chỉ\b.*\bmà còn\b", "Việc... (đầu câu)": r"(^|[.!?]\s+)việc\s",
}

# Dinh dang so (Knowledge 8.3)
NUMBER_RULES = [
    (re.compile(r"\b\d+ W\b(?!/)"),"công suất viết liền, ví dụ 100W"),
    (re.compile(r"\b\d{4} K\b"), "nhiệt độ màu viết liền, ví dụ 6500K"),
    (re.compile(r"(?<![\d.\w])\d+\.\d{1,2}(?![\d.])"), "số thập phân dùng dấu phẩy, ví dụ 0,98"),
    (re.compile(r"(?<![\d.,/\w-])\d{5,}(?![\d.,])\s*(lm|giờ|đồng|lux|m²)"), "hàng nghìn dùng dấu chấm, ví dụ 19.500 lm"),
    (re.compile(r"(?<![\d.,])\d{1,3},\d{3}(?![\d,])"), "nếu là hàng nghìn thì dùng dấu chấm (1.200), dấu phẩy chỉ cho thập phân"),
    (re.compile(r"\d\s+-\s+\d"), "khoảng giá trị dùng hyphen không dấu cách, ví dụ 6-8 m"),
    (re.compile(r"\d(lm/W|lm|lux)\b"), "đơn vị có dấu cách, ví dụ 130 lm/W, 300 lux"),
]


TRUOC_CHAM = "[SỬA TRƯỚC KHI CHẤM] "


class Report:
    def __init__(self):
        self.items = {"LỖI": [], "CẢNH BÁO": [], "THÔNG TIN": []}

    def add(self, level, line, msg):
        self.items[level].append((line, msg))

    def error(self, line, msg):
        self.add("LỖI", line, msg)

    def warn(self, line, msg):
        self.add("CẢNH BÁO", line, msg)

    def truoc_cham(self, line, msg):
        """Canh bao may do chac chan (cau, doan, tra loi nhanh, CTA, bang y): Agent viet phai sua truoc khi goi agent
        cham (Opus), 22/12/2026. Van la canh bao: khong doi muc loi khi cham, khong chan dang nhap."""
        self.warn(line, TRUOC_CHAM + msg)

    def info(self, line, msg):
        self.add("THÔNG TIN", line, msg)


def no_accent(text):
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def norm(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def to_int(num):
    return int(re.sub(r"[.,\s]", "", num))


def short(text, n=70):
    text = text.strip()
    return text if len(text) <= n else text[:n] + "..."


# ---------- Doc file bai viet ----------

def parse(path):
    with open(path, encoding="utf-8") as f:
        # NFC: chu dang to hop (NFD, thuong gap khi dan tu web, macOS) lam regex tu cam, [CAN BO SUNG] khong khop
        lines = unicodedata.normalize("NFC", f.read()).splitlines()
    sections, current = {}, None
    for no, line in enumerate(lines, 1):
        m = re.match(r"^# ([ABC])\.", line)
        if m:
            current = m.group(1)
            sections[current] = []
        elif current:
            sections[current].append((no, line))
    return sections


def seo_fields(section_a):
    seo = {}
    for no, line in section_a:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] not in ("Trường", "") and not set(cells[0]) <= set("-: "):
            seo[cells[0]] = (no, cells[1])
    return seo


def strip_markup(text):
    text = PLACEHOLDER.sub(" ", text)
    text = LINK.sub(r"\1", text)
    return re.sub(r"[*`#|]", " ", text)


# ---------- Cac nhom kiem tra ----------

# Tieu de viet nhu bao cao gui nguoi duyet (nguoi dung chot 15/12/2026, file 1 muc 7.1)
TIEU_DE_BAO_CAO = re.compile(r"lên Google|đã gặp nhưng|chưa đưa vào danh sách|các mẫu đã kiểm", re.I)

# Lo hau truong nghien cuu (nguoi dung chot 22/12/2026, file 1 muc 7.1). Chi bat cum chac chan, agent cham doc phan con lai
_NGAY = r"(?:ngày )?\d{1,2}/\d{1,2}"
HAU_TRUONG = {
    "nói về chính bài viết": re.compile(
        r"(?:^|[.!?:;,] |\bnên |\bvà )(?:qua )?bài(?: viết)?(?: này)?(?: sẽ)? (?:nêu|so|gom|gồm|chia|chỉ|giải thích|phân biệt|"
        r"tổng hợp|đặt|hướng dẫn|giúp|theo|là|giới thiệu|phân tích|liệt kê|trình bày|cung cấp|tập trung|đi)\b"
        r"|\bqua bài\b|\bdùng bài (?:này )?để\b|\btheo góc (?:người|nhà)\b|\bsố thứ tự (?:không|chỉ)\b|\bkhông phải (?:bảng )?xếp hạng\b"
        r"|\bkhông xếp hạng\b|\bchúng tôi nêu\b"),
    "kể việc tra cứu": re.compile(
        r"\bchúng tôi (?:đã )?(?:rà|tra|quét|đọc|tìm thấy|không tìm thấy)\b|(?<!kiểm )\b(?:đọc|rà|tra|quét|truy cập)(?: lại)? " + _NGAY +
        r"|\btại ngày viết\b|\bđúng tại ngày\b|\bwebsite (?:của )?hlb (?:hiện )?(?:chưa|không) có\b|\bô tìm kiếm\b"),
    "đáp lại trang khác": re.compile(
        r"\b(?:nhiều|một số|các|vài) (?:trang|website|bài viết)(?: bán hàng| khác| web)?\b(?! sản phẩm| trại)"
        r"|\bnhiều nguồn (?:mô tả|ghi|cho|nói|nêu)\b|\b(?:các|những|nhiều|mà) bài top\b|\bbài top (?:chưa|không|khác|đang|trên)\b|\bđối thủ\b"),
    "nói về từ khóa, việc tìm kiếm": re.compile(
        r"\bnhiều người tìm\b|\bngười tìm (?:kiếm|bằng)\b|\btừ khóa\b|\bserp\b|\b(?:trên|lên|top) google\b|\bcâu trả lời cho \""),
}


# Mot cau gioi thieu bai duoc phep trong sapo blog (nguoi dung chot 24/12/2026, viet.md muc 2.1).
# Cau muc luc (neu, so, gom, liet ke...) khong nam trong mau nay nen van la LOI
CAU_GIOI_THIEU = re.compile(r"\bbài(?: viết)?(?: này| dưới đây| sau đây)?(?: sẽ)? (?:giúp|chỉ|hướng dẫn|giới thiệu|cung cấp|"
                            r"giải thích|phân tích)\b|\btrong bài viết này\b")
CUM_GIOI_THIEU = ("bài viết dưới đây sẽ giúp", "trong bài viết này")


def cau_gioi_thieu(body):
    """(dong, cau) gioi thieu bai dau tien trong doan sapo, khong co thi (None, "")."""
    if DM:
        return None, ""
    trong_sapo = False
    for no, line in body:
        s = line.strip()
        if s.startswith("## "):
            break
        if not s or s.startswith("# ") or IMAGE.fullmatch(s) or PLACEHOLDER.fullmatch(s):
            if trong_sapo:
                break
            continue
        trong_sapo = True
        for c in cau(s):
            if CAU_GIOI_THIEU.search(norm(c)):
                return no, norm(c)
    return None, ""


def tach_video_trich_dan(rep, body):
    """Kiem dong [VIDEO: ...] va khoi "> " (Knowledge 9.8, 24/12/2026), tra ve phan B chi con chu de cac ham khac kiem."""
    out, video, trich, dang = [], 0, [], False
    for no, line in body:
        s = line.strip()
        if s.startswith("[VIDEO"):
            video += 1
            if DM:
                rep.error(no, "Nội dung danh mục không chèn video (Knowledge 9.8)")
            elif not wp_draft.VIDEO.match(s):
                rep.error(no, "Dòng video sai dạng, cần [VIDEO: mô tả | link: https://www.youtube.com/watch?v=<ID> | kênh: <tên>]: " + short(line))
            line = ""
        la_trich = line.startswith(">")
        if la_trich:
            line = line[1:].strip()
            if dang:
                trich[-1][1] += " " + line
            else:
                trich.append([no, line])
        dang = la_trich
        out.append((no, line))
    if video > 1:
        rep.error(None, "Bài có %d video, tối đa 1 (Knowledge 9.8)" % video)
    if DM and trich:
        rep.error(trich[0][0], "Nội dung danh mục không dùng khối trích dẫn (Knowledge 9.8)")
    elif len(trich) > 2:
        rep.truoc_cham(trich[2][0], "Bài có %d khối trích dẫn, tối đa 2 (Knowledge 9.8)" % len(trich))
    for no, t in trich:
        n = len(norm(strip_markup(t)).split())
        if n > 60:
            rep.truoc_cham(no, "Khối trích dẫn %d từ, tối đa 60 (Knowledge 9.8)" % n)
    return out


def check_hau_truong(rep, body):
    no_gt, cau_gt = cau_gioi_thieu(body)
    for no, line in body:
        text = norm(strip_markup(IMAGE.sub("", line)))
        if no == no_gt:
            text = norm(text.replace(cau_gt, "", 1))
        text = re.sub(r"^(?:[-+]|\d+\.) ", "", text)
        for loai, mau in HAU_TRUONG.items():
            m = mau.search(text)
            if m:
                rep.error(no, "Lộ hậu trường nghiên cứu, %s \"%s\": bỏ hoặc viết lại thành điều người mua cần biết "
                              "(file 1 mục 7.1): %s" % (loai, m.group(0).strip(" .,:;!?"), short(line)))


NGOAC_ZALO = re.compile(r"\([^()]*zalo[^()]*\)", re.I)  # nguoi dung chot 31/12/2026


def check_text(rep, lines, gioi_thieu=(None, "")):
    """Dau gach, emoji, tu cam, thuat ngu, so dien thoai. Ap dung cho phan A va B."""
    for no, line in lines:
        if "—" in line or "–" in line:
            rep.error(no, "Có em dash/en dash, thay bằng dấu phẩy, dấu chấm hoặc hyphen (-): " + short(line))
        if EMOJI.search(line):
            rep.error(no, "Có emoji: " + short(line))
        text = norm(strip_markup(line))
        if NGOAC_ZALO.search(text):
            rep.truoc_cham(no, "Bỏ ngoặc Zalo sau hotline, chỉ viết \"hotline 0967569588\" (Knowledge mục 1): " + short(line))
        for pat in ABSOLUTE:
            m = re.search(pat, text)
            if m:
                rep.error(no, "Từ tuyệt đối \"%s\": %s" % (m.group(0), short(line)))
        m = CAM_KET.search(text)
        if m:
            rep.error(no, "Cam kết không làm được \"%s\" (file 1 mục 6.3): %s" % (m.group(0), short(line)))
        for pat in AI_PHRASES:
            if pat in CUM_GIOI_THIEU and no == gioi_thieu[0]:
                m = re.search(pat, norm(strip_markup(line)).replace(gioi_thieu[1], "", 1))
            else:
                m = re.search(pat, text)
            if m:
                rep.error(no, "Cụm văn mẫu kiểu AI \"%s\": %s" % (m.group(0).strip(" .!?"), short(line)))
        # Viet nhu bai tu van, khong nhu ban tong hop nguon (nguoi dung chot 11/12/2026, file 1 muc 7.1)
        m = BAO_NGUON.search(norm(strip_markup(IMAGE.sub("", line))))
        if m:
            rep.error(no, "Văn báo nguồn \"%s\": viết thẳng thông số, nguồn để phần C (file 1 mục 7.1): %s" % (m.group(0), short(line)))
        if (line.lstrip().startswith("#") or "SEO title" in line) and TIEU_DE_BAO_CAO.search(line):
            rep.error(no, "Tiêu đề viết như báo cáo gửi người duyệt \"%s\": viết cho người tìm mua (file 1 mục 7.1): %s"
                      % (TIEU_DE_BAO_CAO.search(line).group(0), short(line)))
        for pat, why in GIONG_LOI.items():
            m = re.search(pat, text)
            if m:
                rep.error(no, "Giọng văn \"%s\": %s" % (m.group(0), why))
        for pat, why in GIONG_CANH_BAO.items():
            m = re.search(pat, text)
            if m:
                rep.warn(no, "Giọng văn \"%s\": %s: %s" % (m.group(0), why, short(line)))
        for pat, why in UNVERIFIED.items():
            if re.search(pat, text):
                rep.error(no, "Câu quảng cáo chưa kiểm chứng (Knowledge mục 5), %s" % why)
        for pat, why in BRAND_ROLE.items():
            if re.search(pat, norm(line)):
                rep.error(no, "Sai vai trò thương hiệu: %s" % why)
        for pat, why in BRAND_ROLE_WARN.items():
            if re.search(pat, norm(line)):
                rep.error(no, "Sai cách gọi dòng sản phẩm: %s" % why)
        for bad, good in TERMS.items():
            if bad in text:
                rep.warn(no, "Thuật ngữ \"%s\" nên thống nhất thành \"%s\"" % (bad, good))
        # Thoi han bao hanh da xac nhan: 24 thang cho moi thuong hieu HLB phan phoi, ke ca Philips (Knowledge muc 1.1)
        for m in re.finditer(r"(bảo hành|bh)\D{0,20}?(\d+)\s*(năm|tháng)", text):
            months = int(m.group(2)) * (12 if m.group(3) == "năm" else 1)
            if months != 24:
                msg = "Thời hạn bảo hành \"%s\" khác 2 năm đã xác nhận (Knowledge mục 1)" % m.group(0)
                if HANG_KHAC.search(text):  # bao hanh cua hang khac HLB (chot 11/12/2026): chi canh bao, kiem theo trang hang
                    rep.warn(no, msg + ", câu nói về hãng khác thì kiểm theo trang hãng")
                elif "philips" in text:
                    rep.warn(no, msg + ", đèn Philips mua tại HLB là 24 tháng, chỉ giữ số khác khi nói chính sách riêng của hãng")
                else:
                    rep.error(no, msg)
        if "philips" in text and re.search(r"theo (?:từng )?model", text) and ("bảo hành" in text or line.lstrip().startswith("|")):
            rep.warn(no, "Philips mua tại HLB bảo hành 24 tháng (Knowledge mục 1.1), không viết \"theo từng model\"")
        for m in re.finditer(r"(?<![\d,.])0[\d .]{8,13}\d(?![\d,])", line):
            digits = re.sub(r"\D", "", m.group(0))
            if len(digits) in (10, 11) and digits not in HOTLINES:
                rep.error(no, "Số điện thoại %s không phải hotline đã xác nhận (0967569588, 02437 918 122)" % m.group(0).strip())


def check_connectors(rep, body):
    text = norm(" ".join(strip_markup(l) for _, l in body))
    sentences = re.split(r"(?<=[.!?])\s+", text)
    for name, pat in CONNECTORS.items():
        n = sum(1 for s in sentences if re.search(pat, s))
        if n > 2:
            rep.warn(None, "Câu nối \"%s\" dùng %d lần, tối đa 1-2 lần mỗi bài" % (name, n))


def check_numbers(rep, body):
    for no, line in body:
        text = LINK.sub(r"\1", PLACEHOLDER.sub(" ", line))
        if re.match(r"^#{1,4} ", line):
            continue
        for pat, why in NUMBER_RULES:
            m = pat.search(text)
            if m:
                rep.warn(no, "Định dạng số \"%s\": %s" % (m.group(0).strip(), why))


def check_structure(rep, body):
    h1 = [(no, l) for no, l in body if re.match(r"^# ", l)]
    if DM:
        if h1:
            rep.error(h1[0][0], "Nội dung danh mục không có H1 (theme tự hiện tên danh mục làm H1), heading bắt đầu từ H2")
    elif len(h1) != 1:
        rep.error(h1[1][0] if len(h1) > 1 else None, "Phần B phải có đúng 1 H1, đang có %d" % len(h1))
    prev, h3_children, last_h3 = 1, {}, None
    for no, line in body:
        m = re.match(r"^(#{1,6}) ", line)
        if not m:
            continue
        level = len(m.group(1))
        if level > prev + 1:
            rep.error(no, "Nhảy cấp heading từ H%d xuống H%d: %s" % (prev, level, short(line)))
        if level > 4:
            rep.error(no, "Không dùng heading cấp H%d" % level)
        if level == 3:
            last_h3 = no
            h3_children[no] = 0
        elif level == 4 and last_h3:
            h3_children[last_h3] += 1
        elif level <= 2:
            last_h3 = None
        prev = level
    for no, n in h3_children.items():
        if n == 1:
            rep.warn(no, "H3 này chỉ có 1 H4, H4 chỉ dùng khi có từ 2 ý con trở lên")

    # Bang toi da 5 cot. Do dai doan, cau: check_trinh_bay (nguoi dung chot 28/10/2026 tinh theo dong, thay "2-4 cau")
    for no, line in body:
        s = line.strip()
        if s.startswith("|"):
            cells = s.strip("|").split("|")
            if len(cells) > 5 and not re.fullmatch(r"\|[\s:|-]+\|", s):
                rep.error(no, "Bảng có %d cột, tối đa 5 cột để đọc được trên điện thoại" % len(cells))


# ---------- Trinh bay (nguoi dung chot 28/10/2026, blog va danh muc) ----------

CAU_DAI = 35       # cau tot nhat khoang 20 tu, tuy ngu canh; tu 35 tu chi nhac doc lai, khong bat sua (25/12/2026)
DOAN_TOI_DA = 4    # so cau: moi doan nen 2-4 cau, khong gioi han so tu; chi nhac, khong chan (25/12/2026)
SAPO_KY_TU = 150
SAPO_DAI = (220, 330)  # ky tu, nen 250-300 (nguoi dung chot 31/12/2026, viet.md muc 2.1); chi nhac
FAQ_H = re.compile(r"câu hỏi thường gặp|hỏi đáp|\bfaq\b", re.I)


def doan_van(lines):
    """Gom dong thanh doan van: [(dong dau, van ban)], bo heading, bang, danh sach, anh, placeholder dung rieng."""
    out, cur, start = [], [], None
    for no, line in lines:
        s = line.strip()
        if not s or s == "---" or s.startswith("|") or re.match(r"^(#{1,6} |- |\* |\d+\. )", s) \
                or IMAGE.search(s) or PLACEHOLDER.fullmatch(s) or s.strip("*") in (KHOI_TREN, KHOI_DUOI):
            if cur:
                out.append((start, " ".join(cur)))
            cur, start = [], None
            continue
        if not cur:
            start = no
        cur.append(s)
    if cur:
        out.append((start, " ".join(cur)))
    return out


def cau(text):
    return [c.strip() for c in re.split(r"(?<=[.!?])\s+", strip_markup(text)) if len(c.strip()) > 3]


def muc_h2(body):
    """Chia phan B theo H2: [(dong, tieu de, [(no, line) trong muc])]."""
    out = []
    for no, line in body:
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            out.append((no, m.group(1), []))
        elif out:
            out[-1][2].append((no, line))
    return out


def cta_qua_dai(lines):
    """Doan ket bai co hotline hoac link Lien he: dem tu cau moi goi dau tien toi het doan, tra [(dong, so cau)] khi > 2."""
    out = []
    for no, text in doan_van(lines):
        if not re.search(r"0967\s?569\s?588|/lien-he/", text):
            continue
        ds = cau(text)
        dau = next((i for i, c in enumerate(ds) if re.search(r"\bgửi\b|liên hệ|0967", c, re.I)), 0)
        if len(ds) - dau > 2:
            out.append((no, len(ds) - dau))
    return out


def doc_loai_bo(article):
    """Anh trang_thai loai_bo trong anh/<ten bai>/anh.json: {ten file: muc chua anh}."""
    p = os.path.join(ROOT, "anh", os.path.splitext(os.path.basename(article))[0], "anh.json")
    try:
        with open(p, encoding="utf-8") as f:
            ds = json.load(f).get("anh", [])
    except (OSError, ValueError):
        return {}
    return {a["ten"]: a.get("muc", "") for a in ds if a.get("trang_thai") == "loai_bo"}


KHONG_DAT_ANH = re.compile(r"không (đặt|cần|có|dùng)?\s*(chỗ )?ảnh|khó có ảnh thật|\bbỏ( chỗ này)?\s*[:.]", re.I)


def outline_co_cho_anh(muc_anh, heading):
    """Muc Anh cua outline co dat anh cho heading nay khong. So 4 tu dau vi outline hay ghi tat ten heading."""
    dau = " ".join(norm(heading).split()[:4])
    return any(dau in norm(l) and not KHONG_DAT_ANH.search(l) for l in muc_anh)


def check_trinh_bay(rep, body, kw, muc_anh=None):
    kwn = norm(kw) if kw else ""
    phan = khoi(body)[0] if DM else body
    if not DM:
        h1 = next((i for i, (_, l) in enumerate(body) if re.match(r"^# ", l)), None)
        phan = body[h1 + 1:] if h1 is not None else body
        phan = phan[:next((i for i, (_, l) in enumerate(phan) if re.match(r"^## ", l)), len(phan))]
    doan = doan_van(phan)
    # Sapo: tu khoa chinh o cau dau tien; do dai blog chi nhac (nguoi dung chot 31/12/2026)
    if doan and not DM:
        dai_sapo = len(strip_markup(doan[0][1]).strip())
        if not SAPO_DAI[0] <= dai_sapo <= SAPO_DAI[1]:
            rep.warn(doan[0][0], "Sapo %d ký tự, nên 250-300, được %d-%d (viet.md mục 2.1)" % ((dai_sapo,) + SAPO_DAI))
    if doan and kwn:
        no, text = doan[0]
        dau = cau(text)[:1]
        if dau and kwn not in norm(dau[0]):
            rep.error(no, "Câu đầu tiên của đoạn mở đầu (sapo) phải có từ khóa chính \"%s\"" % kw)
        elif dau and not DM:
            # Tu khoa nam tron trong 150 ky tu dau (nguoi dung chot 24/12/2026, viet.md muc 2.1)
            het = norm(strip_markup(text)).find(kwn) + len(kwn)
            if het > SAPO_KY_TU:
                rep.error(no, "Từ khóa chính \"%s\" kết thúc ở ký tự %d của sapo, phải nằm trong %d ký tự đầu "
                              "(viet.md mục 2.1)" % (kw, het, SAPO_KY_TU))
    # Truoc H2 dau chi co sapo va doan tra loi nhanh (nguoi dung chot 22/12/2026, viet.md muc 2.1, 2.2)
    if not DM:
        for no, text in doan:
            if re.search(r"\bhlb (?:là|phân phối|cung cấp|chuyên)\b|chưa rõ khái niệm|cần khái niệm nền", norm(strip_markup(text))):
                rep.error(no, "Phần mở đầu có đoạn giới thiệu HLB hoặc dẫn link kiến thức nền, chuyển vào thân bài "
                              "(viet.md mục 2.1): %s" % short(text))
    # Cau, doan
    dai = []
    for no, text in doan_van(body):
        n = len(cau(text))
        if n > DOAN_TOI_DA:
            rep.warn(no, "Đoạn văn %d câu, nên 2-4 câu: %s" % (n, short(text)))
        dai += [(no, c) for c in cau(text) if len(c.split()) >= CAU_DAI]
    for no, c in dai[:8]:
        rep.warn(no, "Câu %d từ, đọc lại xem có khó theo dõi không (tốt nhất khoảng 20 từ, tùy ngữ cảnh): %s" % (len(c.split()), short(c)))
    if len(dai) > 8:
        rep.warn(None, "Còn %d câu dài từ %d từ khác" % (len(dai) - 8, CAU_DAI))
    # In dam y chinh
    if not any(re.search(r"\*\*[^*\[]+\*\*", l) for _, l in body):
        rep.warn(None, "Bài không có chỗ in đậm: in đậm ý chính, từ khóa cần nhấn khi liệt kê, nhấn mạnh")
    # Anh: H2 khong co H3 can 1 anh; H2 co H3 thi moi H3 uu tien 1 anh. Bo FAQ va muc ket bai (H2 cuoi)
    # Anh nguoi dung da chu dong loai bo (nut "Loai bo anh", chot 25/11/2026): muc do khong bao thieu anh,
    # du dong [ANH] con hay da bi xoa khoi bai
    da_loai = {norm(v) for v in LOAI_BO.values() if v}
    co_anh = lambda ten, ls: norm(ten) in da_loai or any(IMAGE.search(l) for _, l in ls)
    if LOAI_BO:
        rep.info(None, "Ảnh người dùng đã loại bỏ (không chèn khi đăng nháp, không tính thiếu ảnh): " + ", ".join(sorted(LOAI_BO)))
    muc = muc_h2(khoi(body)[1] if DM else body)
    # 07/12/2026 (nguoi dung chot): FAQ la H2 cuoi bai, ket bai la H2 ngay truoc FAQ (khong co FAQ thi H2 cuoi)
    i_faq = [i for i, (_, ten, _) in enumerate(muc) if FAQ_H.search(ten)]
    # Bai cu (truoc 07/12/2026) co FAQ dung truoc ket bai: ket bai van la H2 cuoi, chi canh bao thu tu
    i_ket = (i_faq[0] - 1) if i_faq and i_faq[-1] == len(muc) - 1 else len(muc) - 1
    thieu_h3, theo_outline = [], []
    for i, (no, ten, lines) in enumerate(muc):
        if FAQ_H.search(ten) or i == i_ket:
            continue
        h3 = [j for j, (_, l) in enumerate(lines) if re.match(r"^### ", l)]
        if not h3:
            if co_anh(ten, lines):
                pass
            elif muc_anh is not None and not outline_co_cho_anh(muc_anh, ten):
                theo_outline.append(ten)  # nguoi dung chot 22/12/2026: khong tru diem
            else:
                rep.warn(no, "H2 \"%s\" chưa có ảnh (H2 không có H3 cần ít nhất 1 ảnh)" % short(ten, 50))
            continue
        for k, j in enumerate(h3):
            doan_h3 = lines[j:h3[k + 1] if k + 1 < len(h3) else len(lines)]
            if not co_anh(lines[j][1][4:].strip(), doan_h3):
                thieu_h3.append(lines[j][1][4:].strip())
    if theo_outline:
        rep.info(None, "H2 không có ảnh theo outline đã duyệt (không trừ điểm, không thêm ảnh): "
                 + "; ".join(short(t, 40) for t in theo_outline))
    if thieu_h3:
        rep.info(None, "H3 chưa có ảnh (ưu tiên mỗi H3 một ảnh): " + "; ".join(short(t, 40) for t in thieu_h3))
    # Ket bai: H2 ngay truoc FAQ (FAQ la H2 cuoi, chot 07/12/2026), tom tat, danh gia, co tu khoa chinh, co CTA
    if muc:
        if i_faq and i_faq[-1] != len(muc) - 1:
            rep.warn(muc[i_faq[-1]][0], "FAQ phải là H2 cuối bài, kết bài đặt ngay trước FAQ (người dùng chốt 07/12/2026)")
        if i_ket < 0:
            rep.warn(muc[0][0], "Không thấy H2 kết bài trước FAQ (kết bài tóm tắt, đánh giá, kèm lời kêu gọi hành động)")
        else:
            no, ten, lines = muc[i_ket]
            text = " ".join(l for _, l in lines)
            if kwn and kwn not in norm(strip_markup(ten + " " + text)):
                rep.warn(no, "Kết bài chưa có từ khóa chính \"%s\"" % kw)
            if not re.search(r"0967\s?569\s?588|denlednhaxuongcaocap@gmail\.com", text):
                rep.warn(no, "Kết bài chưa có lời kêu gọi hành động (hotline, Zalo 0967569588 hoặc email)")
            for no_cta, n in ([] if DM else cta_qua_dai(lines)):
                rep.truoc_cham(no_cta, "Lời kêu gọi hành động %d câu, cần 1-2 câu (Knowledge 8.6)" % n)


def check_links(rep, body):
    internal, external, seen_url, seen_anchor = [], [], {}, {}
    for no, line in body:
        for anchor, url in LINK.findall(line):
            host = re.sub(r"^https?://(www\.)?", "", url).split("/")[0].lower()
            low = url.lower()
            if any(d in low for d in BANNED_DOMAINS):
                rep.error(no, "Link bị cấm (haledco.com, website hãng đèn hoặc cửa hàng): " + url)
            if norm(anchor) in GENERIC_ANCHOR:
                rep.error(no, "Anchor chung chung \"%s\", cần mô tả đúng trang đích" % anchor)
            if url in seen_url:
                rep.error(no, "URL đã link ở dòng %d, mỗi URL chỉ link 1 lần: %s" % (seen_url[url], url))
            seen_url.setdefault(url, no)
            key = norm(anchor)
            if key in seen_anchor and seen_anchor[key] != url:
                rep.error(no, "Anchor \"%s\" đã dùng cho URL khác" % anchor)
            seen_anchor.setdefault(key, url)
            if host.endswith(SITE_HOST):
                internal.append(url)
            else:
                external.append(url)

    for url in sorted(set(external)):
        host = re.sub(r"^https?://(www\.)?", "", url).split("/")[0].lower()
        if not re.search(r"\.(gov|gov\.vn|edu|edu\.vn|int|org)$|(^|\.)(iec\.ch|iso\.org|tcvn\.gov\.vn|cie\.co\.at)$", host):
            rep.warn(None, "Link ngoài %s không phải nguồn có thẩm quyền (cơ quan nhà nước, tổ chức tiêu chuẩn, hiệp hội), "
                           "kiểm tra lại hoặc bỏ (Knowledge 9.3)" % host)
    if MANG:
        check_urls_live(rep, sorted(set(internal) | set(external)))

    content = [u for u in set(internal) if "/lien-he/" not in u]
    if DM:
        check_links_dm(rep, content, external, internal)
        return
    category = [u for u in content if re.search(r"/den-led-nha-xuong-\d+w/", u)]
    if not 3 <= len(content) <= 5:
        rep.error(None, "Link nội bộ (không tính trang Liên hệ ở CTA): %d, cần 3-5" % len(content))
    if not 1 <= len(category) <= 3:
        rep.error(None, "Link về trang danh mục sản phẩm: %d, cần 1-3" % len(category))
    if len(set(external)) > 3:
        rep.error(None, "Link ngoài: %d, tối đa 3" % len(set(external)))
    rep.info(None, "Link nội bộ %d (danh mục %d), link ngoài %d, link CTA Liên hệ %d"
             % (len(content), len(category), len(set(external)), len(set(internal)) - len(content)))


LINK_DM = None  # link chinh danh muc cua bai DM (doc tu phan A)


def check_links_dm(rep, content, external, internal):
    """Danh muc: 2-6 link noi bo (bai blog lien quan, danh muc cong suat gan), khong link ve chinh danh muc."""
    if LINK_DM:
        tu_than = [u for u in content if u.rstrip("/") == LINK_DM.rstrip("/")]
        if tu_than:
            rep.error(None, "Link về chính danh mục này (%s), bỏ link" % tu_than[0])
    if not 2 <= len(content) <= 6:
        rep.error(None, "Link nội bộ (không tính trang Liên hệ): %d, nội dung danh mục cần 2-6" % len(content))
    if len(set(external)) > 2:
        rep.error(None, "Link ngoài: %d, nội dung danh mục tối đa 2" % len(set(external)))
    rep.info(None, "Link nội bộ %d, link ngoài %d, link CTA Liên hệ %d"
             % (len(content), len(set(external)), len(set(internal)) - len(content)))


MANG = True  # tat bang --khong-mang


def check_urls_live(rep, urls):
    """Mo cac link song song (truoc 21/12/2026 mo lan luot, 5 giay moi link): 404/410 la LOI (link doan, bai da xoa),
    chuyen huong sang trang khac la CANH BAO, loi mang chi ghi THONG TIN (khong chan dang).
    Link mo duoc thi nho HAN_LINK giay, de luc dang (phieu_duyet.kiem chay lai script) khong mo lai; link loi luon mo lai.
    urlopen chi doc header, khong doc than trang, nen khong can HEAD (nhieu may chu tra sai voi HEAD)."""
    import concurrent.futures
    import urllib.error
    import urllib.request

    def mo(url):
        req = urllib.request.Request(url, headers={"User-Agent": "HLB-kiem-tra/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                return url, r.geturl(), None
        except urllib.error.HTTPError as e:
            e.close()
            return url, None, e.code
        except (urllib.error.URLError, OSError):
            return url, None, 0

    loi_mang = []
    urls = list(dict.fromkeys(urls))
    now = time.time()
    nho = {u: v for u, v in tien_ich.doc_json(LINK_DA_MO).items() if now - v["luc"] < HAN_LINK}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        moi = {r[0]: r for r in ex.map(mo, [u for u in urls if u not in nho])}
    if any(r[1] for r in moi.values()):
        with tien_ich.sua_json(LINK_DA_MO) as state:
            for u in [u for u, v in state.items() if now - v["luc"] >= HAN_LINK]:
                del state[u]
            state.update({u: {"dich": r[1], "luc": now} for u, r in moi.items() if r[1]})
    ket_qua = [moi.get(u) or (u, nho[u]["dich"], None) for u in urls]  # giu thu tu link de bao cao on dinh
    for url, final, code in ket_qua:
        if final is not None:
            if final.rstrip("/") != url.rstrip("/"):
                rep.warn(None, "Link %s chuyển hướng sang %s, dùng URL đích" % (url, final))
        elif code in (404, 410):
            rep.error(None, "Link không tồn tại (HTTP %d): %s. Không tự ghép URL, dùng URL đã mở được "
                            "hoặc [LINK: tên trang]" % (code, url))
        else:
            loi_mang.append("%s (HTTP %d)" % (url, code) if code else url)
    if loi_mang:
        rep.info(None, "Chưa mở được để kiểm tra link: " + ", ".join(loi_mang))


def check_images(rep, body, slug=""):
    goc_slug = re.sub(r"-\d+$", "", slug)
    for no, line in body:
        for m in IMAGE.finditer(line):
            parts = {}
            for p in m.group(1).split("|"):
                k, _, v = p.partition(":")
                parts[k.strip().lower()] = v.strip()
            alt = parts.get("alt", "")
            name = parts.get("tên file", "")
            if not alt:
                rep.error(no, "Ảnh thiếu alt text")
            elif len(alt) > 100:
                rep.error(no, "Alt text dài %d ký tự, tối đa 100" % len(alt))
            mo_ta = m.group(1).split("|")[0].strip()
            if any(t[:1].islower() for t in (mo_ta, alt) if t):
                rep.warn(no, "Mô tả hoặc alt ảnh viết thường chữ đầu, nên viết hoa như câu chú thích (Knowledge 9.5)")
            if not name:
                rep.warn(no, "Ảnh thiếu tên file gợi ý")
            elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.jpg", name):
                rep.warn(no, "Tên file ảnh \"%s\" nên không dấu, chữ thường, nối bằng hyphen, đuôi .jpg (Knowledge 9.5)" % name)
            if name and goc_slug and re.sub(r"-\d+$", "", name[:-4] if name.endswith(".jpg") else name) == goc_slug:
                rep.error(no, "Tên ảnh \"%s\" trùng slug bài, WordPress có thể chuyển hướng link bài sang ảnh. "
                              "Thêm từ mô tả nội dung ảnh (Knowledge 9.5)" % name)


def check_seo(rep, seo, body):
    def field(name):
        return seo.get(name, (None, ""))

    kw_no, kw = field("Focus keyword")
    if not kw:
        rep.error(None, "Phần A thiếu Focus keyword")
        return
    kwn = norm(kw)
    if DM:
        return check_seo_dm(rep, seo, body, kw, kwn)
    if re.fullmatch(r"đèn led nhà xưởng( [a-zà-ỹđ ]+)? \d+\s?w", kwn):
        rep.warn(kw_no, "Từ khóa chính \"%s\" trùng kiểu từ khóa của trang danh mục công suất, bài blog dễ cạnh tranh "
                        "với trang danh mục (Knowledge 9.1). Chỉ viết khi intent khác rõ (giá, cách chọn, so sánh)" % kw)

    no, title = field("SEO title")
    if not title:
        rep.error(None, "Phần A thiếu SEO title")
    else:
        check_do_dai(rep, no, "SEO title", title)
        if kwn not in norm(title):
            rep.error(no, "SEO title không chứa từ khóa chính \"%s\"" % kw)

    no, meta = field("Meta description")
    if not meta:
        rep.error(None, "Phần A thiếu Meta description")
    else:
        check_meta(rep, no, meta, kwn)

    no, slug_raw = field("Slug")
    slug = slug_raw.split(" ")[0] if slug_raw else ""
    if not slug:
        rep.error(None, "Phần A thiếu Slug")
    else:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            rep.error(no, "Slug \"%s\" phải không dấu, chữ thường, nối bằng hyphen" % slug)
        if not 3 <= len(slug.split("-")) <= 6:
            rep.warn(no, "Slug có %d từ, nên 3-6 từ" % len(slug.split("-")))
        if re.search(r"20\d\d", slug):
            rep.warn(no, "Slug không gắn năm")
        kw_words = no_accent(kwn).split()
        if len(kw_words) > 6:
            # Tu khoa tren 6 tu khong vua slug 3-6 tu: slug lay cac tu loi cua tu khoa, giu dung thu tu (Knowledge 9.4)
            it = iter(kw_words)
            if not all(w in it for w in slug.split("-")):
                rep.warn(no, "Slug phải gồm các từ lõi của từ khóa chính, đúng thứ tự (từ khóa có %d từ)" % len(kw_words))
        elif "-".join(kw_words) not in slug:
            rep.warn(no, "Slug không chứa từ khóa chính%s" % (" (đã ghi giữ URL cũ)" if "giữ" in slug_raw else ""))

    no, excerpt = field("Excerpt")
    if excerpt and len(excerpt) >= 200:
        rep.error(no, "Excerpt dài %d ký tự, cần dưới 200" % len(excerpt))
    if excerpt and excerpt == meta:
        rep.error(no, "Excerpt trùng nguyên văn meta description")
    no, tags = field("Tag")
    n_tags = len([t for t in tags.split(",") if t.strip()])
    if not 3 <= n_tags <= 5:
        rep.warn(no, "Có %d tag, cần 3-5" % n_tags)
    if not field("Category")[1]:
        rep.warn(None, "Phần A thiếu Category")

    h1 = next(((n, l) for n, l in body if re.match(r"^# ", l)), None)
    if h1:
        check_do_dai(rep, h1[0], "H1", re.sub(r"^#\s+", "", h1[1]))
    if h1 and kwn not in norm(h1[1]):
        rep.error(h1[0], "H1 không chứa từ khóa chính \"%s\"" % kw)
    if not any(kwn in norm(l) for _, l in body if re.match(r"^## ", l)):
        rep.warn(None, "Không có H2 nào chứa nguyên cụm từ khóa chính")
    after = [l for _, l in body[body.index(h1) + 1:]] if h1 else []
    words = norm(strip_markup(" ".join(l for l in after if not re.match(r"^#", l)))).split()
    if kwn not in " ".join(words[:100]):
        rep.error(None, "Từ khóa chính không có trong 100 chữ đầu bài")


# H1 (nguoi dung chot 28/10/2026): 55-65 ky tu. SEO title: 50-60 ky tu, tieu_de.do_dai (24/12/2026)
TIEU_DE = (55, 65)
# SEO title va meta khong ghi gia cu the (nguoi dung chot 23/12/2026, Knowledge 9.4).
# "k" chi tinh khi viet thuong va toi da 3 chu so, de khong bat nham nhiet do mau 6500K
GIA_TITLE = re.compile(r"\d[\d.,]*\s*(?:triệu|tr|nghìn|ngàn|đồng|đ|vnđ|vnd)(?!\w)|(?<![\d.,])\d{1,3}(?-i:k)(?!\w)", re.I)


def check_do_dai(rep, no, ten, text):
    text = text.strip()
    if ten == "SEO title" and GIA_TITLE.search(text):
        rep.error(no, "SEO title ghi giá cụ thể \"%s\", bỏ giá (Knowledge 9.4)" % GIA_TITLE.search(text).group(0))
    tu, den = tieu_de.do_dai(text) if ten == "SEO title" else TIEU_DE
    if not tu <= len(text) <= den:
        rep.error(no, "%s dài %d ký tự, cần %d-%d: %s" % (ten, len(text), tu, den, text))


# Meta description (nguoi dung chot 28/10/2026, blog va danh muc): 150-155 ky tu, tu khoa chinh o dau,
# khong lap qua 2 lan, co tu goi hanh dong
META_MIN, META_MAX, META_DAU = 150, 155, 30
CTA_META = ("xem", "tham khảo", "tìm hiểu", "nhận", "liên hệ", "gọi", "chọn", "so sánh", "tính", "đọc", "đặt",
            "báo giá", "hỏi", "gửi", "mua")


def check_meta(rep, no, meta, kwn):
    if GIA_TITLE.search(meta):
        rep.error(no, "Meta description ghi giá cụ thể \"%s\", bỏ giá (Knowledge 9.4)" % GIA_TITLE.search(meta).group(0))
    if not META_MIN <= len(meta) <= META_MAX:
        rep.error(no, "Meta description dài %d ký tự, cần %d-%d" % (len(meta), META_MIN, META_MAX))
    m = norm(meta)
    vi_tri = m.find(kwn)
    if vi_tri < 0:
        rep.error(no, "Meta description không chứa nguyên cụm từ khóa chính, từ khóa phải đặt ở phần đầu")
    elif vi_tri > META_DAU:
        rep.error(no, "Từ khóa chính nằm ở ký tự %d của meta description, cần đặt ở phần đầu (trong %d ký tự đầu)"
                  % (vi_tri, META_DAU))
    if m.count(kwn) > 2:
        rep.error(no, "Từ khóa chính lặp %d lần trong meta description, tối đa 2" % m.count(kwn))
    if not any(re.search(r"(?<!\w)%s(?!\w)" % re.escape(w), m) for w in CTA_META):
        rep.warn(no, "Meta description chưa có từ gợi hành động (xem, tham khảo, nhận báo giá, liên hệ...)")


def check_seo_dm(rep, seo, body, kw, kwn):
    """Phan A cua noi dung danh muc: Danh muc/Term ID, SEO title, meta description; khong co slug, excerpt, tag."""
    for name in ("Danh mục", "Term ID", "Link danh mục"):
        if not seo.get(name, (None, ""))[1]:
            rep.error(None, "Phần A thiếu dòng %s (lấy từ nghien_cuu/DM_<slug>/danh_muc.json)" % name)
    no, title = seo.get("SEO title", (None, ""))
    if not title:
        rep.error(None, "Phần A thiếu SEO title")
    else:
        check_do_dai(rep, no, "SEO title", title)
        if kwn not in norm(title):
            rep.error(no, "SEO title không chứa từ khóa chính \"%s\"" % kw)
        if re.search(r"20\d\d", title):
            rep.warn(no, "SEO title danh mục gắn năm sẽ cũ nhanh, chỉ giữ khi người dùng muốn")
    no, meta = seo.get("Meta description", (None, ""))
    if not meta:
        rep.error(None, "Phần A thiếu Meta description")
    else:
        check_meta(rep, no, meta, kwn)
    tren = khoi(body)[0]
    words = norm(strip_markup(" ".join(l for _, l in tren if not re.match(r"^#", l)))).split()
    if kwn not in " ".join(words[:50]):
        rep.error(tren[0][0] if tren else None, "Từ khóa chính không có trong 50 chữ đầu khối trên")
    if not any(kwn in norm(l) for _, l in body if re.match(r"^## ", l)):
        rep.warn(None, "Không có H2 nào ở khối dưới chứa nguyên cụm từ khóa chính")


def khoi(body):
    """Tach phan B thanh (khoi tren, khoi duoi) theo 2 dong danh dau."""
    tren, duoi, cur = [], [], None
    for no, line in body:
        s = line.strip().strip("*")
        if s == KHOI_TREN:
            cur = tren
        elif s == KHOI_DUOI:
            cur = duoi
        elif cur is not None:
            cur.append((no, line))
    return tren, duoi


def check_khoi(rep, body):
    marks = [(no, l.strip().strip("*")) for no, l in body if l.strip().strip("*") in (KHOI_TREN, KHOI_DUOI)]
    if [m for _, m in marks] != [KHOI_TREN, KHOI_DUOI]:
        rep.error(None, "Phần B cần đúng 2 dòng đánh dấu, theo thứ tự: %s rồi %s" % (KHOI_TREN, KHOI_DUOI))
        return
    if any(l.strip() for no, l in body if no < marks[0][0]):
        rep.error(marks[0][0], "Có nội dung trước dòng %s, nội dung ngoài 2 khối sẽ không được ghi lên danh mục" % KHOI_TREN)
    tren, duoi = khoi(body)
    for no, l in tren:
        if re.match(r"^#", l):
            rep.error(no, "Khối trên không dùng heading, chỉ một đoạn 3-4 câu")
    n = len(norm(strip_markup(" ".join(l for _, l in tren if not IMAGE.search(l)))).split())
    # Nguoi dung chot 31/12/2026 (Knowledge 1.2): 3-4 cau, 60-110 tu. Noi dung cu viet theo muc 80-150 chi bi nhac
    if not 60 <= n <= 150:
        rep.error(tren[0][0] if tren else None, "Khối trên có %d từ, cần 60-110 (hiện trên lưới sản phẩm, dài quá đẩy sản phẩm xuống)" % n)
    elif n > 110:
        rep.truoc_cham(tren[0][0], "Khối trên có %d từ, nên 60-110, 3-4 câu (Knowledge 1.2)" % n)
    else:
        rep.info(None, "Khối trên %d từ" % n)
    n2 = len(norm(strip_markup(" ".join(l for _, l in duoi))).split())
    rep.info(None, "Khối dưới %d từ" % n2)


def check_san_pham_dm(rep, article, body):
    """Model nhac trong bai phai dang ban trong chinh danh muc (nghien_cuu/DM_<slug>/san_pham.json)."""
    path = os.path.join(nghien_cuu.thu_muc_bai(article), "san_pham.json")
    try:
        with open(path, encoding="utf-8") as f:
            sp = json.load(f)
    except (OSError, ValueError):
        rep.error(None, "Chưa có danh sách sản phẩm của danh mục. Chạy python tools/danh_muc.py doc <slug> trước khi viết")
        return
    ten = set(tim_model(" ".join(s["ten"] for s in sp)))
    ten |= {m.group(1) for m in (re.match(r"(BY\d{3}P)[ -]", c) for c in ten) if m}  # bai ghi tat "BY218P"
    for no, line in body:
        for code in sorted(set(tim_model(PLACEHOLDER.sub(" ", line)))):
            if code not in ten:
                rep.error(no, "Model %s không có trong danh mục này (%s), chỉ nêu sản phẩm đang bán trong danh mục"
                          % (code, os.path.relpath(path, ROOT)))


def check_faq(rep, body):
    """FAQ 3-5 cau (Knowledge 9.6): dem H3 duoi H2 co "câu hỏi thường gặp" hoac "FAQ"."""
    start, n = None, 0
    for no, line in body:
        if re.match(r"^## ", line):
            if start is not None:
                break
            if re.search(r"câu hỏi thường gặp|\bfaq\b", line.lower()):
                start = no
        elif start is not None and re.match(r"^### ", line):
            n += 1
    if start is None:
        rep.info(None, "Không thấy mục FAQ (H2 \"Câu hỏi thường gặp\"), kiểm tra outline đã chốt có FAQ không")
    elif not 3 <= n <= 5:
        rep.warn(start, "FAQ có %d câu, nên 3-5 câu (ít hơn chỉ khi không đủ câu có giá trị)" % n)


# Cau dan rong o cuoi H2 (checklist S12, loi bi cham 28/109 lan): chi bao "phan sau noi gi", khong chot y
CAU_DAN_RONG = re.compile(r"\b(phần|mục) (tiếp theo|sau|dưới)\b|\bdưới đây\b|\b(hãy )?cùng (tìm hiểu|xem|điểm qua)\b|"
                          r"\bsẽ (được )?(trình bày|giải thích|phân tích|đề cập|hướng dẫn)\b|\btiếp tục (tìm hiểu|xem)\b", re.I)


def check_cau_ket_h2(rep, body):
    """Moi H2 (tru FAQ va ket bai: H2 cuoi truoc FAQ) ket bang mot doan van chot y: khong ket bang bang, danh sach
    hay H3 trong (anh cuoi muc bo qua, xet dong truoc anh), cau cuoi khong mo dau bang cau dan rong ("Phan tiep
    theo...", "Bang duoi day..."). Cau chot y roi moi goi sang phan sau la dung. Chi canh bao, agent cham quyet (S12)."""
    muc = [m for m in muc_h2(body) if not re.match(r"(?i)(câu hỏi thường gặp|faq)\b", m[1])]
    for no_h2, tieu_de, dong in muc[:-1]:  # muc cuoi (khong tinh FAQ) la ket bai
        noi_dung = [(no, l.strip()) for no, l in dong if l.strip() and l.strip() != "---" and not IMAGE.search(l)]
        if not noi_dung:
            continue
        no, cuoi = noi_dung[-1]
        if cuoi.startswith("|") or cuoi.startswith("#") or re.match(r"^(- |\* |\d+\. )", cuoi):
            loai = "bảng" if cuoi.startswith("|") else "heading" if cuoi.startswith("#") else "danh sách"
            rep.warn(no, "H2 \"%s\" kết bằng %s, thiếu câu kết chốt ý và gợi sang H2 sau (S12)" % (short(tieu_de, 50), loai))
            continue
        cs = cau(PLACEHOLDER.sub(" ", cuoi))
        if cs and CAU_DAN_RONG.search(" ".join(cs[-1].split()[:5])) and not re.search(r"\d", cs[-1]):
            rep.warn(no, "H2 \"%s\" kết bằng câu dẫn rỗng: \"%s\". Câu kết phải chốt ý có thông tin rồi mới gợi sang H2 sau (S12)"
                     % (short(tieu_de, 50), short(cs[-1])))


LAP_Y = 0.5        # cau o hai muc H2 khac nhau trung tu 50% cum 3 tu tro len thi canh bao (chot 07/12/2026)


def check_lap_y(rep, body):
    """Y lap giua cac phan (loi bi cham nhieu nhat): so tung cau giua cac muc H2 khac nhau bang cum 3 tu.
    Chi canh bao, agent cham van doc va quyet dinh. Bo bang, anh, placeholder."""
    cau_list, muc = [], 0  # muc 0: sapo va doan tra loi nhanh truoc H2 dau
    for no, line in body:
        s = line.strip()
        if re.match(r"^## ", s):
            muc += 1
            continue
        if not s or s.startswith("#") or s.startswith("|") or IMAGE.search(s):
            continue
        s = re.sub(r"^(- |\* |\d+\. )", "", s)
        for c in cau(PLACEHOLDER.sub(" ", s)):
            w = re.findall(r"\w+", no_accent(c).lower())
            if len(w) >= 8:
                cau_list.append((no, muc, c, {" ".join(w[i:i + 3]) for i in range(len(w) - 2)}))
    trung, da = {}, set()  # gom theo cau goc: {dong goc: (cau, [dong lap])}
    for i in range(len(cau_list)):
        if i in da:
            continue
        for j in range(i + 1, len(cau_list)):
            a, b = cau_list[i], cau_list[j]
            if a[1] == b[1] or not a[3] or not b[3]:
                continue
            if len(a[3] & b[3]) / min(len(a[3]), len(b[3])) >= LAP_Y:
                trung.setdefault(a[0], (short(a[2], 60), []))[1].append(b[0])
                da.add(j)
    nhom = sorted(trung.items())
    for d1, (c, ds) in nhom[:8]:
        rep.warn(d1, "Câu có thể lặp ý ở mục H2 khác, dòng %s: \"%s\". Giữ một chỗ đúng phạm vi, chỗ kia xóa hoặc dẫn ngắn"
                 % (", ".join(str(d) for d in sorted(set(ds))), c))
    if len(nhom) > 8:
        rep.warn(None, "Còn %d câu khác có thể lặp ý" % (len(nhom) - 8))


BANG_Y_TOI_DA = 2  # y chinh nam o qua 2 H2 noi dung (goc + 1 cho dan ngan) thi canh bao (chot 08/12/2026)


def doc_bang_y(notes):
    """Bang y o phan C (Knowledge muc 10, diem 10): bang co cot "Cụm nhận diện".
    Tra ve [(dong, y chinh, [cum], heading giu y)] hoac None neu khong co bang."""
    cot, out = None, []
    for no, line in notes:
        s = line.strip()
        if not s.startswith("|"):
            if cot is not None and out:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cot is None:
            ten = [norm(c) for c in cells]
            if "cụm nhận diện" in ten:
                cot = (0, ten.index("cụm nhận diện"),
                       next((i for i, t in enumerate(ten) if "heading" in t), len(cells) - 1))
            continue
        if set("".join(cells)) <= set("-: ") or len(cells) <= max(cot):
            continue
        cum = [norm(strip_markup(x)).strip("\"' ") for x in re.split(r"[;,]", cells[cot[1]])]
        cum = [x for x in cum if len(x) >= 2]
        if cum:
            out.append((no, cells[cot[0]], cum, cells[cot[2]]))
    return out if cot is not None else None


def check_bang_y(rep, body, notes):
    """Y chinh trai qua nhieu H2 (cung y, khac chu, check_lap_y khong bat duoc): dem H2 co cum nhan dien
    trong bang y o phan C. Bo sapo, doan tra loi nhanh, ket bai (cho tom tat duoc nhac y chinh), bang va anh."""
    if DM:
        return
    bang = doc_bang_y(notes)
    if bang is None:
        rep.warn(None, "Phần C chưa có bảng ý (Knowledge mục 10, điểm 10): mỗi ý chính một dòng, cột Ý chính | "
                       "Cụm nhận diện | Heading giữ ý. Script dùng bảng này để đếm ý lặp giữa các H2")
        return
    if not bang:
        rep.warn(None, "Bảng ý ở phần C không có dòng nào có cụm nhận diện")
        return
    muc = muc_h2(body)
    i_faq = [i for i, (_, ten, _) in enumerate(muc) if FAQ_H.search(ten)]
    i_ket = (i_faq[0] - 1) if i_faq and i_faq[-1] == len(muc) - 1 else len(muc) - 1
    van = []  # (dong H2, tieu de, [(no, dong da chuan hoa)])
    for i, (no, ten, lines) in enumerate(muc):
        if i == i_ket:
            continue
        ls = [(n, norm(strip_markup(IMAGE.sub(" ", l)))) for n, l in lines
              if l.strip() and not l.strip().startswith("|")]
        van.append((no, ten, ls))
    for no_y, y, cum, giu in bang:
        gap, mau = [], re.compile("|".join(r"(?<!\w)" + re.escape(c) for c in cum))
        for no, ten, ls in van:
            dong = [n for n, l in ls if mau.search(l)]
            if dong:
                gap.append((ten, dong))
        if len(gap) > BANG_Y_TOI_DA:
            rep.truoc_cham(no_y, "Ý \"%s\" (cụm %s) nằm ở %d H2: %s. Giữ ở \"%s\", chỗ khác xóa hoặc dẫn ngắn nửa câu"
                     % (short(y, 50), ", ".join("\"%s\"" % c for c in cum), len(gap),
                        "; ".join("%s (dòng %s)" % (short(t, 35), ", ".join(map(str, d))) for t, d in gap),
                        short(giu, 50)))


def check_quick_answer(rep, body):
    """Doan tra loi nhanh 40-60 tu (Knowledge 8.1): khoi cuoi truoc H2 dau tien (gop voi mo bai neu chi co 1 khoi)."""
    blocks, cur = [], []
    for no, line in body:
        s = line.strip()
        if re.match(r"^## ", s):
            break
        if re.match(r"^# ", s) or not s or IMAGE.fullmatch(s) or PLACEHOLDER.fullmatch(s):
            if cur:
                blocks.append(cur)
            cur = []
            continue
        cur.append((no, s))
    if cur:
        blocks.append(cur)
    if not blocks:
        rep.warn(None, "Không thấy mở bài và đoạn trả lời nhanh trước H2 đầu tiên")
        return
    qa = blocks[-1]
    n = len(norm(strip_markup(" ".join(s for _, s in qa))).split())
    gop = " (gộp với mở bài)" if len(blocks) == 1 else ""
    tran = 60
    if len(blocks) > 1 and not 40 <= n <= tran:  # doan gop voi sapo tinh theo do dai sapo
        rep.truoc_cham(qa[0][0], "Đoạn trả lời nhanh%s có %d từ, cần 40-%d (Knowledge 8.1)" % (gop, n, tran))
    else:
        rep.info(qa[0][0], "Đoạn trả lời nhanh%s %d từ" % (gop, n))


def check_price_note(rep, body):
    """Gia phai ghi "giá tham khảo" kem thoi diem (file 1 muc 4.2)."""
    price_lines = [no for no, line in body if re.search(r"\d{1,3}(?:\.\d{3})+\s*(đồng|đ\b|vnđ)", line, re.I)]
    text = norm(" ".join(l for _, l in body))
    m = re.search(r"(giá[^.\n]{0,60}(tại |ở )?thời điểm\s+\d{1,2}/\d{1,2}|cập nhật (ngày|tháng)\s+\d|giá tham khảo tháng\s+\d)", text, re.I)
    if m:
        rep.error(price_lines[0] if price_lines else body[0][0], "Ngày gắn với giá trong nội dung (cấm từ 23/12/2026): \"%s\"" % m.group(0))


def check_placeholders(rep, body, notes):
    counts = {}
    for no, line in body:
        for m in PLACEHOLDER.finditer(line):
            counts.setdefault(m.group(1), []).append(no)
    for kind, nos in counts.items():
        if kind == "ẢNH":
            continue
        rep.info(None, "[%s] còn %d chỗ trong phần B, dòng %s" % (kind, len(nos), ", ".join(map(str, nos))))
    if not notes:
        rep.error(None, "Thiếu phần C. Ghi chú cho người duyệt")
    elif any(k in counts for k in ("CẦN BỔ SUNG", "CẦN KIỂM TRA", "CHỜ XÁC NHẬN", "LINK")):
        text = " ".join(l for _, l in notes)
        for kind in ("CẦN BỔ SUNG", "CẦN KIỂM TRA", "CHỜ XÁC NHẬN", "LINK"):
            if kind in counts and kind not in text:
                rep.error(None, "Phần B có [%s] nhưng phần C không liệt kê" % kind)


# ---------- Doi chieu voi file CSV san pham ----------

# Ma model: chu hoa dau, chu hoa/so, gach, so, "w"/"W" tuy y (B1-100, B11-200w, BUFO1-200w, BY218P-200w, HLEP1-80w);
# den Rang Dong "HB02L 430/100W"; Philips "BY239P" (CSV ghi "BY239P LED180 PSU GM G2", khong co gach).
# Truoc 21/12/2026 regex doi 2 chu cai dau va chi nhan "W" hoa nen bo sot 73/113 dong CSV (ca dong B1..B11).
# 31/12/2026: them MPE "HBE2-100T", Dien Quang "HERA 1-100", Rang Dong "HB03 PLUS 290/100W", "HB04 300/100W"; Philips moi
# "BY698P G5 LED200" la mot ma rieng theo so LED (truoc day moi "BY239P LED..." gop chung mot dong). Viet tat "BY239P" la ca dong.
# Ma tieu chuan viet co gach (ISO-9001, LM-80, IP-65) khong phai model (22/12/2026).
MODEL = re.compile(r"\b(?!(?:ISO|IEC|TCVN|QCVN|EN|CIE|LM|TM|IP|IK|CRI|RA)-)(?:(?:HBE\d?|LHB)-\d+T|HERA \d-\d+[Ww]?|"
                   r"[A-Z][A-Z0-9]*-\d+[Ww]?|HB0\d(?:L| PLUS)? \d+/\d+W|BY\d{3}P(?: SE| G\d)? LED\d+|BY\d{3}P(?![\w-]))\b")


def chuan_model(code):
    """Ma so sanh: bo chu W cuoi sau gach (CSV ghi lan "B1-200" va "B11-200w", bai co the ghi "B11-200W")."""
    code = re.sub(r"^(BY\d{3}P)(?: SE| G\d)? (LED\d+)$", r"\1 \2", code)
    return re.sub(r"(-\d+)[Ww]$", r"\1", code)


def tim_model(text):
    return [chuan_model(c) for c in MODEL.findall(text)]


def chuan_dong_csv(row):
    """O CSV viet bang chu (mau dang tu 28/12/2026) ve dang so de so duoc: "13.000 lm (3000K), 14.000 lm (6500K)" ->
    "13000/14000"; "50.000 giờ (L70)" -> "50000"; "Từ 70" -> ">70"."""
    row = dict(row)
    lm = re.findall(r"(\d[\d.]*)\s*(?:lm\b|\(\d{4}K)", row.get("lm") or "")
    if lm:
        row["lm"] = "/".join(x.replace(".", "") for x in lm)
    m = re.match(r"(\d[\d.]*)\s*giờ", row.get("life") or "")
    if m:
        row["life"] = m.group(1).replace(".", "")
    for cot in ("ra", "pf"):
        m = re.match(r"từ\s+(\d+(?:[.,]\d+)?)$", (row.get(cot) or "").strip(), re.I)
        if m:
            row[cot] = ">" + m.group(1).replace(",", ".")
    return row


def dong_cua(models, codes):
    """{ma: dong CSV} cua cac ma co trong CSV. Viet tat ca dong Philips ("BY239P") thi lay moi mau cua dong do."""
    out = {}
    for code in codes:
        if code in models:
            out[code] = models[code]
        elif re.fullmatch(r"BY\d{3}P", code):
            out.update({c: r for c, r in models.items() if re.match(code + r"[ -]", c)})
    return out


def load_csv(path):
    models = {}
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            for code in tim_model(row["name"]):
                models[code] = chuan_dong_csv(row)
    return models


PRICE = re.compile(r"(\d{1,3}(?:\.\d{3})+)\s*(đồng|đ\b|vnđ)(\s*/\s*(m²|m2|m³|m\b|kwh|tháng|năm|giờ))?", re.I)
# Chung nhan hay bi bia: chi duoc neu khi co trong cot cert/ip cua CSV (file 1 muc 3, quy tac 1)
CERTS = ["UL", "cUL", "DLC", "ENEC", "TÜV", "TUV", "SASO", "ETL", "CB", "GS", "SAA", "PSE", "KC", "BIS",
         "ISO", "CE", "RoHS", "FCC", "ERP", "LM-80", "TM-21"]
# Ma tieu chuan da kiem tra nguon (Knowledge muc 6). Ma khac phai ghi nguon o phan C hoac dat trong [CAN KIEM TRA]
STANDARD = re.compile(r"\b(TCVN|QCVN|IEC|EN|ISO|CIE)[\s-]?\d[\d.\-]*(?:-\d+)?(?::\d{4})?")
TIEU_CHUAN = os.path.join(ROOT, "tieu_chuan_da_kiem.csv")


def doc_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_tieu_chuan():
    """Danh sach tieu chuan da tra nguon chinh thuc (tieu_chuan_da_kiem.csv): ma (bo hau to /BYT, /BXD) -> dong."""
    try:
        rows = doc_csv(TIEU_CHUAN)
    except OSError:
        return {}
    return {re.sub(r"/\w+$", "", r["ma"].strip()): r for r in rows if r.get("ma")}


def check_standard(rep, no, code, verified, notes_text):
    base = code.split(":")[0]
    row = verified.get(code)
    if row:
        if row.get("tinh_trang", "").startswith("đã thay thế"):
            rep.warn(no, "%s đã bị thay thế bởi %s (tieu_chuan_da_kiem.csv), dùng bản mới" % (code, row.get("thay_the_boi")))
        return
    cung_so = [k for k in verified if k.split(":")[0] == base]
    if cung_so and ":" not in code:
        return  # viet ma khong kem nam, vi du "IEC 60529"
    if cung_so:
        rep.warn(no, "%s: năm ban hành khác danh sách đã kiểm tra (%s)" % (code, ", ".join(cung_so)))
        return
    if code not in notes_text and base not in notes_text:
        rep.warn(no, "Mã tiêu chuẩn %s chưa có trong tieu_chuan_da_kiem.csv và phần C không ghi nguồn. "
                     "Tra nguồn chính thức rồi thêm vào danh sách, hoặc để [CẦN KIỂM TRA]" % code)


def so_csv(val):
    """O chi so trong CSV: so thuong -> int; muc "tren X" (">0.95") hoac khoang ("50000-65000") giu chuoi de khop() so."""
    val = val.strip()
    return to_int(val) if re.fullmatch(r"[\d.,\s]+", val) else val


def nums(pattern, text):
    return [to_int(x) for x in re.findall(pattern, text)]


def ghep_model_so(text, so):
    """Ghep moi so voi model di kem trong dong. so: [(vi tri, gia tri)]. Tra [(gia tri, [model co the la chu cua so])].
    Cum model roi cum so cung so luong ("A va B lan luot x va y") thi ghep theo thu tu; khac so luong thi so thuoc
    mot trong cac model cua cum. So dung truoc moi model thi bo qua."""
    moc = sorted([(m.start(), 0, chuan_model(m.group(0))) for m in MODEL.finditer(text)] + [(vt, 1, v) for vt, v in so])
    out, ms, vs = [], [], []

    def chot():
        if ms:
            out.extend((v, [ms[i]] if len(ms) == len(vs) else list(ms)) for i, v in enumerate(vs))
    for _, la_so, x in moc:
        if la_so:
            vs.append(x)
            continue
        if vs:
            chot()
            ms, vs = [], []
        ms.append(x)
    chot()
    return out


def check_against_csv(rep, body, models, csv_name, notes_text=""):
    def gia_cua(r):
        """Gia dang ban (thap nhat) va gia goc (cao nhat, cot regular_price tu 23/12/2026)."""
        return {to_int(r[k]) for k in ("price", "regular_price") if (r.get(k) or "").strip("0 ")}

    prices = {g for r in models.values() for g in gia_cua(r)}
    verified = load_tieu_chuan()
    def certs_cua(rows):
        out = set()
        for r in rows:
            for tok in re.split(r"[,.;\s]+", "%s %s" % (r.get("cert", ""), r.get("ip", ""))):
                if tok:
                    out.add(tok.lower())
        return out

    certs_csv = certs_cua(models.values())
    for no, line in body:
        text = PLACEHOLDER.sub(" ", line)
        if re.match(r"^#{1,4} ", line):
            heading = True
        else:
            heading = False
        line_prices = []
        for m in PRICE.finditer(text):
            if m.group(3):
                continue  # don gia xay dung, gia dien... khong phai gia den
            if text[:m.start()].rstrip().endswith("="):
                continue  # ket qua phep tinh (tien dien, tong tien den), khong phai gia niem yet
            line_prices.append(to_int(m.group(1)))
            if to_int(m.group(1)) not in prices:
                rep.warn(no, "Giá %s không khớp sản phẩm nào trong %s" % (m.group(0), csv_name))

        # Chung nhan khong co trong du lieu san pham
        # Dong co model: so voi chung nhan cua chinh model do (it nhat mot model trong dong co); dong khong co model
        # (cau chung ve hang): so voi ca CSV. Truoc 21/12/2026 luon so voi ca CSV nen model chi co CE, RoHS
        # van gan duoc ISO. "ISO 9001" la tieu chuan he thong, de check_standard xu ly.
        ma_dong = dong_cua(models, dict.fromkeys(tim_model(text)))
        ma = list(ma_dong.values())
        cho_phep = certs_cua(ma) if ma else certs_csv
        for c in CERTS:
            mau = r"(?<![\w-])%s(?![\w-])" % re.escape(c) + (r"(?!\s?\d)" if c == "ISO" else "")
            if re.search(mau, text) and c.lower() not in cho_phep:
                if re.search(r"philips|rạng đông|điện quang|signify|\bmpe\b", text, re.I) and \
                        not any(re.search(r"^hlb$|haledco", r.get("brand", ""), re.I) for r in ma):
                    rep.warn(no, "Chứng nhận \"%s\" của hãng khác: chỉ giữ khi hãng công bố, ghi nguồn ở phần C" % c)
                    continue
                if ma:
                    rep.error(no, "Chứng nhận \"%s\" không có trong %s cho %s (CSV ghi: %s). Chỉ nêu chứng nhận trang "
                                  "sản phẩm công bố, chưa có nguồn thì để [CẦN KIỂM TRA]"
                              % (c, csv_name, ", ".join(ma_dong),
                                 "; ".join(dict.fromkeys(r.get("cert", "") for r in ma))))
                else:
                    rep.error(no, "Chứng nhận \"%s\" không có trong %s. Chỉ nêu chứng nhận trang sản phẩm công bố, "
                                  "chưa có nguồn thì để [CẦN KIỂM TRA]" % (c, csv_name))
        # Ma tieu chuan chua co nguon
        for m in STANDARD.finditer(text):
            check_standard(rep, no, re.sub(r"^([A-Z]+)-", r"\1 ", re.sub(r"\s+", " ", m.group(0))), verified, notes_text)
        # Ten du an, khach hang (Knowledge muc 1: chi dung khi nguoi dung cung cap)
        if re.search(r"(dự án|công trình|nhà máy|khách hàng|tập đoàn|công ty)\s+(của\s+)?[A-ZĐ][\wÀ-ỹ]*\s+[A-ZĐ]", text) \
                or re.search(r"\bđã (lắp|cung cấp|thi công|lắp đặt)( đặt)? (cho|tại)\b", text, re.I):
            rep.warn(no, "Nêu dự án, khách hàng cụ thể: chỉ dùng khi người dùng đã cung cấp (Knowledge mục 1)")

        codes = sorted(set(tim_model(text)))
        if not codes:
            continue
        known = {}
        for code in codes:
            dong = dong_cua(models, [code])
            known.update(dong)
            if not dong:
                goc = {chuan_model(c): c for c in MODEL.findall(text)}  # bao dung cach viet trong bai (TL3-9W)
                rep.warn(no, "Model %s không có trong %s, kiểm tra lại tên model" % (goc.get(code, code), csv_name))
        if not known:
            continue
        names = ", ".join(known)
        # Hang khac (Philips, Rang Dong, Dien Quang): thong so duoc lay theo hang cong bo, gia ghi khoang gia thi truong
        # (nguoi dung chot 26/10/2026), nen lech CSV chi canh bao, nguon ghi o phan C
        hang_khac = all(not re.search(r"^hlb$|haledco", r.get("brand", ""), re.I) for r in known.values())
        # Mot dong co the co nhieu gia tri va nhieu model: bao loi khi khong gia tri nao khop model nao trong dong
        # CSV co the ghi muc "tren X" (">0.95", ">70") hoac khoang ("50000-65000"), bang HLB tu 12/12/2026
        def khop(x, v):
            if isinstance(v, str) and (v.startswith(">") or "-" in v):
                try:
                    x = float(str(x).replace(",", "."))
                    if v.startswith(">"):
                        return x >= float(v[1:])
                    lo, hi = (float(p) for p in v.split("-", 1))
                    return lo <= x <= hi
                except ValueError:
                    return False
            return x == v

        def cmp(label, found, values, error=True, fmt=str):
            values = {v for v in values if v not in (None, "")}
            if found and values and not any(khop(x, v) for x in found for v in values):
                msg = "%s: %s trong bài %s, CSV ghi %s" % (names, label, ", ".join(fmt(x) for x in found),
                                                           ", ".join(sorted(fmt(v) for v in values)))
                if hang_khac and error:
                    rep.warn(no, msg + ". Hãng khác: dùng được số hãng công bố hoặc khoảng giá thị trường, ghi nguồn ở phần C")
                else:
                    (rep.error if error else rep.warn)(no, msg)

        cmp("quang thông (lm)", nums(r"(\d{1,3}(?:\.\d{3})+|\d{4,})\s*lm\b", text),
            {so_csv(x) for r in known.values() for x in r["lm"].split("/") if x.strip()})  # CSV co the ghi nhieu muc "16500/16500/15750"
        cmp("PF", [x.replace(",", ".") for x in re.findall(r"PF\D{0,10}(\d[,.]\d+)", text)],
            {r["pf"] for r in known.values()})
        cmp("Ra", re.findall(r"\bRa\D{0,10}(\d{2})\b", text), {r["ra"] for r in known.values()})
        cmp("cấp bảo vệ", re.findall(r"\bIP[\s-]?(\d{2})\b", text),
            {x for r in known.values() for x in re.findall(r"IP(\d{2})", r["ip"])}, fmt=lambda x: "IP" + x)
        if line_prices:
            listed = {g for r in known.values() for g in gia_cua(r)}
            if not listed and not hang_khac:
                rep.error(no, "%s: trang sản phẩm ghi giá Liên hệ (CSV giá 0), bài không được nêu giá" % names)
            elif not listed:
                rep.warn(no, "%s: website ghi giá Liên hệ, giá trong bài phải là khoảng giá thị trường có nguồn ở phần C" % names)
            else:
                cmp("giá (đồng)", line_prices, listed, fmt=lambda x: "{:,}".format(x).replace(",", "."))
        # Dong nhieu model: cmp() chi can mot so khop mot model, nen so bi trao giua hai model van qua (22/12/2026)
        if len(known) > 1:
            lm_vt = [(m.start(), to_int(m.group(1))) for m in re.finditer(r"(\d{1,3}(?:\.\d{3})+|\d{4,})\s*lm\b", text)]
            gia_vt = [(m.start(), to_int(m.group(1))) for m in PRICE.finditer(text)
                      if not m.group(3) and not text[:m.start()].rstrip().endswith("=")]
            for nhan, so, lay in (
                    ("quang thông (lm)", lm_vt, lambda r: {so_csv(x) for x in r["lm"].split("/") if x.strip()}),
                    ("giá (đồng)", gia_vt, gia_cua)):
                for v, chu in ghep_model_so(text, so):
                    dung = [lay(known[c]) if c in known else set() for c in chu]
                    if all(dung) and not any(khop(v, x) for d in dung for x in d):
                        rep.warn(no, "%s %s ghi cho %s, CSV ghi %s: kiểm tra có tráo số giữa các model không" % (
                            nhan, "{:,}".format(v).replace(",", "."), ", ".join(chu),
                            ", ".join(str(x) for x in sorted(set().union(*dung), key=str))))
        # Cong suat, tuoi tho: dong co the nhac den den cu (cao ap 250W, 10.000 gio) nen chi canh bao
        no_codes = MODEL.sub(" ", text)
        cmp("công suất (W)", [int(x) for x in re.findall(r"(?<![\d.,/])(\d{2,3})\s?W\b(?!/)", no_codes)],
            {so_csv(r["w"]) for r in known.values() if r["w"].strip()}, error=False)
        cmp("tuổi thọ (giờ)", [x for x in nums(r"(\d{1,3}(?:\.\d{3})+|\d{5,})\s*giờ", text) if x >= 10000],
            {so_csv(r["life"]) for r in known.values() if r["life"].strip()},
            error=False)
        eff = [float(x.replace(",", ".")) for x in re.findall(r"(\d{2,3}(?:,\d+)?)\s*lm/W", text)]
        calc = [so_csv(x) / so_csv(r["w"]) for r in known.values() if isinstance(so_csv(r["w"]), int) and so_csv(r["w"])
                for x in r["lm"].split("/") if isinstance(so_csv(x), int)]
        # Dong lay hieu suat CHIP lam moc (co dong do "65 mA", hoac "muc chip", "hieu suat cua chip"): so lm/W la cua chip,
        # khong so voi CSV. Chi nhac chu "chip" ("B1-100 dung chip Nichia dat 190 lm/W") thi van so (22/12/2026)
        chip = re.search(r"\b\d+\s?mA\b|\b(mức|mốc|hiệu suất|số)\s+(của\s+)?chip\b", text, re.I)
        if eff and calc and not chip and not any(abs(e - c) <= 1 for e in eff for c in calc):
            rep.warn(no, "%s: hiệu suất trong bài %s lm/W, tính từ CSV %s lm/W" % (
                names, ", ".join("%g" % e for e in eff), ", ".join("%.0f" % c for c in calc)))


def check_do_dai_heading(rep, body):
    """H2, H3 toi da 60 ky tu, cau hoi FAQ 70 (nguoi dung chot 23/12/2026, Knowledge 9.2)."""
    heads = [(no, len(m.group(1)), m.group(2)) for no, l in body for m in [re.match(r"^(#{1,4}) (.+?)\s*$", l)] if m]
    cu, bo_qua = nghien_cuu.heading_cu(), 0
    for j, n, toi_da in nghien_cuu.heading_qua_dai([(cap, chu) for _, cap, chu in heads]):
        no, cap, chu = heads[j]
        if chu.strip().rstrip(".") in cu:
            bo_qua += 1
        else:
            rep.error(no, "H%d dài %d ký tự, tối đa %d: %s" % (cap, n, toi_da, chu))
    if bo_qua:
        rep.info(None, "%d heading dài có trước 23/12/2026 (không trừ điểm, rút khi viết lại bài)" % bo_qua)


def check_outline(rep, article, body):
    """Heading bai phai dung outline da chot (viet.md buoc 3), luu o nghien_cuu/<bai>/outline.md."""
    outline = nghien_cuu.doc_outline(article)
    if outline is None:
        rep.info(None, "Chưa lưu outline đã chốt (tools/nghien_cuu.py luu-outline), chưa so heading với outline")
        return
    heads = [(no, len(m.group(1)), m.group(2)) for no, l in body for m in [re.match(r"^(#{1,4}) (.+?)\s*$", l)] if m]
    for level, j, msg in nghien_cuu.so_outline([(l, t) for _, l, t in heads], outline):
        rep.add(level, heads[j][0] if j is not None else None, msg)


def check_chep_bai(rep, article, body):
    """Doan trung dai voi bai top SERP da luu (nghien_cuu/<bai>/serp/)."""
    nguon = nghien_cuu.doc_serp(article)
    if not nguon:
        rep.info(None, "Chưa lưu văn bản bài top SERP (tools/nghien_cuu.py luu-serp), chưa kiểm tra chép bài")
        return
    lines = [(no, strip_markup(l)) for no, l in body if not IMAGE.search(l)]
    for no, n, doan, url in nghien_cuu.doan_trung(lines, nguon):
        msg = "%d từ liền nhau trùng bài %s: \"%s\". Viết lại bằng ý và lời của mình" % (n, url, short(doan, 90))
        (rep.error if n >= nghien_cuu.N_LOI else rep.warn)(no, msg)
    rep.info(None, "Đã so với %d bài top SERP" % len(nguon))


def check_trung_noi_bo(rep, article, body):
    """Khong trung noi dung giua cac trang HLB (nguoi dung chot 23/12/2026, file 1 muc 7.1)."""
    nhe = []
    for ten, ty_le, doan in trung_noi_bo.trung_chu(article, body):
        no, n, chu, kia = max(doan, key=lambda x: x[1])
        if n < trung_noi_bo.N_LOI and ty_le < trung_noi_bo.TY_LE_LOI:
            nhe.append("%s dòng %d (%d từ)" % (ten, no, n))
            continue
        rep.error(no, "Trùng câu chữ %.0f%% với %s, %d đoạn (dòng %s), dài nhất %d từ (dòng %d bài này, dòng %d bài kia): \"%s\". Thay bằng ý, ví dụ, tình huống "
                      "riêng của bài hoặc link sang bài kia, không chỉ đổi từ đồng nghĩa" % (
                          ty_le * 100, ten, len(doan), ", ".join(str(d[0]) for d in doan[:12]) + ("..." if len(doan) > 12 else ""),
                          n, no, kia, short(chu, 90)))
    if nhe:
        rep.warn(None, "Có câu giống bài HLB khác: %s. Xem đủ: python tools/trung_noi_bo.py %s" % (
            "; ".join(nhe[:4]) + ("; và %d bài nữa" % (len(nhe) - 4) if len(nhe) > 4 else ""), os.path.basename(article)))
    # Chi canh bao: heading phai dung outline nguoi dung da duyet, loi chan o buoc outline (outline_len_bang.py)
    dan = trung_noi_bo.trung_dan_bai([l[3:] for _, l in body if l.startswith("## ")], article)
    if dan:
        rep.warn(None, "Dàn bài cùng khuôn: " + "; ".join("%s (%d/%d H2)" % (t, n, tong) for t, n, tong, _ in dan)
                 + ". Heading theo outline đã duyệt, muốn đổi thì người dùng duyệt lại outline")


# ---------- File quy tac cham rut gon ----------

# Ban chep quy tac khong co dong "Ma nguon": nhac nguoi sua doi chieu bang tay
BAN_CHEP = ("cham_blog.md", ".claude/agents/agent-blog.md", "UNVERIFIED và các mẫu trong tools/kiem_tra_bai.py")
BAN_CHEP_DM = ("viet_danh_muc.md", ".claude/agents/agent-danh-muc.md")


def ma_nguon(dm=False):
    out = []
    for name in (NGUON_QUY_TAC_DM if dm else NGUON_QUY_TAC):
        with open(os.path.join(ROOT, name), "rb") as f:
            out.append("%s %s" % (name, hashlib.sha256(f.read()).hexdigest()[:12]))
    return out


def check_quy_tac(rep):
    """cham_chung.md phai duoc lam tu dung ban file 1, viet_blog, Knowledge hien tai (dong 'Ma nguon:')."""
    path = QUY_TAC_DM if DM else QUY_TAC
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"^Mã nguồn: (.*)$", text, re.M)
    if not m or m.group(1).strip() != "; ".join(ma_nguon(DM)):
        rep.warn(None, "%s làm từ bản quy tắc/Knowledge cũ. Agent đánh giá đọc file gốc cho lần chấm này; "
                       "cập nhật file rồi chạy --cap-nhat-quy-tac%s" % (os.path.basename(path), " --danh-muc" if DM else ""))


def cap_nhat_quy_tac(dm=False):
    path = QUY_TAC_DM if dm else QUY_TAC
    with open(path, encoding="utf-8") as f:
        text = f.read()
    line = "Mã nguồn: " + "; ".join(ma_nguon(dm))
    text, n = re.subn(r"^Mã nguồn: .*$", line, text, flags=re.M)
    if not n:
        sys.exit("%s thiếu dòng 'Mã nguồn: ...'" % os.path.basename(path))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("Đã ghi: " + line)
    print("Nhớ đối chiếu cả các bản chép khác: " + ", ".join(BAN_CHEP_DM if dm else BAN_CHEP))


def tim_csv(base):
    # sap theo ngay trong ten file (dd-mm-yyyy), sap theo chu thi 01-11 dung truoc 21-10
    found = sorted(glob.glob(os.path.join(base, "du_lieu_san_pham_*.csv")), key=lambda f: re.findall(r"(\d{2})-(\d{2})-(\d{4})", f)[-1][::-1] if re.findall(r"(\d{2})-(\d{2})-(\d{4})", f) else ())
    return found[-1] if found else None


def tra(value, csv_path):
    """Tim trong CSV theo ma model (mot phan ten) hoac so (quang thong, gia, cong suat). In cac dong khop va so dong."""
    rows = doc_csv(csv_path)
    q = value.strip()
    digits = re.sub(r"[.,\s]", "", q)
    hits = []
    for r in rows:
        if digits.isdigit():
            vals = [re.sub(r"[.,\s]", "", r.get(k) or "") for k in ("lm", "price", "regular_price")]
            if digits in vals or re.fullmatch(digits + r"W?", re.sub(r"\s", "", r.get("w") or "")):
                hits.append(r)
        elif q.lower() in r["name"].lower():
            hits.append(r)
    keys = [k for k in ("name", "w", "lm", "pf", "ra", "ip", "goc", "price", "url") if k in (rows[0] if rows else {})]
    print("Tra \"%s\" trong %s: %d dòng khớp" % (q, os.path.basename(csv_path), len(hits)))
    for r in hits:
        print("- " + " | ".join("%s=%s" % (k, r.get(k, "")) for k in keys))


def ghi_da_kiem(article, n_err):
    """Ghi lai lan chay tren noi dung nay, de phieu_duyet.py ghi biet da kiem tra co hoc dung ban dang cham."""
    with open(article, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    luc = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).isoformat(timespec="seconds")  # gio VN
    with tien_ich.sua_json(DA_KIEM) as state:
        state[os.path.basename(article)] = {"sha256": sha, "loi": n_err, "luc": luc}


# ---------- Chay ----------

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("article", nargs="?")
    ap.add_argument("--csv", help="file CSV san pham (mac dinh: file du_lieu_san_pham_*.csv moi nhat)")
    ap.add_argument("--gon", action="store_true", help="chi in LOI, CANH BAO va dong tom tat")
    ap.add_argument("--truoc-cham", action="store_true",
                    help="in gon, thoat ma 1 khi con LOI hoac con cho phai sua truoc khi goi agent cham")
    ap.add_argument("--tra", help="tra CSV theo ma model hoac so")
    ap.add_argument("--cap-nhat-quy-tac", action="store_true")
    ap.add_argument("--danh-muc", action="store_true", help="voi --cap-nhat-quy-tac: cap nhat cham_danh_muc.md")
    ap.add_argument("--khong-mang", action="store_true", help="khong mo link de kiem tra (khi khong co mang)")
    args = ap.parse_args()
    if args.cap_nhat_quy_tac:
        return cap_nhat_quy_tac(args.danh_muc)
    if args.tra:
        csv_path = args.csv or tim_csv(ROOT)
        if not csv_path:
            sys.exit("Không thấy file CSV sản phẩm")
        return tra(args.tra, csv_path)
    if not args.article:
        ap.error("cần file bài")
    args.gon = args.gon or args.truoc_cham
    args.article = duong_dan.tim_bai(args.article)
    global MANG
    MANG = not args.khong_mang

    sections = parse(args.article)
    missing = [k for k in "AB" if k not in sections]
    if missing:
        print("File sai cấu trúc: thiếu phần %s (tiêu đề dạng \"# A.\", \"# B.\", \"# C.\")" % ", ".join(missing))
        sys.exit(2)
    a, b, c = sections["A"], sections["B"], sections.get("C", [])
    global DM, LINK_DM
    DM, LINK_DM = os.path.basename(args.article).startswith("DM_"), None

    global LOAI_BO
    LOAI_BO = doc_loai_bo(args.article)
    rep = Report()
    with open(args.article, encoding="utf-8") as f:
        goc = f.read()
    if unicodedata.normalize("NFC", goc) != goc:
        dong = next(i for i, l in enumerate(goc.splitlines(), 1) if unicodedata.normalize("NFC", l) != l)
        rep.error(dong, "File có chữ tiếng Việt dạng tổ hợp (NFD), từ dòng này. Chuẩn hóa cả file về NFC "
                        "(python -c \"import unicodedata,sys;p=sys.argv[1];t=open(p,encoding='utf-8').read();"
                        "open(p,'w',encoding='utf-8',newline='\\n').write(unicodedata.normalize('NFC',t))\" <file>)")
    b = tach_video_trich_dan(rep, b)
    seo = seo_fields(a)
    if DM:
        LINK_DM = seo.get("Link danh mục", (None, ""))[1].strip("` ")
        check_khoi(rep, b)
        check_san_pham_dm(rep, args.article, b)
        # Heading khong gan mot muc IP theo hang dang dang (nguoi dung chot 23/12/2026, Knowledge muc 1),
        # tru khi tu khoa chinh cua danh muc co muc IP do
        tu_khoa_dm = seo.get("Focus keyword", (None, ""))[1].lower()
        for no_h, dong_h in b:
            muc_ip = set(re.findall(r"\bIP\s?-?(\d{2})\b", dong_h, re.I)) if re.match(r"#{2,4} ", dong_h) else set()
            if len(muc_ip) == 1 and "ip%s" % list(muc_ip)[0] not in tu_khoa_dm.replace(" ", ""):
                rep.error(no_h, "Heading gắn một mức IP%s, viết \"chọn cấp IP nào\" hoặc nêu từ hai mức (Knowledge mục 1)" % list(muc_ip)[0])
    check_text(rep, a + b, cau_gioi_thieu(b))
    check_hau_truong(rep, b)
    no_title, title = seo.get("SEO title", (None, ""))
    for ten, t in tieu_de.trung_khuon(title, os.path.splitext(os.path.basename(args.article))[0]):
        (rep.error if DM else rep.warn)(no_title, "SEO title trùng khuôn với %s (\"%s\"), Knowledge 9.4" % (ten, t))
    if not DM:
        for ten, t in tieu_de.sapo_giong(goc, os.path.splitext(os.path.basename(args.article))[0]):
            rep.warn(None, "Câu đầu sapo giống %s (\"%s\"), viet.md mục 2.1" % (ten, short(t)))
    check_connectors(rep, b)
    check_numbers(rep, b)
    check_structure(rep, b)
    check_links(rep, b)
    check_images(rep, b, (seo.get("Slug", (None, ""))[1] or " ").split(" ")[0])
    check_seo(rep, seo, b)
    check_trinh_bay(rep, b, seo.get("Focus keyword", (None, ""))[1], nghien_cuu.muc_anh_outline(args.article))
    check_faq(rep, b)
    check_cau_ket_h2(rep, b)
    check_lap_y(rep, b)
    check_bang_y(rep, b, c)
    if not DM:
        check_quick_answer(rep, b)
    check_price_note(rep, b)
    check_placeholders(rep, b, c)
    check_do_dai_heading(rep, b)
    check_outline(rep, args.article, b)
    check_chep_bai(rep, args.article, b)
    check_trung_noi_bo(rep, args.article, b)
    check_quy_tac(rep)

    csv_path = args.csv or tim_csv(ROOT)
    if csv_path:
        check_against_csv(rep, b, load_csv(csv_path), os.path.basename(csv_path), " ".join(l for _, l in c))
    else:
        rep.info(None, "Không tìm thấy file CSV sản phẩm, bỏ qua đối chiếu thông số và giá")

    n_err, n_warn = len(rep.items["LỖI"]), len(rep.items["CẢNH BÁO"])
    ghi_da_kiem(args.article, n_err)
    print("KIỂM TRA CƠ HỌC: %s" % args.article)
    for level, items in rep.items.items():
        if args.gon and level == "THÔNG TIN":
            print("\n" + "Thông tin: " + "; ".join(m for _, m in items))
            continue
        if args.gon and not items:
            continue
        print("\n## %s (%d)" % (level, len(items)))
        for line, msg in sorted(items, key=lambda x: x[0] or 0):
            print("- %s%s" % ("[dòng %d] " % line if line else "", msg))
    print("\nTổng: %d lỗi, %d cảnh báo. %s" % (
        n_err, n_warn, "Sửa hết LỖI trước khi đăng bản nháp." if n_err else "Không có lỗi cơ học."))
    n_truoc = sum(m.startswith(TRUOC_CHAM) for _, m in rep.items["CẢNH BÁO"])
    if n_truoc:
        print("Còn %d chỗ PHẢI SỬA TRƯỚC KHI CHẤM." % n_truoc)
    sys.exit(1 if n_err or (args.truoc_cham and n_truoc) else 0)


if __name__ == "__main__":
    main()

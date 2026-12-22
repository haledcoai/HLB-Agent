"""So SEO title và câu đầu sapo với các bài cùng website để không ra cùng một khuôn (người dùng chốt 22/12/2026, Knowledge 9.4).

Dùng chung cho tools/kiem_tra_bai.py và dieu_phoi/outline_len_bang.py. Chỉ áp cho bài blog.
"""
import difflib
import pathlib
import re
import unicodedata

import duong_dan

GOC = pathlib.Path(duong_dan.ROOT)
NGUONG = 0.8  # tỷ lệ chữ trùng, đúng thứ tự, của phần còn lại sau khi bỏ từ khóa


def _khong_dau(s):
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def phan_rieng(title, ten_bai):
    """Các từ của title sau khi bỏ từ khóa (lấy theo slug tên file) và chữ HLB."""
    bo = set(re.split(r"[-_]", ten_bai.split("_", 1)[-1].lower())) | {"hlb"}
    return [w for w in re.findall(r"\w+", _khong_dau(title)) if w not in bo]


def title_da_co(ten_bai):
    """{tên bài: SEO title} của các bài khác trong bai_viet/."""
    out = {}
    for f in sorted((GOC / "bai_viet").glob("Bai_*.md")):
        if f.stem == ten_bai:
            continue
        m = re.search(r"^\|\s*SEO title\s*\|\s*(.+?)\s*\|\s*$", f.read_text(encoding="utf-8"), re.M)
        if m:
            out[f.stem] = m.group(1)
    return out


def trung_khuon(title, ten_bai):
    """[(tên bài, title)] có phần sau từ khóa gần như giống title này."""
    rieng = phan_rieng(title, ten_bai)
    return [(ten, t) for ten, t in title_da_co(ten_bai).items()
            if difflib.SequenceMatcher(None, rieng, phan_rieng(t, ten), autojunk=False).ratio() >= NGUONG]


NGUONG_SAPO = 0.6


def cau_dau_sapo(text):
    """Câu đầu tiên sau H1 của phần B."""
    b = re.split(r"^# B\.[^\n]*\n", text, maxsplit=1, flags=re.M)
    m = re.search(r"^# (?!#)[^\n]*\n+([^\n#|\[]+)", b[-1], re.M)
    return re.split(r"(?<=[.!?])\s", m.group(1).strip(), maxsplit=1)[0] if m else ""


def sapo_giong(text, ten_bai):
    """[(tên bài, câu)] của bài khác có câu đầu sapo gần giống, sau khi bỏ từ khóa."""
    rieng = phan_rieng(cau_dau_sapo(text), ten_bai)
    out = []
    for f in sorted((GOC / "bai_viet").glob("Bai_*.md")):
        if f.stem != ten_bai and len(rieng) >= 6:
            c = cau_dau_sapo(f.read_text(encoding="utf-8"))
            if difflib.SequenceMatcher(None, rieng, phan_rieng(c, f.stem), autojunk=False).ratio() >= NGUONG_SAPO:
                out.append((f.stem, c))
    return out

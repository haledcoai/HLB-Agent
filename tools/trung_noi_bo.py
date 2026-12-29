"""So một bài với các bài blog, danh mục khác của HLB trong repo (người dùng chốt 23/12/2026, file 1 mục 7.1).

Hai phép so, dùng chung cho tools/kiem_tra_bai.py và dieu_phoi/outline_len_bang.py:
- Câu chữ: đoạn từ 10 từ liền nhau giống bài khác. Bỏ qua chính sách, liên hệ, bảng (phải thống nhất giữa các trang).
- Khuôn heading: các H2 chỉ khác từ khóa và con số.

Xem nhanh: python tools/trung_noi_bo.py [Bai_<slug>.md | DM_<slug>.md] (không ghi tên bài thì chạy mọi bài)
Trước khi lập outline: python tools/trung_noi_bo.py --cung-loat Bai_<slug>.md (in heading các bài gần chủ đề, bài chưa viết cũng được)
Chỉ so file trong bai_viet/ và danh_muc/, không so bài cũ trên website (việc đó của tools/audit_web.py).
"""
import difflib
import os
import re
import sys
import unicodedata

import duong_dan
import nghien_cuu
import tieu_de

N_LOI = 25          # đoạn giống liền nhau từ chừng này từ là LỖI
TY_LE_LOI = 0.10    # hoặc tổng phần giống một bài khác từ 10% số từ được so
H2_GIONG = 0.75     # hai H2 coi là cùng khuôn
TY_LE_H2 = 0.6      # từ 60% H2 cùng khuôn với một bài khác là trùng dàn bài
MIN_H2 = 3          # ít H2 hơn thì không kết luận

# Nội dung phải giống nhau ở mọi trang: chính sách, liên hệ, dịch vụ (Knowledge mục 1, 1.1), giả định và lưu ý của phép tính (8.2)
CHUNG = re.compile(r"bảo hành|đổi trả|đổi mới|đổi theo nhu cầu|giao hàng|vận chuyển|chiết khấu|hotline|zalo|email|"
                   r"hàng mẫu|văn phòng|chưa qua sử dụng|10% giá trị|sửa chữa hoặc thay|"
                   r"cấu hình cần đặt|tìm model của hãng khác|dialux|hệ số sử dụng|hệ số duy trì|N = \(E", re.I)
H_CHINH_SACH = re.compile(r"bảo hành|đổi trả|giao hàng|vận chuyển", re.I)
H_BO = re.compile(r"câu hỏi thường gặp|faq", re.I)


def phan_b(path):
    """[(số dòng, dòng)] của phần B."""
    with open(path, encoding="utf-8") as f:
        lines = unicodedata.normalize("NFC", f.read()).splitlines()
    out, trong = [], False
    for no, l in enumerate(lines, 1):
        m = re.match(r"^# ([ABC])\.", l)
        if m:
            trong = m.group(1) == "B"
        elif trong:
            out.append((no, l))
    return out


def cau_can_so(body, dau="ngatdoan"):
    """[(số dòng, chữ)] các câu phải khác bài khác. Chỗ bỏ qua thay bằng một dấu ngắt để hai câu xa nhau không nối thành đoạn.
    dau: hai bài đem so phải dùng dấu khác nhau, để dấu ngắt không tự khớp nhau."""
    out, bo_muc = [], 0
    for no, l in body:
        h = re.match(r"^(#{1,4}) (.+)", l)
        if h:
            cap = len(h.group(1))
            if not bo_muc or cap <= bo_muc:
                bo_muc = cap if H_CHINH_SACH.search(h.group(2)) and cap <= 2 else 0
            out.append((no, "%s%d" % (dau, no)))
            continue
        if bo_muc or not l.strip() or l.lstrip().startswith(("|", "[ẢNH", "[KHỐI")):
            out.append((no, "%s%d" % (dau, no)))
            continue
        l = re.sub(r"\[ẢNH[^\]]*\]", " ", l)
        l = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l)
        for i, cau in enumerate(re.split(r"(?<=[.!?])\s+", re.sub(r"[*`_#|]", " ", l))):
            out.append((no, "%s%dc%d" % (dau, no, i) if CHUNG.search(cau) else cau))
    return out


def bai_khac(path):
    ten = os.path.basename(path)
    return [p for p in duong_dan.tat_ca_bai() if os.path.basename(p) != ten]


def trung_chu(path, body=None):
    """[(tên bài khác, tỷ lệ, [(dòng, số từ, đoạn, dòng ở bài kia)])], bài giống nhiều nhất trước."""
    minh = cau_can_so(body if body is not None else phan_b(path))
    tong = sum(len(nghien_cuu.chuan(c).split()) for _, c in minh if not c.startswith("ngatdoan")) or 1
    tu, dong = nghien_cuu.tach_tu(minh)
    out = []
    for p in bai_khac(path):
        tu_kia, dong_kia = nghien_cuu.tach_tu(cau_can_so(phan_b(p), "ngatkia"))
        doan = [(dong[i], n, " ".join(tu[i:i + n]), dong_kia[j]) for i, n, j in nghien_cuu.khop_lien(tu, tu_kia)]
        if doan:
            out.append((os.path.splitext(os.path.basename(p))[0], sum(x[1] for x in doan) / tong, doan))
    return sorted(out, key=lambda x: -x[1])


def khuon(h2, ten_bai):
    """Chữ của H2 sau khi bỏ từ khóa (theo slug) và con số."""
    return [w for w in tieu_de.phan_rieng(h2, ten_bai) if not w[0].isdigit()]


def h2_can_so(heads):
    return [h for h in heads if not H_CHINH_SACH.search(h) and not H_BO.search(h)]


def trung_dan_bai(h2, path):
    """h2: chữ các H2 của bài hoặc outline. Trả về [(tên bài khác, số H2 cùng khuôn, tổng, [(H2 này, H2 kia)])]."""
    ten = os.path.splitext(os.path.basename(path))[0]
    minh = [(h, khuon(h, ten)) for h in h2_can_so(h2)]
    if len(minh) < MIN_H2:
        return []
    out = []
    for p in bai_khac(path):
        kia_ten = os.path.splitext(os.path.basename(p))[0]
        if kia_ten[:3] != ten[:3]:
            continue
        kia = [(h, khuon(h, kia_ten)) for h in h2_can_so([l[3:] for _, l in phan_b(p) if l.startswith("## ")])]
        cap = []
        for h, k in minh:
            for g, kk in kia:
                if k and kk and difflib.SequenceMatcher(None, k, kk, autojunk=False).ratio() >= H2_GIONG:
                    cap.append((h, g))
                    kia.remove((g, kk))
                    break
        if len(cap) >= MIN_H2 and len(cap) / len(minh) >= TY_LE_H2:
            out.append((kia_ten, len(cap), len(minh), cap))
    return sorted(out, key=lambda x: -x[1])


def cung_loat(ten_file):
    """In title, H2, H3 của tối đa 6 bài gần từ khóa nhất, cả blog lẫn danh mục."""
    def tu(p):
        slug = os.path.splitext(os.path.basename(p))[0].split("_", 1)[-1]
        return {w for w in re.split(r"[-_]", slug.lower()) if w not in ("den", "led")}
    minh = tu(ten_file)
    diem = sorted(((len(minh & tu(p)) / len(minh | tu(p)), p) for p in bai_khac(ten_file)), key=lambda x: -x[0])
    gan = [p for d, p in diem if d >= 0.2][:6]
    if not gan:
        print("Không có bài HLB nào gần chủ đề trong repo.")
    for p in gan:
        with open(p, encoding="utf-8") as f:
            m = re.search(r"^\|\s*SEO title\s*\|\s*(.+?)\s*\|\s*$", f.read(), re.M)
        print("\n%s | %s" % (os.path.basename(p), m.group(1) if m else "(chưa có title)"))
        for _, l in phan_b(p):
            if re.match(r"#{2,3} ", l):
                print("  " + l)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["--cung-loat"]:
        if len(sys.argv) != 3:
            sys.exit("Cần đúng một tên file: --cung-loat Bai_<slug>.md")
        return cung_loat(sys.argv[2])
    bai = [duong_dan.tim_bai(a) for a in sys.argv[1:]] or duong_dan.tat_ca_bai()
    for p in bai:
        chu = trung_chu(p)
        dan = trung_dan_bai([l[3:] for _, l in phan_b(p) if l.startswith("## ")], p)
        print("\n%s" % os.path.basename(p))
        for ten, ty_le, doan in chu[:3]:
            print("  câu chữ %3.0f%% giống %s, đoạn dài nhất %d từ" % (ty_le * 100, ten, max(x[1] for x in doan)))
        for ten, n, tong, _ in dan[:3]:
            print("  dàn bài %d/%d H2 cùng khuôn %s" % (n, tong, ten))
        if len(sys.argv) > 1:
            for ten, _, doan in chu[:3]:
                for no, n, d, kia in doan:
                    print("    [dòng %d] %d từ, %s dòng %d: %s" % (no, n, ten, kia, d[:160]))


if __name__ == "__main__":
    main()

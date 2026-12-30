"""Kiem mo ta san pham theo viet_san_pham.md, chep sang file nhap CSV va trang xem truoc.

    python tools/kiem_san_pham.py [<slug> ...]            # khong co slug thi kiem tat ca
    python tools/kiem_san_pham.py <slug> ... --dong-bo    # 0 loi thi chep vao CSV, xem_truoc.html"""
import argparse
import csv
import glob
import html
import io
import os
import re
import sys

SP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "san_pham")
CHINH_SACH = "<h2>Chính sách đảm bảo của công ty</h2>"
# Vi du, phep tinh, tinh huong gia dinh khong duoc lam heading (nguoi dung chot 30/12/2026)
HEADING_VI_DU = r"\bví dụ\b|^tính |^xếp |^áp dụng cho|phương án cho|\bm²|\d+ x \d+|cần bao nhiêu đèn|cần mấy đèn|\d+ đèn\b"
CAM = (r"—|–|100%|duy nhất|hoàn hảo|tốt nhất|rẻ nhất|hàng đầu|vượt trội|siêu sáng|quý khách|haledco\.com|đáng chú ý là"
       r"|của trang này|file đo|hãng không công bố|hỏi thêm hãng|hỏi lại hãng|giải pháp tối ưu|đóng vai trò quan trọng"
       r"|Ngoài ra, .*Ngoài ra, .*Ngoài ra, ")


def doc(ten):
    with open(ten, encoding="utf-8") as f:
        return f.read()


def chu(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def kiem(slug):
    mo = doc(os.path.join(SP, slug, "mo_ta.html"))
    nguon = doc(os.path.join(SP, slug, "nguon.md"))
    khoa = re.search(r"^- Từ khóa chính \(Rank Math\): (.+)$", nguon, re.M)[1].strip().lower()
    loi = []
    if mo.count(CHINH_SACH) != 1:
        return ["thiếu hoặc thừa khối chính sách"]
    than = mo.split(CHINH_SACH)[0]
    bang = re.findall(r"<h2>[^<]*</h2>\s*<table>(?:\s*<tbody>)?\s*<tr>\s*<t[dh]>Model</t[dh]>.*?</table>\s*(<\w+>)", than, re.S)
    if bang != ["<h2>"]:
        loi.append("cần đúng một bảng thông số (dòng đầu Model), ngay sau bảng là H2")
    for the in ("p", "ul", "ol", "li", "h2", "h3", "table", "tbody", "tr", "td", "th", "strong", "a"):
        if len(re.findall(r"<%s[ >]" % the, mo)) != mo.count("</%s>" % the):
            loi.append("thẻ <%s> mở, đóng không đều" % the)
    dau = re.findall(r"<h([23])>(.*?)</h\1>", than)
    for _, h in dau:
        h = chu(h)
        if re.search(HEADING_VI_DU, h, re.I):
            loi.append("heading là ví dụ, phép tính: " + h)
        if len(h) > 60:
            loi.append("heading %d ký tự: %s" % (len(h), h))
    doan = [chu(p) for p in re.findall(r"<p>(.*?)</p>", than, re.S)]
    van = re.sub(r"<table>.*?</table>", " ", than, flags=re.S)
    if khoa not in (doan[0] if doan else "").lower():
        loi.append("đoạn đầu thiếu từ khóa chính")
    if not any(c == "2" and khoa in chu(h).lower() for c, h in dau):
        loi.append("chưa H2 nào có từ khóa chính")
    for m in re.finditer(CAM, chu(van), re.I):
        loi.append("cụm cấm: " + m[0][:40])
    so_tu = len(chu(van).split())
    if not 600 <= so_tu <= 1050:
        loi.append("dài %d từ, nên 650-1.000" % so_tu)
    meta = re.search(r"^- Meta description: (.+)$", nguon, re.M)[1].strip()
    if not 150 <= len(meta) <= 155 or khoa not in meta.lower():
        loi.append("meta %d ký tự (cần 150-155, có từ khóa chính)" % len(meta))
    li = [chu(x) for x in re.findall(r"<li>(.*?)</li>", van, re.S)]
    if len(li) > 8:
        loi.append("%d gạch đầu dòng, viết thành đoạn văn" % len(li))
    mot_cau = [p for p in doan if len(p.split()) < 18]
    if len(mot_cau) > 1:
        loi.append("đoạn quá ngắn: " + " | ".join(p[:50] for p in mot_cau))
    cau = [c for p in doan for c in re.split(r"(?<=[.!?]) (?=[A-ZĐÀ-Ỹ])", p)]
    ngan = [c for c in cau if len(c.split()) < 8]
    if len(ngan) > 2:
        loi.append("câu cụt: " + " | ".join(ngan))
    return loi


def trung(slugs, n=25):
    """Doan lien nhau tu n tu giong het giua hai san pham (tru bang va chinh sach)."""
    noi, kq = {}, {}
    for s in sorted(os.listdir(SP)):
        f = os.path.join(SP, s, "mo_ta.html")
        if os.path.exists(f):
            t = chu(re.sub(r"<table>.*?</table>", " ", doc(f).split(CHINH_SACH)[0], flags=re.S)).lower().split()
            for i in range(len(t) - n + 1):
                k = " ".join(t[i:i + n])
                o = noi.setdefault(k, s)
                if o != s and (s in slugs or o in slugs):
                    kq.setdefault((o, s), k)
    return kq


def dong_bo(slug, moi):
    goc = moi.strip()
    sku = re.search(r"<td>Model</td>\s*<td>(.*?)</td>|<th>Model</th>\s*<t[dh]>(.*?)</t[dh]>", goc)
    ma = html.unescape(sku[1] or sku[2])
    for ten in glob.glob(os.path.join(SP, "nhap_woocommerce_dot_*.csv")):
        with open(ten, encoding="utf-8-sig", newline="") as f:
            r = csv.DictReader(f)
            cot, dong = r.fieldnames, list(r)
        khop = [d for d in dong if d["SKU"] == ma]
        if not khop:
            continue
        cu, khop[0]["Description"] = khop[0]["Description"].strip(), goc
        ra = io.StringIO()
        w = csv.DictWriter(ra, cot, lineterminator="\r\n")
        w.writeheader()
        w.writerows(dong)
        xem = os.path.join(SP, slug, "xem_truoc.html")
        x = doc(xem)
        if x.count(cu) != 1:
            sys.exit("Khong thay mo ta cu trong " + xem)
        with open(ten, "w", encoding="utf-8-sig", newline="") as f:
            f.write(ra.getvalue())
        with open(xem, "w", encoding="utf-8", newline="\n") as f:
            f.write(x.replace(cu, goc))
        return
    sys.exit("Khong thay SKU %s trong file nhap CSV" % ma)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("slug", nargs="*")
    ap.add_argument("--dong-bo", action="store_true")
    a = ap.parse_args()
    slugs = a.slug or sorted(s for s in os.listdir(SP) if os.path.exists(os.path.join(SP, s, "mo_ta.html")))
    tong = 0
    tr = trung(slugs)
    for s in slugs:
        loi = kiem(s) + ["trùng %s: %s" % (x if y == s else y, k) for (x, y), k in tr.items() if s in (x, y)]
        tong += len(loi)
        print(s, "OK" if not loi else "\n  - " + "\n  - ".join(loi))
        if a.dong_bo and not loi:
            dong_bo(s, doc(os.path.join(SP, s, "mo_ta.html")))
    print("%d san pham, %d loi" % (len(slugs), tong))
    sys.exit(1 if tong else 0)


if __name__ == "__main__":
    main()

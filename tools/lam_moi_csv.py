"""Lam moi file du lieu san pham tu website denlednhaxuongcaocap.com.

Cach dung:
  python tools/lam_moi_csv.py            # doc lai gia, thong so 113 san pham, ghi du_lieu_san_pham_HLB_<dd-mm-yyyy>.csv
  python tools/lam_moi_csv.py --xem      # chi in khac biet so voi file CSV moi nhat, khong ghi file
  python tools/lam_moi_csv.py --chap-nhan-mat-thong-so  # nguoi dung xac nhan da co y go bang thong so tren website

Gia lay tu API WooCommerce Store: price = prices.price (gia dang ban, muc thap nhat), regular_price =
prices.regular_price (muc cao nhat; bang price khi san pham chi co mot gia).
Thong so lay tu 2 bang tren trang san pham (khoi dau trang va bang "Thong so ky thuat").
San pham mat het thong so so voi file cu (trang tai duoc nhung thieu bang): giu file cu. Mat vai o: van ghi, in canh bao.
Ghi file moi va xoa file cu (lich su con trong git). In danh sach thay doi gia, thong so,
san pham moi, san pham bi go de agent biet bai nao co the da cu.
Chay dau moi luot dieu phoi (DIEU_PHOI.md muc 4) va truoc khi viet bai co gia.
"""
import argparse
import concurrent.futures
import csv
import glob
import html
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tien_ich  # noqa: E402

SITE = "https://denlednhaxuongcaocap.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = ["name", "price", "regular_price", "brand", "bh", "ip", "w", "pf", "lm", "life", "cct", "ra", "cert", "goc", "url"]
# Ten dong trong bang tren trang san pham -> cot CSV. Trang khac nhau ghi nhan khac nhau
# ("Công suất (W)", "Công suất (w)", "Quang thông (lm)", "Quang thông"), nen so theo dau nhan, thu tu quan trong
NHAN = [
    ("hệ số công suất", "pf"), ("công suất", "w"), ("quang thông", "lm"), ("tuổi thọ", "life"),
    ("nhiệt độ màu", "cct"), ("chỉ số hoàn màu", "ra"), ("chứng nhận", "cert"), ("góc", "goc"),
    ("bảo hành", "bh"), ("hãng sản xuất", "brand"),
]
# Cot chi giu so (bo don vi viet lien: "26000lm", "50000 giờ", "85Ra", "250W"), bo dau cham hang nghin
# ("26.000" -> "26000"). Tu 12/12/2026 bang HLB ghi muc chuan (nguoi dung chot): PF ">0,95" (B6, B7 "0,8"),
# tuoi tho "50.000-65.000", Ra ">70"; CSV giu dang "tren X" (">0.95", ">70") va khoang ("50000-65000")
CHI_SO = {"w", "lm", "life", "ra", "pf"}


def cot(label):
    low = label.lower().strip()
    for prefix, key in NHAN:
        if low.startswith(prefix):
            return key
    return None


def so(s, key):
    """Mot so: PF doi dau phay thanh cham ("0,98" -> "0.98"); cot khac bo dau cham, phay hang nghin."""
    if key == "pf":
        return s.replace(",", ".")
    return re.sub(r"[.,](?=\d{3}\b)", "", s)


def gia_tri(key, val):
    if key in CHI_SO:
        m = re.fullmatch(r"(>|≥|trên)?\s*([\d.,]+)\s*(?:-\s*([\d.,]+))?\s*(w|lm|giờ|h|ra)?", val.strip(), re.I)
        if m:
            out = so(m.group(2), key)
            if m.group(3):
                out += "-" + so(m.group(3), key)
            return (">" if m.group(1) else "") + out
    return val


def get(url, as_json=False):
    req = urllib.request.Request(url, headers={"User-Agent": "HLB-lam-moi-csv/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8")
    return json.loads(body) if as_json else body


def ngay_file(path):
    m = re.search(r"(\d{2})-(\d{2})-(\d{4})\.csv$", path)
    return (m.group(3), m.group(2), m.group(1)) if m else ("0", "0", "0")


def csv_moi_nhat():
    found = sorted(glob.glob(os.path.join(ROOT, "du_lieu_san_pham_*.csv")), key=ngay_file)
    return found[-1] if found else None


def doc_trang(url):
    """Hai bang dau trang san pham -> dict cot CSV."""
    page = get(url)
    row = {}
    tables = re.findall(r"<table.*?</table>", page, re.S)
    for i, t in enumerate(tables[:2]):
        for tr in re.findall(r"<tr.*?</tr>", t, re.S):
            cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip()
                     for c in re.findall(r"<t[dh].*?</t[dh]>", tr, re.S)]
            if len(cells) != 2:
                continue
            key, val = cells
            if key == "Tiêu chuẩn" and i == 0:
                row["ip"] = val  # khoi dau trang: "IP54, CE, RoHS", giong cot ip cua file cu
            elif cot(key) and cot(key) not in row and val:
                row[cot(key)] = gia_tri(cot(key), val)
    return row


def lay_san_pham():
    items, page = [], 1
    while True:
        batch = get("%s/wp-json/wc/store/v1/products?per_page=100&page=%d" % (SITE, page), as_json=True)
        items += batch
        if len(batch) < 100:
            break
        page += 1
    rows = []

    def one(p):
        row = {k: "" for k in COLS}
        row.update(name=html.unescape(p["name"]), price=p["prices"]["price"] or "0",
                   regular_price=p["prices"]["regular_price"] or "0", url=p["permalink"])
        try:
            row.update(doc_trang(p["permalink"]))
        except OSError as e:
            row["_loi"] = str(e)
        return row

    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        rows = list(ex.map(one, items))
    return rows


def khac_biet(old_rows, new_rows):
    old = {r["url"]: r for r in old_rows}
    new = {r["url"]: r for r in new_rows}
    out = []
    for url, r in new.items():
        o = old.get(url)
        if not o:
            out.append("Mới: %s" % r["name"])
            continue
        for k in COLS:
            if k in ("url",):
                continue
            if (o.get(k) or "").strip() != (r.get(k) or "").strip():
                out.append("%s: %s %s -> %s" % (r["name"], k, o.get(k) or "(trống)", r.get(k) or "(trống)"))
    for url, o in old.items():
        if url not in new:
            out.append("Không còn trên website: %s" % o["name"])
    return out


def mat_thong_so(old_rows, new_rows):
    """(san pham mat het thong so, san pham mat vai o, san pham moi khong co thong so nao).
    Doi chieu theo URL, URL doi thi theo ten."""
    ts = [c for c in COLS if c not in ("name", "price", "regular_price", "url")]
    theo_url, theo_ten = {r["url"]: r for r in old_rows}, {r["name"]: r for r in old_rows}
    het, vai, moi = [], [], []
    for r in new_rows:
        o = theo_url.get(r["url"]) or theo_ten.get(r["name"]) or {}
        co = [c for c in ts if (r.get(c) or "").strip()]
        mat = [c for c in ts if (o.get(c) or "").strip() and c not in co]
        dong = "%s (%s)" % (r["name"], r["url"])
        if mat and not co:
            het.append(dong)
        elif mat:
            vai.append("%s: mất %s" % (dong, ", ".join("%s (cũ: %s)" % (c, o[c]) for c in mat)))
        elif not co:
            moi.append(dong)
    return het, vai, moi


def doc_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--xem", action="store_true", help="chi in khac biet, khong ghi file")
    ap.add_argument("--chap-nhan-mat-thong-so", action="store_true",
                    help="ghi file du co san pham mat het thong so (chi khi nguoi dung xac nhan)")
    args = ap.parse_args()

    rows = lay_san_pham()
    if not rows:
        sys.exit("Website không trả về sản phẩm nào, giữ nguyên file cũ. Chạy lại sau.")
    loi = [r for r in rows if r.pop("_loi", None)]
    cu = csv_moi_nhat()
    old_rows = doc_csv(cu) if cu else []
    diff = khac_biet(old_rows, rows)
    print("Đọc %d sản phẩm từ website%s." % (len(rows), ", %d trang không mở được" % len(loi) if loi else ""))
    print("So với %s: %d thay đổi" % (os.path.basename(cu) if cu else "(chưa có file)", len(diff)))
    for d in diff:
        print("- " + d)
    # trang khong mo duoc da bao rieng o tren, khong tinh la thieu bang
    het, vai, moi = mat_thong_so(old_rows, [r for r in rows if r not in loi])
    for ten_nhom, ds in (("MẤT HẾT THÔNG SỐ, trang tải được nhưng không đọc thấy bảng", het),
                         ("CẢNH BÁO: mất một số thông số so với file cũ, kiểm tra lại trang", vai),
                         ("CẢNH BÁO: sản phẩm chưa có thông số nào", moi)):
        if ds:
            print("\n%s (%d sản phẩm):" % (ten_nhom, len(ds)))
            for d in ds:
                print("- " + d)
    if args.xem:
        return
    if loi:
        sys.exit("Có trang sản phẩm không mở được, giữ nguyên file cũ. Chạy lại sau.")
    if het and not args.chap_nhan_mat_thong_so:
        sys.exit("Có %d sản phẩm mất hết thông số, giữ nguyên file cũ. Mở trang kiểm tra: website lỗi thì chạy lại sau; "
                 "người dùng xác nhận cố ý gỡ bảng thì chạy lại với --chap-nhan-mat-thong-so." % len(het))
    ten = "du_lieu_san_pham_HLB_%s.csv" % tien_ich.bay_gio().strftime("%d-%m-%Y")
    path = os.path.join(ROOT, ten)
    with open(path + ".tmp", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in sorted(rows, key=lambda r: r["url"]):
            w.writerow({k: r.get(k, "") for k in COLS})
    os.replace(path + ".tmp", path)
    if cu and os.path.abspath(cu) != os.path.abspath(path):
        os.remove(cu)
    print("Đã ghi %s%s" % (ten, ", xóa %s" % os.path.basename(cu) if cu and os.path.basename(cu) != ten else ""))


if __name__ == "__main__":
    main()

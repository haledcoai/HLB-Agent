"""Dua mot san pham trong san_pham/<slug>/ len website o dang NHAP, kem anh, bang dau trang, bang thong so, SEO.

    python tools/dang_san_pham.py <slug>          # xem truoc, khong ghi gi
    python tools/dang_san_pham.py <slug> --post   # tai anh (cong khai ngay), tao hoac cap nhat ban nhap

    python tools/dang_san_pham.py <slug> --post --cong-khai "<nguyen van loi nguoi dung>"

Chi chay --post khi nguoi dung da dong y dung mau do. Chi tao, sua ban nhap: san pham da cong khai thi dung,
tru khi co --cong-khai (nguoi dung cho phep 30/12/2026): chi thay mo ta va SEO, giu gia, anh, bang thong so
va khoi chinh sach dang co tren trang.
San pham khong co phieu cham (phieu chi cho Bai_*.md, DM_*.md) nen cong cu nay khong kiem phieu.
Bang thong so trong mo ta duoc chuyen sang o "Thong so ky thuat" rieng cua theme (tskt), nhu 113 san pham san co.
san_pham/<slug>/dang.json giu ten, sku, gia (rong = Lien he), danh_muc va id san pham, id anh de chay lai khong tao trung.
Mau moi: tao dang.json voi 4 muc dau, id null, anh {}. Anh de o san_pham/<slug>/anh/ (khong vao git); da co id
trong dang.json thi khong can file anh nua."""
import argparse
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_san_pham
import wp_draft as w

SP = os.path.join(w.ROOT, "san_pham")
O_THEME = {"Thương hiệu": ("hsx", "field_5d2e7f52c7907"), "Bảo hành": ("bh", "field_5d2e7f5ec7908"),
           "Xuất xứ": ("xx", "field_5d2e7f74c7909"), "Tình trạng": ("tt", "field_5d2e7f7cc790a"),
           "Tiêu chuẩn": ("tc", "field_5d2e7f85c790b")}


def danh_so(mo):
    """Danh so heading 1., 1.1 nhu cac san pham dot 1 dang cong khai (sau khi da bo muc thong so)."""
    so = [0, 0]

    def them(m):
        if m[1] == "2":
            so[:] = [so[0] + 1, 0]
            return "<h2>%d. " % so[0]
        so[1] += 1
        return "<h3>%d.%d " % tuple(so)
    return re.sub(r"<h([23])>(?!\d+\.)", them, mo)


def doc(slug):
    d = os.path.join(SP, slug)
    with open(os.path.join(d, "mo_ta.html"), encoding="utf-8") as f:
        mo = f.read().strip()
    with open(os.path.join(d, "nguon.md"), encoding="utf-8") as f:
        nguon = f.read()
    with open(os.path.join(d, "dang.json"), encoding="utf-8") as f:
        luu = json.load(f)
    thieu = [k for k in ("ten", "sku", "gia", "danh_muc") if k not in luu or (k != "gia" and not luu[k])]
    if thieu:
        sys.exit("dang.json cua %s thieu: %s" % (slug, ", ".join(thieu)))
    luu.setdefault("id", None)
    # Chi chan mau moi: mot so mau cu (2021) con ma co khoang trang
    if not luu["id"] and not re.fullmatch(r"[A-Z0-9]+(-[A-Z0-9]+)*", luu["sku"]):
        sys.exit("Ma SP phai viet lien, noi bang dau - (viet_san_pham.md muc 5): %s" % luu["sku"])
    luu.setdefault("anh", {})
    # Muc thong so: h2 roi bang co dong Model. Bang nam o o rieng cua theme nen bo ca muc khoi mo ta.
    m = re.findall(r"<h2>[^<]*</h2>\s*<table>(?:\s*<tbody>)?\s*<tr>\s*<t[dh]>Model</t[dh]>.*?</table>", mo, re.S)
    if len(m) != 1:
        sys.exit("Khong tim thay dung mot bang thong so trong mo ta cua %s" % slug)
    bang = m[0][m[0].index("<table>"):]
    sau = mo.split(m[0])[1].lstrip()
    if not sau.startswith("<h2>"):
        print("LUU Y: sau bang thong so con doan van, se noi vao muc truoc:", sau[:200])
    mo = danh_so(re.sub(r"\n{3,}", "\n\n", mo.replace(m[0], "")))
    dau = {k: v.strip() for k, v in re.findall(r"^(?:\| |- )(%s)(?: \| |: )([^|\n]+)" % "|".join(O_THEME),
                                               nguon[nguon.index("đầu trang"):], re.M)}
    seo = {"SEO title": re.search(r"^- SEO title: (.+)$", nguon, re.M)[1].strip(),
           "Meta description": re.search(r"^- Meta description: (.+)$", nguon, re.M)[1].strip(),
           "Focus keyword": re.search(r"^- Từ khóa chính \(Rank Math\): (.+)$", nguon, re.M)[1].strip()}
    # Rank Math so dung tung chu: tu khoa phai co trong SEO title, meta, mo ta va alt anh dau (loi 28/12/2026)
    alt = nguon.split("alt \"")[1:2]  # san pham da cong khai co the khong co anh trong bai
    for ten, chu in list(seo.items())[:2] + [("mo ta", mo)] + [("alt anh dau", x) for x in alt]:
        if seo["Focus keyword"].lower() not in chu.lower():
            sys.exit("Tu khoa chinh khong co trong %s cua %s" % (ten, slug))
    anh = re.findall(r'^- `([^`]+\.jpg)`: alt "([^"]+)"', nguon, re.M)
    return luu, mo, bang, dau, seo, [(os.path.join(d, "anh", f), alt) for f, alt in anh]


CHINH_SACH = r"<h2[^>]*>\s*(?:\d+\.\s*)?Chính sách đảm bảo"


def giu_chinh_sach(mo, web):
    """Mo ta moi nhung giu khoi chinh sach dang co tren trang (nguoi dung tu sua tay), danh so lai theo bai moi."""
    a, b = re.search(CHINH_SACH, mo), re.search(CHINH_SACH, web)
    if not a or not b:
        sys.exit("Khong tim thay khoi chinh sach trong mo ta moi hoac tren trang.")
    khoi = re.sub(r"<h([23])[^>]*>\s*(?:\d+(?:\.\d+)?\.?\s+)?", r"<h\1>", web[b.start():])
    than = re.sub(r"<h([23])>\d+(?:\.\d+)?\.? ", r"<h\1>", mo[:a.start()])
    return danh_so(than + khoi.strip())


def cap_nhat_cong_khai(ma, mo, seo, auth):
    p = w.call("GET", "/wc/v3/products/%d?context=edit" % ma, auth=auth)
    if p["status"] != "publish":
        sys.exit("San pham %d khong dang cong khai, bo --cong-khai." % ma)
    kq = w.call("PUT", "/wc/v3/products/%d" % ma, {"description": giu_chinh_sach(mo, p["description"])}, auth=auth)
    w.fill_rank_math(ma, seo, auth)
    print("Da cap nhat san pham cong khai %d: %s" % (ma, kq["permalink"]))


def danh_muc(chuoi, auth):
    ds, trang = [], 1
    while True:
        them = w.call("GET", "/wc/v3/products/categories?per_page=100&page=%d" % trang, auth=auth)
        ds += them
        if len(them) < 100:
            break
        trang += 1
    ids, chinh = [], None
    for muc in chuoi.split(", "):
        pid = 0
        for ten in muc.split(" > "):
            c = [x for x in ds if x["name"] == ten and x["parent"] == pid]
            if len(c) != 1:
                sys.exit("Khong thay dung mot danh muc: %s" % muc)
            pid = c[0]["id"]
            chinh = chinh or pid
        if pid not in ids:
            ids.append(pid)
    # Danh muc chinh phai nam trong danh sach gan: file chi ghi "Cha > Con" thi lay danh muc con (29/12/2026)
    return ids, chinh if chinh in ids else ids[0]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("slug")
    ap.add_argument("--post", action="store_true", help="ghi len website (mac dinh chi xem truoc)")
    ap.add_argument("--cong-khai", metavar="LOI", help="nguyen van loi nguoi dung cho sua san pham dang cong khai")
    a = ap.parse_args()
    luu, mo, bang, dau, seo, anh = doc(a.slug)
    auth = w.credentials()
    ids, chinh = danh_muc(luu["danh_muc"], auth)
    print(luu["ten"], "| SKU", luu["sku"], "| gia", luu["gia"] or "Liên hệ", "| danh muc", ids)
    print(dau, "\n", seo, "\n", [os.path.basename(p) for p, _ in anh], "| bang", bang.count("<tr>"), "dong")
    if not a.post:
        print("Xem truoc, chua ghi gi len website.")
        return
    loi = kiem_san_pham.kiem(a.slug)
    if loi:
        sys.exit("Mo ta con loi theo viet_san_pham.md:\n- " + "\n- ".join(loi))

    so = os.path.join(SP, a.slug, "dang.json")

    def ghi():
        with open(so, "w", encoding="utf-8", newline="\n") as f:
            json.dump(luu, f, ensure_ascii=False, indent=1)

    if a.cong_khai:
        if not luu["id"]:
            sys.exit("Chua co id san pham trong dang.json.")
        return cap_nhat_cong_khai(luu["id"], mo, seo, auth)
    if luu["id"]:
        if w.call("GET", "/wc/v3/products/%d" % luu["id"], auth=auth)["status"] != "draft":
            sys.exit("San pham %d khong con la ban nhap, khong ghi de." % luu["id"])
    elif w.call("GET", "/wc/v3/products?status=any&sku=" + urllib.parse.quote(luu["sku"], safe=""), auth=auth):
        sys.exit("Website da co san pham mang SKU nay, dung lai.")
    for p, alt in anh:
        ten = os.path.basename(p)
        if ten not in luu["anh"]:
            mid, url = w.gui_anh(p, auth)
            luu["anh"][ten] = {"id": mid, "url": url}
            ghi()
            print("Da tai anh", mid, url)
        w.call("POST", "/wp/v2/media/%d" % luu["anh"][ten]["id"], {"alt_text": alt, "title": alt}, auth=auth)
    meta = [{"key": "tskt", "value": bang}, {"key": "_tskt", "value": "field_5d3222f236dd4"},
            {"key": "rank_math_primary_product_cat", "value": str(chinh)}]
    for k, (o, f) in O_THEME.items():
        if k in dau:
            meta += [{"key": o, "value": dau[k]}, {"key": "_" + o, "value": f}]
    data = {"name": luu["ten"], "slug": a.slug, "type": "simple", "status": "draft", "sku": luu["sku"],
            "description": mo, "regular_price": luu["gia"], "tax_status": "taxable", "stock_status": "instock",
            "categories": [{"id": i} for i in ids],
            "images": [{"id": luu["anh"][os.path.basename(p)]["id"]} for p, _ in anh], "meta_data": meta}
    if luu["id"]:
        kq = w.call("PUT", "/wc/v3/products/%d" % luu["id"], data, auth=auth)
    else:
        kq = w.call("POST", "/wc/v3/products", data, auth=auth)
    luu["id"] = kq["id"]
    ghi()
    w.fill_rank_math(kq["id"], seo, auth)
    print("Ban nhap %d (%s): %s/?post_type=product&p=%d&preview=true" % (kq["id"], kq["status"], w.SITE, kq["id"]))


if __name__ == "__main__":
    main()

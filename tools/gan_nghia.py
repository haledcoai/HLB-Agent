"""Dò trang HLB gần nghĩa với từ khóa trước khi lập outline (người dùng chốt 29/12/2026).

Dùng ở bước nghiên cứu, bài chưa có chữ nào, chỉ có từ khóa:
  python tools/gan_nghia.py Bai_<slug>.md "<từ khóa chính>" ["<từ khóa phụ>" ...]
  python tools/gan_nghia.py DM_<slug>.md "<từ khóa chính>"

So từ khóa với tiêu đề và các H2 của: bài blog, danh mục đang đăng; bản nháp trên WordPress; bài đang làm trong repo.
In tối đa 6 trang gần nhất, ghi nghien_cuu/<tên bài>/gan_nghia.json (outline_len_bang.py kiểm file này).
Bài cũ đang viết lại (ID trong bai_cu.txt) và chính danh mục đang làm không tính là ứng viên.

Điểm chỉ để XẾP THỨ TỰ ứng viên, không phải ngưỡng trùng: thử ngày 29/12/2026 với 21 bài đã viết lại, bài gốc luôn nằm
trong 3 trang đầu, nhưng bài trùng thật (0,79-0,84) và bài chỉ cùng ngành (tới 0,79) có điểm sát nhau. Agent đọc H2 rồi kết luận.
Điểm nghĩa cộng thêm phần chữ hiếm (TRONG_SO_CHU): các trang "đèn nhà xưởng" na ná nhau nên từ riêng như "cao áp" phải được tính thêm.
Không có mô hình (phiên cloud) thì xếp theo chữ chung với từ khóa và báo rõ. Chỉ đọc website, không ghi gì.
"""
import argparse
import contextlib
import glob
import hashlib
import html
import json
import math
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_web  # noqa: E402
import duong_dan  # noqa: E402
import nghien_cuu  # noqa: E402
import tien_ich  # noqa: E402

DEM = os.path.join(audit_web.OUT, "embed_ngan.npz")
KHOA = os.path.join(audit_web.OUT, "embed_ngan.lock")
CHO_KHOA = 600      # giây; lần đầu tính hết các trang mất khoảng 2 phút, nhiều agent chạy cùng lúc thì chờ nhau
TOI_DA = 6
CHU_H2 = 600        # số ký tự H2 đưa vào mô hình
TRONG_SO_CHU = 0.1  # thử 29/12/2026: 21 bài đối chiếu không tụt hạng, bài "báo giá bóng đèn cao áp" từ hạng 17 lên 6; 0,2 thì bài gần nghĩa bị đẩy ra
CHU_BO = {"đèn", "led", "là", "gì", "và", "cho", "các", "của"}


# ---------- Ứng viên ----------

def h2_html(noi_dung):
    out = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()
           for x in re.findall(r"<h2[^>]*>(.*?)</h2>", noi_dung or "", re.S | re.I)]
    return [x for x in out if x and not nghien_cuu.FAQ.search(x)]


def id_bai_cu(ten):
    """ID bài gốc đang viết lại, đọc từ nghien_cuu/<tên bài>/bai_cu.txt; None nếu là bài mới."""
    try:
        with open(os.path.join(duong_dan.ROOT, "nghien_cuu", ten, "bai_cu.txt"), encoding="utf-8") as f:
            m = re.match(r"ID: (\d+)", f.read(40))
    except OSError:
        return None
    return int(m.group(1)) if m else None


def slug_cua(url):
    return audit_web.chuan_url(url).rsplit("/", 1)[-1]


def trang_website():
    return [{"loai": t["loai"], "id": t["id"], "link": t["url"], "ten": t["ten"], "h2": h2_html(t["noi_dung"]), "ghi_chu": ""}
            for t in audit_web.ds_trang({"blog", "danh_muc"})]


def ban_nhap():
    """[(bản nháp)] trên WordPress; None nếu không đọc được (thiếu tài khoản, mạng lỗi)."""
    import wp_draft
    try:
        auth, out, trang = wp_draft.credentials(), [], 1
        while True:
            them = wp_draft.call("GET", "/wp/v2/posts?status=draft&context=edit&per_page=100&page=%d&_fields=id,slug,title,content"
                                 % trang, auth=auth)
            out += them
            if len(them) < 100:
                return out
            trang += 1
    except (SystemExit, Exception):  # noqa: B014  credentials() dừng bằng sys.exit khi thiếu biến môi trường
        return None


def gop_nhap(trang, nhap):
    """Bản nháp [CẬP NHẬT #ID] là bản mới của bài đang đăng: ghi chú vào bài đó, không thêm ứng viên."""
    theo_id = {t["id"]: t for t in trang if t["loai"] == "blog"}
    for p in nhap or []:
        ten = html.unescape(p["title"]["raw"])
        m = re.match(r"\[CẬP NHẬT #(\d+)\]", ten)
        if m and int(m.group(1)) in theo_id:
            theo_id[int(m.group(1))]["ghi_chu"] = "đang có bản nháp viết lại %d" % p["id"]
            continue
        trang.append({"loai": "nháp", "id": p["id"], "link": "%s/?p=%d" % (audit_web.SITE, p["id"]), "slug": p.get("slug") or "",
                      "ten": re.sub(r"^\[[^\]]*\]\s*", "", ten), "h2": h2_html(p["content"]["raw"]), "ghi_chu": ""})


def bai_trong_repo(trang):
    """Bài đang làm trong repo mà website chưa có (kể cả mới có outline), để các bài làm cùng đợt không trùng nhau."""
    co_id = {t["id"] for t in trang if t["loai"] == "blog"}
    co_slug = {t.get("slug") or slug_cua(t["link"]) for t in trang}
    ten = {os.path.splitext(os.path.basename(p))[0] for p in duong_dan.tat_ca_bai()}
    ten |= {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(duong_dan.ROOT, "nghien_cuu", "*", "outline_de_xuat.md"))}
    out = []
    for t in sorted(ten):
        if id_bai_cu(t) in co_id or t.split("_", 1)[-1] in co_slug:
            continue
        path = duong_dan.tim_bai(t + ".md")
        if not os.path.isfile(path):
            path = os.path.join(duong_dan.ROOT, "nghien_cuu", t, "outline_de_xuat.md")
            if not os.path.isfile(path):
                continue
        with open(path, encoding="utf-8") as f:
            chu = f.read()
        m = re.search(r"^\|\s*Slug\s*\|\s*`?([a-z0-9-]+)", chu, re.M)
        if m and m.group(1) in co_slug:
            continue
        heads = nghien_cuu.heading_outline(chu)
        h1 = [x for cap, x in heads if cap == 1 and not re.match(r"[ABC]\.", x)]
        out.append({"loai": "đang làm", "id": None, "link": t + ".md", "ten": h1[0] if h1 else t.split("_", 1)[-1].replace("-", " "),
                    "h2": [x for cap, x in heads if cap == 2 and not nghien_cuu.FAQ.search(x)], "ghi_chu": ""})
    return out


def bo_chinh_no(trang, ten):
    """Bỏ bài cũ đang viết lại, bản nháp và danh mục của chính từ khóa này."""
    goc, slug = id_bai_cu(ten), ten.split("_", 1)[-1]
    loai = "danh_muc" if ten.startswith("DM_") else "blog"

    def la_no(t):
        if t["link"] == ten + ".md" or (goc and t["loai"] == "blog" and t["id"] == goc):
            return True
        # Bài mới mà website đã có bài cùng slug: đó là trùng thật, phải giữ lại để báo
        return (t["loai"] == "nháp" and t.get("slug") == slug) or (loai == t["loai"] == "danh_muc" and slug_cua(t["link"]) == slug)
    return [t for t in trang if not la_no(t)]


# ---------- Xếp hạng ----------

def diem_chu(tu_khoa, trang):
    """Phần chữ của từ khóa có trong tiêu đề (chính) và H2 (phụ), dùng khi không có mô hình."""
    def tu(x):
        return set(nghien_cuu.chuan(x).split())
    can = tu(tu_khoa) - CHU_BO or tu(tu_khoa)
    return [len(can & tu(t["ten"])) / len(can) + 0.01 * len(can & tu(" ".join(t["h2"]))) / len(can) for t in trang]


def diem_hiem(tu_khoa, trang):
    """Như diem_chu nhưng chỉ xét tiêu đề và từ có ở ít trang thì nặng hơn từ có ở khắp nơi ("nhà", "xưởng")."""
    ten = [set(nghien_cuu.chuan(t["ten"]).split()) for t in trang]
    nang = {w: max(math.log(len(ten) / (1 + sum(w in x for x in ten))), 0.01) for w in set(nghien_cuu.chuan(tu_khoa).split()) - CHU_BO}
    tong = sum(nang.values()) or 1
    return [sum(v for w, v in nang.items() if w in x) / tong for x in ten]


@contextlib.contextmanager
def _khoa():
    os.makedirs(audit_web.OUT, exist_ok=True)
    while True:
        try:
            os.close(os.open(KHOA, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except (FileExistsError, PermissionError):
            with contextlib.suppress(OSError):
                if time.time() - os.path.getmtime(KHOA) > CHO_KHOA:  # tiến trình giữ khóa đã chết
                    os.remove(KHOA)
            time.sleep(1)
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            os.remove(KHOA)


def diem_nghia(tu_khoa, trang):
    """([điểm từng trang] cho mỗi từ khóa, None) hoặc (None, lý do). Vector trang lưu ở .audit/embed_ngan.npz."""
    try:
        import numpy as np
        import torch
        from sentence_transformers import SentenceTransformer
        from transformers.utils import logging as hf_log
        hf_log.disable_progress_bar()  # thanh "Loading weights" dài hàng nghìn ký tự, tốn token của agent
    except ImportError:
        return None, "máy này chưa cài sentence-transformers"
    vao = ["title: %s | text: %s" % (t["ten"], "; ".join(t["h2"])[:CHU_H2] or "none") for t in trang]
    khoa = [hashlib.sha1(("%s|%s" % (audit_web.MODEL, x)).encode()).hexdigest() for x in vao]
    with _khoa():  # nạp mô hình lần lượt: 5 agent cùng nạp thì máy hết bộ nhớ
        cu = {}
        if os.path.exists(DEM):
            with np.load(DEM, allow_pickle=False) as z:
                cu = dict(zip(z["khoa"].tolist(), z["vec"]))
        try:
            m = SentenceTransformer(audit_web.MODEL, device="cpu", model_kwargs={"torch_dtype": torch.float32},
                                    token=os.environ.get("HF_TOKEN"))
        except Exception as e:  # chưa tải mô hình, mất mạng
            return None, "không nạp được %s (%s)" % (audit_web.MODEL, (str(e).splitlines() or [""])[0][:120])
        m.max_seq_length = 256
        can = {k: x for k, x in zip(khoa, vao) if k not in cu}
        if can:
            print("Tính nghĩa cho %d trang mới hoặc đã đổi..." % len(can), flush=True)
            cu.update(zip(can, m.encode(list(can.values()), normalize_embeddings=True, batch_size=16)))
            tam = DEM + ".%d.tmp.npz" % os.getpid()
            np.savez(tam, khoa=np.array(khoa), vec=np.stack([cu[k] for k in khoa]))  # chỉ giữ trang còn dùng
            os.replace(tam, DEM)
        q = m.encode(["task: search result | query: " + x for x in tu_khoa], normalize_embeddings=True)
    diem = q @ np.stack([cu[k] for k in khoa]).T
    if np.isnan(diem).any():
        return None, "vector có NaN"
    return diem.tolist(), None


def chon(trang, diem, chu, tu_khoa):
    """Tối đa TOI_DA ứng viên: gần từ khóa chính nhất, chừa chỗ cho trang có đủ chữ của từ khóa và trang gần từ khóa phụ nhất."""
    thu_tu = sorted(range(len(trang)), key=lambda i: -diem[0][i])
    them = [(i, "tiêu đề có đủ chữ của từ khóa") for i in thu_tu if chu[i] >= 1][:2]
    for k, d in zip(tu_khoa[1:], diem[1:]):
        if d:
            i = max(range(len(d)), key=d.__getitem__)
            them.append((i, "gần từ khóa phụ \"%s\"" % k))
    lay = {}
    for i in thu_tu[:3]:
        lay[i] = "gần từ khóa chính"
    for i, vi in them:
        if i not in lay and len(lay) < TOI_DA:
            lay[i] = vi
    for i in thu_tu[3:]:
        if len(lay) >= TOI_DA:
            break
        lay.setdefault(i, "gần từ khóa chính")
    return [dict(trang[i], diem=round(diem[0][i], 3), vi_sao=lay[i]) for i in sorted(lay, key=lambda i: -diem[0][i])]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("bai", help="Bai_<slug>.md hoặc DM_<slug>.md (file chưa cần có)")
    ap.add_argument("tu_khoa", nargs="+", help="từ khóa chính, rồi các từ khóa phụ")
    a = ap.parse_args()
    ten = os.path.splitext(os.path.basename(a.bai))[0]
    if not ten.startswith(("Bai_", "DM_")):
        sys.exit("Tên file phải dạng Bai_<slug>.md hoặc DM_<slug>.md")
    try:
        trang = trang_website()
    except (OSError, ValueError) as e:
        sys.exit("Không đọc được website (%s). Thử lại một lần; vẫn lỗi thì báo trưởng phòng, chưa lập outline." % e)
    nhap = ban_nhap()
    gop_nhap(trang, nhap)
    trang = bo_chinh_no(trang + bai_trong_repo(trang), ten)
    chu = diem_chu(a.tu_khoa[0], trang)
    diem, ly_do = diem_nghia(a.tu_khoa, trang)
    cach = "nghĩa" if diem else "chữ"
    if diem:
        diem = [[n + TRONG_SO_CHU * h for n, h in zip(d, diem_hiem(k, trang))] for k, d in zip(a.tu_khoa, diem)]
    gan = chon(trang, diem or [diem_chu(k, trang) for k in a.tu_khoa], chu, a.tu_khoa)
    luu_y = []
    if not diem:
        luu_y.append("Xếp theo chữ chung, không theo nghĩa: %s. Tìm thêm bằng ô tìm kiếm của website với cách gọi khác của từ khóa." % ly_do)
    if nhap is None:
        luu_y.append("Không đọc được bản nháp trên WordPress, chỉ so trang đang đăng và bài trong repo.")
    tien_ich.ghi_json(os.path.join(duong_dan.ROOT, "nghien_cuu", ten, "gan_nghia.json"),
                      {"luc": tien_ich.bay_gio().isoformat(timespec="minutes"), "tu_khoa": a.tu_khoa, "cach": cach, "luu_y": luu_y,
                       "gan": [{k: t[k] for k in ("loai", "id", "link", "ten", "diem", "vi_sao", "ghi_chu")} for t in gan]})
    print("Đã so \"%s\" với %d trang (theo %s). Gần nhất:" % (a.tu_khoa[0], len(trang), cach))
    for i, t in enumerate(gan, 1):
        print("\n%d. %s | %s%s\n   %s\n   %s, điểm %.2f\n   H2: %s" % (
            i, t["loai"], t["ten"], " (%s)" % t["ghi_chu"] if t["ghi_chu"] else "", t["link"], t["vi_sao"], t["diem"],
            "; ".join(t["h2"][:8]) or "(không có)"))
    for x in luu_y:
        print("\nLƯU Ý: " + x)
    print("\nĐiểm chỉ để xếp thứ tự. Đọc H2 rồi ghi mục 4 của serp_bao_cao.md theo viet_blog/nghien_cuu.md Bước 1.")


if __name__ == "__main__":
    main()

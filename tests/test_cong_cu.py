"""Kiem tra tu dong cac loi cong cu da sua 21/12/2026. Chay: python tests/test_cong_cu.py (in OK hoac dung o loi dau tien),
hoac python -m unittest discover -s tests, hoac pytest.

Chay lai moi khi sua kiem_tra_bai.py, phieu_duyet.py hoac doi file CSV san pham.
"""
import contextlib
import csv
import io
import json
import os
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "dieu_phoi"))
sys.stdout.reconfigure(encoding="utf-8")

import kiem_tra_bai as k  # noqa: E402
import bang  # noqa: E402
import chay_ngam  # noqa: E402
import danh_muc  # noqa: E402
import doi_chieu_bang  # noqa: E402
import duong_dan  # noqa: E402
import lam_moi_csv  # noqa: E402
import loc_san_pham  # noqa: E402
import phieu_duyet as p  # noqa: E402
import tien_ich  # noqa: E402
import wp_draft  # noqa: E402


def test_moi_dong_csv_deu_nhan_model():
    """Moi dong CSV moi nhat phai nhan ra dung mot ma model, khong hai dong trung ma (loi 1.1: sot 73/113 dong)."""
    path = k.tim_csv(ROOT)
    rows = k.doc_csv(path)
    thieu = [r["name"] for r in rows if not k.tim_model(r["name"])]
    assert not thieu, "Khong nhan ra model: %s" % thieu
    ma = [c for r in rows for c in k.tim_model(r["name"])]
    trung = sorted({c for c in ma if ma.count(c) > 1})
    assert not trung, "Hai dong CSV trung ma model: %s" % trung


def test_cach_viet_model():
    assert k.tim_model("Highbay B11-200w") == ["B11-200"]
    assert k.tim_model("B11-200W và B1-200") == ["B11-200", "B1-200"]
    assert k.tim_model("BUFO1-200W") == ["BUFO1-200"]
    assert k.tim_model("Philips BY239P LED180 PSU GM G2") == ["BY239P LED180"]
    assert k.tim_model("Philips BY698P G5 LED200 121W, BY518P SE LED140, BY239P") == ["BY698P LED200", "BY518P LED140", "BY239P"]
    assert k.tim_model("MPE HBE2-100T, LHB-200T, HERA 1-100") == ["HBE2-100T", "LHB-200T", "HERA 1-100"]
    assert k.tim_model("HB03 PLUS 290/100W và HB04 300/100W") == ["HB03 PLUS 290/100W", "HB04 300/100W"]
    assert k.tim_model("BY698P-120 G3") == ["BY698P-120"]
    assert k.tim_model("BD HB02L 430/100W") == ["HB02L 430/100W"]
    assert k.tim_model("https://x.com/den-led-nha-xuong-100w/") == []  # slug viet thuong khong phai model


def test_mau_moi_doi_chieu_so():
    """31/12/2026: O CSV viet bang chu phai so duoc; "BY239P" viet tat so voi ca dong, ma day du chi so voi chinh no."""
    r = {"name": "", "brand": "Rạng Đông", "cert": "", "ip": "IP65", "price": "1143000", "w": "100", "pf": "từ 0,6",
         "lm": "9.500 lm (3000K), 10.000 lm (4000K, 6500K)", "life": "50.000 giờ (L70)", "ra": "Từ 70"}
    c = k.chuan_dong_csv(r)
    assert (c["lm"], c["life"], c["ra"], c["pf"]) == ("9500/10000", "50000", ">70", ">0.6"), c
    assert k.chuan_dong_csv(dict(r, lm="21.000 (6500K, 4000K), 19.000 (3000K)"))["lm"] == "21000/19000"
    m = {"HB04 300/100W": c, "BY239P LED130": dict(c, lm="13000"), "BY239P LED260": dict(c, lm="26000")}

    def canh_bao(dong):
        rep = k.Report()
        k.check_against_csv(rep, [(1, dong)], m, "csv")
        return " ".join(x for t in ("LỖI", "CẢNH BÁO") for _, x in rep.items[t])
    assert not canh_bao("HB04 300/100W cho 10.000 lm, Ra 80, tuổi thọ 50.000 giờ.")
    assert "quang thông" in canh_bao("HB04 300/100W cho 12.000 lm.")
    assert not canh_bao("Philips BY239P cho 26.000 lm.")
    assert "quang thông" in canh_bao("Philips BY239P LED130 cho 26.000 lm.")


def _models():
    return {
        "B1-100": {"name": "B1-100", "brand": "HLB", "cert": "ISO, CE, RoHS", "ip": "IP40",
                   "price": "2297700", "w": "100", "lm": "13000", "life": "50000-65000", "ra": ">70", "pf": ">0.95"},
        "B4-100": {"name": "B4-100", "brand": "HLB", "cert": "CE, RoHS", "ip": "IP40",
                   "price": "1509600", "w": ">100", "lm": "12000-13000", "life": "50000", "ra": ">80", "pf": ">0.95"},
    }


def _loi(body):
    rep = k.Report()
    k.check_against_csv(rep, list(enumerate(body, 1)), _models(), "csv")
    return rep.items["LỖI"], rep.items["CẢNH BÁO"]


def test_chung_nhan_theo_model():
    """Loi 1.3: ISO cua B1-100 khong duoc dung cho B4-100."""
    loi, _ = _loi(["Đèn B4-100 đạt ISO, CE."])
    assert any("ISO" in m and "B4-100" in m for _, m in loi), loi
    loi, _ = _loi(["Đèn B1-100 đạt ISO, CE."])
    assert not loi, loi
    loi, _ = _loi(["Các mẫu HLB có ISO, CE."])  # cau chung, khong co model: so voi ca CSV
    assert not loi, loi
    loi, _ = _loi(["B4-100 sản xuất theo ISO 9001."])  # tieu chuan he thong, khong phai chung nhan model
    assert not any("ISO" in m for _, m in loi), loi


def test_cot_chi_so_dang_khoang_khong_crash():
    """Loi 1.4: lm, w ghi khoang hoac ">X" khong lam to_int nem ValueError."""
    loi, _ = _loi(["B4-100 cho 12.500 lm, 100W."])
    assert not any("quang thông" in m for _, m in loi), loi
    loi, _ = _loi(["B4-100 cho 15.000 lm."])
    assert any("quang thông" in m for _, m in loi), loi


def test_so_sai_cua_den_hlb_la_loi_voi_csv_that():
    """31/12/2026: CSV doi ten hang thi den HLB van phai bao LỖI khi sai so, khong tut xuong canh bao nhu hang khac."""
    rep = k.Report()
    k.check_against_csv(rep, [(1, "B4-100 cho 99.000 lm.")], k.load_csv(k.tim_csv(k.ROOT)), "csv")
    assert any("quang thông" in m for _, m in rep.items["LỖI"]), rep.items


def test_ghi_phieu_khong_xoa_dau_dang_cham_cua_bai_khac():
    """Loi 1.2: 5 bai cham song song, mot bai cham xong khong duoc xoa dau 'dang cham' cua 4 bai con lai."""
    goc = p.DANG_CHAM
    with tempfile.TemporaryDirectory() as d:
        p.DANG_CHAM = os.path.join(d, "_dang_cham.json")
        try:
            for _ in range(5):
                p.them_dang_cham("phien-1")
            p.bot_dang_cham("phien-1")
            assert p.dang_cham("phien-1"), "con 4 luot cham ma dang_cham() tra False"
            for _ in range(4):
                p.bot_dang_cham("phien-1")
            assert not p.dang_cham("phien-1")
            # file dang cu: {phien: timestamp} van doc duoc
            with open(p.DANG_CHAM, "w", encoding="utf-8") as f:
                json.dump({"phien-cu": __import__("time").time()}, f)
            assert p.dang_cham("phien-cu")
            assert not p.dang_cham("phien-khac"), "luot cham cua phien khac khong duoc tinh"
        finally:
            p.DANG_CHAM = goc


def test_gio_da_kiem_co_hoac_khong_mui_gio():
    """Loi 1.4: so 'luc' co mui gio voi gio may khong duoc nem TypeError."""
    import datetime
    for luc in ["2026-12-21T10:00:00", "2026-12-21T10:00:00+07:00"]:
        p.qua_han_da_kiem(datetime.datetime.fromisoformat(luc))


def test_lm_w_cua_chip_khong_bao_nham():
    """Nhom 3 diem 7: dong so hieu suat chip (201 lm/W) voi ca bo den khong bi bao lech CSV."""
    _, canh_bao = _loi(["B1-100 dùng chip SMD, nên so với mức chip SMD 2835 trong bảng là 201 lm/W."])
    assert not any("hiệu suất" in m for _, m in canh_bao), canh_bao
    _, canh_bao = _loi(["Lấy LM301B làm mốc: 220 lm/W ở 65 mA. Bộ đèn 13.000 lm như B1-100 tính ra như sau."])
    assert not any("hiệu suất" in m for _, m in canh_bao), canh_bao
    _, canh_bao = _loi(["B1-100 dùng chip Nichia đạt 190 lm/W."])  # chi nhac chu chip: so nay van la cua bo den
    assert any("hiệu suất" in m for _, m in canh_bao), canh_bao
    _, canh_bao = _loi(["B1-100 đạt 160 lm/W."])  # dong khong noi ve chip van duoc kiem
    assert any("hiệu suất" in m for _, m in canh_bao), canh_bao


def test_cau_ket_h2():
    """S12: H2 ket bang danh sach hoac cau dan rong thi canh bao; chot y roi goi sang phan sau thi khong."""
    body = ["## Mục một", "Đoạn mở.", "- ý a", "- ý b",
            "## Mục hai", "Đoạn mở.", "Phần tiếp theo hướng dẫn cách chọn.",
            "## Mục ba", "Đoạn mở.", "Chip tốt chỉ là một nửa, nên phần tiếp theo nói về nguồn.",
            "## Kết bài", "- tóm tắt", "## Câu hỏi thường gặp", "### Hỏi?", "- đáp"]
    rep = k.Report()
    k.check_cau_ket_h2(rep, list(enumerate(body, 1)))
    msg = " ".join(m for _, m in rep.items["CẢNH BÁO"])
    assert "Mục một" in msg and "Mục hai" in msg, msg
    assert "Mục ba" not in msg and "Kết bài" not in msg and "Câu hỏi" not in msg, msg


def test_file_cham_khop_ma_nguon():
    """cham_chung.md, cham_danh_muc.md lam tu dung ban file 1, viet_*, Knowledge hien tai. Lech thi agent cham
    (Opus) phai doc ca file goc moi lan cham (08/12 -> 21/12/2026 lech 13 ngay khong ai thay).
    Sua: doi chieu thay doi cua file goc, chep quy tac cham moi vao file cham, roi chay
    python tools/kiem_tra_bai.py --cap-nhat-quy-tac (va --cap-nhat-quy-tac --danh-muc)."""
    import re
    for path, dm in ((k.QUY_TAC, False), (k.QUY_TAC_DM, True)):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        m = re.search(r"^Mã nguồn: (.*)$", text, re.M)
        assert m and m.group(1).strip() == "; ".join(k.ma_nguon(dm)), \
            "%s lech ma nguon: file goc da doi tu lan cap nhat truoc" % os.path.basename(path)


def test_canh_bao_chu_thich_anh():
    """File 1 muc 7.3 (23/12/2026): canh bao chu thich dai, ta goc chup, tu tuyet doi; cho dung "chat luong", "gia re"."""
    import tao_anh
    assert tao_anh.canh_bao_chu("Đèn LED Highbay chiếu sáng nhà kho có trần cao",
                                "Đèn LED Highbay chất lượng, giá rẻ, chiếu sáng không gian nhà kho trần cao") == []
    xau = " ".join(tao_anh.canh_bao_chu("Đèn B6-100 nhìn nghiêng", "Đèn tốt nhất, ô trái là chóa " + "x " * 20))
    for x in ("nhìn nghiêng", "ô trái", "tốt nhất", "nên tối đa 20"):
        assert x in xau, (x, xau)


def test_sua_json_song_song_khong_mat_du_lieu():
    """8 tien trinh cung ghi mot file trang thai: khong mat luot nao, khong con file khoa, file tam."""
    lenh = ("import sys; sys.path.insert(0, sys.argv[1]); import tien_ich\n"
            "for i in range(15):\n"
            "    with tien_ich.sua_json(sys.argv[2]) as s: s.setdefault('ds', []).append(1)")
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "x.json")
        ps = [subprocess.Popen([sys.executable, "-c", lenh, os.path.join(ROOT, "tools"), path]) for _ in range(8)]
        assert [q.wait() for q in ps] == [0] * 8
        assert len(tien_ich.doc_json(path)["ds"]) == 120
        assert os.listdir(d) == ["x.json"], os.listdir(d)


def test_khoa_cua_tien_trinh_chet_duoc_bo():
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "x.json")
        open(path + ".lock", "w").close()
        os.utime(path + ".lock", (0, 0))
        with tien_ich.sua_json(path) as s:
            s["a"] = 1
        assert tien_ich.doc_json(path) == {"a": 1}


def test_general_purpose_viec_khac_khong_tru_luot_cham():
    with tempfile.TemporaryDirectory() as d:
        def ban_ghi(ten, loi):
            path = os.path.join(d, ten)
            with open(path, "w", encoding="utf-8") as f:
                f.write(json.dumps({"type": "user", "message": {"role": "user", "content": loi}}, ensure_ascii=False) + "\n")
            return path
        assert p.la_viec_khac(ban_ghi("a.jsonl", "Tìm giá đèn trên website hãng"))
        assert not p.la_viec_khac(ban_ghi("b.jsonl", "Đọc .claude/agents/danh-gia-noi-dung-blog.md rồi chấm bài"))
        assert not p.la_viec_khac(None) and not p.la_viec_khac(os.path.join(d, "khong-co"))


def test_hook_chan_ghi_phieu_bang_code():
    def bi_chan(lenh):
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                p.chan_ghi_phieu_bang_lenh(lenh.replace('"', "").replace("'", ""))
        except SystemExit:
            return True
        return False
    for lenh in ("""python -c "open('.danh_gia/Bai_x.json','w').write('{}')" """,
                 """python -c "open('.danh_gia/nhat_ky.jsonl', mode='a')" """,
                 """python -c "json.dump(d, open(r'.danh_gia/Bai_x.json', 'w', encoding='utf-8'))" """,
                 """python -c "Path('.danh_gia/Bai_x.json').write_text('{}')" """,
                 """python -c "import os; os.remove('.danh_gia/Bai_x.json')" """,
                 """node -e "fs.writeFileSync('.danh_gia/Bai_x.json','{}')" """,
                 "cp a.json .danh_gia/Bai_x.json"):
        assert bi_chan(lenh), lenh
    for lenh in ("""python -c "print(open('.danh_gia/nhat_ky.jsonl', encoding='utf-8').read())" """,
                 """python -c "d=open('.danh_gia/nhat_ky.jsonl','r').read(); open('ra.txt','w').write(d)" """,
                 """python -c "open('.danh_gia/bao_cao/x.md','w')" """,
                 "cat .danh_gia/Bai_x.json"):
        assert not bi_chan(lenh), lenh


def test_pid_dung_tien_trinh_python():
    assert chay_ngam.pid_con_song(os.getpid())
    assert not chay_ngam.pid_con_song(None)
    if os.name == "nt":
        assert not chay_ngam.pid_con_song(4), "PID 4 la System, khong phai luot chay ngam"


def test_wp_call_thu_lai():
    """429 khong kem header van thu lai duoc; GET het gio thi thu lai; POST het gio thi khong (tranh trung ban nhap)."""
    goc_mo, goc_ngu = wp_draft.urllib.request.urlopen, wp_draft.time.sleep
    kich_ban = []

    def gia(req, body=None, timeout=None):
        x = kich_ban.pop(0)
        if isinstance(x, Exception):
            raise x
        return contextlib.closing(io.BytesIO(x))
    wp_draft.urllib.request.urlopen, wp_draft.time.sleep = gia, lambda s: None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            kich_ban[:] = [urllib.error.HTTPError("u", 429, "x", None, io.BytesIO(b"")), b'{"ok": 1}']
            assert wp_draft.call("POST", "/a", {}) == {"ok": 1}
            kich_ban[:] = [TimeoutError("het gio"), b'{"ok": 1}']
            assert wp_draft.call("GET", "/a") == {"ok": 1}
            kich_ban[:] = [TimeoutError("het gio"), b'{"ok": 1}']
            try:
                wp_draft.call("POST", "/a", {})
                raise AssertionError("POST het gio khong duoc thu lai")
            except RuntimeError:
                assert len(kich_ban) == 1
    finally:
        wp_draft.urllib.request.urlopen, wp_draft.time.sleep = goc_mo, goc_ngu


def test_link_da_mo_khong_mo_lai():
    """Link mo duoc thi lan sau dung ket qua da nho; link 404 luon mo lai va van la LOI."""
    import urllib.request
    goc_mo, goc_nho, dem = urllib.request.urlopen, k.LINK_DA_MO, []

    class TraLoi(io.BytesIO):
        def geturl(self):
            return "https://a.vn/tot"

    def gia(req, timeout=None):
        dem.append(req.full_url)
        if req.full_url.endswith("hong"):
            raise urllib.error.HTTPError(req.full_url, 404, "x", None, io.BytesIO(b""))
        return TraLoi()
    with tempfile.TemporaryDirectory() as d:
        k.LINK_DA_MO, urllib.request.urlopen = os.path.join(d, "l.json"), gia
        try:
            for _ in range(2):
                rep = k.Report()
                k.check_urls_live(rep, ["https://a.vn/tot", "https://a.vn/hong"])
                assert len(rep.items["LỖI"]) == 1 and not rep.items["CẢNH BÁO"], rep.items
            assert sorted(dem) == ["https://a.vn/hong"] * 2 + ["https://a.vn/tot"], dem
        finally:
            k.LINK_DA_MO, urllib.request.urlopen = goc_nho, goc_mo


def _kiem(cau):
    rep = k.Report()
    k.check_text(rep, [(1, cau)])
    k.check_against_csv(rep, [(1, cau)], k.load_csv(k.tim_csv(ROOT)), "csv")
    return rep.items


def test_graphene_theo_day_chuyen():
    """Nguoi dung chot 22/12/2026: ghi theo day chuyen san xuat, khong ghi theo cong bo cua HALEDCO."""
    cau = "Model B1-100 dùng tản nhiệt Graphene, TCPlus 5s %s."
    assert not _kiem(cau % "theo dây chuyền sản xuất của HALEDCO")["LỖI"]
    for sai in ("", "theo công bố của HALEDCO", "theo công bố trên trang sản phẩm",
                "theo dây chuyền sản xuất của HALEDCO, theo công bố của HALEDCO"):
        assert any("Graphene" in m for _, m in _kiem(cau % sai)["LỖI"]), sai


def test_graphene_khong_neu_so():
    cau = "B1-100 dùng tản nhiệt Graphene, TCPlus 5s theo dây chuyền sản xuất của HALEDCO, %s."
    for so in ("tuổi thọ tăng 30%", "giảm 5-6 °C", "giảm 5 độ C"):
        assert any("số liệu" in m for _, m in _kiem(cau % so)["LỖI"]), so
    assert not _kiem(cau % "quang thông 13.000 lm")["LỖI"]


def test_ma_tieu_chuan_khong_la_model():
    assert k.tim_model("ISO-9001, LM-80, TM-21, IP-65, IEC-60598, B1-100") == ["B1-100"]
    assert any("ISO 9001" in m for _, m in _kiem("Nhà máy đạt ISO-9001.")["CẢNH BÁO"])
    assert any("LM-80" in m for _, m in _kiem("Chip thử nghiệm LM-80.")["LỖI"])
    assert any("cấp bảo vệ" in m for _, m in _kiem("B1-100 đạt IP-65.")["LỖI"])


def test_trao_so_giua_hai_model():
    trao = lambda cau: [m for _, m in _kiem(cau)["CẢNH BÁO"] if "tráo số" in m]
    assert len(trao("B1-100 đạt 19.500 lm và B1-150 đạt 13.000 lm.")) == 2
    assert len(trao("B1-100 và B1-150 lần lượt đạt 19.500 lm và 13.000 lm.")) == 2
    assert len(trao("B2-100 giá 2.947.050 đồng, B2-150 giá 1.964.700 đồng.")) == 2
    assert not trao("B1-100 đạt 13.000 lm và B1-150 đạt 19.500 lm.")
    assert not trao("B1-100 và B1-150 lần lượt đạt 13.000 lm và 19.500 lm.")
    assert not trao("B1-150 sáng hơn B1-100 (13.000 lm).")


def test_inline_url_va_placeholder():
    i = wp_draft.inline
    assert i("[a](https://e.com/a**b) và **đậm**") == '<a href="https://e.com/a**b" target="_blank" rel="noopener">a</a> và <strong>đậm</strong>'
    assert i("**[CẦN BỔ SUNG: giá]**") == "<strong>[CẦN BỔ SUNG: giá]</strong>"
    assert i("**Giá [CẦN BỔ SUNG: giá] đồng** [LINK: x]") == \
        "<strong>Giá [CẦN BỔ SUNG: giá] đồng</strong> <strong>[LINK: x]</strong>"
    assert i("**[x](https://a.vn/?a=1&b=2)**") == '<strong><a href="https://a.vn/?a=1&amp;b=2" target="_blank" rel="noopener">x</a></strong>'
    assert i("[x](https://denlednhaxuongcaocap.com/a/)") == '<a href="https://denlednhaxuongcaocap.com/a/">x</a>'
    assert "_blank" in i("[x](https://denlednhaxuongcaocap.com.vn/a/)")


def test_video_va_khoi_trich_dan():
    """Knowledge 9.8 (nguoi dung chot 24/12/2026)."""
    v = "[VIDEO: Cách treo đèn | link: https://www.youtube.com/watch?v=abcdefghijk | kênh: HLB]"
    ra = wp_draft.md_to_html(["Đoạn.", "> **Lưu ý:** ngắt điện", "> trước khi lắp.", "Sau.", "", v])
    assert ra.split("\n") == ["<p>Đoạn.</p>", "<blockquote><p><strong>Lưu ý:</strong> ngắt điện trước khi lắp.</p></blockquote>",
                              "<p>Sau.</p>", "[embed]https://www.youtube.com/watch?v=abcdefghijk[/embed]",
                              '<p style="text-align: center;"><em>Cách treo đèn (Video: kênh HLB)</em></p>']

    def loi(dong, muc="LỖI"):
        rep = k.Report()
        b = k.tach_video_trich_dan(rep, list(enumerate(dong, 1)))
        return b, [e for m in rep.items.values() for _, e in m]
    b, e = loi([v, "> Lưu ý.", "Chữ."])
    assert not e and [l for _, l in b] == ["", "Lưu ý.", "Chữ."]
    assert loi([v, v])[1] and loi(["[VIDEO: a | link: https://vimeo.com/1 | kênh: b]"])[1]
    assert loi(["> a", "", "> b", "", "> c"])[1] and loi(["> " + "từ " * 61])[1]


def test_do_dai_seo_title():
    """SEO title 50-60 ky tu, title cu toi 65; H1 van 55-65 (nguoi dung chot 24/12/2026)."""
    def loi(ten, chu):
        rep = k.Report()
        k.check_do_dai(rep, 1, ten, chu)
        return rep.items["LỖI"]
    with open(k.tieu_de.TITLE_CU, encoding="utf-8") as f:
        cu = [l.strip() for l in f if not l.startswith("#")]
    assert cu and not any(loi("SEO title", c) for c in cu)
    assert not loi("SEO title", "a" * 50) and not loi("SEO title", "a" * 60)
    assert loi("SEO title", "a" * 49) and loi("SEO title", "a" * 61)
    assert not loi("H1", "a" * 65) and loi("H1", "a" * 54)


def test_cam_ket_khong_lam_duoc():
    def loi(c):
        rep = k.Report()
        k.check_text(rep, [(1, c)])
        return [e for _, e in rep.items["LỖI"] if "Cam kết" in e]
    assert loi("Đèn được bảo hành trọn đời.") and loi("Đèn không bao giờ hỏng.")
    assert not loi("Đèn được bảo hành 2 năm, quá nhiệt lâu ngày làm chip hỏng vĩnh viễn.")


def test_tai_anh_loi_giua_chung_khong_tai_trung():
    """429 thi thu lai; buoc ghi mo ta loi thi media_id van da luu, lan sau chi ghi mo ta."""
    goc_mo, goc_ngu = wp_draft.urllib.request.urlopen, wp_draft.time.sleep
    loi429 = lambda: urllib.error.HTTPError("u", 429, "x", None, io.BytesIO(b""))
    kich_ban, goi, luu = [], [], []

    def gia(req, body=None, timeout=None):
        goi.append(req.full_url.rsplit("/wp/v2/", 1)[1])
        x = kich_ban.pop(0)
        if isinstance(x, Exception):
            raise x
        return contextlib.closing(io.BytesIO(x))
    wp_draft.urllib.request.urlopen, wp_draft.time.sleep = gia, lambda s: None
    try:
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            f = os.path.join(d, "a.jpg")
            with open(f, "wb") as g:
                g.write(b"anh")
            a = {"file": f, "alt": "đèn", "ten": "a.jpg", "mo_ta": "đèn", "nguon": "ve", "chu_thich_da_ghi": "cu"}
            kich_ban[:] = [loi429(), b'{"id": 7, "source_url": "https://x/a.jpg"}', TimeoutError("het gio")]
            try:
                wp_draft.tai_anh_bai(a, "x", lambda: luu.append(dict(a)))
                raise AssertionError("phai bao loi khi ghi mo ta hong")
            except RuntimeError:
                pass
            assert luu[-1]["media_id"] == 7 and luu[-1]["chua_ghi_mo_ta"] and "chu_thich_da_ghi" not in luu[-1]
            goi.clear()
            kich_ban[:] = [b"{}"]
            wp_draft.tai_anh_bai(a, "x", lambda: luu.append(dict(a)))
            assert goi == ["media/7"] and "chua_ghi_mo_ta" not in luu[-1], goi
            goi.clear()
            wp_draft.tai_anh_bai(a, "x", lambda: None)
            assert not goi
    finally:
        wp_draft.urllib.request.urlopen, wp_draft.time.sleep = goc_mo, goc_ngu


def test_phieu_lech_tong_diem_khong_ghi():
    import argparse
    goc = p.da_kiem_co_hoc, p.PHIEU_DIR, p.BAN_CHAM, p.NHAT_KY
    with tempfile.TemporaryDirectory() as d:
        bai = os.path.join(d, "Bai_thu.md")
        open(bai, "w").close()
        p.da_kiem_co_hoc = lambda a: None
        p.PHIEU_DIR, p.BAN_CHAM, p.NHAT_KY = d, os.path.join(d, "ban"), os.path.join(d, "nk.jsonl")
        try:
            assert os.path.dirname(p.phieu_path(bai)) == d, "test khong duoc ghi vao .danh_gia that"
            tc = {m: v[1] for m, v in p.tieu_chi_cua(bai).items()}
            a = argparse.Namespace(article=bai, tieu_chi=",".join("%s=%d" % x for x in tc.items()), van_de=None,
                                   diem=sum(tc.values()) - 1, diem_cho=0, loi_bat_buoc=0, vong=1, che_do="du")
            try:
                p.ghi(a)
                raise AssertionError("lech tong diem ma van ghi")
            except SystemExit:
                assert not os.path.exists(p.phieu_path(bai)) and not os.path.exists(p.NHAT_KY)
            a.diem += 1
            with contextlib.redirect_stdout(io.StringIO()):
                p.ghi(a)
            phieu = tien_ich.doc_json(p.phieu_path(bai))
            assert phieu["ket_luan"] == "DAT"
            ten = phieu["bao_cao"].rsplit("/", 1)[-1]
            assert phieu["bao_cao"].startswith(".danh_gia/bao_cao/Bai_thu_") and ten.endswith("_vong1.md"), ten
            assert os.path.isdir(os.path.join(d, "bao_cao"))
        finally:
            p.da_kiem_co_hoc, p.PHIEU_DIR, p.BAN_CHAM, p.NHAT_KY = goc


def test_chay_ngam_chi_xoa_khoa_cua_minh():
    goc = chay_ngam.KHOA
    with tempfile.TemporaryDirectory() as d:
        chay_ngam.KHOA = chay_ngam.Path(d) / "khoa.json"
        try:
            chay_ngam.KHOA.write_text('{"pid": 2}', encoding="utf-8")
            chay_ngam.bo_khoa({"pid": 1})
            assert chay_ngam.KHOA.exists()
            chay_ngam.bo_khoa({"pid": 2})
            assert not chay_ngam.KHOA.exists()
            chay_ngam.KHOA.write_text("", encoding="utf-8")  # khoa hong: moi tao thi giu, cu thi bo
            assert chay_ngam.khoa_hieu_luc() is None and chay_ngam.KHOA.exists()
            os.utime(chay_ngam.KHOA, (0, 0))
            assert chay_ngam.khoa_hieu_luc() is None and not chay_ngam.KHOA.exists()
        finally:
            chay_ngam.KHOA = goc


def test_bang_file_do_va_rut_lenh():
    goc = bang.HOP_THU, bang.KET_QUA, bang.ROOT, bang.can_song, bang.CHO_SAU_RUT
    with tempfile.TemporaryDirectory() as d:
        g = bang.Path(d)
        bang.ROOT, bang.HOP_THU, bang.KET_QUA = g, g / "ht", g / "ht" / "kq"
        bang.can_song, bang.CHO_SAU_RUT = lambda: None, 0
        try:
            f = g / "a.json"
            f.write_text('{"ok": tr', encoding="utf-8")
            assert bang.doc_ket_qua(f) is None and f.exists()
            f.write_text('{"ok": true}', encoding="utf-8")
            assert bang.doc_ket_qua(f) == {"ok": True} and not f.exists()
            for moc, con in ((None, 0), ("2026-12-22", 1)):
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        bang.ghi("set", "tu_khoa/x", {}, moc, 0)
                    raise AssertionError("het gio phai bao loi")
                except SystemExit:
                    assert len(list(bang.HOP_THU.glob("*.json"))) == con, moc
        finally:
            bang.HOP_THU, bang.KET_QUA, bang.ROOT, bang.can_song, bang.CHO_SAU_RUT = goc


def test_bay_gio_la_gio_viet_nam():
    assert tien_ich.bay_gio().isoformat(timespec="minutes").endswith("+07:00")


def test_csv_rong_giu_file_cu():
    goc = lam_moi_csv.lay_san_pham, lam_moi_csv.ROOT, sys.argv
    with tempfile.TemporaryDirectory() as d:
        cu = os.path.join(d, "du_lieu_san_pham_HLB_01-01-2026.csv")
        open(cu, "w").close()
        lam_moi_csv.lay_san_pham, lam_moi_csv.ROOT, sys.argv = lambda: [], d, ["x"]
        try:
            lam_moi_csv.main()
            raise AssertionError("website tra rong phai dung")
        except SystemExit as e:
            assert "giữ nguyên" in str(e) and os.listdir(d) == [os.path.basename(cu)]
        finally:
            lam_moi_csv.lay_san_pham, lam_moi_csv.ROOT, sys.argv = goc


def _chay(ham, argv):
    """Goi ham main cua script voi argv, tra (ma thoat hoac loi nhan sys.exit, chu in ra)."""
    goc, out, ma = sys.argv, io.StringIO(), 0
    out.reconfigure = lambda **_: None
    sys.argv = argv
    try:
        with contextlib.redirect_stdout(out):
            ham()
    except SystemExit as e:
        ma = e.code
    finally:
        sys.argv = goc
    return ma, out.getvalue()


def _ghi(path, chu):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(chu)


def _cam_mang(*_a, **_k):
    raise AssertionError("khong duoc goi website")


def test_cta_qua_dai():
    gui = "Gửi diện tích và chiều cao lắp cho HLB."
    assert k.cta_qua_dai([(5, gui + " Chúng tôi tính số đèn. Liên hệ hotline 0967569588 để được tư vấn.")]) == [(5, 3)]
    # Cau khuyen dung truoc loi keu goi trong cung doan khong tinh
    assert not k.cta_qua_dai([(5, "Tên chip chưa đủ để chọn đèn. " + gui + " HLB báo giá qua Zalo 0967569588.")])
    assert not k.cta_qua_dai([(5, "Đoạn một. Đoạn hai. Đoạn ba. Không có số điện thoại.")])


def test_python_chi_ve_so_do_bieu_do():
    """Nguoi dung chot 25/12/2026: Python chi ve bieu do, so do, nhan thong so, cach doc IP, Ex; bang, san pham khong duoc."""
    import tao_anh
    ok = lambda mo_ta, alt="": tao_anh.la_cho_so_do({"mo_ta": mo_ta, "alt": alt})
    assert ok("Sơ đồ bố trí 3 đèn") and ok("Biểu đồ điện năng") and ok("Sơ đồ các bước đấu nối")
    # Siet 25/12/2026: "cac buoc", "quy trinh" dung mot minh la canh lam that, can anh that
    assert not ok("Các bước đấu nối") and not ok("Quy trình lắp đèn")
    assert not ok("Bảng so sánh sáu đèn") and not ok("Bảng chọn chip", "Sơ đồ chọn chip")
    assert ok("Nhãn thông số đèn 150W") and ok("Bảng cách đọc cấp bảo vệ IP54") and ok("Cách đọc ký hiệu Ex")
    assert not ok("Bảng so sánh sáu đèn theo cấp bảo vệ, ký hiệu Ex") and not ok("So sánh ba mẫu đèn") and not ok("Đèn tròn treo trần")


def test_anh_trung_giua_cac_bai():
    """Anh da dung o bai khac bi bat (media, canh video, hinh); so do khac so lieu, anh khac thi khong (30/12/2026)."""
    import random
    import tao_anh
    from PIL import Image
    with tempfile.TemporaryDirectory(dir=ROOT) as d:
        def anh(ten, hat, chat=90):
            rd = random.Random(hat)
            im = Image.new("L", (17, 16))
            im.putdata([rd.randrange(256) for _ in range(17 * 16)])
            f = os.path.join(d, ten)
            im.resize((820, 615)).convert("RGB").save(f, quality=chat)
            return os.path.relpath(f, ROOT)
        a, a2, b = anh("a.jpg", 1), anh("a2.jpg", 1, 60), anh("b.jpg", 2)
        def trung(x, y):
            return len(tao_anh.tim_trung(x, [("Bai_khac", dict(y, ten="y.jpg"))])[0])
        assert trung({"nguon": "nguoi-dung", "file": a}, {"nguon": "nguoi-dung", "file": a2}) == 1
        assert trung({"nguon": "nguoi-dung", "file": a}, {"nguon": "nguoi-dung", "file": b}) == 0
    assert trung({"nguon": "website", "media_id": 5}, {"nguon": "nguoi-dung", "ghi_chu": "Ảnh bài cũ, media 5, đã gỡ dấu"}) == 1
    assert trung({"nguon": "website", "media_id": 5}, {"nguon": "python", "kieu": "ghep-anh-that", "ghi_chu": "media 5"}) == 0
    v = "https://www.youtube.com/watch?v=abc&t=%ds"
    assert trung({"nguon": "video", "url_nguon": v % 20}, {"nguon": "video", "url_nguon": v % 22}) == 1
    assert trung({"nguon": "video", "url_nguon": v % 20}, {"nguon": "video", "url_nguon": v % 60}) == 0


def test_san_pham_danh_so_heading():
    import dang_san_pham
    assert dang_san_pham.danh_so("<h2>A</h2><h2>B</h2><h3>C</h3><h3>D</h3>") == \
        "<h2>1. A</h2><h2>2. B</h2><h3>2.1 C</h3><h3>2.2 D</h3>"


def test_san_pham_doc_du_tu_ba_file():
    import dang_san_pham as d
    for s in os.listdir(d.SP):
        luu, _, _, _, _, anh = d.doc(s)  # thieu muc trong dang.json thi doc() dung han
        assert not luu["id"] or all(os.path.basename(p) in luu["anh"] for p, _ in anh), s


def test_san_pham_cong_khai_giu_chinh_sach():
    import dang_san_pham as d
    moi = "<h2>1. A</h2>\n<h2>2. B</h2>\n<h3>2.1 100W có 10 đèn</h3>\n<h2>3. Chính sách đảm bảo của công ty</h2>\n<p>bản repo</p>"
    web = "<h2>1. Cũ</h2><h2>4. Chính sách đảm bảo của công ty</h2><h3>4.1 Bảo hành</h3><p>02 năm</p>"
    assert d.giu_chinh_sach(moi, web) == ("<h2>1. A</h2>\n<h2>2. B</h2>\n<h3>2.1 100W có 10 đèn</h3>\n"
                                          "<h2>3. Chính sách đảm bảo của công ty</h2><h3>3.1 Bảo hành</h3><p>02 năm</p>")


def test_san_pham_vi_du_khong_lam_heading():
    import re
    from kiem_san_pham import HEADING_VI_DU
    for h in ("Ví dụ cho xưởng 360 m²", "Xếp 18 đèn cho xưởng 36 x 24 m", "28 đèn 250W hay 48 đèn 150W?", "Tính cho kho 1.000 m²"):
        assert re.search(HEADING_VI_DU, h, re.I), h
    for h in ("Tư vấn chọn số lượng và bố trí đèn", "Cách ước tính số lượng đèn", "Ứng dụng của đèn HB08 150W"):
        assert not re.search(HEADING_VI_DU, h, re.I), h


def test_ma_san_pham_phai_co_trong_doan_van():
    import tao_anh
    c = {"mo_ta": "Đèn BUFO4-50 treo trần", "alt": "", "doan_truoc": "", "doan_sau": ""}
    assert tao_anh.kiem_ma_san_pham("BUFO4-50", c) == "BUFO4-50"
    for sai in ("BUFO4-100", "BUFO4-5", "den nha xuong", "50"):
        try:
            tao_anh.kiem_ma_san_pham(sai, c)
        except SystemExit:
            continue
        raise AssertionError(sai)


def test_canh_khac_ten_den():
    import tao_anh
    assert tao_anh.la_canh("Xưởng cơ khí có nhiều cầu trục, đèn treo thả giữa các dầm")
    assert tao_anh.la_canh("Đèn LED nhà xưởng đang lắp đặt trên trần")
    assert not tao_anh.la_canh("Đèn LED nhà xưởng B7-200 chóa nhôm")


def test_khung_video_tu_chuyen_link():
    """Link dau loi thi chuyen link sau, dung o link dau tien ra khung (30/12/2026)."""
    import types
    import anh_video
    class GiaPopen:
        goi = []
        def __init__(self, cmd, **_k):
            self.url = cmd[-1]
            self.goi.append(self.url)
            self.returncode = 0 if "tot" in self.url else 1
        def communicate(self, timeout=None):
            return ("xong " + self.url, None)
    that, anh_video.subprocess.Popen = anh_video.subprocess.Popen, GiaPopen
    ra = io.StringIO()
    try:
        with contextlib.redirect_stdout(ra):
            anh_video.khung(types.SimpleNamespace(nguon=["https://x/loi", "https://x/tot", "https://x/tot2"], bai="b", tu=None,
                                                  den=None, so=12, giu_video=False))
    finally:
        anh_video.subprocess.Popen = that
    assert GiaPopen.goi == ["https://x/loi", "https://x/tot"], GiaPopen.goi
    assert "Bỏ qua https://x/loi" in ra.getvalue()


def test_danh_muc_chinh_nam_trong_danh_sach():
    """Danh muc chinh Rank Math phai la mot danh muc da gan cho san pham (29/12/2026)."""
    import dang_san_pham
    goc = wp_draft.call
    wp_draft.call = lambda *_a, **_k: [{"id": 1, "name": "Cha", "parent": 0}, {"id": 2, "name": "Con", "parent": 1}]
    try:
        assert dang_san_pham.danh_muc("Cha > Con", "x") == ([2], 2)
        assert dang_san_pham.danh_muc("Cha, Cha > Con", "x") == ([1, 2], 1)
        assert dang_san_pham.danh_muc("Cha > Con, Cha", "x") == ([2, 1], 1)
    finally:
        wp_draft.call = goc


def test_truoc_cham_thoat_ma_1():
    """--truoc-cham chan khi khoi trich dan qua 60 tu; cau dai, doan qua 4 cau chi nhac, khong chan (25/12/2026)."""
    goc = k.ghi_da_kiem, k.Report.error, k.MANG
    k.ghi_da_kiem = k.Report.error = lambda *_: None  # chi xet nhom sua truoc khi cham
    with tempfile.TemporaryDirectory() as d:
        bai = os.path.join(d, "Bai_thu.md")
        _ghi(bai, "# A. SEO\n\n# B. Bài\n\n## Mục\n\n" + "chữ " * 40 + "hết.\n\n# C. Ghi chú\n")
        try:
            ma, chu = _chay(k.main, ["x", bai, "--khong-mang", "--truoc-cham"])
            _ghi(bai, "# A. SEO\n\n# B. Bài\n\n## Mục\n\n" + "> " + "chữ " * 70 + "hết.\n\n" + "Một câu ngắn. " * 5 + "\n\n# C. Ghi chú\n")
            ma_doan, chu_doan = _chay(k.main, ["x", bai, "--khong-mang", "--truoc-cham"])
            ma_thuong, _ = _chay(k.main, ["x", bai, "--khong-mang", "--gon"])
        finally:
            k.ghi_da_kiem, k.Report.error, k.MANG = goc
    assert ma == 0 and "Câu 41 từ" in chu and "[SỬA TRƯỚC KHI CHẤM]" not in chu, (ma, chu)
    assert ma_doan == 1 and "[SỬA TRƯỚC KHI CHẤM] Khối trích dẫn 71 từ" in chu_doan and "Đoạn văn 5 câu" in chu_doan and ma_thuong == 0, (ma_doan, ma_thuong, chu_doan)


def test_chua_co_phieu_khong_dang_nhap():
    """Bai chua cham thi wp_draft dung truoc khi goi WordPress (website gia lap)."""
    goc = wp_draft.call, wp_draft.gui, wp_draft.credentials
    wp_draft.call = wp_draft.gui = _cam_mang
    wp_draft.credentials = lambda: "x"
    with tempfile.TemporaryDirectory() as d:
        bai = os.path.join(d, "Bai_chua-cham-bao-gio.md")
        _ghi(bai, "# A. SEO\n\n# B. Bài\n\n# Tiêu đề\n\nNội dung.\n\n# C. Ghi chú\n")
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                ma, _ = _chay(wp_draft.main, ["x", bai, "--new", "--post"])
        finally:
            wp_draft.call, wp_draft.gui, wp_draft.credentials = goc
    # Phai dung vi thieu phieu, khong phai vi sai tham so (argparse thoat ma 2)
    assert "Lam theo vong duyet" in str(ma), ma


def test_kiem_ban_nhap_truoc_khi_tai_anh():
    """Da co ban nhap cung slug (du tieu de da doi) hoac --draft-id khong phai ban nhap thi dung, chua tai anh nao (29/12/2026)."""
    import phieu_duyet
    ten = ("call", "gui", "credentials", "load_images", "split_images", "luu_y", "len_media")
    goc, goc_kiem = [getattr(wp_draft, t) for t in ten], phieu_duyet.kiem
    phieu_duyet.kiem = lambda _: []

    def call(method, path, *_a, **_k):
        assert method == "GET", "khong duoc ghi len website"
        if "status=draft" in path and "slug=den-thu" in path:
            return [{"id": 77, "title": {"raw": "[MỚI] Tiêu đề cũ"}}]
        return {"id": 5, "status": "publish"} if "/posts/5?" in path else []
    wp_draft.call, wp_draft.gui, wp_draft.credentials, wp_draft.len_media = call, _cam_mang, lambda: "x", _cam_mang
    wp_draft.load_images = lambda _: {"a.jpg": {"nguon": "python"}}
    wp_draft.split_images, wp_draft.luu_y = lambda im, _b: (im, []), lambda *_: []
    with tempfile.TemporaryDirectory() as d:
        bai = os.path.join(d, "Bai_den-thu.md")
        _ghi(bai, "# A. SEO\n\n| Trường | Nội dung |\n|---|---|\n| Slug | den-thu |\n\n# B. Bài\n\n# Tiêu đề mới\n\nNội dung.\n\n# C. Ghi chú\n")
        try:
            ma, _ = _chay(wp_draft.main, ["x", bai, "--new", "--post"])
            ma_id, _ = _chay(wp_draft.main, ["x", bai, "--new", "--post", "--draft-id", "5"])
        finally:
            for t, v in zip(ten, goc):
                setattr(wp_draft, t, v)
            phieu_duyet.kiem = goc_kiem
    assert "ID 77" in str(ma) and "--draft-id 77" in str(ma), ma
    assert "khong phai ban nhap" in str(ma_id), ma_id


def test_khong_ghi_len_danh_muc():
    goc = danh_muc.get, wp_draft.call, wp_draft.gui
    danh_muc.get = wp_draft.call = wp_draft.gui = _cam_mang
    try:
        ma, _ = _chay(danh_muc.main, ["x", "ap-dung", "DM_den-led-nha-xuong-150w.md", "--post"])
    finally:
        danh_muc.get, wp_draft.call, wp_draft.gui = goc
    assert "Không ghi lên danh mục" in str(ma), ma


def test_trang_nhap_danh_muc_khong_nhan():
    """Trang nhap danh muc chi co noi dung bai, khong nhan duyet, khong ghi chu SEO."""
    h = danh_muc.ghep_trang({"slug": "den-x"}, "<p>Tren</p>", "<h2>Duoi</h2>")
    assert h == '<p>Tren</p>\n[products category="den-x" limit="8" columns="4" paginate="false"]\n<h2>Duoi</h2>', h


def test_outline_len_bang():
    """Outline du 6 muc duoc chep nguyen van vao JSON; thieu muc thi thoat ma 1, khong ghi file."""
    script = os.path.join(ROOT, "dieu_phoi", "outline_len_bang.py")
    muc = ["**1. Loại bài:** hướng dẫn chọn đèn cho nhà xưởng\n- Khác bài HLB cùng loạt: chưa có bài gần chủ đề", "**2. Từ khóa phụ:** đèn led, đèn xưởng, highbay",
           "**3. Outline**\n- H1: %s\n- SEO title 1: %s\n- SEO title 2: %s\n- SEO title 3: %s" % ("H" * 60, "S" * 60, "T" * 60, "U" * 60),
           "**4. Câu hỏi:** không có câu hỏi nào cho người dùng", "**5. CTA:** gửi diện tích, nhận báo giá",
           "**6. Ảnh:** bài mới, không có ảnh cũ"]
    goc = duong_dan.ROOT
    with tempfile.TemporaryDirectory() as d:
        tm, ra = os.path.join(d, "nghien_cuu", "Bai_thu"), os.path.join(d, "ra.json")
        _ghi(os.path.join(tm, "serp_bao_cao.md"), "\n".join("## %d. Mục\nNội dung." % i for i in range(1, 6)))
        serp_du = "\n".join("## %d. Mục\n%s" % (i, "- Trang gần nhất: [Bài A](https://x.vn/a/): cùng hỏi giá.\n- **Đề xuất:** đổi góc, vì bài A chỉ có giá."
                                                if i == 4 else "Nội dung.") for i in range(1, 6))
        _ghi(os.path.join(tm, "ghi_chu_viet.md"), "## Link\n- /tu-van/a/\n- /tu-van/b/\n- /den-led/\n")
        duong_dan.ROOT = d
        try:
            # Chua do bai gan nghia, roi do ma muc 4 SERP khong nhac: deu la LOI (29/12/2026)
            _ghi(os.path.join(tm, "outline_de_xuat.md"), "\n\n".join(muc))
            ma, chu = _chay(lambda: runpy.run_path(script), [script, "Bai_thu.md", "--ra", ra])
            assert ma == 1 and "Chưa dò bài gần nghĩa" in chu, chu
            _ghi(os.path.join(tm, "gan_nghia.json"), json.dumps({"gan": [{"ten": "Bài A", "link": "https://x.vn/a/"}]}))
            ma, chu = _chay(lambda: runpy.run_path(script), [script, "Bai_thu.md", "--ra", ra])
            assert ma == 1 and "chưa nhắc trang gần nghĩa nhất" in chu and "thiếu dòng 'Đề xuất" in chu, chu
            _ghi(os.path.join(tm, "serp_bao_cao.md"), serp_du)
            for so_muc, ma_can in ((5, 1), (6, 0)):
                _ghi(os.path.join(tm, "outline_de_xuat.md"), "\n\n".join(muc[:so_muc]))
                ma, chu = _chay(lambda: runpy.run_path(script), [script, "Bai_thu.md", "--ra", ra])
                assert ma == ma_can and os.path.exists(ra) == (ma_can == 0), (so_muc, ma, chu)
        finally:
            duong_dan.ROOT = goc
        with open(ra, encoding="utf-8") as f:
            assert json.load(f)["outline"] == "\n\n".join(muc)


def test_gan_nghia_chon_ung_vien():
    """Bo bai cu dang viet lai, gop ban nhap cap nhat vao bai goc, them bai dang lam; tu khoa phu co cho rieng (29/12/2026)."""
    import gan_nghia as g
    web = "https://denlednhaxuongcaocap.com/tu-van/"
    trang = [{"loai": "blog", "id": i, "link": web + s + "/", "ten": t, "h2": [], "ghi_chu": ""} for i, s, t in (
        (1, "goc", "Đèn cao áp nhà xưởng"), (2, "gia", "Báo giá đèn cao áp nhà xưởng"), (3, "xich", "Xích treo đèn"))]
    nhap = [{"id": 90, "slug": "x", "title": {"raw": "[CẬP NHẬT #2] Giá mới"}, "content": {"raw": ""}},
            {"id": 91, "slug": "moi", "title": {"raw": "[MỚI] Chóa đèn"}, "content": {"raw": "<h2>Chóa &amp; giá</h2><h2>Câu hỏi thường gặp</h2>"}}]
    goc = duong_dan.ROOT
    with tempfile.TemporaryDirectory() as d:
        duong_dan.ROOT = d
        try:
            _ghi(os.path.join(d, "nghien_cuu", "Bai_cao-ap", "bai_cu.txt"), "ID: 1\nTiêu đề: x\n")
            _ghi(os.path.join(d, "nghien_cuu", "Bai_cao-ap", "outline_de_xuat.md"), "- H1: Bài này\n")
            _ghi(os.path.join(d, "nghien_cuu", "Bai_halide", "outline_de_xuat.md"), "- H1: Đèn metal halide\n- H2: Giá\n")
            g.gop_nhap(trang, nhap)
            ds = g.bo_chinh_no(trang + g.bai_trong_repo(trang), "Bai_cao-ap")
        finally:
            duong_dan.ROOT = goc
    assert [t["ten"] for t in ds] == ["Báo giá đèn cao áp nhà xưởng", "Xích treo đèn", "Chóa đèn", "Đèn metal halide"], ds
    assert "90" in ds[0]["ghi_chu"] and ds[2]["h2"] == ["Chóa & giá"]
    khoa = ["đèn cao áp nhà xưởng", "xích treo"]
    gan = g.chon(ds, [g.diem_chu(x, ds) for x in khoa], g.diem_chu(khoa[0], ds), khoa)
    assert gan[0]["ten"] == "Báo giá đèn cao áp nhà xưởng" and len(gan) == 4, gan
    # Bai moi ma website da co bai cung slug: trung that, phai giu lai de bao
    assert [t["id"] for t in g.bo_chinh_no(trang[:3], "Bai_gia")] == [1, 2, 3]
    # Tu hiem nang hon tu co o moi tieu de: "cao ap" phai hon "nha xuong"
    ds2 = [dict(trang[2], ten=t) for t in ("Đèn nhà xưởng 100w", "Đèn nhà xưởng 150w", "Đèn nhà xưởng 200w", "Bóng cao áp", "Xích")]
    d2 = g.diem_hiem("đèn cao áp nhà xưởng", ds2)
    assert d2[3] > d2[0] > d2[4] == 0, d2
    nhieu = [dict(trang[2], ten="Trang %d" % i, link=web + "t%d/" % i) for i in range(12)]
    diem = [[1 - i / 100 for i in range(12)], [i / 100 for i in range(12)]]
    ten = [t["ten"] for t in g.chon(nhieu, diem, [0] * 12, khoa)]
    assert len(ten) == g.TOI_DA and "Trang 0" == ten[0] and "Trang 11" in ten, ten


def test_doi_chieu_bang():
    """Bang xuat loi (thu muc rong) thi dung, khong bao nap lai moi bai; bai sua sau khi cham thi bao cham lai."""
    goc = doi_chieu_bang.ROOT, duong_dan.tim_bai, duong_dan.tat_ca_bai
    with tempfile.TemporaryDirectory() as d:
        ma, _ = _chay(doi_chieu_bang.main, ["x", d])
        assert "Không thấy dữ liệu bảng" in str(ma), ma
        bai = os.path.join(d, "Bai_thu.md")
        _ghi(bai, "noi dung moi")
        _ghi(os.path.join(d, ".danh_gia", "Bai_thu.json"), json.dumps({"sha256": "cu", "ket_luan": "DAT"}))
        _ghi(os.path.join(d, "tu_khoa", "a.json"), json.dumps({"file_bai": "Bai_thu.md", "trang_thai": "cho_duyet_bai"}))
        doi_chieu_bang.ROOT, duong_dan.tim_bai, duong_dan.tat_ca_bai = d, lambda _p: bai, lambda: [bai]
        try:
            ma, chu = _chay(doi_chieu_bang.main, ["x", d])
        finally:
            doi_chieu_bang.ROOT, duong_dan.tim_bai, duong_dan.tat_ca_bai = goc
    assert ma == 1 and "chấm lại" in chu and "không có dòng tu_khoa" not in chu, chu


def test_thieu_anh_theo_outline():
    """H2 khong co cho anh trong muc Anh cua outline da duyet: khong canh bao. Outline co dat ma bai thieu: canh bao."""
    than = [(1, "# T"), (2, "## Bảng so sánh nhanh các dòng"), (3, "a"), (4, "## Nguồn Meanwell là gì"), (5, "b"),
            (6, "## Đèn dùng nguồn Meanwell tại HLB"), (7, "c"), (8, "## Kết"), (9, "d")]
    muc = ['- H2 "Bảng so sánh nhanh các dòng": không ảnh (bảng).', '- H2 "Đèn dùng nguồn Meanwell...": ảnh sản phẩm BUFO4-50.']

    def thieu(muc_anh):
        rep = k.Report()
        k.check_trinh_bay(rep, than, "", muc_anh)
        return [no for no, m in rep.items["CẢNH BÁO"] if "chưa có ảnh" in m]
    assert thieu(muc) == [6], thieu(muc)
    assert thieu(None) == [2, 4, 6]  # outline cu khong co muc Anh


def _hook_bang(ten, **ti):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "bang.py"), "hook"],
                       input=json.dumps({"tool_name": "mcp__claude-artifacts__" + ten, "tool_input": ti}).encode("utf-8"),
                       capture_output=True)
    return r.returncode


def test_hook_chan_doc_ca_bang():
    assert _hook_bang("db_list", collection="tu_khoa", limit=200) == 2
    assert _hook_bang("db_query", collection="tu_khoa", where={"trang_thai": "moi"}) == 2
    assert _hook_bang("db_get", path="bai_viet/x") == 2
    assert _hook_bang("db_write", writes=[{"op": "set", "path": "bai_viet/x", "data": {"noi_dung": "a" * 9000}}]) == 2
    assert _hook_bang("db_list", collection="tu_khoa", as_file=True) == 0
    assert _hook_bang("db_get", path="cau_hinh/chung") == 0
    assert _hook_bang("db_list", collection="yeu_cau") == 0
    assert _hook_bang("db_write", writes=[{"op": "update", "path": "tu_khoa/x", "data": {"trang_thai": "moi"}}]) == 0


def test_tom_tat_doc_file_va_thu_muc():
    with tempfile.TemporaryDirectory() as t:
        with open(os.path.join(t, "a.json"), "w", encoding="utf-8") as f:
            json.dump({"trang_thai": "moi", "outline": "x" * 9000}, f)
        assert bang.doc_file_db(t)["a"][0]["trang_thai"] == "moi"
        dong = os.path.join(t, "db.txt")
        with open(dong, "w", encoding="utf-8") as f:
            f.write(json.dumps({"id": "b", "data": {"trang_thai": "cho_viet", "outline": "x" * 9000}, "version": 7}) + "\n")
        docs = bang.doc_file_db(dong)
        assert docs["b"][1] == 7
        ra = io.StringIO()
        with contextlib.redirect_stdout(ra):
            bang.tom_tat("tu_khoa", docs, [])
        assert "cho_viet" in ra.getvalue() and len(ra.getvalue()) < 300


def test_get_rut_gon_giu_loi_nguoi_dung():
    """Truong dai cua Agent bi rut, loi nguoi dung in du; ban rut gon khong duoc ghi nguoc len bang."""
    d = {"outline": "a" * 5000, "gop_y_bai": "b" * 5000, "ghi_chu": "c" * 5000, "trang_thai": "sua_bai"}
    r = bang.rut_gon("tu_khoa", d)
    assert r["outline"].startswith(bang.DAU_BO_BOT) and len(r["outline"]) < 200
    assert r["gop_y_bai"] == d["gop_y_bai"] and r["ghi_chu"] == d["ghi_chu"]
    assert bang.con_bo_bot(r) and not bang.con_bo_bot(d)


def test_dem_dong_den_da_dung():
    """Luan phien model: dem so bai co nhac dong den trong phan B, khong tinh phan C, khong nham B1 voi B11, L70B10."""
    ten = {"Đèn LED highbay BUFO4-50": "BUFO4", "Đèn B5-100": "B5", "Đèn B8 DX-150": "B8 DX",
           "Philips BY698P-120 G3": "BY698P", "Rạng Đông BD HB02L 430/100W": "HB02L",
           "Rạng Đông HB03 PLUS 290/100W": "HB03 PLUS", "Rạng Đông HB04 300/100W": "HB04", "Điện Quang HERA 1-100": "HERA",
           "MPE HBE2-100T 100W": "HBE2"}
    for t, d in ten.items():
        assert loc_san_pham.dong_den(t) == d, (t, loc_san_pham.dong_den(t))
    with tempfile.TemporaryDirectory() as d:
        for n, b, c in (("a", "BUFO4-50, BUFO4-100, B11-100, L70B10", "B5-100"), ("b", "đèn BUFO4", "")):
            with open(os.path.join(d, "Bai_%s.md" % n), "w", encoding="utf-8") as f:
                f.write("# A. SEO\nB5-50\n# B. Nội dung\n%s\n# C. Ghi chú\n%s\n" % (b, c))
        kq = loc_san_pham.so_bai_da_dung(["BUFO4", "B1", "B10", "B11", "B5"], d)
    assert kq == {"BUFO4": 2, "B1": 0, "B10": 0, "B11": 1, "B5": 0}, kq


def test_hook_nhac_cham_bo_qua_bao_cao():
    """Hook da-sua, stop: bao cao trong .danh_gia/ khong bi nhac, bai that chua cham van bi chan."""
    from unittest import mock
    with tempfile.TemporaryDirectory() as d:
        phieu = os.path.join(d, ".danh_gia")
        bao_cao = os.path.join(phieu, "bao_cao", "Bai_x_202612220000_vong1.md")
        bai = os.path.join(d, "bai_viet", "Bai_x.md")
        for f in (bao_cao, bai):
            os.makedirs(os.path.dirname(f))
            with open(f, "w", encoding="utf-8") as fh:
                fh.write("# A. SEO\n")

        def chay(ham, **data):
            ra = io.StringIO()
            with mock.patch.object(p, "doc_stdin", lambda: dict(data, session_id="s", cwd=d)), \
                    contextlib.redirect_stdout(ra):
                ham(None)
            return ra.getvalue()

        with mock.patch.object(p, "PHIEU_DIR", phieu), mock.patch.object(p, "dang_cham", lambda _s: False), \
                mock.patch.object(p, "CAN_CHAM", os.path.join(phieu, "_can_cham.json")):
            chay(p.da_sua, tool_input={"file_path": bao_cao})
            assert chay(p.stop) == ""
            # dong cu ghi truoc khi sua hook cung duoc bo
            with open(p.CAN_CHAM, "w", encoding="utf-8") as fh:
                json.dump({"s": {bao_cao: 0}}, fh)
            assert chay(p.stop) == ""
            for path in (bai, os.path.join("bai_viet", "Bai_x.md")):
                chay(p.da_sua, tool_input={"file_path": path})
                ra = chay(p.stop)
                assert '"block"' in ra and "Bai_x.md" in ra, ra


def test_sapo_cau_gioi_thieu():
    def loi(sapo, than="Nội dung."):
        body = list(enumerate(["# Tiêu đề", "", sapo, "", "## Mục", "", than], 1))
        rep = k.Report()
        k.check_text(rep, body, k.cau_gioi_thieu(body))
        k.check_hau_truong(rep, body)
        k.check_trinh_bay(rep, body, "đèn nhà xưởng")
        return [e for _, e in rep.items["LỖI"] if re.search("hậu trường|văn mẫu|sapo", e)]
    dau = "Chọn đèn nhà xưởng sai thì nền tối. "
    assert not loi(dau + "Bài viết này giúp bạn tính đúng số đèn.")
    assert not loi(dau + "Bài viết dưới đây sẽ giúp bạn tính đúng số đèn.")
    assert loi(dau + "Bài so các dòng và chỉ cách chọn.")
    assert loi(dau + "Bài viết này giúp bạn tính đèn. Bài viết này hướng dẫn bạn lắp.")
    assert loi(dau, "Bài viết này giúp bạn tính đúng số đèn.")
    assert loi("Chủ xưởng " + "rất " * 40 + "cần đèn nhà xưởng.")


def test_sapo_mau():
    """5 sapo mau nguoi dung chot 31/12/2026 (viet.md 2.1) khong bi bao loi, dung do dai; qua ngan, qua dai thi nhac."""
    def chay(sapo, kw):
        body = list(enumerate(["# Tiêu đề", "", sapo, "", "## Mục", "", "Nội dung."], 1))
        rep = k.Report()
        k.check_text(rep, body, k.cau_gioi_thieu(body))
        k.check_hau_truong(rep, body)
        k.check_trinh_bay(rep, body, kw)
        return [e for _, e in rep.items["LỖI"]], [e for _, e in rep.items["CẢNH BÁO"] if e.startswith("Sapo")]
    with open(os.path.join(k.ROOT, "viet_blog", "viet.md"), encoding="utf-8") as fh:
        mau = re.findall(r'^- "(.+)" \(([^()]+)\)$', fh.read().split("**Ví dụ đúng** (người dùng chốt 31/12/2026")[1].split("### 2.2")[0], re.M)
    assert len(mau) == 5
    for sapo, kw in mau:
        assert chay(sapo, kw) == ([], []), kw
    assert chay("Chọn đèn nhà xưởng sai thì nền tối.", "đèn nhà xưởng")[1]
    assert chay("Chọn đèn nhà xưởng sai thì nền tối. " * 12, "đèn nhà xưởng")[1]


def test_mo_dau_danh_muc_san_pham():
    """Knowledge 1.2 (31/12/2026): vi du mau dung do dai, khong loi; ngoac Zalo sau hotline bi nhac."""
    import kiem_san_pham
    with open(os.path.join(k.ROOT, "2_Knowledge_Du_lieu_tham_chieu_HLB.md"), encoding="utf-8") as fh:
        muc = fh.read().split("### 1.2 ")[1].split("\n## ")[0]
    mau = re.findall(r'^- (?:Danh mục|Sản phẩm): "(.+)"$', muc, re.M)
    assert len(mau) == 2

    def chay(s):
        rep = k.Report()
        k.check_text(rep, [(1, s)])
        return rep.items["LỖI"], rep.items["CẢNH BÁO"]
    for s in mau:
        assert 60 <= len(s.split()) <= 110 and chay(s) == ([], []), chay(s)
        assert not re.search(kiem_san_pham.CAM, s, re.I)
    for s in ("Gọi hotline 0967569588 (có Zalo).", "Gọi hotline 0967569588 (Zalo cùng số)."):
        assert chay(s)[1] and re.search(kiem_san_pham.CAM, s, re.I)
    assert not chay("Gọi hotline hoặc nhắn Zalo 0967569588.")[1]


def test_doan_trung_phai_lien_tiep():
    """Cac cum 10 tu nam rai rac trong nguon khong duoc ghep thanh mot doan dai (29/12/2026)."""
    import nghien_cuu
    tu = ["w%d" % i for i in range(30)]
    roi = " x ".join(" ".join(tu[i:i + 10]) for i in range(21))
    assert max(n for _, n, _, _ in nghien_cuu.doan_trung([(1, " ".join(tu))], [("u", roi)])) == 10
    # Cum dau lap hai lan trong nguon: lay cho khop dai nhat
    lien = " ".join(tu[:10]) + " khac " + " ".join(tu)
    assert nghien_cuu.doan_trung([(7, " ".join(tu))], [("u", lien)]) == [(7, 30, " ".join(tu), "u")]


def test_trung_noi_bo():
    """Cung cau chu, cung khuon H2 voi bai khac thi bat; chinh sach giong nhau va dau ngat thi khong."""
    import trung_noi_bo
    tu_van = " ".join("tu%d" % i for i in range(30)) + "."
    rieng = " ".join("rieng%d" % i for i in range(30)) + "."
    chinh_sach = "Bảo hành " + " ".join("cs%d" % i for i in range(30)) + "."
    h2 = ["Cách chọn đèn %s theo chiều cao trần", "So sánh các dòng %s đang bán", "Giá đèn %s và cách nhận báo giá"]

    def bai(w, doan):
        return "# A. SEO\n\n# B. Bài\n\n" + "\n\n".join("## %s\n\n%s" % (h % w, doan) for h in h2[:1]) + \
            "\n\n" + "\n\n".join("## " + h % w for h in h2[1:]) + "\n\n## Kết\n\n" + chinh_sach + "\n\n# C. Ghi chú\n"
    goc = duong_dan.ROOT
    with tempfile.TemporaryDirectory() as d:
        duong_dan.ROOT = d
        try:
            p = {w: os.path.join(d, "danh_muc", "DM_den-%s.md" % w) for w in ("100w", "200w", "300w")}
            _ghi(p["100w"], bai("100w", tu_van))
            _ghi(p["200w"], bai("200w", tu_van))
            _ghi(p["300w"], bai("300w", rieng))
            assert [(t, x[0][1]) for t, _, x in trung_noi_bo.trung_chu(p["100w"])] == [("DM_den-200w", 30)]
            assert trung_noi_bo.trung_chu(p["300w"]) == []
            _, _, _, kia = trung_noi_bo.trung_chu(p["100w"])[0][2][0]
            with open(p["200w"], encoding="utf-8") as f:
                assert f.read().splitlines()[kia - 1] == tu_van
            assert len(trung_noi_bo.trung_dan_bai([h % "100w" for h in h2], p["100w"])) == 2
            assert trung_noi_bo.trung_dan_bai(["Trần cao 12 m lắp mấy bộ", "Thay cao áp 400W", "Khi nào nên lên 240W"], p["100w"]) == []
        finally:
            duong_dan.ROOT = goc


def test_do_dai_heading():
    """H2, H3 toi da 60 ky tu, cau hoi FAQ 70; H1 khong tinh (nguoi dung chot 23/12/2026)."""
    heads = [(1, "a" * 65), (2, "a" * 60), (2, "b" * 61), (3, "c" * 61), (2, "Câu hỏi thường gặp"), (3, "d" * 70), (3, "e" * 71)]
    assert k.nghien_cuu.heading_qua_dai(heads) == [(2, 61, 60), (3, 61, 60), (6, 71, 70)]
    rep = k.Report()
    k.check_do_dai_heading(rep, [(1, "## " + "b" * 61)] + [(i, "## " + h) for i, h in enumerate(sorted(k.nghien_cuu.heading_cu())[:2], 2)])
    assert [no for no, _ in rep.items["LỖI"]] == [1]


def test_xoa_watermark():
    """Dong watermark HLB len anh gia, go lai phai gan dung anh goc; anh khong co watermark thi ty le tren nguong."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return  # cloud chua cai opencv
    import xoa_watermark as x
    rng = np.random.default_rng(1)
    for w in (600, 337):
        goc = cv2.GaussianBlur(rng.integers(0, 255, (400, w, 3)).astype(np.float32), (0, 0), 6)
        goc = np.clip((goc - goc.mean()) * 4 + 128, 0, 255)
        s, b = x.lop(400, w, 0, 0)
        dau = np.clip(goc * s[..., None] + b[..., None], 0, 255).astype(np.uint8)
        sach, ty_le = x.go(dau)
        y = slice(180, 220)
        assert ty_le < x.CHUA_CO
        assert np.abs(sach[y] - goc[y]).mean() < np.abs(dau[y] - goc[y]).mean() / 4
        assert x.go(goc.astype(np.uint8))[1] > x.CHUA_CO


def test_audit_chi_dong_loi_da_kiem_lai():
    import audit_web as aw
    a, b, link = aw.SITE + "/tu-van/a/", aw.SITE + "/tu-van/b/", "https://vi-du.com/x"
    def dk(**k):
        hai = {aw.chuan_url(a), aw.chuan_url(b)}
        return {"toan_site": True, "loai_quet": {"blog"}, "trang": hai, "da_doc": hai, "embed": True, "sitemap": hai,
                "sitemap_du": True, "robots": True, "moi_link": {link: {a}}, "kq_link": {link: (200, link)}, **k}
    def loi(ma, **k):
        return {"ma": ma, "url": a, "loai_trang": "blog", **k}
    nghia = loi("trung_nghia", url_2=b)
    hong = loi("link_hong", url_2=link)
    # da kiem du: moi loi deu dong duoc
    for x in [nghia, hong] + [loi(m) for m in ("title_do_dai", "title_trung", "mo_coi", "ngoai_sitemap", "robots_chan", "trang_loi")]:
        assert aw.chua_kiem(x, dk()) is None, x
    # phep kiem bi bo qua hoac loi: khong dong
    mot = {aw.chuan_url(a)}
    for x, k in ((nghia, {"embed": False}), (nghia, {"toan_site": False, "trang": mot}), (loi("mo_coi"), {"toan_site": False}),
                 (loi("ngoai_sitemap"), {"sitemap": None}), (loi("ngoai_sitemap"), {"sitemap": set(), "sitemap_du": False}), (loi("sitemap_loi"), {"sitemap_du": False}),
                 (loi("robots_chan"), {"robots": False}), (loi("title_do_dai"), {"da_doc": set()}),
                 (loi("title_trung"), {"da_doc": mot}), (hong, {"kq_link": {}}), (hong, {"kq_link": {link: (0, link)}}),
                 (loi("h1_do_dai"), {"trang": set(), "loai_quet": set()})):
        assert aw.chua_kiem(x, dk(**k)), (x, k)
    # may chu tu choi (401, 403...): chua xac minh duoc link, khong dong
    for st in (401, 403, 405, 451, 503):
        for x in (hong, loi("link_chuyen_huong", url_2=link)):
            assert "HTTP %d" % st in aw.chua_kiem(x, dk(kq_link={link: (st, link)}))
    # thieu sitemap con nhung da thay trang trong phan doc duoc: dong
    assert aw.chua_kiem(loi("ngoai_sitemap"), dk(sitemap_du=False)) is None
    # trang da go, link da bo khoi trang: dong
    assert aw.chua_kiem(loi("h1_do_dai"), dk(trang=set())) is None
    assert aw.chua_kiem(hong, dk(moi_link={}, kq_link={})) is None


def test_audit_thieu_sitemap_con_khong_bao_vang_mat():
    import audit_web as aw
    a, b = aw.SITE + "/tu-van/a/", aw.SITE + "/tu-van/b/"
    ten = ("OUT", "CACHE", "ds_trang", "tai_html", "mo_link", "get")
    goc = [getattr(aw, n) for n in ten]

    def get(hong):
        def g(u, **_):
            if u.endswith("sitemap_index.xml"):
                return "<loc>%s/s1.xml</loc><loc>%s/s2.xml</loc>" % (aw.SITE, aw.SITE)
            if u.endswith("s1.xml"):
                return "<loc>%s</loc>" % a
            if u.endswith("s2.xml") and not hong:
                return ""
            raise OSError("HTTP 503")
        return g
    try:
        for hong, so in ((False, 1), (True, 0)):
            with tempfile.TemporaryDirectory() as d:
                aw.OUT, aw.CACHE = d, os.path.join(d, "cache")
                os.makedirs(aw.CACHE)
                aw.ds_trang = lambda _l: [{"loai": "blog", "id": i, "url": u, "ten": "T", "noi_dung": "<p>chu</p>"}
                                          for i, u in ((1, a), (2, b))]
                aw.tai_html = lambda u, _m: {"url": u, "status": 200, "final": u, "html": "<html></html>"}
                aw.mo_link, aw.get = (lambda u, lan=0: (200, u)), get(hong)
                ra = os.path.join(d, "ra.json")
                _chay(aw.main, ["x", "--khong-embed", "--ra", ra])
                with open(ra, encoding="utf-8") as fh:
                    kq = json.load(fh)
                assert sum(x["ma"] == "ngoai_sitemap" for x in kq["loi"]) == so, hong
                assert any("s2.xml" in g for g in kq["tom_tat"]["ghi_chu"]) == hong
    finally:
        for n, v in zip(ten, goc):
            setattr(aw, n, v)


def test_anh_facebook():
    import anh_facebook as fb
    import tao_anh
    assert fb.ma_trang("https://www.facebook.com/DenNhaXuongCaoCap/posts/a/1") == "dennhaxuongcaocap"
    for x in ("https://www.facebook.com/watch/?v=1", "https://www.facebook.com/photo.php?fbid=2", "https://facebook.com.xau.vn/hlb/"):
        assert fb.ma_trang(x) == "", x
    assert fb.ma_trang("https://www.facebook.com/groups/1/posts/2") == "groups/1"
    assert fb.trang_hlb("https://www.facebook.com/dennhaxuongcaocap/posts/1")
    assert fb.trang_hlb("https://www.facebook.com/trang-la/posts/1") is None
    assert tao_anh.co_nguon_ngoai("nền https://www.facebook.com/trang-la/posts/1") and tao_anh.co_nguon_ngoai("https://youtu.be/x")
    assert not tao_anh.co_nguon_ngoai("nền https://www.facebook.com/dennhaxuongcaocap/posts/1 và media 12")
    assert fb.ten_trang('<title>Xưởng &amp; Kho | Hà Nội</title>') == "Xưởng & Kho" and fb.ten_trang("<title>Facebook</title>") == ""
    # moi anh giu mot link co lon nhat, giai ma ky tu trong ma trang, bo anh dai dien (-1)
    g = "https:\\/\\/scontent.a.fbcdn.net\\/v\\/t39.30808-%s\\/%s?ctp=%s\\u0026oh=1"
    s = '"%s" "%s" "%s"' % (g % (6, "1_n.jpg", "p600x600"), g % (6, "1_n.jpg", "p2048x2048"), g % (1, "2_n.jpg", "s720x720"))
    assert fb.link_anh(s) == ["https://scontent.a.fbcdn.net/v/t39.30808-6/1_n.jpg?ctp=p2048x2048&oh=1"]
    t = "https://www.facebook.com/a/posts/%d"
    kq = fb.gom([{"link": t % 1, "original_width": 1080, "original_height": 1080}, {"link": t % 2, "original_width": 2048, "original_height": 1536},
                 {"link": "https://www.facebook.com/b/posts/3", "original_width": 2048, "original_height": 1000},
                 {"link": "https://www.facebook.com/photo.php", "original_width": 2048, "original_height": 1000}], ["b"])
    assert [(b["link"][-7:], b["ngang"]) for b in kq] == [("posts/3", 1), ("posts/2", 1), ("posts/1", 0)]
    # hai video khac nhau cua mot trang khong bi coi la mot
    v = "https://www.facebook.com/a/videos/d%%E1%%BA%%A5u/%d/"
    assert tao_anh.video_moc(v % 123456789)[0] == "123456789" and tao_anh.video_moc(v % 987654321)[0] == "987654321"


def test_do_net():
    import do_net
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.new("RGB", (820, 500), "white")
    d = ImageDraw.Draw(im)
    for i in range(12):
        d.rectangle((40 + i * 62, 60 + i * 20, 80 + i * 62, 200 + i * 20), fill=(30, 60, 20 * i))
        d.ellipse((40 + i * 62, 300, 85 + i * 62, 345), fill=(200, 20 * i, 30))
    mo = lambda r: do_net.chi_so(im.filter(ImageFilter.GaussianBlur(r)))
    net = do_net.chi_so(im)
    assert do_net.nhan_xet(*net) == "đủ nét", net
    assert do_net.nhan_xet(*mo(3)).startswith("MỜ NẶNG"), mo(3)
    vua = im.filter(ImageFilter.GaussianBlur(1.1))
    truoc, sau = do_net.chi_so(vua)[0], do_net.chi_so(do_net.lam_net(vua))[0]
    assert do_net.MO_NHE < truoc <= do_net.MO_NANG and sau < truoc, (truoc, sau)
    assert do_net.chi_so(Image.new("RGB", (820, 500), "white")) == (None, None)


def test_khop_lien_uu_tien_doan_dai():
    import nghien_cuu
    k, tu = nghien_cuu.khop_lien, ["t%d" % i for i in range(60)]
    # doan ngan dung truoc chong len doan dai: phai ra doan 29 tu, khong phai 10 va 20
    assert k(tu[:30], tu[:10] + ["x"] + tu[1:30]) == [(1, 29, 11)]
    # phan con du dai cua doan bi chong van tinh, khong tinh trung tu nao hai lan
    kq = k(tu, tu[:25] + ["x"] + tu[15:60])
    assert kq == [(0, 15, 0), (15, 45, 26)] and sum(n for _, n, _ in kq) == len(tu)
    assert k(tu[:9], tu) == [] and k(tu[:20], tu) == [(0, 20, 0)]


def test_csv_mat_thong_so():
    m = lam_moi_csv
    def sp(ten, **k):
        return {**{c: "" for c in m.COLS}, "name": ten, "url": "u/" + ten, "price": "1", "regular_price": "1", **k}
    cu = [sp("A", w="100", ip="IP65"), sp("B", w="200", ip="IP65")]
    assert m.mat_thong_so(cu, cu) == ([], [], [])
    het, vai, moi = m.mat_thong_so(cu, [{**sp("A"), "url": "u/doi"}, sp("B", w="200"), sp("C")])
    assert len(het) == 1 and "A" in het[0] and len(vai) == 1 and "ip (cũ: IP65)" in vai[0] and len(moi) == 1
    goc = m.lay_san_pham, m.ROOT
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "du_lieu_san_pham_HLB_01-01-2026.csv")
        with open(f, "w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=m.COLS)
            w.writeheader()
            w.writerows(cu)
        try:
            m.ROOT = d
            m.lay_san_pham = lambda: [sp("A"), sp("B", w="200", ip="IP65")]
            ma, _ = _chay(m.main, ["x"])
            assert "giữ nguyên file cũ" in str(ma) and os.listdir(d) == [os.path.basename(f)]
            ma, _ = _chay(m.main, ["x", "--chap-nhan-mat-thong-so"])
            assert not ma and not os.path.exists(f) and len(os.listdir(d)) == 1
            m.lay_san_pham = lambda: [sp("A"), sp("B", w="200")]  # chi mat them mot o: van ghi, co canh bao
            ma, ra = _chay(m.main, ["x"])
            assert not ma and "CẢNH BÁO: mất một số thông số" in ra
        finally:
            m.lay_san_pham, m.ROOT = goc


def test_phieu_neu_ro_loi_bi_chan():
    ra = "KIỂM TRA CƠ HỌC: x\n\n## LỖI (7)\n" + "".join("- [dòng %d] lỗi %d\n" % (i, i) for i in range(1, 8)) + "\n## CẢNH BÁO (1)\n- khác\n"
    kq = p.tom_tat_loi(ra, 1)
    assert kq.startswith("7 LỖI") and "[dòng 5]" in kq and "[dòng 6]" not in kq and "còn 2 lỗi" in kq and "khác" not in kq
    assert "thiếu phần B" in p.tom_tat_loi("File sai cấu trúc: thiếu phần B\n", 2)


def load_tests(_loader, _tests, _pattern):
    """De python -m unittest discover -s tests chay duoc cac ham test_ o tren."""
    return unittest.TestSuite(unittest.FunctionTestCase(v) for n, v in sorted(globals().items()) if n.startswith("test_"))


if __name__ == "__main__":
    tests = [v for n, v in sorted(globals().items()) if n.startswith("test_")]
    for t in tests:
        t()
        print("OK  ", t.__name__)
    print("Tất cả %d bài kiểm đều qua." % len(tests))

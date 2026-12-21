"""Kiem tra tu dong cac loi cong cu da sua 21/12/2026. Chay: python tests/test_cong_cu.py (in OK hoac dung o loi dau tien).

Chay lai moi khi sua kiem_tra_bai.py, phieu_duyet.py hoac doi file CSV san pham.
"""
import csv
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.stdout.reconfigure(encoding="utf-8")

import kiem_tra_bai as k  # noqa: E402
import phieu_duyet as p  # noqa: E402


def test_moi_dong_csv_deu_nhan_model():
    """Moi dong CSV moi nhat phai nhan ra dung mot ma model, khong hai dong trung ma (loi 1.1: sot 73/113 dong)."""
    path = k.tim_csv(ROOT)
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    thieu = [r["name"] for r in rows if not k.tim_model(r["name"])]
    assert not thieu, "Khong nhan ra model: %s" % thieu
    ma = [c for r in rows for c in k.tim_model(r["name"])]
    trung = sorted({c for c in ma if ma.count(c) > 1})
    assert not trung, "Hai dong CSV trung ma model: %s" % trung


def test_cach_viet_model():
    assert k.tim_model("Highbay B11-200w") == ["B11-200"]
    assert k.tim_model("B11-200W và B1-200") == ["B11-200", "B1-200"]
    assert k.tim_model("BUFO1-200W") == ["BUFO1-200"]
    assert k.tim_model("Philips BY239P LED180 PSU GM G2") == ["BY239P"]
    assert k.tim_model("BY698P-120 G3") == ["BY698P-120"]
    assert k.tim_model("BD HB02L 430/100W") == ["HB02L 430/100W"]
    assert k.tim_model("https://x.com/den-led-nha-xuong-100w/") == []  # slug viet thuong khong phai model


def _models():
    return {
        "B1-100": {"name": "B1-100", "brand": "Đèn led nhà xưởng cao cấp", "cert": "ISO, CE, RoHS", "ip": "IP40",
                   "price": "2297700", "w": "100", "lm": "13000", "life": "50000-65000", "ra": ">70", "pf": ">0.95"},
        "B4-100": {"name": "B4-100", "brand": "Đèn led nhà xưởng cao cấp", "cert": "CE, RoHS", "ip": "IP40",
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


def test_ghi_phieu_khong_xoa_dau_dang_cham_cua_bai_khac():
    """Loi 1.2: 5 bai cham song song, mot bai cham xong khong duoc xoa dau 'dang cham' cua 4 bai con lai."""
    goc = p.DANG_CHAM
    with tempfile.TemporaryDirectory() as d:
        p.DANG_CHAM = os.path.join(d, "_dang_cham.json")
        try:
            for _ in range(5):
                p.them_dang_cham("phien-1")
            p.bot_dang_cham("phien-1")
            assert p.dang_cham(), "con 4 luot cham ma dang_cham() tra False"
            for _ in range(4):
                p.bot_dang_cham("phien-1")
            assert not p.dang_cham()
            # file dang cu: {phien: timestamp} van doc duoc
            with open(p.DANG_CHAM, "w", encoding="utf-8") as f:
                json.dump({"phien-cu": __import__("time").time()}, f)
            assert p.dang_cham()
        finally:
            p.DANG_CHAM = goc


def test_gio_da_kiem_co_hoac_khong_mui_gio():
    """Loi 1.4: so 'luc' co mui gio voi gio may khong duoc nem TypeError."""
    import datetime
    for luc in ["2026-12-21T10:00:00", "2026-12-21T10:00:00+07:00"]:
        p.qua_han_da_kiem(datetime.datetime.fromisoformat(luc))


if __name__ == "__main__":
    tests = [v for n, v in sorted(globals().items()) if n.startswith("test_")]
    for t in tests:
        t()
        print("OK  ", t.__name__)
    print("Tất cả %d bài kiểm đều qua." % len(tests))

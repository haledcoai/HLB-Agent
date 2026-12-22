"""Đọc, ghi Bảng điều phối qua ứng dụng bảng trên máy (người dùng chốt 21/12/2026).

Phiên Claude chạy ngầm (`tools/chay_ngam.py`, lệnh `claude -p`) không có công cụ ArtifactData. Ứng dụng
Bảng điều phối trên máy (đang mở, chế độ Máy) làm cầu nối:
  - chép dữ liệu bảng ra `.chay_ngam/bang/<collection>.json` ({id: dữ liệu}) mỗi khi bảng đổi,
    kèm `.chay_ngam/bang/_song.json` ghi giờ chép gần nhất;
  - mỗi vài giây đọc lệnh ghi trong `.chay_ngam/hop_thu/*.json`, ghi lên bảng, trả kết quả ra
    `.chay_ngam/hop_thu/ket_qua/<tên lệnh>.json`.

Cách dùng (thay cho ArtifactData trong phiên chạy ngầm):
  python tools/bang.py song                              # ứng dụng bảng còn chép dữ liệu không
  python tools/bang.py list tu_khoa [--ra <file>]        # cả collection
  python tools/bang.py list tu_khoa bai_viet da_xoa --out-dir <thư mục>  # mỗi tài liệu một file <thư mục>/<coll>/<id>.json,
                                                         # đúng dạng out_dir của ArtifactData (doi_chieu_bang.py, anh_len_bang.py)
  python tools/bang.py get tu_khoa/<id> [--ra <file>]    # một tài liệu (in JSON; --ra ghi ra file)
  python tools/bang.py update tu_khoa/<id> --json '{"trang_thai": "dang_viet"}' [--neu-cap-nhat <cap_nhat đã đọc>]
  python tools/bang.py update tu_khoa/<id> --tu <file JSON>   # vd. file của outline_len_bang.py --ra
  python tools/bang.py set bai_viet/<id> --tu <file JSON>
  python tools/bang.py delete anh/<id>
  python tools/bang.py tai-anh anh/Bai_<slug>/<tên>.jpg [...]   # tải ảnh lên bảng, in {file, url, asset_id} (thay Artifact asset)
  python tools/bang.py tai-anh <file> ... --ra <file JSON>     # ghi {tên file: {url, asset_id}} cho anh_len_bang.py --tai-san
  python tools/bang.py xoa-anh <asset_id>

`--neu-cap-nhat` thay cho if_version: ứng dụng bảng chỉ ghi khi trường `cap_nhat` hiện tại của tài liệu
còn bằng giá trị đã đọc, khác thì trả `xung_dot` (thường do người dùng vừa bấm nút): đọc lại rồi làm tiếp.
Lệnh ghi chờ ứng dụng bảng xác nhận (mặc định 90 giây). Ứng dụng không chạy thì báo lỗi, không ghi gì.
Hết giờ chờ: lệnh có `--neu-cap-nhat` nằm lại chờ ứng dụng mở lại (ghi muộn vẫn an toàn), lệnh khác được rút để
không ghi đè dữ liệu mới.
"""
import argparse
import datetime
import json
import os
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANG = ROOT / ".chay_ngam" / "bang"
HOP_THU = ROOT / ".chay_ngam" / "hop_thu"
KET_QUA = HOP_THU / "ket_qua"
SONG_TOI_DA = 180  # giây: ứng dụng bảng ghi _song.json mỗi 30 giây


CHO_SAU_RUT = 5  # giây


def loi(msg, ma=1):
    print(json.dumps({"loi": msg}, ensure_ascii=False))
    sys.exit(ma)


def tuoi_song():
    try:
        d = json.loads((BANG / "_song.json").read_text(encoding="utf-8"))
        luc = datetime.datetime.fromisoformat(d["luc"].replace("Z", "+00:00"))
        return (datetime.datetime.now(datetime.timezone.utc) - luc).total_seconds()
    except Exception:
        return None


def can_song():
    t = tuoi_song()
    if t is None:
        loi("Chưa có dữ liệu bảng trên máy (.chay_ngam/bang/). Ứng dụng Bảng điều phối phải đang mở ở chế độ Máy.")
    if t > SONG_TOI_DA:
        loi("Ứng dụng Bảng điều phối không còn chép dữ liệu (lần cuối %d giây trước). Mở lại ứng dụng bảng." % t)


def doc_coll(coll):
    p = BANG / (coll + ".json")
    if not p.is_file():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def in_ra(obj, ra):
    s = json.dumps(obj, ensure_ascii=False, indent=1)
    if ra:
        Path(ra).write_text(s, encoding="utf-8")
        print("Đã ghi %s" % ra)
    else:
        print(s)


def xuat(out_dir, coll, docs):
    d = Path(out_dir) / coll
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("*.json"):
        f.unlink()
    for id_, v in docs.items():
        (d / (id_ + ".json")).write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Đã ghi %d tài liệu vào %s" % (len(docs), d))


def tach(duong):
    if duong.count("/") != 1:
        loi("Đường dẫn tài liệu dạng <collection>/<id>, nhận được: %s" % duong)
    return duong.split("/")


def doc_ket_qua(p):
    """Ket qua ung dung bang tra ve; chua co hoac dang ghi do thi None de lan sau doc lai."""
    try:
        kq = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    try:
        p.unlink(missing_ok=True)
    except OSError:
        pass  # ung dung bang con mo file: ten lenh khong dung lai nen de lai cung khong sao
    return kq


def ghi(op, duong, data, neu_cap_nhat, cho, them=None, thoat=True):
    can_song()
    if duong:
        tach(duong)
    HOP_THU.mkdir(parents=True, exist_ok=True)
    ten = "%s-%s" % (datetime.datetime.now().strftime("%Y%m%dT%H%M%S"), uuid.uuid4().hex[:6])
    lenh = {"op": op, "duong": duong, "data": data, "neu_cap_nhat": neu_cap_nhat, **(them or {})}
    tam = HOP_THU / (ten + ".tmp")
    tam.write_text(json.dumps(lenh, ensure_ascii=False), encoding="utf-8")
    lenh_file = HOP_THU / (ten + ".json")
    os.replace(tam, lenh_file)  # đổi tên sau khi ghi xong để bảng không đọc file dở
    kq_file = KET_QUA / (ten + ".json")
    het, da_rut = time.time() + cho, False
    while True:
        kq = doc_ket_qua(kq_file)
        if kq is not None:
            if not thoat:
                return kq
            print(json.dumps(kq, ensure_ascii=False))
            sys.exit(0 if kq.get("ok") else 1)
        if time.time() >= het:
            if neu_cap_nhat or da_rut:
                break
            # Rut lenh, roi cho them vai giay: ung dung co the da doc lenh ngay truoc khi rut
            lenh_file.unlink(missing_ok=True)
            da_rut, het = True, time.time() + CHO_SAU_RUT
        time.sleep(1)
    if da_rut:
        loi("Ứng dụng bảng chưa xác nhận sau %d giây, đã rút lệnh. Đọc lại bảng xem đã ghi chưa rồi mới chạy lại." % cho)
    loi("Ứng dụng bảng chưa xác nhận sau %d giây. Lệnh vẫn nằm ở %s, bảng sẽ ghi khi mở lại nếu tài liệu chưa đổi; "
        "đọc lại trước khi ghi tiếp." % (cho, lenh_file.relative_to(ROOT).as_posix()))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    sub = ap.add_subparsers(dest="lenh", required=True)
    sub.add_parser("song")
    p = sub.add_parser("list"); p.add_argument("coll", nargs="+"); p.add_argument("--ra"); p.add_argument("--out-dir")
    p = sub.add_parser("get"); p.add_argument("duong"); p.add_argument("--ra"); p.add_argument("--out-dir")
    for ten in ("update", "set"):
        p = sub.add_parser(ten); p.add_argument("duong")
        p.add_argument("--json"); p.add_argument("--tu")
        p.add_argument("--neu-cap-nhat"); p.add_argument("--cho", type=int, default=90)
    p = sub.add_parser("delete"); p.add_argument("duong"); p.add_argument("--cho", type=int, default=90)
    p = sub.add_parser("tai-anh"); p.add_argument("file", nargs="+"); p.add_argument("--ra"); p.add_argument("--cho", type=int, default=120)
    p = sub.add_parser("xoa-anh"); p.add_argument("asset_id"); p.add_argument("--cho", type=int, default=90)
    a = ap.parse_args()

    if a.lenh == "xoa-anh":
        ghi("xoa_anh", None, None, None, a.cho, {"asset_id": a.asset_id})
    if a.lenh == "tai-anh":
        ket, loi_ = {}, 0
        for f in a.file:
            p_ = Path(f).resolve()
            try:
                rel = p_.relative_to(ROOT).as_posix()
            except ValueError:
                loi("File phải nằm trong thư mục dự án: %s" % f)
            if not p_.is_file():
                loi("Không có file %s" % f)
            loai = {".png": "image/png", ".webp": "image/webp"}.get(p_.suffix.lower(), "image/jpeg")
            kq = ghi("tai_anh", None, None, None, a.cho, {"file": rel, "type": loai}, thoat=False)
            print(json.dumps(kq, ensure_ascii=False))
            if kq.get("ok"):
                ket[p_.name] = {"url": kq["url"], "asset_id": kq["asset_id"]}
            else:
                loi_ += 1
        if a.ra:
            Path(a.ra).write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
            print("Đã ghi %s" % a.ra)
        sys.exit(1 if loi_ else 0)

    if a.lenh == "song":
        t = tuoi_song()
        print(json.dumps({"song": t is not None and t <= SONG_TOI_DA, "giay_truoc": None if t is None else int(t)}))
        return
    if a.lenh == "list":
        can_song()
        if a.out_dir:
            for c in a.coll:
                xuat(a.out_dir, c, doc_coll(c))
            return
        in_ra(doc_coll(a.coll[0]) if len(a.coll) == 1 else {c: doc_coll(c) for c in a.coll}, a.ra)
        return
    if a.lenh == "get":
        can_song()
        coll, id_ = tach(a.duong)
        d = doc_coll(coll).get(id_)
        if d is None:
            loi("Không có tài liệu %s" % a.duong, 2)
        if a.out_dir:
            p_ = Path(a.out_dir) / coll
            p_.mkdir(parents=True, exist_ok=True)
            (p_ / (id_ + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            print("Đã ghi %s" % (p_ / (id_ + ".json")))
            return
        in_ra(d, a.ra)
        return
    if a.lenh == "delete":
        ghi("delete", a.duong, None, None, a.cho)
    if bool(a.json) == bool(a.tu):
        loi("Cần đúng một trong --json hoặc --tu")
    try:
        data = json.loads(a.json) if a.json else json.loads(Path(a.tu).read_text(encoding="utf-8"))
    except Exception as e:
        loi("JSON không đọc được: %s" % e)
    if not isinstance(data, dict):
        loi("Dữ liệu ghi phải là object JSON")
    ghi(a.lenh, a.duong, data, a.neu_cap_nhat, a.cho)


if __name__ == "__main__":
    main()

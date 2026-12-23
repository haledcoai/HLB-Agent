"""Đọc, ghi Bảng điều phối qua ứng dụng bảng trên máy (người dùng chốt 21/12/2026).

Phiên Claude chạy ngầm (`tools/chay_ngam.py`, lệnh `claude -p`) không có công cụ ArtifactData. Ứng dụng
Bảng điều phối trên máy (đang mở, chế độ Máy) làm cầu nối:
  - chép dữ liệu bảng ra `.chay_ngam/bang/<collection>.json` ({id: dữ liệu}) mỗi khi bảng đổi,
    kèm `.chay_ngam/bang/_song.json` ghi giờ chép gần nhất;
  - mỗi vài giây đọc lệnh ghi trong `.chay_ngam/hop_thu/*.json`, ghi lên bảng, trả kết quả ra
    `.chay_ngam/hop_thu/ket_qua/<tên lệnh>.json`.

Cách dùng (thay cho ArtifactData trong phiên chạy ngầm):
  python tools/bang.py song                              # ứng dụng bảng còn chép dữ liệu không
  python tools/bang.py tom-tat [tu_khoa anh yeu_cau da_xoa] [--trang-thai moi,cho_viet]   # mỗi tài liệu một dòng ngắn;
                                                         # đọc bảng thì dùng lệnh này, không in cả collection
  python tools/bang.py list tu_khoa --ra <file>          # cả collection ra file
  python tools/bang.py list tu_khoa bai_viet da_xoa --out-dir <thư mục>  # mỗi tài liệu một file <thư mục>/<coll>/<id>.json,
                                                         # đúng dạng out_dir của ArtifactData (doi_chieu_bang.py, anh_len_bang.py)
  python tools/bang.py get tu_khoa/<id> [--truong a,b] [--ra <file>]   # một tài liệu; in ra thì trường dài (serp, outline,
                                                         # bao_cao, noi_dung...) rút thành một dòng, cần thì --truong hoặc --ra (đủ)
  python tools/bang.py update tu_khoa/<id> --json '{"trang_thai": "dang_viet"}' [--neu-cap-nhat <cap_nhat đã đọc>]
  python tools/bang.py update tu_khoa/<id> --tu <file JSON>   # vd. file của outline_len_bang.py --ra
  python tools/bang.py set bai_viet/<id> --tu <file JSON>
  python tools/bang.py delete anh/<id>
  python tools/bang.py tai-anh anh/Bai_<slug>/<tên>.jpg [...]   # tải ảnh lên bảng, in {file, url, asset_id} (thay Artifact asset)
  python tools/bang.py tai-anh <file> ... --ra <file JSON>     # ghi {tên file: {url, asset_id}} cho anh_len_bang.py --tai-san
  python tools/bang.py xoa-anh <asset_id>
  python tools/bang.py lay-anh tu_khoa/<id>                    # tải ảnh người dùng gửi từ máy (trường anh_gui) về anh/<bài>/_goc/

Phiên chat có công cụ db_* của artifact (không cần ứng dụng bảng): gọi db_list, db_query, db_get với `as_file: true`,
rồi đọc file nhận được bằng `--tu-file`:
  python tools/bang.py tom-tat tu_khoa --tu-file <file> [--out-dir <thư mục>]   # --out-dir tách file cho doi_chieu_bang.py
  python tools/bang.py get tu_khoa/<id> --tu-file <file> [--truong a,b] [--ra <file>]
--tu-file cũng nhận thư mục <out_dir>/<collection> do ArtifactData list ghi ra.
Hook PreToolUse `bang.py hook` chặn đọc nguyên bảng và chép nguyên bài vào phiên (người dùng chốt 22/12/2026: mỗi lần
đọc cả bảng phiên phình khoảng 150.000 token).

`--neu-cap-nhat` thay cho if_version: ứng dụng bảng chỉ ghi khi trường `cap_nhat` hiện tại của tài liệu
còn bằng giá trị đã đọc, khác thì trả `xung_dot` (thường do người dùng vừa bấm nút): đọc lại rồi làm tiếp.
Lệnh ghi chờ ứng dụng bảng xác nhận (mặc định 90 giây). Ứng dụng không chạy thì báo lỗi, không ghi gì.
Hết giờ chờ: lệnh có `--neu-cap-nhat` nằm lại chờ ứng dụng mở lại (ghi muộn vẫn an toàn), lệnh khác được rút để
không ghi đè dữ liệu mới.
"""
import argparse
import base64
import datetime
import json
import os
import re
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


# Trường dài do Agent ghi: không in vào phiên. Trường người dùng ghi (góp ý, ghi chú, trả lời) luôn in đủ.
TRUONG_DAI = ("serp", "outline", "bao_cao", "noi_dung", "thay_doi", "lich_su")
DAU_BO_BOT = "<<BỎ BỚT"
DAI_TOI_DA = 1000  # ký tự: trường ngắn hơn thì in luôn
IN_TOI_DA = 8000  # ký tự: list dài hơn thì phải ghi ra file
COT = {
    "tu_khoa": ("trang_thai", "loai", "file_bai", "draft_id", "khoa_luc", "goi_agent_luc", "agent_nhan_luc",
                "chuyen_cloud_luc", "cap_nhat", "tien_do"),
    "bai_viet": ("file_bai", "vong", "diem", "ket_luan", "cap_nhat"),
    "anh": ("trang_thai", "vong", "ghi_chu", "cap_nhat"),
    "da_xoa": ("trang_thai", "file_bai", "draft_id", "cap_nhat"),
}


def rut_gon(coll, d):
    """Bản để in: thay trường dài bằng một dòng ghi độ dài."""
    kq = {}
    for k, v in d.items():
        n = len(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
        if (k in TRUONG_DAI or (coll == "bai_viet" and k == "ghi_chu")) and n > DAI_TOI_DA:
            v = "%s %d ký tự: lấy đủ bằng --truong %s hoặc --ra <file>>>" % (DAU_BO_BOT, n, k)
        kq[k] = v
    return kq


def con_bo_bot(v):
    """Dữ liệu sắp ghi có chứa dòng rút gọn không (chép từ get rồi ghi lại sẽ mất nội dung thật)."""
    if isinstance(v, dict):
        return any(con_bo_bot(x) for x in v.values())
    if isinstance(v, list):
        return any(con_bo_bot(x) for x in v)
    return isinstance(v, str) and v.startswith(DAU_BO_BOT)


def doc_file_db(path):
    """File db_list, db_query, db_get (as_file) lưu ra: mỗi dòng một tài liệu {id, data, version}. Trả {id: (data, version)}."""
    kq = {}
    if Path(path).is_dir():  # out_dir của ArtifactData list: mỗi tài liệu một file <id>.json
        for f in sorted(Path(path).glob("*.json")):
            try:
                x = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                loi("Không đọc được %s: %s" % (f, e))
            kq[f.stem] = (x["data"], x.get("version")) if isinstance(x.get("data"), dict) else (x, None)
        if not kq:
            loi("Không thấy file .json nào trong %s" % path)
        return kq
    try:
        for i, dong in enumerate(Path(path).read_text(encoding="utf-8").splitlines()):
            if not dong.strip():
                continue
            x = json.loads(dong)
            if isinstance(x, dict) and isinstance(x.get("data"), dict):
                kq[x.get("id") or "dong%d" % (i + 1)] = (x["data"], x.get("version"))
            elif isinstance(x, dict) and x.get("tooLarge"):
                loi("Tài liệu %s quá lớn, file không có dữ liệu: đọc riêng bằng db_get as_file" % x.get("id"))
    except (OSError, ValueError) as e:
        loi("Không đọc được %s (cần file do db_* as_file: true lưu ra): %s" % (path, e))
    if not kq:
        loi("Không thấy tài liệu nào trong %s" % path)
    return kq


def tom_tat(coll, docs, trang_thai):
    """docs: {id: (data, version)}. Mỗi tài liệu một dòng; ảnh đã duyệt, đã loại chỉ đếm theo bài."""
    dem = {}
    for d, _ in docs.values():
        dem[d.get("trang_thai") or "-"] = dem.get(d.get("trang_thai") or "-", 0) + 1
    print("## %s: %d tài liệu%s" % (coll, len(docs), "" if set(dem) <= {"-"} else
                                   " (" + ", ".join("%s %d" % x for x in sorted(dem.items())) + ")"))
    an = 0
    for id_, (d, ver) in sorted(docs.items()):
        tt = d.get("trang_thai")
        if trang_thai and tt not in trang_thai:
            continue
        if coll == "anh" and not trang_thai and tt in ("duyet", "loai_bo"):
            an += 1
            continue
        o = ["v%s" % ver] if ver is not None else []
        for k in COT.get(coll) or [k for k, v in d.items() if not isinstance(v, (dict, list))]:
            v = d.get(k)
            if v in (None, "", [], {}):
                continue
            v = " ".join(str(v).split())
            o.append("%s=%s" % (k, v if len(v) <= 100 else v[:100] + "..."))
        print("- %s | %s" % (id_, " | ".join(o)))
    if an:
        print("(không in %d ảnh duyet, loai_bo; xem bằng --trang-thai)" % an)


BANG_NANG = ("tu_khoa", "bai_viet", "anh", "cham_bai")


def hook():
    """PreToolUse cho công cụ db_* của artifact: chặn đưa nguyên bảng, nguyên bài vào phiên. Thoát 2 là chặn."""
    try:
        vao = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    except ValueError:
        return
    ten = str(vao.get("tool_name") or "").rsplit("__", 1)[-1]
    ti = vao.get("tool_input") or {}
    if ten == "db_write":
        n = len(json.dumps(ti, ensure_ascii=False))
        if n > IN_TOI_DA:
            print("Chặn: lệnh ghi dài %d ký tự làm phình phiên. Để dữ liệu ở file JSON (bai_len_bang.py, outline_len_bang.py --ra, "
                  "cham_len_bang.py ghi sẵn) trong .chay_ngam/, rồi gọi db_write_files với file_path và ifVersion, "
                  "hoặc `python tools/bang.py update|set <collection>/<id> --tu <file>` khi ứng dụng bảng đang mở." % n, file=sys.stderr)
            sys.exit(2)
        return
    if ten not in ("db_list", "db_query", "db_get") or ti.get("as_file"):
        return
    coll = str(ti.get("collection") or ti.get("path") or "").strip("/").split("/")[0]
    if coll in BANG_NANG:
        print("Chặn: đọc `%s` thẳng vào phiên làm phình ngữ cảnh (cả bảng khoảng 150.000 token). Gọi lại đúng lệnh này thêm "
              "`as_file: true`, rồi chạy `python tools/bang.py %s --tu-file <file vừa lưu>`. Ứng dụng bảng đang mở thì chạy "
              "thẳng `python tools/bang.py tom-tat`, không cần --tu-file."
              % (coll, "get " + str(ti.get("path")) if ten == "db_get" else "tom-tat " + coll), file=sys.stderr)
        sys.exit(2)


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


def lay_anh(duong, cho):
    """Ảnh người dùng gửi trên bảng: lưu vào _goc/ (không commit, tự xóa khi đủ ảnh). Ảnh đã tải thì bỏ qua."""
    coll, id_ = tach(duong)
    can_song()
    d = doc_coll(coll).get(id_)
    if d is None:
        loi("Không có tài liệu %s" % duong, 2)
    ds = d.get("anh_gui") or []
    if not ds:
        print("Người dùng chưa gửi ảnh nào cho từ khóa này.")
        return 0
    bai = re.sub(r"\.md$", "", d.get("file_bai") or "")
    if not re.fullmatch(r"[\w-]+", bai):
        loi("Từ khóa chưa có file_bai hợp lệ: %r" % bai)
    goc = ROOT / "anh" / bai / "_goc"
    goc.mkdir(parents=True, exist_ok=True)
    hong = 0
    for i, x in enumerate(ds, 1):
        p = goc / ("nguoi-dung-%02d.jpg" % i)
        if not p.is_file():
            kq = ghi("lay_anh", None, None, None, cho, {"asset_id": x.get("asset_id")}, thoat=False)
            if not kq.get("ok"):
                hong += 1
                print("LỖI ảnh %d (%s): %s" % (i, x.get("ten"), kq.get("loi")))
                continue
            p.write_bytes(base64.b64decode(kq["b64"]))
        print("%s | tên gốc: %s | %sx%s | gửi %s" % (p.relative_to(ROOT).as_posix(), x.get("ten"), x.get("rong"), x.get("cao"), x.get("luc")))
    print("Lời nhắn của người dùng: %s" % (d.get("tra_loi") or "(không có)"))
    return 1 if hong else 0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    sub = ap.add_subparsers(dest="lenh", required=True)
    sub.add_parser("song")
    p = sub.add_parser("list"); p.add_argument("coll", nargs="+"); p.add_argument("--ra"); p.add_argument("--out-dir")
    p = sub.add_parser("get"); p.add_argument("duong"); p.add_argument("--ra"); p.add_argument("--out-dir")
    p.add_argument("--truong"); p.add_argument("--tu-file")
    p = sub.add_parser("tom-tat"); p.add_argument("coll", nargs="*"); p.add_argument("--trang-thai")
    p.add_argument("--tu-file"); p.add_argument("--out-dir")
    sub.add_parser("hook")
    for ten in ("update", "set"):
        p = sub.add_parser(ten); p.add_argument("duong")
        p.add_argument("--json"); p.add_argument("--tu")
        p.add_argument("--neu-cap-nhat"); p.add_argument("--cho", type=int, default=90)
    p = sub.add_parser("delete"); p.add_argument("duong"); p.add_argument("--cho", type=int, default=90)
    p = sub.add_parser("tai-anh"); p.add_argument("file", nargs="+"); p.add_argument("--ra"); p.add_argument("--cho", type=int, default=120)
    p = sub.add_parser("xoa-anh"); p.add_argument("asset_id"); p.add_argument("--cho", type=int, default=90)
    p = sub.add_parser("lay-anh"); p.add_argument("duong"); p.add_argument("--cho", type=int, default=120)
    a = ap.parse_args()

    if a.lenh == "hook":
        sys.stderr.reconfigure(encoding="utf-8")
        hook()
        return
    if a.lenh == "tom-tat":
        tt = [x.strip() for x in (a.trang_thai or "").split(",") if x.strip()]
        colls = a.coll or ["tu_khoa", "anh", "yeu_cau", "da_xoa"]
        if a.tu_file and len(a.coll) != 1:
            loi("--tu-file cần đúng một tên collection")
        if not a.tu_file:
            can_song()
        for c in colls:
            docs = doc_file_db(a.tu_file) if a.tu_file else {i: (d, None) for i, d in doc_coll(c).items()}
            tom_tat(c, docs, tt)
            if a.out_dir:
                xuat(a.out_dir, c, {i: d for i, (d, _) in docs.items()})
        return
    if a.lenh == "lay-anh":
        sys.exit(lay_anh(a.duong, a.cho))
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
        kq = doc_coll(a.coll[0]) if len(a.coll) == 1 else {c: doc_coll(c) for c in a.coll}
        n = len(json.dumps(kq, ensure_ascii=False))
        if not a.ra and n > IN_TOI_DA:
            loi("Dữ liệu dài %d ký tự, in ra làm phình phiên. Dùng `tom-tat %s`, hoặc thêm --ra <file>, --out-dir <thư mục>"
                % (n, " ".join(a.coll)))
        in_ra(kq, a.ra)
        return
    if a.lenh == "get":
        coll, id_ = tach(a.duong)
        if a.tu_file:
            docs = doc_file_db(a.tu_file)
            d, ver = docs.get(id_) or (next(iter(docs.values())) if list(docs) == ["dong1"] else (None, None))
            if d is not None and ver is not None:
                print("version: %s" % ver)
        else:
            can_song()
            d = doc_coll(coll).get(id_)
        if d is None:
            loi("Không có tài liệu %s" % a.duong, 2)
        if a.out_dir:
            p_ = Path(a.out_dir) / coll
            p_.mkdir(parents=True, exist_ok=True)
            (p_ / (id_ + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            print("Đã ghi %s" % (p_ / (id_ + ".json")))
            return
        if a.truong:
            d = {k: d.get(k) for k in (x.strip() for x in a.truong.split(",")) if k}
        elif not a.ra:
            d = rut_gon(coll, d)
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
    if con_bo_bot(data):
        loi("Dữ liệu ghi còn dòng '%s ...' của lệnh get rút gọn: bỏ trường đó, hoặc lấy đủ bằng get --ra" % DAU_BO_BOT)
    ghi(a.lenh, a.duong, data, a.neu_cap_nhat, a.cho)


if __name__ == "__main__":
    main()

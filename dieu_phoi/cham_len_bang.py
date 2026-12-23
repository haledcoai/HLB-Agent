"""Gộp kết quả `tools/phieu_duyet.py xuat` thành một tài liệu cho tab Lịch sử chấm điểm trên Bảng điều phối HLB.

Dùng: python tools/phieu_duyet.py xuat && python dieu_phoi/cham_len_bang.py > /tmp/cham.json
Sau đó ArtifactData "set" collection cham_bai, doc_id tong_hop, file_path = file JSON.
"""
import datetime
import json
import pathlib
import sys

goc = pathlib.Path(__file__).resolve().parent.parent / ".danh_gia" / "xuat"
out = {}
for ten in ("cham", "van_de", "bac_bo", "tieu_chi"):
    f = goc / f"{ten}.json"
    out[ten] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
# Một tài liệu trên bảng tối đa 256 KB. Tab Lịch sử chấm (topIssues) đếm van_de theo nhan, chỉ lấy mo_ta và
# ten_tieu_chi ở lần đầu của mỗi nhan, nên các lần sau chỉ gửi nhan, muc, bai. Bản đủ nằm ở .danh_gia/xuat.
da_co, gon = set(), []
for v in out["van_de"]:
    truong = ("nhan", "muc", "bai") if v["nhan"] in da_co else ("nhan", "muc", "bai", "mo_ta", "ten_tieu_chi")
    da_co.add(v["nhan"])
    gon.append({k: v[k] for k in truong if k in v})
out["van_de"] = gon
out["cap_nhat"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).isoformat(timespec="seconds")
sys.stdout.reconfigure(encoding="utf-8")  # Windows mặc định cp1252, chữ Việt làm script lỗi
json.dump(out, sys.stdout, ensure_ascii=False)

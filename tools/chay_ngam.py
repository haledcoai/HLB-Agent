"""Chạy ngầm một lượt điều phối trên máy (người dùng chốt 15/12/2026).

Bảng điều phối cài thành ứng dụng Windows gọi script này khi có việc ở chế độ Máy,
để người dùng không phải gõ "chạy lượt điều phối" trong Claude Code.

Cách dùng:
  python tools/chay_ngam.py goi        # mở một lượt chạy ngầm (tách khỏi cửa sổ gọi), trả về ngay
  python tools/chay_ngam.py trang-thai # in JSON: đang chạy hay không, lượt cuối, file nhật ký
  python tools/chay_ngam.py chay       # chạy lượt ngay trong cửa sổ này
  Thêm --thu vào goi hoặc chay: thay Claude bằng lệnh chờ 20 giây, để thử khóa và việc tách tiến trình.

Khóa `.chay_ngam/khoa.json` chống mở hai lượt cùng lúc. Nhật ký mỗi lượt ở `.chay_ngam/nhat_ky/`.
Phiên chạy ngầm không có người bấm Allow: chạy ở chế độ quyền auto như phiên trong ứng dụng (người dùng chốt
15/12/2026, vì chế độ acceptEdits từ chối việc ghi Bảng điều phối); công cụ trong CONG_CU được duyệt sẵn,
việc khác do bộ kiểm tra của chế độ auto quyết định, việc bị từ chối ghi trong nhật ký. Lượt chạy đặt sẵn
PYTHONIOENCODING=utf-8 nên agent gọi python không cần tiền tố biến môi trường. Hook trong .claude/settings.json vẫn chạy như phiên thường.
"""
import csv
import datetime
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THU_MUC = ROOT / ".chay_ngam"
KHOA = THU_MUC / "khoa.json"
CUOI = THU_MUC / "luot_cuoi.json"
NHAT_KY = THU_MUC / "nhat_ky"
HAN_GIO = 4  # lượt chạy quá 4 giờ thì dừng và coi khóa là cũ
LENH = ("chạy lượt điều phối. Đây là lượt chạy ngầm trên máy: phiên không có ArtifactData, đọc và ghi Bảng điều phối "
        "bằng `python tools/bang.py` (tom-tat, get, list --out-dir, update, set, delete; --neu-cap-nhat thay if_version), "
        "xem DIEU_PHOI.md mục 'Lượt chạy ngầm trên máy'. Không bảo người dùng chuyển sang cloud.")

CONG_CU = [
    "Agent", "Task", "Read", "Grep", "Glob", "Write", "Edit", "MultiEdit",
    "WebFetch", "WebSearch", "Artifact", "ArtifactData", "ArtifactComments", "TodoWrite",
    "Bash(git:*)", "Bash(python:*)", "Bash(python3:*)", "Bash(py:*)",
    "Bash(TZ=UTC-7 date:*)", "Bash(date:*)", "Bash(ls:*)", "Bash(cat:*)", "Bash(head:*)",
    "Bash(tail:*)", "Bash(wc:*)", "Bash(grep:*)", "Bash(sed -n:*)", "Bash(mkdir:*)", "Bash(cd:*)",
    "Bash(echo:*)", "Bash(sha256sum:*)", "Bash(yt-dlp:*)",
    "PowerShell(git:*)", "PowerShell(python:*)", "PowerShell(py:*)", "PowerShell(Get-Date:*)",
    "PowerShell(Get-ChildItem:*)", "PowerShell(Get-Content:*)", "PowerShell(Test-Path:*)",
]


def gio_vn():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).isoformat(timespec="seconds")


def tim_claude():
    for p in (shutil.which("claude"), str(Path.home() / ".local" / "bin" / "claude.exe")):
        if p and Path(p).exists():
            return p
    sys.exit("Không tìm thấy claude.exe (cần Claude Code CLI ở ~/.local/bin hoặc trong PATH)")


def pid_con_song(pid):
    if not pid:
        return False
    if os.name == "nt":
        r = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid, "/FO", "CSV", "/NH"], capture_output=True, text=True,
                           errors="replace", creationflags=0x08000000)
        # Cot 1 la ten tien trinh, cot 2 la PID. Doi ca ten: PID cua luot da chet co the duoc cap cho chuong trinh khac
        return any(len(c) > 1 and c[1] == str(pid) and c[0].lower().startswith("python")
                   for c in csv.reader(r.stdout.splitlines()))
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def doc_json(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def khoa_hieu_luc():
    k = doc_json(KHOA)
    if not k:
        # File khoa rong hoac hong (mat dien luc dang ghi): khong bo thi moi luot sau deu bao "dang co luot chay".
        # Cho 60 giay de khong xoa khoa luot khac vua tao, chua kip ghi noi dung
        try:
            if time.time() - KHOA.stat().st_mtime > 60:
                KHOA.unlink()
        except OSError:
            pass
        return None
    try:
        bat_dau = datetime.datetime.fromisoformat(k["luc"])
        qua_han = datetime.datetime.now(bat_dau.tzinfo) - bat_dau > datetime.timedelta(hours=HAN_GIO)
    except Exception:
        qua_han = True
    if qua_han or not pid_con_song(k.get("pid")):
        if doc_json(KHOA) == k:  # luot khac co the vua thay khoa cu bang khoa cua no
            KHOA.unlink(missing_ok=True)
        return None
    return k


def bo_khoa(cua_minh):
    """Xoa khoa khi con la khoa cua luot nay: luot chay qua han co the da bi luot moi thay khoa."""
    if doc_json(KHOA) == cua_minh:
        KHOA.unlink(missing_ok=True)


def trang_thai(_args):
    print(json.dumps({"dang_chay": khoa_hieu_luc(), "luot_cuoi": doc_json(CUOI)}, ensure_ascii=False))


def goi(args):
    """Mở lượt chạy tách hẳn khỏi tiến trình gọi, để đóng ứng dụng bảng không làm dừng lượt."""
    if khoa_hieu_luc():
        print(json.dumps({"ket_qua": "dang_chay"}))
        return
    co = 0x00000008 | 0x00000200 | 0x08000000  # DETACHED_PROCESS, NEW_PROCESS_GROUP, CREATE_NO_WINDOW
    lenh = [sys.executable, str(Path(__file__).resolve()), "chay"] + (["--thu"] if "--thu" in args else [])
    kw = dict(cwd=str(ROOT), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
    if os.name == "nt":
        try:
            subprocess.Popen(lenh, creationflags=co | 0x01000000, **kw)  # thử thoát job của ứng dụng gọi
        except OSError:
            subprocess.Popen(lenh, creationflags=co, **kw)
    else:
        subprocess.Popen(lenh, start_new_session=True, **kw)
    print(json.dumps({"ket_qua": "da_goi"}))


def chay(args):
    THU_MUC.mkdir(exist_ok=True)
    NHAT_KY.mkdir(exist_ok=True)
    if khoa_hieu_luc():
        print("Đang có lượt chạy, bỏ qua.")
        return
    luc = gio_vn()
    file_nk = NHAT_KY / (luc[:19].replace(":", "-") + ".log")
    # Tao file khoa nguyen tu (O_EXCL): hai luot goi sat nhau thi chi mot luot tao duoc, luot kia bo qua
    try:
        fd = os.open(KHOA, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        print("Đang có lượt chạy, bỏ qua.")
        return
    cua_minh = {"pid": os.getpid(), "luc": luc, "nhat_ky": file_nk.relative_to(ROOT).as_posix()}
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(json.dumps(cua_minh))
    ma = None
    try:
        with open(file_nk, "w", encoding="utf-8") as f:
            f.write("Bắt đầu %s\n" % luc)
            f.flush()
            lenh = [sys.executable, "-c", "import time; time.sleep(20); print('thu xong')"] if "--thu" in args else [tim_claude(), "-p", LENH, "--permission-mode", "auto",
                    "--allowedTools", ",".join(CONG_CU), "--output-format", "stream-json", "--verbose"]
            try:
                r = subprocess.run(lenh, cwd=str(ROOT), env={**os.environ, "PYTHONIOENCODING": "utf-8"}, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT,
                                   timeout=HAN_GIO * 3600, creationflags=0x08000000 if os.name == "nt" else 0)
                ma = r.returncode
            except subprocess.TimeoutExpired:
                ma = "het_gio"
            f.write("\nKết thúc %s, mã %s\n" % (gio_vn(), ma))
    finally:
        CUOI.write_text(json.dumps({"bat_dau": luc, "ket_thuc": gio_vn(), "ma": ma,
                                    "nhat_ky": file_nk.relative_to(ROOT).as_posix()}, ensure_ascii=False), encoding="utf-8")
        bo_khoa(cua_minh)
    # Xóa nhật ký cũ, giữ 30 lượt gần nhất
    for cu in sorted(NHAT_KY.glob("*.log"))[:-30]:
        cu.unlink(missing_ok=True)


if __name__ == "__main__":
    viec = {"goi": goi, "chay": chay, "trang-thai": trang_thai}
    if len(sys.argv) < 2 or sys.argv[1] not in viec:
        sys.exit(__doc__)
    viec[sys.argv[1]](sys.argv[2:])

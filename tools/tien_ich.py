"""Ham dung chung cho cac script: sua file JSON trang thai an toan khi chay song song, doc bien moi truong tren Windows."""
import contextlib
import datetime
import json
import os
import sys
import time

CHO_KHOA = 5  # giay; khoa cu hon muc nay la cua tien trinh da chet


def bien_moi_truong(ten):
    """os.environ, thieu thi doc bien nguoi dung trong registry Windows (them bien khi ung dung dang mo thi
    tien trinh con chua thay trong os.environ). Khong co thi tra None."""
    gia_tri = os.environ.get(ten)
    if gia_tri or sys.platform != "win32":
        return gia_tri
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, ten)[0] or None
    except OSError:
        return None


def bay_gio():
    """Gio Viet Nam co mui gio (+07:00), giong nhau tren may va tren cloud (cloud chay gio UTC)."""
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))


def doc_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _thu_lai(viec):
    """Windows tu choi thay/xoa file khi tien trinh khac dang mo: thu lai trong giay lat."""
    for _ in range(50):
        try:
            return viec()
        except PermissionError:
            time.sleep(0.02)
    return viec()


def ghi_json(path, obj):
    """Ghi JSON qua file tam roi thay the: tien trinh chet giua chung khong de lai file ghi do."""
    path = str(path)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tam = "%s.%d.tmp" % (path, os.getpid())
    with open(tam, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    _thu_lai(lambda: os.replace(tam, path))


@contextlib.contextmanager
def sua_json(path):
    """with sua_json(p) as state: sua state. Khoa file trong luc doc-sua-ghi, ghi qua file tam roi thay the,
    de tien trinh song song khong mat du lieu cua nhau va khong doc phai file ghi do."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    khoa = path + ".lock"
    han = time.monotonic() + CHO_KHOA * 2
    while True:
        try:
            os.close(os.open(khoa, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except (FileExistsError, PermissionError):
            if time.monotonic() > han:
                raise TimeoutError("Không lấy được khóa %s" % khoa)
            with contextlib.suppress(OSError):
                if time.time() - os.path.getmtime(khoa) > CHO_KHOA:
                    os.remove(khoa)
            time.sleep(0.02)
    try:
        state = doc_json(path)
        yield state
        ghi_json(path, state)
    finally:
        with contextlib.suppress(OSError):
            _thu_lai(lambda: os.remove(khoa))

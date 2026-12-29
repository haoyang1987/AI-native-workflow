"""Local-only P1 destinations. Do not probe a UNC destination for writability."""
import json
import os
import stat
import tempfile
from pathlib import Path

from . import config as C


def reparse(st):
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def local_path(value, cfg):
    if C.is_placeholder(value):
        raise ValueError("本机路径为空或仍为占位符")
    raw = str(value).strip().strip('"')
    if raw.replace("/", "\\").startswith("\\\\"):
        raise ValueError("拒绝 UNC 网络路径：" + raw)
    p = Path(raw).expanduser()
    if ".." in p.parts:
        raise ValueError("本机路径不能含 ..，请指定规范路径")
    p = Path(os.path.abspath(p))
    if os.name == "nt":
        import ctypes
        if len(p.drive) != 2 or ctypes.windll.kernel32.GetDriveTypeW(p.anchor) not in (2, 3, 6):
            raise ValueError("拒绝网络盘或无法确认的本机盘：" + str(p))
        if any(":" in part or part.endswith((" ", ".")) for part in p.parts[1:]) or p.is_reserved():
            raise ValueError("无效的本机路径：" + str(p))
    net, why = C.is_network_path(p, cfg)
    if net:
        raise ValueError("拒绝 NAS 或网络路径（%s）：%s" % (why, p))
    for part in [*reversed(p.parents), p]:
        try:
            st = part.lstat()
        except FileNotFoundError:
            break
        if reparse(st):
            raise ValueError("本机路径不能经过符号链接或重解析点：" + str(part))
        if part == p and stat.S_ISREG(st.st_mode) and st.st_nlink != 1:
            raise ValueError("拒绝写入硬链接：" + str(p))
    real = p.resolve()
    net, why = C.is_network_path(real, cfg)
    if net:
        raise ValueError("拒绝 NAS 或网络路径（%s）：%s" % (why, real))
    return real


def atomic_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8", newline="\n")
    try:
        with tmp:
            json.dump(data, tmp, ensure_ascii=False, indent=2)
            tmp.write("\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)

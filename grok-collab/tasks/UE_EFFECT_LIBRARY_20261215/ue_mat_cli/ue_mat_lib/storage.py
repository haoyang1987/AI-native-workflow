"""Pull into a unique local directory. Clean only an unchanged registered tree."""
import json
import os
import re
import shutil
import stat
import subprocess
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath

from . import archives as A, assets, config as C
from .local import atomic_json, local_path, reparse

REGISTRY = "ue-mat.pull.v1"
PREFIX = "ue-mat-"


def safe_name(name):
    parts = name.replace("\\", "/").removesuffix("/").split("/")
    for part in parts:
        if (not part or part.endswith((".", " ")) or re.search(r'[<>:"|?*\x00-\x1f]', part)
                or PureWindowsPath(part).is_reserved()):
            raise ValueError("危险或无效的包内路径：" + repr(name))
    return "/".join(parts)


def members(path, exe):
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as z:
            for item in z.infolist():
                if item.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED,
                                               zipfile.ZIP_BZIP2, zipfile.ZIP_LZMA):
                    raise ValueError("当前 Python 不支持 ZIP 压缩方式 %d" % item.compress_type)
                yield A.zip_member(item)
    else:
        yield from A.list_external(path, exe)


def layout(path, exe):
    """Use the same path semantics for preflight and extraction, including case aliases."""
    expected = {}
    aliases = {}
    for m in members(path, exe):
        name = safe_name(m.name)
        if m.unsafe or m.encrypted or m.size < 0 or (m.directory and m.size):
            raise ValueError("拒绝链接、加密、分卷或异常条目：" + name)
        parts = name.split("/")
        for i in range(1, len(parts) + 1):
            key = "/".join(parts[:i])
            size = None if i < len(parts) or m.directory else m.size
            lower = key.casefold()
            if lower in aliases and (key != aliases[lower] or size is not None or expected[key] is not None):
                raise ValueError("包内路径重复或大小写冲突：" + key)
            aliases[lower] = key
            expected[key] = size
    if not expected:
        raise ValueError("空归档不能拉取")
    return expected


def extract(path, dest, exe):
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as z:
            for info in z.infolist():
                m = A.zip_member(info)
                target = dest / safe_name(m.name)
                if m.directory:
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with z.open(info) as src, target.open("xb") as out:
                    shutil.copyfileobj(src, out, length=1024*1024)
    else:
        cmd = [A.seven_zip(exe), "x", "-aos", "-p-", "-spd", "-o" + str(dest), "--", str(path)]
        result = subprocess.run(cmd, cwd=dest, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                stderr=subprocess.PIPE)
        if result.returncode:
            raise ValueError("本机 7z 解压失败，退出码 %s" % result.returncode)


def identity(p):
    st = p.lstat()
    if reparse(st) or not (stat.S_ISDIR(st.st_mode) or stat.S_ISREG(st.st_mode)):
        raise ValueError("临时副本包含链接或异常条目：" + str(p))
    if stat.S_ISDIR(st.st_mode):
        return [st.st_dev, st.st_ino, None, None]
    if st.st_nlink != 1:
        raise ValueError("临时副本包含硬链接：" + str(p))
    return [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns]


def snapshot(root):
    found = {}
    def walk(p):
        key = p.relative_to(root).as_posix()
        ident = identity(p)
        found[key] = ident
        if ident[2] is None:
            for child in p.iterdir():
                walk(child)
    walk(root)
    return found


def check_space(base, required):
    probe = base
    while not probe.exists() and probe != probe.parent:
        probe = probe.parent
    free = shutil.disk_usage(probe).free
    print("required_bytes=%d free_bytes=%d enough=%s" % (required, free, free >= required))
    if free < required:
        raise ValueError("本机剩余空间不足")


def pull(a, cfg, base):
    src, row = assets.selected_source(a, cfg)
    exe = C.pick(a.seven_zip, cfg, "seven_zip_path")
    expected = layout(src, exe)
    raw_size = sum(n or 0 for n in expected.values())
    if raw_size != row["uncompressed_bytes"]:
        raise ValueError("解压后大小与索引不一致，请刷新清单")
    uid = uuid.uuid4().hex
    root = local_path(base / (PREFIX + uid), cfg)
    reg = root.with_suffix(".json")
    copy = root / "archive" / safe_name(src.name)
    dest = root / "project"
    print("source=%s\ncopy=%s\nextract=%s\ncompressed_bytes=%s uncompressed_bytes=%s" %
          (src, copy, dest, row["size_bytes"], raw_size))
    # Allow for allocation units, registry metadata and the directories themselves.
    need = raw_size + len(expected) * 8192 + 1024*1024
    check_space(base, row["size_bytes"] + need)
    if a.dry_run:
        print("dry-run 结束，未复制、解压或登记")
        return 0
    base.mkdir(parents=True, exist_ok=True)
    local_path(base, cfg)
    root.mkdir()
    try:
        copy.parent.mkdir()
        with src.open("rb") as f, copy.open("xb") as out:
            shutil.copyfileobj(f, out, length=4*1024*1024)
        if (copy.stat().st_size != row["size_bytes"] or src.stat().st_mtime_ns != row["mtime_ns"]
                or layout(copy, exe) != expected):
            raise ValueError("本机副本与源清单不一致")
        check_space(base, need)
        dest.mkdir()
        extract(copy, dest, exe)
        files = snapshot(root)
        wanted = {".": None, "project": None, "archive": None, "archive/" + src.name: row["size_bytes"]}
        wanted.update({"project/" + k: v for k, v in expected.items()})
        if {k: v[2] for k, v in files.items()} != wanted:
            raise ValueError("本机解压结果与包内路径或文件大小不一致")
        record = dict(schema=REGISTRY, id=uid, directory=str(root), source=row["relative_path"],
                      created=datetime.now(timezone.utc).isoformat(), files=files)
        atomic_json(reg, record)
    except (Exception, KeyboardInterrupt):
        # Do not recursively delete a tree if identity/ownership is uncertain.
        print("拉取未完成，请检查本机未登记目录：" + str(root))
        raise
    print("id=%s\nregistry=%s\nregistered_entries=%d" % (uid, reg, len(files)))
    return 0


def registrations(base, cfg, a):
    if any(v is not None and not v.strip() for v in (a.id, a.kit, a.path)):
        raise ValueError("拒绝清理：筛选条件不能为空")
    if a.path and not Path(a.path).is_absolute():
        raise ValueError("--path 必须是已登记副本的绝对路径")
    target = local_path(a.path, cfg) if a.path else None
    matches = []
    if base.is_dir():
        for reg in sorted(base.glob(PREFIX + "*.json")):
            if not re.fullmatch(PREFIX + "[0-9a-f]{32}", reg.stem):
                continue
            uid = reg.stem[len(PREFIX):]
            root = reg.with_suffix("")
            if (a.id and uid != a.id) or (target and root != target):
                continue
            local_path(reg, cfg)
            registration_id = identity(reg)
            record = json.loads(reg.read_text(encoding="utf-8-sig"))
            if (not isinstance(record, dict) or record.get("schema") != REGISTRY or record.get("id") != uid
                    or record.get("directory") != str(root) or not isinstance(record.get("source"), str)
                    or not isinstance(record.get("files"), dict) or not {".", "archive", "project"} <= record["files"].keys()):
                raise ValueError("登记文件无效：" + str(reg))
            if assets.match_kit(record["source"], a.kit):
                matches.append((root, reg, record, registration_id))
    if not matches:
        raise ValueError("拒绝清理：未登记或没有匹配的本机临时副本")
    return matches


def clean(a, cfg, base):
    matches = registrations(base, cfg, a)
    for root, reg, record, _ in matches:
        print("%s\t%s\t%s" % (record["id"], record["source"], root))
    if len(matches) != 1 and not a.dry_run:
        raise ValueError("存在多份登记，请用 --id 选择一个")
    for root, reg, record, registration_id in matches:
        local_path(root, cfg)
        files = snapshot(root)
        if files != record["files"] or identity(reg) != registration_id:
            raise ValueError("拒绝清理：目录存在未登记、已改动或缺失的条目：" + str(root))
        if a.dry_run:
            print("dry-run 将清理 %d 项和登记文件 %s" % (len(files), reg))
            for rel in sorted(files):
                print(root / rel)
            continue
        # All paths below come from a fresh walk, never from caller-supplied JSON keys.
        for rel in sorted(files, key=lambda s: len(Path(s).parts), reverse=True):
            path = root / rel
            if identity(path) != files[rel]:
                raise ValueError("清理期间文件身份已变，停止：" + str(path))
            if files[rel][2] is None:
                path.rmdir()
            else:
                if os.name == "nt" and path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
                    path.chmod(stat.S_IWRITE)
                path.unlink()
        if identity(reg) != registration_id:
            raise ValueError("清理期间登记发生变化，保留登记文件")
        reg.unlink()
        print("已清理 %d 项及登记文件" % len(files))
    return 0

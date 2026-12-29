"""Read central directories only, except for small ZIP version descriptors."""
import csv
import json
import os
import re
import shutil
import stat
import subprocess
import tempfile
import time
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple

EXTENSIONS = (".zip", ".rar", ".7z")
TYPES = ("ue_project", "post_production", "non_ue_asset", "unknown")
INDEX = "koa_archive_index.json"
SCENE = re.compile(r"^(?:maps?|levels?|worlds?|scenes?|environments?|env|landscapes?|locations?|stages?)(?:[_ -]|\d|$)|场景|地图|关卡|环境", re.I)
ACTOR = re.compile(r"^(?:characters?|chars?|heroes|hero|npcs?|units?|soldiers?|monsters?|creatures?|enemies|enemy|avatars?|players?|roles?)(?:[_ -]|\d|$)|角色|人物|英雄|士兵|怪物", re.I)


class Member(NamedTuple):
    name: str
    size: int
    directory: bool
    unsafe: bool
    encrypted: bool


def seven_zip(configured=None):
    if configured:
        exe = Path(configured).expanduser()
        if exe.is_file():
            return str(exe.absolute())
        raise ValueError("找不到配置的 7-Zip 可执行文件")
    for name in ("7z", "7zz", "7za"):
        exe = shutil.which(name)
        if exe:
            return exe
    for key in ("ProgramFiles", "ProgramFiles(x86)"):
        if os.environ.get(key):
            exe = Path(os.environ[key]) / "7-Zip" / "7z.exe"
            if exe.is_file():
                return str(exe)
    raise ValueError("未找到 7-Zip，请配置 seven_zip_path 或 --seven-zip")


def unrar():
    exe = shutil.which("unrar")
    if exe:
        return exe
    for key in ("ProgramFiles", "ProgramFiles(x86)"):
        if os.environ.get(key):
            exe = Path(os.environ[key]) / "WinRAR" / "UnRAR.exe"
            if exe.is_file():
                return str(exe)


def rar_listing(path, exe):
    cmd = [exe, "lt", "-cfg-", "-p-", "-c-", "-scfr", "--", str(path.absolute())]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, timeout=300)
    text = p.stdout.decode("utf-8", "replace").replace("\r", "")
    if p.returncode:
        detail = p.stderr.decode("utf-8", "replace").strip() or text[-400:]
        raise ValueError("UnRAR lt exit=%d: %s" % (p.returncode, detail[:500]))
    if not re.search(r"(?mi)^\s*(?:Details|详细资料):\s*RAR", text):
        raise NotImplementedError("UnRAR lt 无法识别包头或输出语言：" + text[-300:])
    if re.search(r"(?mi)^\s*(?:Details|详细资料):.*(?:volume|分卷)", text):
        raise ValueError("UnRAR lt: 分卷归档，单包清单不完整")
    for block in text.strip().split("\n\n")[1:]:
        if not block.strip():
            continue
        fields = {}
        for line in block.strip().splitlines():
            k, sep, v = line.strip().partition(": ")
            if sep:
                fields[k.strip()] = v
        name = fields.get("名称", fields.get("Name"))
        kind = fields.get("类型", fields.get("Type", "")).casefold()
        directory = kind in ("目录", "directory", "folder")
        size = fields.get("大小", fields.get("Size", "0" if directory else ""))
        if not name or not size.isdigit():
            raise NotImplementedError("UnRAR lt 条目不完整或语言不支持")
        flags = fields.get("标志", fields.get("Flags", "")).lower()
        yield Member(name, int(size), directory, not directory and kind not in ("文件", "file"),
                     "加密" in flags or "encrypted" in flags)


def list_external(path, exe):
    # No shell, no interactive password prompt, no extraction or testing command.
    cmd = [seven_zip(exe), "l", "-slt", "-sccUTF-8", "-p-", "-spd", "--", str(path.absolute())]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, timeout=300)
    data = p.stdout.decode("utf-8", "replace").replace("\r", "")
    header, marker, body = data.partition("\n----------\n")
    if p.returncode or not marker:
        detail = p.stderr.decode("utf-8", "replace").strip() or header[-500:]
        raise ValueError("7z l exit=%d: %s" % (p.returncode, detail[:600]))
    if re.search(r"^(?:Multivolume = \+|Volumes = (?!1$)\d+)", header, re.M):
        raise ValueError("7z l: 分卷归档，无法将清单归属于单个包")
    for block in body.strip("\n").split("\n\n"):
        if not block:
            continue
        fields = {}
        for line in block.split("\n"):
            k, sep, v = line.partition(" = ")
            if not sep or k in fields:
                raise ValueError("无法安全解析 7z l 条目")
            fields[k] = v
        if "Path" not in fields or not fields.get("Size", "").isdigit():
            raise ValueError("7z l 条目缺路径或大小")
        attrs = fields.get("Attributes", "")
        isdir = fields.get("Folder") == "+" or attrs.startswith("D")
        unsafe = any(fields.get(k) for k in ("Symbolic Link", "Hard Link", "Copy Link", "Reparse Point"))
        unsafe |= any(fields.get(k) == "+" for k in ("Alternate Stream", "Split Before", "Split After"))
        unsafe |= bool(re.search(r"(?:^| )l[rwx-]{9}", attrs)) or "\ufffd" in fields["Path"]
        yield Member(fields["Path"], int(fields["Size"]), isdir, unsafe, fields.get("Encrypted") == "+")


def zip_member(i):
    name = i.orig_filename
    if not i.flag_bits & 0x800 and not name.isascii():
        # Legacy simplified Chinese Windows ZIP writers often omit the UTF-8 flag.
        raw = name.encode("cp437")
        for codec in ("utf-8", "gbk"):
            try:
                name = raw.decode(codec)
                break
            except UnicodeError:
                continue
    kind = stat.S_IFMT(i.external_attr >> 16)
    unsafe = kind not in (0, stat.S_IFREG, stat.S_IFDIR) or bool(i.external_attr & 0x400)
    return Member(name, i.file_size, i.is_dir() or name.endswith("\\"), unsafe, bool(i.flag_bits & 1))


def zip_listing(z, versions):
    for item in z.infolist():
        m = zip_member(item)
        lower = m.name.replace("\\", "/").lower()
        if (lower.endswith((".uproject", "/build.version")) or lower == "build.version") and (
                0 < m.size <= 65536 and item.compress_size <= 131072 and not m.encrypted and not m.unsafe):
            try:
                with z.open(item) as stream:
                    desc = json.loads(stream.read(65537).decode("utf-8-sig"))
                if isinstance(desc, dict):
                    ver = desc.get("EngineAssociation")
                    if not ver and all(k in desc for k in ("MajorVersion", "MinorVersion")):
                        ver = "%s.%s" % (desc["MajorVersion"], desc["MinorVersion"])
                    if isinstance(ver, str) and ver.strip():
                        versions.add(ver.strip()[:128])
            except (ValueError, RuntimeError, OSError, zipfile.BadZipFile, EOFError):
                pass
        yield m


def classify(members):
    projects, post, folders = [], set(), set()
    total = count = encrypted = 0
    for m in members:
        count += 1
        total += m.size
        encrypted += int(m.encrypted)
        name = m.name.replace("\\", "/").rstrip("/")
        if not m.directory:
            lower = name.lower()
            if lower.endswith(".uproject"):
                projects.append(name)
            if lower.endswith((".aep", ".aepx", ".prproj", ".aet", ".aetx")):
                post.add(lower.rsplit(".", 1)[1])
            name = name.rpartition("/")[0]
        while name and name not in folders:
            folders.add(name)
            name = name.rpartition("/")[0]
    by_lower = {s.casefold() for s in folders}
    roots = sorted(d for d in folders if d.rsplit("/", 1)[-1].lower() == "content"
                   and (d[:-7] + "config").casefold() in by_lower)
    if projects:
        kind, reason = "ue_project", ".uproject × %d" % len(projects)
    elif roots:
        kind, reason = "ue_project", "同级 Content/ + Config/，例如 " + roots[0]
    elif post:
        kind, reason = "post_production", " / ".join("." + s for s in sorted(post))
    elif count:
        kind, reason = "non_ue_asset", "清单未见 UE 工程结构或 AE/PR 工程文件"
    else:
        kind, reason = "unknown", "空清单"
    def hints(pattern):
        candidates = [s for s in folders if pattern.search(s.rsplit("/", 1)[-1])]
        return sorted(candidates, key=lambda s: ("/content/" not in ("/" + s.lower()), s.count("/"), s))[:24]
    return dict(entry_count=count, uncompressed_bytes=total, encrypted_entries=encrypted, type=kind,
                basis=reason, uprojects=sorted(projects), scenes=hints(SCENE), characters=hints(ACTOR))


def linked(st):
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def inventory(root):
    rows, top = [], []
    def walk(folder):
        with os.scandir(folder) as it:
            entries = sorted(it, key=lambda e: e.name)
        for ent in entries:
            path = Path(ent.path)
            rel = path.relative_to(root)
            st = ent.stat(follow_symlinks=False)
            ext = path.suffix.lower()
            if linked(st):
                skip = "link_or_reparse"
            elif stat.S_ISDIR(st.st_mode):
                if folder == root:
                    top.append(ent.name)
                walk(path)
                continue
            elif not stat.S_ISREG(st.st_mode):
                skip = "not_regular"
            elif ext in (".temp", ".crdownload", ".part", ".tmp", ".download"):
                skip = "incomplete"
            else:
                skip = "" if ext in EXTENSIONS else "other_file"
            rows.append(dict(relative_path=rel.as_posix(), top_dir=rel.parts[0] if len(rel.parts)>1 else "",
                             filename=ent.name, extension=ext, size_bytes=st.st_size, mtime_ns=st.st_mtime_ns,
                             modified=datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(),
                             status="skipped" if skip else "pending", error=skip))
    walk(root)
    return top, rows


def inspect(root, record, exe=None):
    row = dict(record, entry_count=None, uncompressed_bytes=None, encrypted_entries=None,
               type="unknown", basis="", ue_versions=[], uprojects=[], scenes=[], characters=[])
    path = root / row["relative_path"]
    try:
        versions = set()
        if row["extension"] == ".zip":
            with zipfile.ZipFile(path, "r") as z:
                result = classify(zip_listing(z, versions))
        elif row["extension"] == ".rar" and (rar := unrar()):
            try:
                result = classify(rar_listing(path, rar))
            except NotImplementedError:
                result = classify(list_external(path, exe))
        else:
            result = classify(list_external(path, exe))
        now = path.stat()
        if (now.st_size, now.st_mtime_ns) != (row["size_bytes"], row["mtime_ns"]):
            raise ValueError("扫描时大小或修改时间变化，请刷新")
        row.update(result, ue_versions=sorted(versions), status="ok", error="")
    except Exception as exc:
        row.update(status="failed", error="%s: %s" % (type(exc).__name__, str(exc)[:700]), basis="清单未读完，不判定")
    return row


def generate(root, exe=None, jobs=4, previous=None):
    start = time.monotonic()
    top, files = inventory(root)
    skipped = [r for r in files if r["status"] == "skipped"]
    records = [r for r in files if r["status"] != "skipped"]
    old = {}
    if previous and previous.get("source") == str(root) and previous.get("schema") == 1:
        old = {r["relative_path"]: r for r in previous["archives"] if r["status"] == "ok"}
    def scan(r):
        match = old.get(r["relative_path"], {})
        if all(match.get(k) == r[k] for k in ("size_bytes", "mtime_ns")):
            return match
        return inspect(root, r, exe)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        rows = list(pool.map(scan, records))
    summary = dict(top_directories=len(top), archive_count=len(rows), archive_bytes=sum(r["size_bytes"] for r in rows),
                   extensions=dict(Counter(r["extension"] for r in rows)), types=dict(Counter(r["type"] for r in rows)),
                   failed=sum(r["status"] == "failed" for r in rows), skipped=dict(Counter(r["error"] for r in skipped)),
                   reused=sum(r is old.get(r["relative_path"]) for r in rows), seconds=round(time.monotonic()-start, 3))
    return dict(schema=1, source=str(root), generated=datetime.now(timezone.utc).isoformat(),
                summary=summary, top_directories=top, archives=rows, skipped=skipped)


def save(data, out):
    out.mkdir(parents=True, exist_ok=True)
    rows = data["archives"] + data["skipped"]
    columns = list(dict.fromkeys(k for row in rows for k in row)) or ["relative_path", "status", "error"]
    for suffix in (".csv", ".json"):
        dest = (out / INDEX).with_suffix(suffix)
        tmp = tempfile.NamedTemporaryFile(mode="w", dir=out, encoding="utf-8-sig" if suffix==".csv" else "utf-8",
                                          newline="", delete=False)
        try:
            with tmp:
                if suffix == ".csv":
                    writer = csv.DictWriter(tmp, fieldnames=columns)
                    writer.writeheader()
                    for row in rows:
                        writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, list) else v
                                         for k, v in row.items()})
                else:
                    json.dump(data, tmp, indent=2, ensure_ascii=False)
                    tmp.write("\n")
            os.replace(tmp.name, dest)
        finally:
            Path(tmp.name).unlink(missing_ok=True)

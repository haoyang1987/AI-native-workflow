"""上传三尺寸成片到 NAS 投放目录。默认只预演，制作人确认后才复制。"""
import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path, PureWindowsPath

from . import config as C, ledger, pool, video_size
from .local import atomic_json, reparse

BEIJING = timezone(timedelta(hours=8))
ENV_ROOT = "UE_MAT_DELIVERY_ROOT"
BUCKETS = {
    "0常规素材-承担消耗": "K1 正式线上、承担消耗的素材",
    "0非消耗": "玩法撒网测试和 K2 相关素材",
}
REQUIRED = ("16x9", "1x1", "9x16")
PROTECTED = ("nas_readonly_source", "nas_writable_index_root", "nas_writable_archive_root")
VIDEO_EXT = (".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v")


def add_parser(sub, options):
    group = sub.add_parser("deliver", help="上传三尺寸成片到 NAS 投放目录",
                           description="三尺寸检查和工程归档校验完成后使用。默认只预演。")
    actions = group.add_subparsers(dest="action", required=True)
    p = actions.add_parser("upload", help="预演或上传一条正式编号的三尺寸成片",
                           description="默认只预演；投放系统会自动抓取投放目录中的成片。")
    options(p)
    p.add_argument("--material-id", required=True, help="本机台账中已分配的正式编号")
    p.add_argument("--asset-id", help="可选，核对对应的内部编号")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--source-dir", help="本机最终三尺寸成片目录，不递归")
    src.add_argument("--file", action="append", help="指定最终成片，三个尺寸各传一次")
    p.add_argument("--delivery-root", help="投放根目录，即包含各年份广告汇总目录的目录；默认读 UE_MAT_DELIVERY_ROOT 或 nas_writable_delivery_root")
    p.add_argument("--month", help="目标年月 YYYY-MM，默认北京时间当月")
    p.add_argument("--bucket", choices=list(BUCKETS), help="制作人选择的投放分类；不指定时预演列出可用目录")
    p.add_argument("--subfolder", help="分类下已存在的具体子目录，可含下级目录，如 分类目录/日期目录")
    p.add_argument("--ledger", help="本机台账，须与取号时相同")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="只校验并预览，不复制、不写台账（默认）")
    mode.add_argument("--confirm", metavar="预演确认码", help="制作人确认预演中的目录和文件后，传入该次预演给出的确认码执行复制")
    p.add_argument("--archive-verified", action="store_true", help="表示对应工程的 NAS 归档已校验完整；正式上传必填")
    p.add_argument("--json", action="store_true", help="输出 JSON")

    s = actions.add_parser("skip", help="制作人选择不上传；只记录到本机台账，保留本地成片",
                           description="制作人在选择路径阶段选择不上传。不需要投放目录或确认码，不复制任何文件到 NAS。")
    options(s)
    s.add_argument("--material-id", required=True, help="本机台账中已分配的正式编号")
    s.add_argument("--asset-id", help="可选，核对对应的内部编号")
    s.add_argument("--reason", help="可选，不上传的原因，只写入本机台账")
    s.add_argument("--ledger", help="本机台账，须与取号时相同")
    s.add_argument("--dry-run", action="store_true", help="只预览不上传的决定，不写台账")
    s.add_argument("--json", action="store_true", help="输出 JSON")


def now():
    return datetime.now(BEIJING)


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _exists(path):
    try:
        path.lstat()
        return True
    except FileNotFoundError:
        return False


def _norm(path):
    s = str(path)
    if os.name == "nt":
        if s.lower().startswith("\\\\?\\unc\\"):
            s = "\\\\" + s[8:]
        elif s.startswith("\\\\?\\"):
            s = s[4:]
        if len(s) >= 2 and s[1] == ":":
            import ctypes
            buf = ctypes.create_unicode_buffer(1024)
            size = ctypes.c_ulong(len(buf))
            try:
                if ctypes.windll.mpr.WNetGetConnectionW(s[:2], buf, ctypes.byref(size)) == 0:
                    s = buf.value.rstrip("\\") + s[2:]
            except (AttributeError, OSError):
                pass
        return s.replace("/", "\\").casefold().rstrip("\\")
    return s.rstrip("/") or "/"


def _within(child, parent):
    c, p = _norm(child), _norm(parent)
    if c == p:
        return True
    sep = "\\" if os.name == "nt" else "/"
    return c.startswith(p if p.endswith(sep) else p + sep)


def _same(a, b):
    try:
        return os.path.samefile(str(a), str(b))
    except OSError:
        return False


def guard(path, cfg):
    """拒绝只读原库、共享索引和工程归档目录，包括链接和映射盘别名。"""
    resolved = path.resolve()
    for key in PROTECTED:
        value = C.pick(None, cfg, key)
        if not value:
            continue
        other = Path(value).expanduser()
        other_resolved = other.resolve()
        bad = False
        for a in (path, resolved):
            for b in (Path(os.path.abspath(str(other))), other_resolved):
                if _within(a, b):
                    bad = True
        if not bad and other_resolved.exists():
            for a in (resolved, *resolved.parents):
                if _same(a, other_resolved):
                    bad = True
                    break
        if bad:
            raise ValueError("投放目录不能位于 %s 内，拒绝写入：%s" % (key, path))


def root_path(args, cfg):
    value = args.delivery_root or os.environ.get(ENV_ROOT) or C.pick(None, cfg, "nas_writable_delivery_root")
    if C.is_placeholder(value):
        raise ValueError("未配置投放根目录。请在本机 local.config.json 填写 nas_writable_delivery_root，"
                         "或使用环境变量 %s、命令行 --delivery-root；不要猜路径" % ENV_ROOT)
    value = str(value).strip().strip('"')
    p = Path(value).expanduser()
    if ".." in p.parts or ".." in re.split(r"[\\/]", value):
        raise ValueError("投放根目录不能含 ..：" + value)
    if not p.is_absolute():
        raise ValueError("投放根目录须为绝对路径：" + value)
    if not C.pick(None, cfg, "nas_readonly_source"):
        raise ValueError("须先配置 nas_readonly_source 以核对只读边界")
    guard(p, cfg)
    if not p.is_dir():
        raise ValueError("投放根目录不存在或不可访问：" + str(p))
    return p.resolve()


def descend(base, parts, cfg):
    current = base
    for part in parts:
        current = current / part
        if not _exists(current):
            raise ValueError("目标目录不存在：%s。请制作人选择已有目录；不会自动新建或改用其他目录" % current)
        st = current.lstat()
        if reparse(st):
            raise ValueError("投放目标不能经过符号链接或重解析点：" + str(current))
        if not stat.S_ISDIR(st.st_mode):
            raise ValueError("投放目标不是目录：" + str(current))
        if not _within(current.resolve(), base.resolve()):
            raise ValueError("投放目标超出配置的投放根目录：" + str(current))
        guard(current, cfg)
    return current


def subfolders(bucket):
    return sorted(p.name for p in bucket.iterdir()
                  if p.is_dir() and not reparse(p.lstat()) and not p.name.startswith("."))


def split_subfolder(value):
    parts = value.replace("\\", "/").split("/")
    for part in parts:
        if (not part or part in (".", "..") or part != part.strip() or part.endswith(".")
                or re.search(r'[<>:"|?*\x00-\x1f]', part) or PureWindowsPath(part).is_reserved()):
            raise ValueError("子目录须为所选分类下的相对路径，不能含 .. 或无效字符：" + repr(value))
    return parts


def parse_name(name, material_id):
    parts = name.split("_", 7)
    error = "不符合 KOA 正式命名规范：" + name
    if len(parts) != 8 or not name.endswith(".mp4"):
        raise ValueError(error)
    project, mid, size, language, creator, day, vendor, tail = parts
    tags = tail[:-4]
    if project != "KOA" or mid != material_id:
        raise ValueError("文件名与 KOA 正式编号 %s 不一致：%s" % (material_id, name))
    match = ledger.MATERIAL.fullmatch(mid)
    if not match or match["kind"] not in pool.TYPE_LETTERS or match["kind"] in pool.PA_TYPES or match["kind"] == "V":
        raise ValueError("不是可上传的三尺寸视频正式编号：" + mid)
    sizes = {pool.RATIO_CODES[r]: r for r in REQUIRED}
    sizes.update({k: v for k, v in pool.PIXEL_SIZES.items() if v in REQUIRED})
    if size not in sizes:
        raise ValueError("只上传 169、11、916 三个尺寸：" + name)
    if language not in ledger.LANGUAGES or not pool.TOKEN.fullmatch(creator) or not pool.TOKEN.fullmatch(vendor):
        raise ValueError(error)
    if not re.fullmatch(r"[0-9]{8}", day):
        raise ValueError(error)
    try:
        datetime.strptime(day, "%Y%m%d")
    except ValueError:
        raise ValueError(error) from None
    if (not tags.strip() or any(not t.strip() for t in tags.split("^"))
            or re.search(r'[\\/:*?"<>|\x00-\x1f]', name) or "<" in name or ">" in name):
        raise ValueError(error)
    return sizes[size], (project, mid, language, creator, day, vendor, tags)


def find_entry(data, args):
    ledger.material_parts(args.material_id)
    key = None
    if args.asset_id:
        key, _ = ledger.working_id(args.asset_id, data=data)
    hits = []
    for row in data["records"]:
        if key is not None and row["asset_id"] != key:
            continue
        for o in ledger.active_official(row):
            if o["material_id"] == args.material_id:
                hits.append((row, o))
    if len(hits) != 1:
        raise ValueError("本机台账中正式编号 %s 的有效记录有 %d 条，须恰好一条；请核对台账"
                         % (args.material_id, len(hits)))
    return hits[0]


def select_files(args, cfg, entry):
    recorded = entry.get("files") or {}
    if not isinstance(recorded, dict):
        raise ValueError("台账中的正式文件名记录异常")
    if args.file:
        paths = [Path(x).expanduser() for x in args.file]
    else:
        folder = Path(args.source_dir).expanduser()
        if not folder.is_dir():
            raise ValueError("本机成片目录不存在：" + str(folder))
        if all(recorded.get(r) for r in REQUIRED) and all(pool.name_is_complete(str(recorded[r])) for r in REQUIRED):
            paths = []
            for r in REQUIRED:
                name = str(recorded[r])
                if name != Path(name).name or "/" in name or "\\" in name:
                    raise ValueError("台账中的正式文件名异常：" + name)
                paths.append(folder / name)
        else:
            paths = sorted(p for p in folder.iterdir() if p.suffix.lower() in VIDEO_EXT)
    found = {}
    signature = None
    for p in paths:
        ratio, sig = parse_name(p.name, args.material_id)
        if ratio in found:
            raise ValueError("尺寸 %s 有重复文件，请用 --file 指定要上传的三个文件" % pool.RATIO_CODES[ratio])
        if signature is not None and sig != signature:
            raise ValueError("三个尺寸须属于同一正式编号、语言和命名批次：" + p.name)
        signature = sig
        if recorded.get(ratio) and pool.name_is_complete(str(recorded[ratio])) and recorded[ratio] != p.name:
            raise ValueError("文件名与台账记录不一致：%s；台账为 %s" % (p.name, recorded[ratio]))
        found[ratio] = p
    missing = [pool.RATIO_CODES[r] for r in REQUIRED if r not in found]
    if missing:
        raise ValueError("缺少最终成片尺寸：" + "、".join(missing))
    if entry.get("language") and signature[2] != entry["language"]:
        raise ValueError("成片语言与台账记录不一致")
    ordered = [found[r] for r in REQUIRED]
    video_size.enforce(ordered)
    files = []
    for r in REQUIRED:
        p = found[r]
        if reparse(p.lstat()):
            raise ValueError("最终成片不能是符号链接或重解析点：" + str(p))
        size = video_size.measure(p)
        if size == 0:
            raise ValueError("最终成片为空文件：" + str(p))
        files.append(dict(ratio=r, source=str(Path(os.path.abspath(str(p)))), name=p.name,
                          size=size, sha256=digest(p)))
    return files


def verify(path, item):
    if not _exists(path) or reparse(path.lstat()) or not path.is_file():
        raise ValueError("上传校验失败，目标文件不存在或不是普通文件：" + str(path))
    if path.stat().st_size != item["size"] or digest(path) != item["sha256"]:
        raise ValueError("上传校验失败，文件大小或 SHA-256 不一致：" + str(path))


def plan(args, cfg, led_path, stamp):
    data = ledger.load(led_path)
    row, entry = find_entry(data, args)
    files = select_files(args, cfg, entry)
    if args.month:
        m = re.fullmatch(r"([0-9]{4})-([0-9]{2})", args.month)
        if not m or not (1 <= int(m[2]) <= 12) or int(m[1]) == 0:
            raise ValueError("--month 格式应为 YYYY-MM，例如 2030-01")
        year, month = int(m[1]), int(m[2])
    else:
        year, month = stamp.year, stamp.month
    root = root_path(args, cfg)
    year_dir = "【%d】年KOA广告汇总" % year
    month_dir = "%d月" % month
    base = descend(root, [year_dir, month_dir], cfg)
    result = dict(asset_id=row["asset_id"], material_id=args.material_id, year=year, month=month,
                  ledger=str(led_path), files=files)
    if not args.bucket:
        if args.subfolder:
            raise ValueError("指定 --subfolder 时也须指定 --bucket")
        if args.confirm is not None:
            raise ValueError("正式上传前须由制作人确认 --bucket 和 --subfolder")
        available = {}
        for b, desc in BUCKETS.items():
            if _exists(base / b):
                d = descend(base, [b], cfg)
                available[b] = dict(description=desc, exists=True, subfolders=subfolders(d))
            else:
                available[b] = dict(description=desc, exists=False, subfolders=[])
        result.update(month_directory=str(base), available=available)
        return result
    bucket = descend(base, [args.bucket], cfg)
    if not args.subfolder:
        if args.confirm is not None:
            raise ValueError("正式上传前须由制作人确认具体子目录 --subfolder")
        result.update(bucket=args.bucket, available={args.bucket: dict(
            description=BUCKETS[args.bucket], exists=True, subfolders=subfolders(bucket))})
        return result
    parts = split_subfolder(args.subfolder)
    target = descend(bucket, parts, cfg)
    existing = {p.name.casefold() for p in target.iterdir()}
    for item in files:
        dst = target / item["name"]
        if item["name"].casefold() in existing or _exists(dst):
            raise ValueError("目标已存在同名文件，不覆盖：" + str(dst))
        item["target"] = str(dst)
    history = entry.get("delivery_uploads", [])
    if not isinstance(history, list):
        raise ValueError("台账中的投放上传记录结构异常")
    result.update(bucket=args.bucket, subfolder="/".join(parts), target_directory=str(target),
                  previous_uploads=history)
    identity = dict(asset_id=row["asset_id"], material_id=args.material_id, target=str(target),
                    ledger=str(led_path), files=files, previous=len(history))
    token = hashlib.sha256(json.dumps(identity, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    result["confirmation"] = token
    return result


def publish(temp, dest, created):
    """不覆盖已存在的目标文件。"""
    if os.name == "nt":
        os.rename(str(temp), str(dest))  # Windows 上目标已存在时失败
        created.append(dest)
        return
    try:
        os.link(str(temp), str(dest))
    except FileExistsError:
        raise ValueError("目标已存在同名文件，不覆盖：" + str(dest)) from None
    except OSError as exc:
        import errno
        if exc.errno not in (errno.EPERM, errno.ENOTSUP, errno.EOPNOTSUPP, errno.EXDEV, errno.ENOSYS, errno.EINVAL):
            raise
        # 部分 NAS 不支持硬链接；独占创建仍能防止覆盖。
        with open(dest, "xb") as out:
            created.append(dest)
            with open(temp, "rb") as inp:
                shutil.copyfileobj(inp, out, length=1024 * 1024)
                out.flush()
                os.fsync(out.fileno())
    else:
        created.append(dest)
    temp.unlink()


def remove_owned(paths):
    remaining = []
    for p in reversed(paths):
        try:
            if _exists(p):
                p.unlink()
        except OSError:
            remaining.append(str(p))
    return remaining


def record(led_path, args, metadata):
    data = ledger.load(led_path)
    _, entry = find_entry(data, args)
    entry.setdefault("delivery_uploads", []).append(metadata)
    atomic_json(led_path, data)


def execute(args, cfg, led_path):
    with ledger.writing(led_path):
        p = plan(args, cfg, led_path, now())
        if not args.archive_verified:
            raise ValueError("须先完成工程 NAS 归档并校验完整，再加 --archive-verified 上传")
        if args.confirm != p.get("confirmation"):
            raise ValueError("确认码与当前预演不一致：文件、日期或目标目录可能已变化。请重新预演并请制作人确认")
        target = Path(p["target_directory"])
        temps, created = [], []
        meta = dict(bucket=p["bucket"], subfolder=p["subfolder"], year=p["year"], month=p["month"],
                    target_directory=str(target), confirmed_by="producer",
                    files=[dict(ratio=f["ratio"], name=f["name"], size=f["size"], sha256=f["sha256"])
                           for f in p["files"]])
        try:
            staged = []
            # 先以非视频扩展名复制并校验，尽量避免投放系统抓到未复制完的文件。
            for f in p["files"]:
                guard(target, cfg)
                temp = target / (".ue-mat-" + uuid.uuid4().hex + ".part")
                with open(temp, "xb") as out:
                    temps.append(temp)
                    with open(f["source"], "rb") as inp:
                        shutil.copyfileobj(inp, out, length=1024 * 1024)
                    out.flush()
                    os.fsync(out.fileno())
                verify(temp, f)
                staged.append((temp, Path(f["target"]), f))
            for temp, dest, f in staged:
                root = root_path(args, cfg)
                descend(root, ["【%d】年KOA广告汇总" % p["year"], "%d月" % p["month"],
                               p["bucket"], *p["subfolder"].split("/")], cfg)
                publish(temp, dest, created)
                if temp in temps and not _exists(temp):
                    temps.remove(temp)
            for f in p["files"]:
                verify(Path(f["target"]), f)
                verify(Path(f["source"]), f)
        except (Exception, KeyboardInterrupt) as exc:
            remaining = remove_owned(created + [t for t in temps if _exists(t)])
            meta.update(timestamp=now().isoformat(timespec="seconds"), status="failed", verified=False,
                        error=str(exc) or type(exc).__name__, remaining_files=remaining)
            try:
                record(led_path, args, meta)
            except (OSError, ValueError):
                pass
            if isinstance(exc, KeyboardInterrupt):
                raise
            suffix = ("；以下 NAS 文件未能清理，请制作人检查：" + "、".join(remaining)) if remaining else ""
            raise ValueError("上传失败，本地成片已保留：%s%s" % (exc, suffix)) from exc
        meta.update(timestamp=now().isoformat(timespec="seconds"), status="verified", verified=True)
        try:
            record(led_path, args, meta)
        except (OSError, ValueError) as exc:
            raise ValueError("三个成片已上传并校验通过，但写入本机台账失败：%s。目标：%s。请勿重复上传，先核对目标文件和台账"
                             % (exc, target)) from exc
        p["delivery"] = meta
        return p


def skip(args, led_path):
    """制作人选择不上传。只写本机台账，不访问投放目录。"""
    def apply(write):
        data = ledger.load(led_path)
        row, entry = find_entry(data, args)
        history = entry.get("delivery_uploads", [])
        if not isinstance(history, list):
            raise ValueError("台账中的投放上传记录结构异常")
        reason = (args.reason or "").strip() or None
        meta = dict(status="skipped", verified=False, timestamp=now().isoformat(timespec="seconds"),
                    reason=reason, confirmed_by="producer")
        previous = any(isinstance(x, dict) and x.get("status") == "verified" for x in history)
        if write:
            entry.setdefault("delivery_uploads", []).append(meta)
            atomic_json(led_path, data)
        return dict(asset_id=row["asset_id"], material_id=args.material_id, status="skipped",
                    dry_run=not write, ledger=str(led_path), delivery=meta, previously_uploaded=previous)

    if args.dry_run:
        result = apply(False)
    else:
        with ledger.writing(led_path):
            result = apply(True)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if args.dry_run:
        print("预演：制作人选择不上传；未写台账，未复制任何文件到 NAS。")
    else:
        print("已选择不上传：已记录到本机台账，未复制任何文件到 NAS。台账：" + str(led_path))
    print("本地最终成片已保留。可以直接收尾，写制作档案和使用记录。")
    if result["previously_uploaded"]:
        print("注意：该正式编号此前已有上传成功记录；本次不上传不会删除 NAS 上已有的成片。")
    return 0


def run(args, cfg):
    # 投放目录也属于 NAS，不能把本机台账写进去。
    cfg = dict(cfg)
    delivery_root = getattr(args, "delivery_root", None) or os.environ.get(ENV_ROOT) or C.pick(None, cfg, "nas_writable_delivery_root")
    if not C.is_placeholder(delivery_root):
        cfg["nas_writable_delivery_root"] = delivery_root
    led_path = ledger.ledger_path(args.ledger, cfg)
    if not led_path.is_file():
        raise ValueError("本机台账不存在：" + str(led_path))
    if args.action == "skip":
        return skip(args, led_path)
    if args.confirm is not None:
        result = execute(args, cfg, led_path)
        result["dry_run"] = False
    else:
        result = plan(args, cfg, led_path, now())
        result["dry_run"] = True
        result["can_skip"] = True
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if result["dry_run"]:
        print("预演：未复制文件，未写入台账。")
    else:
        print("上传完成：三个成片的存在性、字节大小和 SHA-256 均校验通过，已写入本机台账。")
    for f in result["files"]:
        print("  %s  %s（%d 字节）%s" % (pool.RATIO_CODES[f["ratio"]], f["source"], f["size"],
                                       " -> " + f["target"] if f.get("target") else ""))
    if "available" in result:
        for b, info in result["available"].items():
            print("%s：%s" % (b, info["description"]))
            print("  " + ("、".join(info["subfolders"]) or ("没有子目录" if info["exists"] else "当月目录不存在")))
        print("请制作人选择投放分类和具体子目录。")
    else:
        print("目标目录：" + result["target_directory"])
        if result["dry_run"]:
            previous = [x for x in result.get("previous_uploads", []) if x.get("status") == "verified"]
            if previous:
                print("注意：该正式编号此前已有 %d 次上传成功记录，请制作人核对是否重复投放。" % len(previous))
            print("上传后投放系统会自动抓取。请制作人确认以上文件和目标目录；确认后用相同参数加 "
                  "--confirm %s --archive-verified 上传。" % result["confirmation"])
        else:
            print("本地最终成片已保留。台账：" + result["ledger"])
    if result["dry_run"]:
        print("制作人也可以选择「不上传」：不需要选择目录，保留本地最终成片，直接收尾写制作档案和使用记录。"
              "需要记录时运行 ue-mat deliver skip --material-id %s [--reason <原因>]。" % args.material_id)
    return 0

"""正式号池：导入叫号系统批量申领的正式编号，终版成片按 KOA 命名规则取号命名，并回填台账和使用记录。

叫号系统目前没有开放接口。制作人先在叫号系统批量申领一批正式编号，交给 Codex；
Codex 用 ue-mat pool import 导入号池，最终成片导出时用 ue-mat pool assign 取号。
"""
import csv
import io
import json
import re
import sys
from datetime import datetime
from pathlib import Path

from . import ledger
from .config import pick
from .local import atomic_json, local_path


SCHEMA = "ue-mat-material-pool/v1"
STATUSES = ("available", "assigned", "void")
# KOA 正式成片文件名：KOA_<编号><类型><变体>_<画幅>_<语言>_<制作者缩写>_<日期>_<制作方>_<描述>
# 画幅写成去掉 x 的数字：9x16 -> 916，16x9 -> 169，1x1 -> 11，4x5 -> 45。
RATIO_CODES = {"9x16": "916", "16x9": "169", "1x1": "11", "4x5": "45"}
DEFAULT_RATIOS = ("9x16", "16x9", "1x1")
DEFAULT_LANGUAGE = "EN"
PREFIX = "KOA"
LANG = re.compile(r"[A-Z]{2}")
TOKEN = re.compile(r"[A-Za-z0-9^]+")
EXT = re.compile(r"\.[A-Za-z0-9]{2,4}\Z")
BAD_NAME = re.compile(r'[\\/:*?"<>|\s]')


def add_arguments(parser, action):
    parser.add_argument("--pool", help="本机正式号池 JSON，默认取 material_id_pool_path，否则放在台账同目录 material_id_pool.json")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出")
    if action == "import":
        parser.add_argument("ids", nargs="*", help="正式编号，可带 KOA_ 前缀或完整 KOA 文件名")
        parser.add_argument("--file", help="正式编号清单（txt 每行一个，或 csv），- 表示从标准输入读取")
        parser.add_argument("--dry-run", action="store_true", help="只校验和预览，不写号池")
    elif action in ("list", "status"):
        parser.add_argument("--status", choices=STATUSES, help="只看某种状态")
    elif action == "assign":
        parser.add_argument("--asset-id", required=True, help="内部编号，可附轮次、画幅和语言后缀")
        parser.add_argument("--id", dest="material_id", help="指定使用的正式编号，默认取号池里最早导入且未使用的一个")
        parser.add_argument("--variant", help="同一内部编号下的投放变体标记，例如 A、B；默认按语言区分")
        parser.add_argument("--language", help="语言，两位大写，例如 EN、JP；默认取内部编号的语言后缀，否则 EN")
        parser.add_argument("--ratio", action="append", default=[], choices=sorted(RATIO_CODES),
                            help="要命名的画幅，可重复；默认 9x16、16x9、1x1")
        parser.add_argument("--creator", help="制作者缩写，可写成 创意^制作 形式")
        parser.add_argument("--date", help="日期 YYYYMMDD，默认今天")
        parser.add_argument("--producer", help="制作方代码，例如 FP")
        parser.add_argument("--description", help="描述，例如 突围")
        parser.add_argument("--ledger", help="本机台账 JSON，默认取 ledger_path")
        parser.add_argument("--usage-log", action="append", default=[], help="要回填 material_id 的使用记录 JSON，可重复")
        parser.add_argument("--rename-dir", help="最终三尺寸成片所在目录：按正式名复制到该目录下以正式编号命名的文件夹")
        parser.add_argument("--source", action="append", default=[], help="源成片，格式 画幅=文件，可重复；默认在 --rename-dir 里按画幅查找")
        parser.add_argument("--dry-run", action="store_true", help="只预览取号、命名和回填，不写入")
    elif action in ("release", "void"):
        parser.add_argument("--id", dest="material_id", required=True, help="正式编号")
        parser.add_argument("--reason", required=True, help="原因，写入号池历史")
        parser.add_argument("--ledger", help="本机台账 JSON，默认取 ledger_path")
        parser.add_argument("--usage-log", action="append", default=[], help="要同步清空 material_id 的使用记录 JSON，可重复")
        parser.add_argument("--dry-run", action="store_true", help="只预览，不写入")


# ---------------------------------------------------------------- 路径与读写
def pool_path(explicit, cfg):
    target = pick(explicit, cfg, "material_id_pool_path")
    if not target:
        led = pick(None, cfg, "ledger_path")
        target = Path(led).expanduser().with_name("material_id_pool.json") if led else Path.cwd() / "material_id_pool.json"
    return local_path(target, cfg)


def load(path):
    if not path.exists():
        return {"schema": SCHEMA, "entries": []}
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or not isinstance(data.get("entries"), list):
        raise ValueError("文件不是 ue-mat 正式号池，拒绝覆盖：" + str(path))
    seen = set()
    for e in data["entries"]:
        if not isinstance(e, dict) or e.get("status") not in STATUSES or not isinstance(e.get("history"), list):
            raise ValueError("号池记录结构异常，拒绝覆盖：" + str(path))
        ledger.material_parts(e.get("material_id"))
        if e["material_id"] in seen:
            raise ValueError("号池正式编号重复：" + e["material_id"])
        seen.add(e["material_id"])
    return data


def counts(data):
    out = {s: 0 for s in STATUSES}
    for e in data["entries"]:
        out[e["status"]] += 1
    return out


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ---------------------------------------------------------------- 编号解析
def normalize_id(token):
    """接受 19351A01、KOA_19351A01 或完整 KOA 文件名，返回正式编号。"""
    t = str(token).strip().strip('"').strip("'")
    t = EXT.sub("", t)
    if t.upper().startswith(PREFIX + "_"):
        t = t[len(PREFIX) + 1:]
    t = t.split("_", 1)[0].upper()
    ledger.material_parts(t)
    return t


def parse_tokens(text, csv_mode=False):
    tokens = []
    if csv_mode:
        for row in csv.reader(io.StringIO(text)):
            tokens.extend(cell for cell in row if cell.strip())
    else:
        tokens.extend(t for t in re.split(r"[\s,;，；、]+", text) if t)
    return tokens


def read_inputs(args):
    tokens = list(args.ids)
    if args.file:
        if args.file == "-":
            text = sys.stdin.read()
            csv_mode = False
        else:
            path = Path(args.file).expanduser()
            if not path.is_file():
                raise ValueError("找不到正式编号清单：" + str(path))
            text = path.read_text(encoding="utf-8-sig")
            csv_mode = path.suffix.lower() == ".csv"
        tokens.extend(parse_tokens(text, csv_mode))
    elif not tokens and sys.stdin is not None and not sys.stdin.isatty():
        tokens.extend(parse_tokens(sys.stdin.read()))
    if not tokens:
        raise ValueError("没有给正式编号：请在命令后列出编号，或用 --file 指定 txt/csv 清单")
    return tokens


# ---------------------------------------------------------------- 命名
def naming_fields(args, cfg):
    fields = {}
    for key, conf in (("creator", "material_name_creator"), ("producer", "material_name_producer"),
                      ("description", "material_name_description")):
        value = getattr(args, key, None) or pick(None, cfg, conf)
        fields[key] = str(value).strip() if value else None
    date = getattr(args, "date", None) or datetime.now().strftime("%Y%m%d")
    if not re.fullmatch(r"[0-9]{8}", date):
        raise ValueError("日期应为 YYYYMMDD：" + date)
    datetime.strptime(date, "%Y%m%d")
    fields["date"] = date
    for key in ("creator", "producer"):
        if fields[key] and not TOKEN.fullmatch(fields[key]):
            raise ValueError(key + " 只能含字母、数字和 ^：" + fields[key])
    if fields["description"] and BAD_NAME.search(fields["description"]):
        raise ValueError("描述不能含空格或文件名禁用字符：" + fields["description"])
    return fields


def official_names(material_id, ratios, language, fields):
    tail = [fields.get("creator"), fields["date"], fields.get("producer"), fields.get("description")]
    complete = all(tail)
    parts_tail = [p for p in tail if p] if complete else []
    names = {}
    for ratio in ratios:
        names[ratio] = "_".join([PREFIX, material_id, RATIO_CODES[ratio], language, *parts_tail]) + ".mp4"
    return names, complete


def missing_tail(fields):
    labels = {"creator": "制作者缩写 --creator", "producer": "制作方 --producer", "description": "描述 --description"}
    return [labels[k] for k in labels if not fields.get(k)]


# ---------------------------------------------------------------- 使用记录回填
def _usage_paths(values, cfg):
    return [local_path(v, cfg) for v in values]


def check_usage(paths, asset_key, material_id):
    records = []
    for path in paths:
        if not path.is_file():
            raise ValueError("找不到使用记录：" + str(path))
        rec = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(rec, dict):
            raise ValueError("使用记录顶层必须是 JSON 对象：" + str(path))
        if ledger.base_id(rec.get("asset_id")) != asset_key:
            raise ValueError("使用记录 %s 的内部编号 %s 与本次 %s 不一致" % (path, rec.get("asset_id"), asset_key))
        records.append((path, rec))
    return records


def write_usage(records, material_id):
    for path, rec in records:
        current = rec.get("material_id") or ""
        ids = list(rec.get("material_ids") or [])
        if not current:
            rec["material_id"] = material_id
        elif current != material_id and material_id not in ids:
            ids.append(material_id)
        if current and current not in ids and (ids or current != material_id):
            ids.insert(0, current)
        if ids:
            rec["material_ids"] = ids
        atomic_json(path, rec)


def clear_usage(paths, material_id, dry_run):
    changed = []
    for path in paths:
        if not path.is_file():
            raise ValueError("找不到使用记录：" + str(path))
        rec = json.loads(path.read_text(encoding="utf-8-sig"))
        ids = [i for i in (rec.get("material_ids") or []) if i != material_id]
        hit = rec.get("material_id") == material_id or ids != (rec.get("material_ids") or [])
        if not hit:
            continue
        if rec.get("material_id") == material_id:
            rec["material_id"] = ids[0] if ids else ""
        if ids:
            rec["material_ids"] = ids
        else:
            rec.pop("material_ids", None)
        if not dry_run:
            atomic_json(path, rec)
        changed.append(str(path))
    return changed


# ---------------------------------------------------------------- 成片复制命名
def _sources(args, cfg, ratios, folder):
    found = {}
    for item in args.source:
        ratio, sep, file = item.partition("=")
        if not sep or ratio not in RATIO_CODES:
            raise ValueError("--source 格式应为 画幅=文件，例如 9x16=final.mp4")
        if ratio in found:
            raise ValueError("--source 画幅重复 " + ratio)
        p = local_path(file, cfg)
        if not p.is_file():
            raise ValueError("找不到源成片：" + str(p))
        found[ratio] = p
    for ratio in ratios:
        if ratio in found:
            continue
        hits = sorted({p for pat in ("*%s*" % ratio, "*%s*" % RATIO_CODES[ratio])
                       for p in folder.glob(pat) if p.is_file() and p.suffix.lower() == ".mp4"})
        if len(hits) != 1:
            raise ValueError("%s 在 %s 里找到 %d 个候选成片，请用 --source %s=<文件> 指定" % (ratio, folder, len(hits), ratio))
        found[ratio] = hits[0]
    return found


def plan_copies(args, cfg, material_id, names, ratios):
    if not args.rename_dir:
        if args.source:
            raise ValueError("--source 需要配合 --rename-dir 使用")
        return None
    folder = local_path(args.rename_dir, cfg)
    if not folder.is_dir():
        raise ValueError("成片目录不存在：" + str(folder))
    sources = _sources(args, cfg, ratios, folder)
    target_dir = local_path(folder / material_id, cfg)
    plan = []
    for ratio in ratios:
        dst = target_dir / names[ratio]
        if dst.exists():
            raise ValueError("目标已存在，不覆盖：" + str(dst))
        plan.append((ratio, sources[ratio], dst))
    return target_dir, plan


# ---------------------------------------------------------------- 命令
def emit(args, payload, lines):
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("\n".join(lines))


def do_import(args, cfg, path):
    tokens = read_inputs(args)
    data = load(path)
    existing = {e["material_id"] for e in data["entries"]}
    added, duplicate, invalid = [], [], []
    for token in tokens:
        try:
            mid = normalize_id(token)
        except ValueError:
            invalid.append(str(token))
            continue
        if mid in existing:
            duplicate.append(mid)
            continue
        existing.add(mid)
        number, _ = ledger.material_parts(mid)
        data["entries"].append(dict(material_id=mid, material_number=number, status="available", asset_id=None,
                                    variant=None, language=None, files={}, assigned_at=None,
                                    history=[dict(at=now(), action="import")]))
        added.append(mid)
    invalid = [t for t in invalid if t.strip().lower() not in ("material_id", "material_number", "id", "正式编号")]
    if invalid:
        raise ValueError("以下编号不符合正式编号格式（作品编号+类型字母+两位变体号），整批未导入：" + "、".join(invalid))
    if added and not args.dry_run:
        atomic_json(path, data)
    c = counts(data)
    emit(args, dict(pool=str(path), added=added, duplicate=duplicate, counts=c, dry_run=args.dry_run),
         ["号池 %s（%s）" % (path, "dry-run，未写入" if args.dry_run else "已导入 %d 个" % len(added)),
          "新增：" + ("、".join(added) or "无"),
          "重复跳过：" + ("、".join(duplicate) or "无"),
          "可用 %d，已分配 %d，已作废 %d" % (c["available"], c["assigned"], c["void"])])
    return 0


def do_list(args, cfg, path):
    data = load(path)
    entries = [e for e in data["entries"] if not args.status or e["status"] == args.status]
    c = counts(data)
    lines = ["号池 %s：可用 %d，已分配 %d，已作废 %d" % (path, c["available"], c["assigned"], c["void"])]
    for e in entries:
        bind = ""
        if e["status"] == "assigned":
            bind = " -> %s（变体 %s，语言 %s）" % (e.get("asset_id"), e.get("variant") or "-", e.get("language") or "-")
        lines.append("%s  %s%s" % (e["material_id"], e["status"], bind))
    emit(args, dict(pool=str(path), counts=c, entries=entries), lines)
    return 0


def _binding(args):
    key, lang_suffix = ledger.split_id(args.asset_id)
    language = (args.language or lang_suffix or DEFAULT_LANGUAGE).upper()
    if not LANG.fullmatch(language):
        raise ValueError("语言应为两位大写字母，例如 EN、JP：" + language)
    variant = args.variant.strip() if args.variant else None
    if variant and not re.fullmatch(r"[A-Za-z0-9_-]{1,16}", variant):
        raise ValueError("变体标记只能含字母、数字、下划线和连字符：" + variant)
    return key, variant, language


def do_assign(args, cfg, path):
    key, variant, language = _binding(args)
    ratios = list(dict.fromkeys(args.ratio)) or list(DEFAULT_RATIOS)
    fields = naming_fields(args, cfg)
    led_path = ledger.ledger_path(args.ledger, cfg)
    usage = _usage_paths(args.usage_log, cfg)
    data = load(path)
    slot = variant if variant is not None else ""

    entry = None
    if args.material_id:
        mid = normalize_id(args.material_id)
        entry = next((e for e in data["entries"] if e["material_id"] == mid), None)
        if entry is None:
            raise ValueError("正式编号 %s 不在号池里，请先导入制作人申领的编号" % mid)
        if entry["status"] == "void":
            raise ValueError("正式编号 %s 已作废，不能使用" % mid)
        if entry["status"] == "assigned" and not (
                entry.get("asset_id") == key and (entry.get("variant") or "") == slot and entry.get("language") == language):
            raise ValueError("正式编号 %s 已分配给 %s（变体 %s，语言 %s），不能重复分配" % (
                mid, entry.get("asset_id"), entry.get("variant") or "-", entry.get("language") or "-"))
    else:
        entry = next((e for e in data["entries"] if e["status"] == "assigned" and e.get("asset_id") == key
                      and (e.get("variant") or "") == slot and e.get("language") == language), None)
        if entry is None:
            entry = next((e for e in data["entries"] if e["status"] == "available"), None)
        if entry is None:
            raise ValueError("号池里没有可用的正式编号，请制作人再批量申领一批后导入")
    mid = entry["material_id"]
    reused = entry["status"] == "assigned"
    names, complete = official_names(mid, ratios, language, fields)
    if reused and not complete:
        old_files = entry.get("files") or {}
        if any(len(v[:-4].split("_")) > 4 for v in old_files.values()):
            names = dict(names, **{k: v for k, v in old_files.items() if k in names})
            complete = True
    check_usage(usage, key, mid)
    copies = plan_copies(args, cfg, mid, names, ratios)

    if not reused:
        entry.update(status="assigned", asset_id=key, variant=variant, language=language, files=names, assigned_at=now())
        entry["history"].append(dict(at=now(), action="assign", asset_id=args.asset_id, variant=variant, language=language))
    else:
        entry["files"] = dict(entry.get("files") or {}, **names)
    number, _ = ledger.material_parts(mid)
    official = dict(variant=variant, language=language, material_number=number, material_id=mid, files=names,
                    folder=mid, assigned_at=entry.get("assigned_at"), status="assigned")

    if not args.dry_run:
        atomic_json(path, data)
    with ledger.writing(led_path) if not args.dry_run else _noop():
        row = ledger.bind_official(led_path, args.asset_id, official, dry_run=args.dry_run)
    if usage and not args.dry_run:
        write_usage(check_usage(usage, key, mid), mid)
    copied = []
    if copies:
        target_dir, plan = copies
        if not args.dry_run:
            import shutil
            target_dir.mkdir(parents=True, exist_ok=True)
            for ratio, src, dst in plan:
                shutil.copy2(src, dst)
        copied = [str(dst) for _, _, dst in plan]

    c = counts(data)
    lines = ["正式编号 %s %s %s（变体 %s，语言 %s）" % (mid, "已分配给" if not reused else "此前已分配给", key,
                                                    variant or "-", language),
             "号池 %s%s：可用 %d，已分配 %d，已作废 %d" % (path, "（dry-run，未写入）" if args.dry_run else "",
                                                    c["available"], c["assigned"], c["void"]),
             "归档文件夹：%s/" % mid]
    lines += ["  %s  %s" % (ratio, names[ratio]) for ratio in ratios]
    if not complete:
        lines.append("提示：文件名暂未带 " + "、".join(missing_tail(fields)) + "，补齐后才是完整 KOA 正式文件名。")
    lines.append("台账 %s：%s" % (led_path, "dry-run 未写入" if args.dry_run else "已回填"))
    if usage:
        lines.append("使用记录：%s" % ("dry-run 未写入" if args.dry_run else "已回填 " + "、".join(str(p) for p in usage)))
    if copied:
        lines.append(("dry-run 将复制：" if args.dry_run else "已复制：") + "、".join(copied))
    emit(args, dict(material_id=mid, material_number=number, asset_id=key, variant=variant, language=language,
                    files=names, folder=mid, name_complete=complete, reused=reused, dry_run=args.dry_run,
                    ledger=str(led_path), ledger_record=row, usage_logs=[str(p) for p in usage], copied=copied,
                    counts=c), lines)
    return 0


class _noop:
    def __enter__(self):
        return None

    def __exit__(self, *exc):
        return False


def do_close(args, cfg, path, action):
    mid = normalize_id(args.material_id)
    led_path = ledger.ledger_path(args.ledger, cfg)
    usage = _usage_paths(args.usage_log, cfg)
    data = load(path)
    entry = next((e for e in data["entries"] if e["material_id"] == mid), None)
    if entry is None:
        raise ValueError("正式编号 %s 不在号池里" % mid)
    if entry["status"] == "void":
        raise ValueError("正式编号 %s 已作废" % mid)
    if action == "release" and entry["status"] != "assigned":
        raise ValueError("正式编号 %s 尚未分配，无需释放；不再使用请用 void 作废" % mid)
    before = dict(asset_id=entry.get("asset_id"), variant=entry.get("variant"), language=entry.get("language"))
    new_status = "available" if action == "release" else "void"
    entry["history"].append(dict(at=now(), action=action, reason=args.reason, previous=before,
                                 previous_status=entry["status"]))
    entry.update(status=new_status, asset_id=None, variant=None, language=None, files={}, assigned_at=None)
    if not args.dry_run:
        atomic_json(path, data)
    if before["asset_id"]:
        with ledger.writing(led_path) if not args.dry_run else _noop():
            ledger.mark_official(led_path, mid, "released" if action == "release" else "void", dry_run=args.dry_run)
    cleared = clear_usage(usage, mid, args.dry_run)
    c = counts(data)
    emit(args, dict(material_id=mid, status=new_status, previous=before, counts=c, usage_cleared=cleared,
                    dry_run=args.dry_run),
         ["正式编号 %s 已%s%s" % (mid, "释放回可用" if action == "release" else "作废",
                                "（dry-run，未写入）" if args.dry_run else ""),
          "原绑定：%s" % (before["asset_id"] or "无"),
          "可用 %d，已分配 %d，已作废 %d" % (c["available"], c["assigned"], c["void"])])
    return 0


def run(args, cfg):
    path = pool_path(args.pool, cfg)
    action = args.action
    if action in ("list", "status"):
        return do_list(args, cfg, path)
    if args.dry_run or action == "status":
        if action == "import":
            return do_import(args, cfg, path)
    with ledger.writing(path, "正式号池"):
        if action == "import":
            return do_import(args, cfg, path)
        if action == "assign":
            return do_assign(args, cfg, path)
        return do_close(args, cfg, path, action)


def assigned_for(cfg, asset_id, variant=None, language=None, explicit_pool=None):
    """render 查询：返回该内部编号已分配的号池记录。"""
    key, lang_suffix = ledger.split_id(asset_id)
    path = pool_path(explicit_pool, cfg)
    data = load(path)
    hits = [e for e in data["entries"] if e["status"] == "assigned" and e.get("asset_id") == key]
    if variant is not None:
        hits = [e for e in hits if (e.get("variant") or "") == variant]
    if language:
        hits = [e for e in hits if e.get("language") == language.upper()]
    return path, hits

"""正式号池：导入叫号系统批量申领的正式编号，终版成片按 KOA 命名规则取号命名，并回填台账和使用记录。

叫号系统目前没有开放接口。号池由每个制作人在本机独立维护。制作人各自在叫号系统批量申领一批正式编号，交给本机 Codex；
Codex 用 ue-mat pool import 导入号池，最终成片导出时用 ue-mat pool assign 取号。
"""
import csv
import io
import json
import re
import sys
from datetime import datetime
from pathlib import Path

from . import ledger, video_size
from .config import pick
from .local import atomic_json, local_path


SCHEMA = "ue-mat-material-pool/v1"
STATUSES = ("available", "assigned", "void")
# 素材类型字母字典（单字母，位于纯数字编号和两位版本号之间）。X 是指定拼接字符，禁止作为类型字母。
TYPE_LETTERS = {
    "A": "UE原创", "B": "UE剪辑素材/二创", "C": "竞品素材测试", "D": "迭代", "E": "商店图",
    "F": "AI混剪", "G": "AI素材", "H": "游戏CG视频", "J": "游戏录屏剪辑+包装", "K": "KOL/口播",
    "M": "不带人的口播素材", "N": "游戏PV视频", "P": "Playable", "Q": "AI短剧", "R": "AI制作的PA",
    "S": "撒网测试", "T": "贴片", "U": "AI拟真的玩法", "V": "图片", "Z": "真人",
}
COMMON_TYPES = ("A", "B", "U", "G", "F", "D", "K", "Q", "R")
TYPE_PIPELINES = {
    "A": "UE管线、AI管线", "B": "UE管线、AI管线", "K": "UE管线、AI管线",
    "F": "AI管线", "G": "AI管线", "U": "AI管线", "Q": "AI管线", "R": "AI管线",
    "D": "其他管线、AI管线", "S": "其他管线、AI管线", "T": "其他管线、AI管线", "V": "其他管线、AI管线", "Z": "其他管线、AI管线", "E": "其他管线、AI管线",
    "C": "其他管线", "H": "其他管线", "J": "其他管线", "M": "其他管线", "N": "其他管线", "P": "其他管线",
}
PA_TYPES = ("P", "R")
NUMBER_ONLY = re.compile(r"[0-9]{4,6}")
# KOA 正式成片文件名：KOA_<编号><类型><变体>_<画幅>_<语言>_<制作者缩写>_<日期>_<制作方>_<描述>
# 画幅写成去掉 x 的数字：9x16 -> 916，16x9 -> 169，1x1 -> 11，4x5 -> 45。
RATIO_CODES = {"9x16": "916", "16x9": "169", "1x1": "11", "4x5": "45"}
DEFAULT_RATIOS = ("9x16", "16x9", "1x1")
DEFAULT_LANGUAGE = "EN"
PREFIX = "KOA"
LANGUAGES = ledger.LANGUAGES
PIXEL_SIZES = {
    "10801920": "9x16", "19201080": "16x9", "10801080": "1x1", "480480": "1x1",
}
TOKEN = re.compile(r"[A-Za-z0-9^]+")
DEFAULT_PRODUCER = "AI&agent"
LEGACY_DEFAULT_PRODUCER = "FP"
EXT = re.compile(r"\.[A-Za-z0-9]{2,4}\Z")
BAD_NAME = re.compile(r'[\\/:*?"<>|\s]')


def add_arguments(parser, action):
    parser.add_argument("--pool", help="本机正式号池 JSON，默认取 material_id_pool_path，否则放在当前用户的 ~/.ue-mat/material_id_pool.json")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出")
    if action == "import":
        parser.add_argument("ids", nargs="*", help="正式编号，可带 KOA_ 前缀或完整 KOA 文件名")
        parser.add_argument("--file", help="正式编号清单（txt 每行一个，或 csv），- 表示从标准输入读取")
        parser.add_argument("--type", dest="type_letter", help="叫号系统申领时已给出的素材大类字母，例如 U；只预先登记，最终命名前仍须制作人确认")
        parser.add_argument("--dry-run", action="store_true", help="只校验和预览，不写号池")
    elif action in ("list", "status"):
        parser.add_argument("--status", choices=STATUSES, help="只看某种状态")
    elif action == "assign":
        parser.add_argument("--asset-id", required=True, help=ledger.ASSET_HELP)
        parser.add_argument("--id", dest="material_id", help="指定使用的正式编号，默认取号池里最早导入且未使用的一个")
        parser.add_argument("--variant", help="同一内部编号下的投放变体标记，例如 A、B；默认按语言区分")
        parser.add_argument("--language", help="语言，例如 EN、JP、ARB。未指定时取内部编号的语言后缀，无后缀时用 EN")
        parser.add_argument("--ratio", action="append", default=[],
                            help="要命名的画幅，可重复；可用 9x16、16x9、1x1、4x5，或比例简称 916、169、11、45，或像素尺寸如 10801920、19201080。默认 9x16、16x9、1x1")
        parser.add_argument("--size-style", choices=("ratio", "pixel"), default="ratio",
                            help="文件名尺寸段写法：ratio 用比例简称（默认），pixel 用像素尺寸")
        parser.add_argument("--creator", help="制作者缩写，可写成 创意^制作 形式")
        parser.add_argument("--date", help="日期 YYYYMMDD，默认今天")
        parser.add_argument("--producer", help="厂商/外包商简称，AI 自制素材默认 AI&agent；非 AI 素材指定其他厂商时使用")
        parser.add_argument("--type", dest="type_letter", help="制作人确认的素材类型字母，例如 U、A、G；纯数字编号必须提供，不替制作人猜")
        parser.add_argument("--version-no", default=None, help="两位版本号，默认 01；同一数字编号的迭代用 02、03 管理")
        parser.add_argument("--channel", help="PA 素材（类型 P 或 R）的渠道")
        parser.add_argument("--project", help="文件名开头的项目代码，默认 KOA")
        parser.add_argument("--description", help="描述，例如 突围")
        parser.add_argument("--ledger", help="本机台账 JSON，默认取 ledger_path")
        parser.add_argument("--usage-log", action="append", default=[], help="要回填 material_id 的使用记录 JSON，可重复")
        parser.add_argument("--rename-dir", help="最终三尺寸成片所在目录：按正式名复制到该目录下以正式编号命名的文件夹")
        parser.add_argument("--source", action="append", default=[], help="源成片，格式 画幅=文件，可重复；默认在 --rename-dir 里按画幅查找")
        parser.add_argument("--final-video", action="append", default=[], help="取号前检查的最终成片，单个文件须 ≤ 100,000,000 字节，可重复；不复制归档时也可用")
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
        target = Path.home() / ".ue-mat" / "material_id_pool.json"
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
        check_pool_key(e.get("material_id"))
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
def check_type(letter):
    letter = (letter or "").strip().upper()
    if letter == "X":
        raise ValueError("X 是指定拼接字符，不能作为素材类型字母")
    if letter not in TYPE_LETTERS:
        raise ValueError("素材类型字母不在字典内：%s。\n%s" % (letter or "（空）", type_hint()))
    return letter


def type_hint():
    common = "、".join("%s %s" % (k, TYPE_LETTERS[k]) for k in COMMON_TYPES)
    full = "、".join("%s %s（%s）" % (k, v, TYPE_PIPELINES[k]) for k, v in TYPE_LETTERS.items())
    return ("请先向制作人确认素材类型字母，再带 --type <字母> 重新执行；不要替制作人猜类型。\n"
            "UE管线/AI管线常用：" + common + "\n完整字典：" + full + "\nX 禁止作为类型字母。")


def check_pool_key(value):
    if isinstance(value, str) and NUMBER_ONLY.fullmatch(value):
        return value
    number, mid = ledger.material_parts(value)
    check_type(mid[len(number)])
    return value


def normalize_id(token):
    """接受纯数字编号 19431、19351A01、带项目前缀的编号或完整正式文件名，返回号池编号。"""
    t = str(token).strip().strip('"').strip("'")
    t = EXT.sub("", t)
    parts = t.split("_")
    if len(parts) > 1 and not parts[0][:1].isdigit():
        t = parts[1]
    else:
        t = parts[0]
    t = t.upper()
    return check_pool_key(t)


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
def valid_producer(value):
    """仅厂商字段额外允许 AI 自制素材的默认值，其他字段仍按原字符集校验。"""
    return value == DEFAULT_PRODUCER or bool(TOKEN.fullmatch(value))


def uses_default_producer(args, cfg):
    explicit = getattr(args, "producer", None)
    if explicit and str(explicit).strip():
        return False
    configured = pick(None, cfg, "material_name_producer")
    return not configured or str(configured).strip() in ("", LEGACY_DEFAULT_PRODUCER, DEFAULT_PRODUCER)


def naming_fields(args, cfg):
    fields = {}
    for key, conf in (("creator", "material_name_creator"), ("producer", "material_name_producer"),
                      ("description", "material_name_description")):
        value = getattr(args, key, None) or pick(None, cfg, conf)
        fields[key] = str(value).strip() if value else None
    # 旧团队配置预填的 FP 在新命名时自动按新默认值处理，不改写本机配置。
    if uses_default_producer(args, cfg):
        fields["producer"] = DEFAULT_PRODUCER
    date = getattr(args, "date", None) or datetime.now().strftime("%Y%m%d")
    if not re.fullmatch(r"[0-9]{8}", date):
        raise ValueError("日期应为 YYYYMMDD：" + date)
    datetime.strptime(date, "%Y%m%d")
    fields["date"] = date
    for key, conf in (("channel", "material_name_channel"), ("project", "material_name_project")):
        value = getattr(args, key, None) or pick(None, cfg, conf)
        fields[key] = str(value).strip() if value else None
    fields["project"] = (fields["project"] or PREFIX).upper()
    for key in ("creator", "producer", "channel", "project", "description"):
        if fields[key] and key != "description":
            valid = valid_producer(fields[key]) if key == "producer" else bool(TOKEN.fullmatch(fields[key]))
            if not valid:
                allowed = "字母、数字和 ^" + ("，或使用 " + DEFAULT_PRODUCER if key == "producer" else "")
                raise ValueError(key + " 只能含" + allowed + "：" + fields[key])
    if fields["description"] and BAD_NAME.search(fields["description"]):
        raise ValueError("描述不能含空格或文件名禁用字符：" + fields["description"])
    return fields


PIXEL_OF = {"9x16": "10801920", "16x9": "19201080", "1x1": "10801080", "4x5": "10801350"}
CODE_TO_RATIO = {v: k for k, v in RATIO_CODES.items()}


def normalize_ratios(values):
    out = []
    for raw in values:
        token = raw.strip()
        low = token.lower()
        if low in RATIO_CODES:
            ratio = low
        elif token in CODE_TO_RATIO:
            ratio = CODE_TO_RATIO[token]
        elif token in PIXEL_SIZES:
            ratio = PIXEL_SIZES[token]
        else:
            raise ValueError("无法识别的尺寸：%s。可用 9x16、16x9、1x1、4x5，比例简称 916、169、11、45，或像素尺寸 10801920、19201080、10801080、480480" % raw)
        if ratio not in out:
            out.append(ratio)
    return out


def size_token(ratio, style, raw_values):
    if style == "pixel":
        for raw in raw_values:
            if raw.strip() in PIXEL_SIZES and PIXEL_SIZES[raw.strip()] == ratio:
                return raw.strip()
        return PIXEL_OF[ratio]
    return RATIO_CODES[ratio]


def official_names(material_id, ratios, language, fields, type_letter=None, size_style="ratio", raw_values=()):
    """图片/视频：[项目]_[编号][类型][版本号]_[尺寸]_[语言]_[创意人]_[时间]_[外包商简称]_[游戏标签]
    PA（类型 P/R）：[项目]_[编号][类型][版本号]_[语言]_[创意人]_[时间]_[外包商简称]_[渠道]_[游戏标签]
    """
    project = fields.get("project") or PREFIX
    if type_letter in PA_TYPES:
        tail = [fields.get("creator"), fields["date"], fields.get("producer"), fields.get("channel"), fields.get("description")]
        complete = all(tail)
        parts_tail = [p for p in tail if p] if complete else []
        name = "_".join([project, material_id, language, *parts_tail])
        return {"pa": name}, complete
    tail = [fields.get("creator"), fields["date"], fields.get("producer"), fields.get("description")]
    complete = all(tail)
    parts_tail = [p for p in tail if p] if complete else []
    ext = ".jpg" if type_letter == "V" else ".mp4"
    names = {}
    for ratio in ratios:
        names[ratio] = "_".join([project, material_id, size_token(ratio, size_style, raw_values), language, *parts_tail]) + ext
    return names, complete


def name_is_complete(name):
    stem = EXT.sub("", name)
    return len(stem.split("_")) >= 8


def stored_producer(files, type_letter):
    for value in files.values():
        if not isinstance(value, str):
            continue
        parts = value.split("_", 7)
        if len(parts) == 8:
            candidate = parts[5] if type_letter in PA_TYPES else parts[6]
            if candidate and valid_producer(candidate):
                return candidate
    return None


def missing_tail(fields):
    labels = {"creator": "制作者缩写 --creator", "producer": "制作方 --producer", "description": "描述 --description"}
    return [labels[k] for k in labels if not fields.get(k)]


# ---------------------------------------------------------------- 使用记录回填
def _usage_paths(values, cfg):
    return [local_path(v, cfg) for v in values]


def _read_usage(path):
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".jsonl":
        rows = [json.loads(line) for line in text.splitlines() if line.strip()]
        return {"jsonl": True, "rows": rows}
    rec = json.loads(text)
    if not isinstance(rec, dict):
        raise ValueError("使用记录顶层必须是 JSON 对象：" + str(path))
    return {"jsonl": False, "rec": rec}


def _usage_records(bundle):
    return bundle["rows"] if bundle["jsonl"] else [bundle["rec"]]


def check_usage(paths, asset_key, material_id):
    records = []
    for path in paths:
        if not path.is_file():
            raise ValueError("找不到使用记录：" + str(path))
        bundle = _read_usage(path)
        rows = _usage_records(bundle)
        if not rows or not all(isinstance(rec, dict) for rec in rows):
            raise ValueError("使用记录必须是 JSON 对象，或每行一个 JSON 对象：" + str(path))
        # 混合新旧记录的 JSONL 先逐行校验，避免取号写入后才发现后面的行格式有误。
        if asset_key not in [ledger.base_id(rec.get("asset_id"), allow_legacy=True) for rec in rows]:
            raise ValueError("使用记录 %s 里没有内部编号 %s" % (path, asset_key))
        records.append((path, bundle))
    return records


def _apply_usage(rec, material_id):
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


def write_usage(records, material_id, asset_key=None):
    for path, bundle in records:
        for rec in _usage_records(bundle):
            if asset_key and ledger.base_id(rec.get("asset_id"), allow_legacy=True) != asset_key:
                continue
            _apply_usage(rec, material_id)
        if bundle["jsonl"]:
            path.write_text("".join(json.dumps(rec, ensure_ascii=False) + "\n" for rec in bundle["rows"]), encoding="utf-8")
        else:
            atomic_json(path, bundle["rec"])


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
    video_size.enforce([src for _, src, dst in plan if video_size.applies_to_copy(src, dst)])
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
    bound_type = check_type(args.type_letter) if getattr(args, "type_letter", None) else None
    by_id = {e["material_id"]: e for e in data["entries"]}
    for token in tokens:
        try:
            mid = normalize_id(token)
        except ValueError:
            invalid.append(str(token))
            continue
        if mid in existing:
            duplicate.append(mid)
            entry = by_id.get(mid)
            if bound_type and entry is not None and not entry.get("material_type"):
                entry["material_type"] = bound_type
                entry["history"].append(dict(at=now(), action="bind-type", material_type=bound_type))
            continue
        existing.add(mid)
        number = mid if NUMBER_ONLY.fullmatch(mid) else ledger.material_parts(mid)[0]
        entry = dict(material_id=mid, material_number=number, status="available", asset_id=None,
                     variant=None, language=None, files={}, assigned_at=None,
                     history=[dict(at=now(), action="import")])
        own_type = bound_type
        if not NUMBER_ONLY.fullmatch(mid):
            own_type = mid[len(number)]
            if bound_type and bound_type != own_type:
                raise ValueError("编号 %s 已带类型字母 %s，与 --type %s 不一致，整批未导入" % (mid, own_type, bound_type))
        if own_type:
            entry["material_type"] = own_type
            entry["history"][0]["material_type"] = own_type
        data["entries"].append(entry)
        by_id[mid] = entry
        added.append(mid)
    invalid = [t for t in invalid if t.strip().lower() not in ("material_id", "material_number", "id", "正式编号")]
    if invalid:
        raise ValueError("以下编号不符合正式编号格式（纯数字编号，或 编号+类型字母+两位版本号），整批未导入：" + "、".join(invalid))
    if (added or bound_type) and not args.dry_run:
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
        if e["status"] == "assigned" and not NUMBER_ONLY.fullmatch(e["material_id"]):
            bind = " -> %s（变体 %s，语言 %s）" % (e.get("asset_id"), e.get("variant") or "-", e.get("language") or "-")
        kind = e.get("material_type")
        kind_text = "  类型 %s %s" % (kind, TYPE_LETTERS.get(kind, "")) if kind else ""
        lines.append("%s  %s%s%s" % (e["material_id"], e["status"], kind_text, bind))
        for v in e.get("versions", []):
            lines.append("  %s  %s -> %s（变体 %s，语言 %s）" % (
                v["material_id"], v.get("status"), v.get("asset_id") or "-", v.get("variant") or "-", v.get("language") or "-"))
    emit(args, dict(pool=str(path), counts=c, entries=entries), lines)
    return 0


def _binding(args, cfg):
    key, lang_suffix = ledger.working_id(args.asset_id, cfg, explicit=args.ledger)
    language = ledger.check_language((args.language or lang_suffix or DEFAULT_LANGUAGE).upper())
    variant = args.variant.strip() if args.variant else None
    if variant and not re.fullmatch(r"[A-Za-z0-9_-]{1,16}", variant):
        raise ValueError("变体标记只能含字母、数字、下划线和连字符：" + variant)
    return key, variant, language


def _version_no(args):
    value = args.version_no if args.version_no is not None else "01"
    if not re.fullmatch(r"[0-9]{2}", value) or value == "00":
        raise ValueError("版本号应为两位数字，例如 01、02：" + str(value))
    return value


def _type_of(material_id):
    if NUMBER_ONLY.fullmatch(material_id):
        return None
    number, _ = ledger.material_parts(material_id)
    return material_id[len(number)]


def _active_versions(entry):
    return [v for v in entry.get("versions", []) if v.get("status") == "assigned"]


def _same_slot(rec, key, slot, language):
    return rec.get("asset_id") == key and (rec.get("variant") or "") == slot and rec.get("language") == language


def do_assign(args, cfg, path):
    from contextlib import ExitStack
    with ExitStack() as stack:
        return _do_assign(args, cfg, path, stack)


def _do_assign(args, cfg, path, stack):
    key, variant, language = _binding(args, cfg)
    ratios = normalize_ratios(args.ratio) or list(DEFAULT_RATIOS)
    fields = naming_fields(args, cfg)
    led_path = ledger.ledger_path(args.ledger, cfg)
    usage = _usage_paths(args.usage_log, cfg)
    data = load(path)
    slot = variant if variant is not None else ""
    want_type = check_type(args.type_letter) if args.type_letter else None
    version_no = _version_no(args)

    entry = None
    composed = None
    if args.material_id:
        mid = normalize_id(args.material_id)
        entry = next((e for e in data["entries"] if e["material_id"] == mid), None)
        if entry is None and not NUMBER_ONLY.fullmatch(mid):
            # 指定了拼好的正式编号时，也允许号池里只有对应的纯数字编号。
            number, _ = ledger.material_parts(mid)
            entry = next((e for e in data["entries"] if e["material_id"] == number), None)
            composed = mid
        if entry is None:
            raise ValueError("正式编号 %s 不在号池里，请先导入制作人申领的编号" % mid)
    else:
        entry = next((e for e in data["entries"] if e["status"] == "assigned" and not NUMBER_ONLY.fullmatch(e["material_id"])
                      and _same_slot(e, key, slot, language)), None)
        if entry is None:
            for e in data["entries"]:
                if NUMBER_ONLY.fullmatch(e["material_id"]) and any(_same_slot(v, key, slot, language) for v in _active_versions(e)):
                    entry = e
                    break
        if entry is None:
            entry = next((e for e in data["entries"] if e["status"] == "available"), None)
        if entry is None:
            raise ValueError("号池里没有可用的正式编号，请制作人再批量申领一批后导入")
    if entry["status"] == "void":
        raise ValueError("正式编号 %s 已作废，不能使用" % entry["material_id"])

    numeric = bool(NUMBER_ONLY.fullmatch(entry["material_id"]))
    version_rec = None
    if numeric:
        versions = entry.setdefault("versions", [])
        if composed:
            number, _ = ledger.material_parts(composed)
            want_type = want_type or _type_of(composed)
            version_no = composed[-2:]
        existing = next((v for v in _active_versions(entry) if _same_slot(v, key, slot, language)
                         and (args.version_no is None and composed is None or v.get("version_no") == version_no)), None)
        if existing is None and args.version_no is None and composed is None:
            existing = next((v for v in _active_versions(entry) if _same_slot(v, key, slot, language)), None)
        if existing is not None:
            version_rec = existing
            mid = existing["material_id"]
            type_letter = _type_of(mid)
            if want_type and want_type != type_letter:
                raise ValueError("正式编号 %s 的类型字母是 %s，与传入的 --type %s 不一致" % (mid, type_letter, want_type))
            reused = True
        else:
            if not want_type:
                pre = entry.get("material_type")
                if pre:
                    raise ValueError(
                        "号池编号 %s 预先登记的素材类型是 %s - %s。请制作人确认沿用，或改成其他类型；确认后再带 --type <字母> 执行，不要替制作人直接采用。\n%s"
                        % (entry["material_id"], pre, TYPE_LETTERS.get(pre, ""), type_hint()))
                raise ValueError("号池编号 %s 是纯数字编号，最终成片命名前必须确认素材类型。\n%s" % (entry["material_id"], type_hint()))
            mid = entry["material_id"] + want_type + version_no
            type_letter = want_type
            clash = next((v for v in versions if v["material_id"] == mid and v.get("status") == "assigned"), None)
            if clash is not None:
                raise ValueError("正式编号 %s 已分配给 %s（变体 %s，语言 %s），不能重复分配" % (
                    mid, clash.get("asset_id"), clash.get("variant") or "-", clash.get("language") or "-"))
            reused = False
    else:
        mid = entry["material_id"]
        type_letter = _type_of(mid)
        if composed and composed != mid:
            raise ValueError("正式编号 %s 与号池里的 %s 不一致" % (composed, mid))
        if want_type and want_type != type_letter:
            raise ValueError("正式编号 %s 已带类型字母 %s，与传入的 --type %s 不一致" % (mid, type_letter, want_type))
        if args.version_no and mid[-2:] != version_no:
            raise ValueError("正式编号 %s 已带版本号 %s，与传入的 --version-no %s 不一致" % (mid, mid[-2:], version_no))
        if entry["status"] == "assigned" and not _same_slot(entry, key, slot, language):
            raise ValueError("正式编号 %s 已分配给 %s（变体 %s，语言 %s），不能重复分配" % (
                mid, entry.get("asset_id"), entry.get("variant") or "-", entry.get("language") or "-"))
        reused = entry["status"] == "assigned"

    holder = version_rec if version_rec is not None else entry
    # 重复执行已完成命名的记录时保留已存厂商，历史 FP 文件不自动改名。
    if reused and uses_default_producer(args, cfg):
        previous = stored_producer(holder.get("files") or {}, type_letter)
        if previous:
            fields["producer"] = previous
    names, complete = official_names(mid, ratios, language, fields, type_letter, getattr(args, "size_style", "ratio"), args.ratio)
    if reused and not complete:
        old_files = holder.get("files") or {}
        if any(name_is_complete(v) for v in old_files.values()):
            names = dict(names, **{k: v for k, v in old_files.items() if k in names or not names})
            if type_letter in PA_TYPES and old_files.get("pa"):
                names = {"pa": old_files["pa"]}
            complete = True
    check_usage(usage, key, mid)
    video_size.enforce([local_path(p, cfg) for p in getattr(args, "final_video", None) or []])
    copies = None if type_letter in PA_TYPES else plan_copies(args, cfg, mid, names, ratios)
    if type_letter in PA_TYPES and (args.rename_dir or args.source):
        raise ValueError("PA 素材不按三尺寸复制命名")

    staged = []
    if copies and not args.dry_run:
        import shutil
        import tempfile
        target_dir, plan = copies
        staging = Path(stack.enter_context(tempfile.TemporaryDirectory(prefix=".ue-mat-final-", dir=str(target_dir.parent))))
        for ratio, src, dst in plan:
            temp = staging / dst.name
            shutil.copy2(src, temp)
            if video_size.applies_to_copy(src, dst):
                video_size.enforce([temp])
            staged.append((temp, dst))

    stamp = now()
    if numeric:
        if not reused:
            version_rec = dict(material_id=mid, type=type_letter, version_no=mid[-2:], status="assigned",
                               asset_id=key, variant=variant, language=language, files=names, assigned_at=stamp)
            entry["versions"].append(version_rec)
            entry["history"].append(dict(at=stamp, action="assign", material_id=mid, type=type_letter,
                                        asset_id=args.asset_id, variant=variant, language=language))
        else:
            version_rec["files"] = dict(version_rec.get("files") or {}, **names)
        entry["status"] = "assigned" if _active_versions(entry) else entry["status"]
        assigned_at = version_rec.get("assigned_at")
    else:
        if not reused:
            entry.update(status="assigned", asset_id=key, variant=variant, language=language, files=names, assigned_at=stamp)
            entry["history"].append(dict(at=stamp, action="assign", asset_id=args.asset_id, variant=variant, language=language))
        else:
            entry["files"] = dict(entry.get("files") or {}, **names)
        assigned_at = entry.get("assigned_at")
    number = entry["material_number"]
    official = dict(variant=variant, language=language, material_number=number, material_id=mid, files=names,
                    folder=mid, assigned_at=assigned_at, status="assigned")

    ledger.bind_official(led_path, args.asset_id, official, dry_run=True)
    if not args.dry_run:
        atomic_json(path, data)
    with ledger.writing(led_path) if not args.dry_run else _noop():
        row = ledger.bind_official(led_path, args.asset_id, official, dry_run=args.dry_run)
    if usage and not args.dry_run:
        write_usage(check_usage(usage, key, mid), mid, key)
    copied = []
    if copies:
        target_dir, plan = copies
        if not args.dry_run:
            import shutil
            target_dir.mkdir(parents=True, exist_ok=True)
            created = []
            try:
                for temp, dst in staged:
                    if dst.exists():
                        raise ValueError("目标已存在，不覆盖：" + str(dst))
                    temp.rename(dst)
                    created.append(dst)
            except (OSError, ValueError):
                for dst in created:
                    try:
                        dst.unlink()
                    except OSError:
                        pass
                raise
        copied = [str(dst) for _, _, dst in plan]

    c = counts(data)
    lines = ["正式编号 %s %s %s（变体 %s，语言 %s，类型 %s %s）" % (
                 mid, "已分配给" if not reused else "此前已分配给", key, variant or "-", language,
                 type_letter, TYPE_LETTERS.get(type_letter, "")),
             "号池 %s%s：可用 %d，已分配 %d，已作废 %d" % (path, "（dry-run，未写入）" if args.dry_run else "",
                                                    c["available"], c["assigned"], c["void"]),
             "归档文件夹：%s/" % mid]
    lines += ["  %s  %s" % (ratio, name) for ratio, name in names.items()]
    if not complete:
        need = missing_tail(fields)
        if type_letter in PA_TYPES and not fields.get("channel"):
            need.append("渠道 --channel")
        lines.append("提示：文件名暂未带 " + "、".join(need) + "，补齐后才是完整正式文件名。")
    lines.append("台账 %s：%s" % (led_path, "dry-run 未写入" if args.dry_run else "已回填"))
    if usage:
        lines.append("使用记录：%s" % ("dry-run 未写入" if args.dry_run else "已回填 " + "、".join(str(p) for p in usage)))
    if copied:
        lines.append(("dry-run 将复制：" if args.dry_run else "已复制：") + "、".join(copied))
    emit(args, dict(material_id=mid, material_number=number, asset_id=key, variant=variant, language=language,
                    type=type_letter, files=names, folder=mid, name_complete=complete, reused=reused, dry_run=args.dry_run,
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
    version_rec = None
    if entry is None and not NUMBER_ONLY.fullmatch(mid):
        number, _ = ledger.material_parts(mid)
        entry = next((e for e in data["entries"] if e["material_id"] == number), None)
        if entry is not None:
            version_rec = next((v for v in entry.get("versions", []) if v["material_id"] == mid), None)
            if version_rec is None:
                raise ValueError("正式编号 %s 不在号池里" % mid)
    if entry is None:
        raise ValueError("正式编号 %s 不在号池里" % mid)
    if entry["status"] == "void":
        raise ValueError("正式编号 %s 已作废" % mid)

    numeric_parent = NUMBER_ONLY.fullmatch(entry["material_id"]) and version_rec is None and mid == entry["material_id"]
    if numeric_parent and action == "release":
        active = _active_versions(entry)
        if len(active) != 1:
            raise ValueError("纯数字编号 %s 下有 %d 个已分配版本，请用拼好的正式编号指定要释放的那一个" % (mid, len(active)))
        version_rec = active[0]
        mid = version_rec["material_id"]

    if version_rec is not None:
        if version_rec.get("status") == "void":
            raise ValueError("正式编号 %s 已作废" % mid)
        if action == "release" and version_rec.get("status") != "assigned":
            raise ValueError("正式编号 %s 尚未分配，无需释放" % mid)
        before = dict(asset_id=version_rec.get("asset_id"), variant=version_rec.get("variant"), language=version_rec.get("language"))
        new_status = "released" if action == "release" else "void"
        entry["history"].append(dict(at=now(), action=action, reason=args.reason, material_id=mid, previous=before,
                                     previous_status=version_rec.get("status")))
        version_rec.update(status="released" if action == "release" else "void", asset_id=None, variant=None,
                           language=None, files={})
        if action == "void" and not _active_versions(entry):
            entry["status"] = "void"
        elif not _active_versions(entry):
            entry["status"] = "available"
        ledger_id = mid
    else:
        if numeric_parent and action == "void":
            before = dict(asset_id=None, variant=None, language=None)
            for v in entry.get("versions", []):
                if v.get("status") == "assigned":
                    v["status"] = "void"
            entry["history"].append(dict(at=now(), action=action, reason=args.reason, previous=before,
                                         previous_status=entry["status"]))
            entry["status"] = "void"
            ledger_id = None
            new_status = "void"
        else:
            if action == "release" and entry["status"] != "assigned":
                raise ValueError("正式编号 %s 尚未分配，无需释放；不再使用请用 void 作废" % mid)
            before = dict(asset_id=entry.get("asset_id"), variant=entry.get("variant"), language=entry.get("language"))
            new_status = "available" if action == "release" else "void"
            entry["history"].append(dict(at=now(), action=action, reason=args.reason, previous=before,
                                         previous_status=entry["status"]))
            entry.update(status=new_status, asset_id=None, variant=None, language=None, files={}, assigned_at=None)
            ledger_id = mid

    if not args.dry_run:
        atomic_json(path, data)
    if ledger_id and before["asset_id"]:
        with ledger.writing(led_path) if not args.dry_run else _noop():
            ledger.mark_official(led_path, ledger_id, "released" if action == "release" else "void", dry_run=args.dry_run)
    cleared = clear_usage(usage, ledger_id or mid, args.dry_run) if (ledger_id or mid) else []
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
    key, lang_suffix = ledger.working_id(asset_id, cfg)
    language = ledger.check_language(language.upper()) if language else lang_suffix
    path = pool_path(explicit_pool, cfg)
    data = load(path)
    hits = [e for e in data["entries"] if e["status"] == "assigned" and e.get("asset_id") == key]
    for e in data["entries"]:
        for v in e.get("versions", []):
            if v.get("status") == "assigned" and v.get("asset_id") == key:
                hits.append(v)
    if variant is not None:
        hits = [e for e in hits if (e.get("variant") or "") == variant]
    if language:
        hits = [e for e in hits if e.get("language") == language]
    return path, hits

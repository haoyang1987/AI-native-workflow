"""本机编号台账。正式编号只由正式号池（ue-mat pool assign）回填。"""
import json
import re
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

from .config import pick
from .local import atomic_json, local_path


SCHEMA = "ue-mat-ledger/v1"
ASSET_HELP = "项目-YYYYMMDD-制作人代号-两位序号，代号用英文字母或数字，可附 _v2、_9x16，语言放最后（如 _EN、_ARB）"
LANGUAGES = ("EN", "ZH", "CN", "KR", "JP", "RU", "TW", "DE", "FR", "ES",
             "PL", "TR", "AR", "LD", "ARB", "PT", "TH", "IT", "VN", "AE")
_PREFIX = r"(?P<base>[^\W_]+(?:_[^\W_]+)*-(?P<date>[0-9]{8})-"
_TAIL = (r"[0-9]{2})(?P<suffix>(?:_(?:v[1-9][0-9]*|[1-9][0-9]*x[1-9][0-9]*)){0,2})"
         r"(?:_(?P<lang>[A-Z]{2,3}))?")
ASSET = re.compile(_PREFIX + r"[A-Za-z0-9]+-" + _TAIL)
# 读取旧台账、历史周报时保留原基编号，不给历史数据猜代号。
_LEGACY_ASSET = re.compile(_PREFIX + _TAIL)
# 叫号系统正式编号：作品编号 + 类型字母 + 两位变体号，例如 19351A01、19431U01。
MATERIAL = re.compile(r"(?P<number>[0-9]{4,6})(?P<kind>[A-Z])(?P<variant>[0-9]{2})")
OFFICIAL_FIELDS = ("variant", "language", "material_number", "material_id", "files", "folder",
                   "assigned_at", "status")


def add_arguments(parser):
    parser.add_argument("--asset-id", required=True, help=ASSET_HELP)
    parser.add_argument("--material-number", help="不手工填写，由正式号池 ue-mat pool assign 回填")
    parser.add_argument("--material-id", help="不手工填写，由正式号池 ue-mat pool assign 回填")
    parser.add_argument("--ledger", help="本机台账 JSON，默认取 ledger_path 或当前目录 ue_mat_ledger.json")
    parser.add_argument("--dry-run", action="store_true", help="校验并预览，不写台账")


def check_language(code):
    if code not in LANGUAGES:
        raise ValueError("语言不在白名单内：%s。可用：%s" % (code, "、".join(LANGUAGES)))
    return code


def split_id(value, *, allow_legacy=False):
    """返回 (基编号, 语言或 None)。语言后缀不参与归属判断。"""
    match = ASSET.fullmatch(value) if isinstance(value, str) else None
    if match and match["lang"]:
        check_language(match["lang"])
    if not match and allow_legacy and isinstance(value, str):
        match = _LEGACY_ASSET.fullmatch(value)
    if not match:
        raise ValueError("asset_id 格式错误，应为 " + ASSET_HELP)
    suffixes = match["suffix"].split("_")[1:]
    if len({s.startswith("v") for s in suffixes}) != len(suffixes):
        raise ValueError("asset_id 只能附一个轮次和一个画幅")
    try:
        datetime.strptime(match["date"], "%Y%m%d")
    except ValueError:
        raise ValueError("asset_id 立项日期无效：" + match["date"]) from None
    return match["base"], match["lang"]


def base_id(value, *, allow_legacy=False):
    return split_id(value, allow_legacy=allow_legacy)[0]


def material_parts(value):
    match = MATERIAL.fullmatch(value) if isinstance(value, str) else None
    if not match:
        raise ValueError("正式编号格式错误，应为 作品编号+类型字母+两位变体号，例如 19351A01：" + repr(value))
    return match["number"], value


@contextmanager
def writing(path, label="台账"):
    # 原子替换保护读取；独占锁覆盖读取到替换的全过程，避免并发回填丢失。
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_name(path.name + ".lock")
    try:
        handle = lock.open("x")
    except FileExistsError:
        raise ValueError(label + "被锁定，请核查其他写入任务：" + str(lock)) from None
    try:
        with handle:
            yield
    finally:
        lock.unlink()


def load(path):
    if not path.exists():
        return {"schema": SCHEMA, "records": []}
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or not isinstance(data.get("records"), list):
        raise ValueError("文件不是 ue-mat 台账，拒绝覆盖：" + str(path))
    seen = set()
    for row in data["records"]:
        if not isinstance(row, dict) or not isinstance(row.get("variants"), list):
            raise ValueError("台账记录结构异常，拒绝覆盖")
        key = base_id(row.get("asset_id"), allow_legacy=True)
        if key != row["asset_id"] or key in seen or any(
                base_id(v, allow_legacy=True) != key for v in row["variants"]):
            raise ValueError("台账编号重复或归属异常：" + key)
        official = row.get("official", [])
        if not isinstance(official, list) or any(
                not isinstance(o, dict) or not isinstance(o.get("material_id"), str) for o in official):
            raise ValueError("台账正式编号列表结构异常，拒绝覆盖：" + key)
        seen.add(key)
    return data


def ledger_path(explicit, cfg):
    target = pick(explicit, cfg, "ledger_path") or Path.cwd() / "ue_mat_ledger.json"
    return local_path(target, cfg)


def working_id(value, cfg=None, *, explicit=None, data=None):
    """新任务用四段编号。仅本机台账中已登记的三段基号可以原名续作。"""
    key, language = split_id(value, allow_legacy=True)
    if _LEGACY_ASSET.fullmatch(key):
        if language:
            check_language(language)
        # 登记和回填复用当前台账，避免检查后另读一份数据再创建记录。
        if data is None:
            data = load(ledger_path(explicit, cfg or {}))
        if not any(row["asset_id"] == key for row in data["records"]):
            raise ValueError("本机台账没有该历史基编号，新任务须填写制作人代号：" + ASSET_HELP)
    return key, language


def _row(data, key):
    row = next((r for r in data["records"] if r["asset_id"] == key), None)
    if row is None:
        row = dict(asset_id=key, material_number=None, material_id=None, variants=[])
        data["records"].append(row)
    return row


def _note_variant(row, asset_id, key):
    if asset_id != key and asset_id not in row["variants"]:
        row["variants"].append(asset_id)
        return True
    return False


def update(args, path):
    data = load(path)
    key, _ = working_id(args.asset_id, data=data)
    existed = any(r["asset_id"] == key for r in data["records"])
    row = _row(data, key)
    changed = _note_variant(row, args.asset_id, key) or not existed
    if changed and not args.dry_run:
        atomic_json(path, data)
    status = "dry-run，未写入" if args.dry_run else ("已更新" if changed else "记录一致，未改动")
    print("台账 %s（%s，共 %d 条）" % (path, status, len(data["records"])))
    print(json.dumps(row, ensure_ascii=False))
    return 0


def active_official(row):
    return [o for o in row.get("official", []) if o.get("status", "assigned") == "assigned"]


def refresh_primary(row):
    """顶层 material_id 保持兼容：取最早仍有效的正式编号；全部释放或作废时清空。"""
    active = active_official(row)
    row["material_id"] = active[0]["material_id"] if active else None
    row["material_number"] = active[0].get("material_number") if active else None


def bind_official(path, asset_id, entry, dry_run=False):
    """把号池分配的正式编号写进台账。同一内部编号可挂多个正式编号（多个投放变体）。"""
    data = load(path)
    key, _ = working_id(asset_id, data=data)
    row = _row(data, key)
    _note_variant(row, asset_id, key)
    official = row.setdefault("official", [])
    for other in data["records"]:
        for o in other.get("official", []):
            if o["material_id"] == entry["material_id"] and o.get("status", "assigned") == "assigned":
                same = other is row and o.get("variant") == entry.get("variant") and o.get("language") == entry.get("language")
                if not same:
                    raise ValueError("台账里正式编号 %s 已绑定 %s，不能重复绑定" % (entry["material_id"], other["asset_id"]))
    current = next((o for o in official if o.get("variant") == entry.get("variant")
                    and o.get("language") == entry.get("language") and o.get("status", "assigned") == "assigned"), None)
    if current is not None and current["material_id"] != entry["material_id"]:
        # 同一数字编号的迭代用两位版本号区分，例如 19431U01 与 19431U02，可以同时记在同一变体下。
        def stem(mid):
            return mid[:-2] if len(mid) > 2 else mid
        if not (stem(current["material_id"]) == stem(entry["material_id"]) and current["material_id"][-2:].isdigit() and entry["material_id"][-2:].isdigit()):
            raise ValueError("台账里 %s 的变体 %s/%s 已绑定正式编号 %s，请先释放" % (
                key, entry.get("variant") or "-", entry.get("language") or "-", current["material_id"]))
        current = None
    if current is None:
        official.append(dict(entry))
    else:
        current.update(entry)
    refresh_primary(row)
    if not dry_run:
        atomic_json(path, data)
    return row


def mark_official(path, material_id, status, dry_run=False):
    """号池释放或作废时，同步把台账里的对应正式编号标为 released / void，不删除历史。"""
    if not path.exists():
        return None
    data = load(path)
    hit = None
    for row in data["records"]:
        for o in row.get("official", []):
            if o["material_id"] == material_id and o.get("status", "assigned") == "assigned":
                o["status"] = status
                refresh_primary(row)
                hit = row
    if hit is not None and not dry_run:
        atomic_json(path, data)
    return hit


def run(args, cfg):
    if args.material_number or args.material_id:
        raise ValueError("正式编号不手工填写：请用 ue-mat pool assign 从正式号池取号并自动回填")
    path = ledger_path(args.ledger, cfg)
    if args.dry_run:
        return update(args, path)
    with writing(path):
        return update(args, path)

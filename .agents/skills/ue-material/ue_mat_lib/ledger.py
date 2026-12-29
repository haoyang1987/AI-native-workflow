"""本机编号台账。正式号仅按调用方提供的值回填。"""
import json
import re
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

from .config import is_placeholder, pick
from .local import atomic_json, local_path


SCHEMA = "ue-mat-ledger/v1"
ASSET = re.compile(r"(?P<base>[^\W_]+(?:_[^\W_]+)*-(?P<date>[0-9]{8})-[0-9]{2})"
                   r"(?P<suffix>(?:_(?:v[1-9][0-9]*|[1-9][0-9]*x[1-9][0-9]*)){0,2})")


def add_arguments(parser):
    parser.add_argument("--asset-id", required=True, help="项目-YYYYMMDD-两位序号，可附轮次和画幅")
    parser.add_argument("--material-number", help="企业系统返回的正式叫号")
    parser.add_argument("--material-id", help="企业系统返回的素材编号")
    parser.add_argument("--ledger", help="本机台账 JSON，默认取 ledger_path 或当前目录 ue_mat_ledger.json")
    parser.add_argument("--dry-run", action="store_true", help="校验并预览，不写台账")


def base_id(value):
    match = ASSET.fullmatch(value) if isinstance(value, str) else None
    if not match:
        raise ValueError("asset_id 格式错误，应为 项目-YYYYMMDD-两位序号，可附 _v2、_9x16 等后缀")
    suffixes = match["suffix"].split("_")[1:]
    if len({s.startswith("v") for s in suffixes}) != len(suffixes):
        raise ValueError("asset_id 只能附一个轮次和一个画幅")
    try:
        datetime.strptime(match["date"], "%Y%m%d")
    except ValueError:
        raise ValueError("asset_id 立项日期无效：" + match["date"]) from None
    return match["base"]


@contextmanager
def writing(path):
    # 原子替换保护读取；独占锁覆盖读取到替换的全过程，避免并发回填丢失。
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_name(path.name + ".lock")
    try:
        handle = lock.open("x")
    except FileExistsError:
        raise ValueError("台账被锁定，请核查其他写入任务：" + str(lock)) from None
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
        key = base_id(row.get("asset_id"))
        if key != row["asset_id"] or key in seen or any(base_id(v) != key for v in row["variants"]):
            raise ValueError("台账编号重复或归属异常：" + key)
        seen.add(key)
    return data


def update(args, path):
    key = base_id(args.asset_id)
    data = load(path)
    rows = data["records"]
    row = next((r for r in rows if r["asset_id"] == key), None)
    changed = row is None
    if row is None:
        row = dict(asset_id=key, material_number=None, material_id=None, variants=[])
        rows.append(row)
    for field in ("material_number", "material_id"):
        value = getattr(args, field)
        if value is None:
            continue
        if is_placeholder(value) or any(c.isspace() for c in value):
            raise ValueError(field + " 不能为空、含空白或使用占位符")
        old = row.get(field)
        if old is not None and old != value:
            raise ValueError("%s 的 %s 冲突，已登记 %s，收到 %s，未写入" % (key, field, old, value))
        if old is None:
            row[field] = value
            changed = True
    if args.asset_id != key and args.asset_id not in row["variants"]:
        row["variants"].append(args.asset_id)
        changed = True
    if changed and not args.dry_run:
        atomic_json(path, data)
    status = "dry-run，未写入" if args.dry_run else ("已更新" if changed else "记录一致，未改动")
    print("台账 %s（%s，共 %d 条）" % (path, status, len(rows)))
    print(json.dumps(row, ensure_ascii=False))
    return 0


def run(args, cfg):
    target = pick(args.ledger, cfg, "ledger_path") or Path.cwd() / "ue_mat_ledger.json"
    path = local_path(target, cfg)
    if args.dry_run:
        return update(args, path)
    with writing(path):
        return update(args, path)

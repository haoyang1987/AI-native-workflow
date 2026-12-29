"""每个套件、类型一条核验记录。仅在已配置的共享目录更新状态表。"""
import argparse
import json
from datetime import date
from pathlib import Path

from .config import pick
from .ledger import writing
from .local import atomic_json

SCHEMA = "ue-asset-status/v1"
KINDS = ("scene", "character")
STATES = ("complete", "incomplete")


def add_arguments(group):
    sub = group.add_subparsers(dest="operation", required=True)
    for action in ("list", "get", "set"):
        p = sub.add_parser(action)
        p.add_argument("--config", default=argparse.SUPPRESS)
        p.add_argument("--json", action="store_true")
        p.add_argument("--kit", required=action != "list", help="索引中的完整一级目录或精确相对路径，不用模糊短号")
        p.add_argument("--kind", choices=KINDS, required=action == "set")
        if action == "set":
            p.add_argument("--status", choices=STATES, required=True)
            p.add_argument("--missing", action="append", default=[], help="缺失项，每项传一次")
            p.add_argument("--verifier", help="核验人代号，默认取 member_alias")
            p.add_argument("--date", default=date.today().isoformat(), help="核验日期 YYYY-MM-DD")
            p.add_argument("--notes", default="")


def table_path(cfg):
    path = pick(None, cfg, "nas_writable_index_root")
    if not path:
        raise ValueError("请配置 nas_writable_index_root，仅存缩略图映射和共享状态表")
    root = Path(path).expanduser()
    if not root.is_absolute() or not root.is_dir():
        raise ValueError("共享状态目录须为已存在的绝对路径")
    source = pick(None, cfg, "nas_readonly_source")
    if source and root.resolve().is_relative_to(Path(source).expanduser().resolve()):
        raise ValueError("共享状态目录不能位于 NAS 只读资产源内")
    table = root / "asset_status.json"
    if table.is_symlink():
        raise ValueError("共享状态表不能是符号链接")
    return table


def kit_id(value):
    if not isinstance(value, str):
        raise ValueError("套件编号必须是字符串")
    key = value.strip().replace("\\", "/")
    if ":" in key or any(part in ("", ".", "..") for part in key.split("/")):
        raise ValueError("请用套件编号或索引中的相对路径")
    return key


def validate(row):
    if not isinstance(row, dict) or row.get("kind") not in KINDS or row.get("status") not in STATES:
        raise ValueError("核验类型或状态无效")
    key = kit_id(row.get("kit"))
    missing = row.get("missing")
    if not isinstance(missing, list) or any(not isinstance(x, str) or not x.strip() for x in missing):
        raise ValueError("缺失清单必须是非空文本组成的数组，完整时用空数组")
    if bool(missing) != (row["status"] == "incomplete"):
        raise ValueError("incomplete 必须列出 --missing，complete 不得带缺失项")
    if not isinstance(row.get("verifier"), str) or not row["verifier"].strip():
        raise ValueError("请传 --verifier 或配置 member_alias")
    if not isinstance(row.get("notes"), str):
        raise ValueError("备注必须是文本")
    day = row.get("date")
    if not isinstance(day, str) or date.fromisoformat(day).isoformat() != day:
        raise ValueError("核验日期应为 YYYY-MM-DD")
    return key.casefold(), row["kind"]


def read(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return {}
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or not isinstance(data.get("records"), list):
        raise ValueError("共享状态表结构异常，拒绝覆盖")
    records = {}
    for row in data["records"]:
        key = validate(row)
        if key in records:
            raise ValueError("共享状态表套件和类型重复，拒绝覆盖")
        records[key] = row
    return records


def describe(row):
    return " · ".join(filter(None, (
        row["kit"], row["kind"], row["status"],
        "缺 " + "、".join(row["missing"]) if row["missing"] else "",
        row["verifier"], row["date"], row["notes"])))


def run(a, cfg):
    path = table_path(cfg)
    if a.operation == "set":
        if not pick(None, cfg, "nas_readonly_source"):
            raise ValueError("须先配置 nas_readonly_source 以核对只读边界")
        row = dict(kit=kit_id(a.kit), kind=a.kind, status=a.status, missing=a.missing,
                   verifier=pick(a.verifier, cfg, "member_alias"), date=a.date, notes=a.notes)
        key = validate(row)
        with writing(path, "共享状态表"):
            records = read(path)
            records[key] = row
            atomic_json(path, dict(schema=SCHEMA, records=list(records.values())))
        rows = [row]
    else:
        kit = kit_id(a.kit).casefold() if a.kit is not None else None
        rows = [v for (k, kind), v in read(path).items()
                if (kit is None or k == kit) and (not a.kind or a.kind == kind)]
    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print("\n".join(map(describe, rows)) or "未核验")
    return int(a.operation == "get" and not rows)

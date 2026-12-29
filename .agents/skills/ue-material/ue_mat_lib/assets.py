"""KOA inventory, read-only queries and single-package selection."""
import json
import os
import re
import sys
from pathlib import Path

from . import archives as A, asset_status, config as C
from .local import local_path, reparse


def add_arguments(p, action):
    if action in ("index", "pull"):
        p.add_argument("--source", help="只读归档源根目录")
        p.add_argument("--seven-zip", help="7-Zip 命令行程序路径")
    if action == "index":
        p.add_argument("--out-dir", "--output-dir", help="本机索引目录")
        p.add_argument("--jobs", type=int, choices=range(1, 9), default=4, help="清单并发数（默认 4）")
        p.add_argument("--incremental", action="store_true", help="只复用同源、大小和时间一致的成功清单")
    else:
        p.add_argument("--kit", "--number", help="素材编号、一级目录或精确相对路径")
    if action in ("list", "pull"):
        p.add_argument("--index", help="本机 JSON 索引文件")
        p.add_argument("--relative-path", "--path", help="精确的包相对路径")
    if action == "list":
        p.add_argument("--keyword", "-k", help="路径、项目、版本或场景角色关键字")
        p.add_argument("--type", choices=A.TYPES)
        p.add_argument("--scene", nargs="?", const="", help="有场景线索，可指定关键字")
        p.add_argument("--character", nargs="?", const="", help="有角色线索，可指定关键字")
        p.add_argument("--json", action="store_true")
    if action == "clean":
        p.add_argument("--id", help="pull 返回的登记 ID")
        p.add_argument("--path", help="登记的临时副本绝对路径")
    if action in ("pull", "clean"):
        p.add_argument("--dry-run", action="store_true", help="只预览，不复制、解压、登记、删除或写配置")


def source_dir(a, cfg):
    value = C.pick(a.source, cfg, "nas_readonly_source")
    if C.is_placeholder(value):
        raise ValueError("需要只读源 --source 或配置 nas_readonly_source")
    return Path(os.path.abspath(Path(value).expanduser()))


def index_dir(cfg):
    return Path(C.pick(None, cfg, "archive_index_dir") or Path.cwd() / "index").expanduser()


def load_index(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or data.get("schema") != 1 or not isinstance(data.get("archives"), list):
        raise ValueError("索引格式错误，请重新运行 asset index")
    return data


def refresh(a, cfg):
    source = source_dir(a, cfg)
    guard = dict(cfg, nas_readonly_source=str(source))
    dest = local_path(a.out_dir or index_dir(cfg), cfg)
    local_path(dest, guard)
    for suffix in (".json", ".csv"):
        local_path((dest / A.INDEX).with_suffix(suffix), guard)
    if not source.is_dir():
        raise ValueError("只读源目录不存在：" + str(source))
    prev = None
    if a.incremental and (dest / A.INDEX).is_file():
        prev = load_index(dest / A.INDEX)
    data = A.generate(source, C.pick(a.seven_zip, cfg, "seven_zip_path"), a.jobs, prev)
    A.save(data, dest)
    print(json.dumps(dict(output=str(dest), **data["summary"]), ensure_ascii=False, indent=2))
    return 1 if data["summary"]["failed"] else 0


def match_kit(rel, value):
    if not value:
        return True
    query = value.strip().replace("\\", "/").casefold()
    if not query:
        raise ValueError("编号不能为空")
    top = rel.partition("/")[0].casefold()
    if query in (rel.casefold(), top, top.partition("_")[2]):
        return True
    # Match the production number as a unit, never as part of a size or hash.
    match = re.fullmatch(r"(?:(?:koa|eden)_)?([0-9]+)(?:[a-z][0-9]+)?", top)
    return bool(match and query == match.group(1))


def select(a, cfg):
    idx = local_path(a.index or index_dir(cfg) / A.INDEX, cfg)
    data = load_index(idx)
    if a.action == "pull" and Path(data["source"]) != source_dir(a, cfg):
        raise ValueError("索引与只读源不一致，请对指定源重建索引")
    items = []
    for row in data["archives"]:
        rel = row["relative_path"]
        if not match_kit(rel, a.kit):
            continue
        if a.relative_path and rel != a.relative_path.replace("\\", "/"):
            continue
        if a.action == "list":
            if a.type and a.type != row["type"]:
                continue
            if a.scene is not None and not any(a.scene.casefold() in x.casefold() for x in row["scenes"]):
                continue
            if a.character is not None and not any(a.character.casefold() in x.casefold() for x in row["characters"]):
                continue
            values = [rel] + row["uprojects"] + row["ue_versions"] + row["scenes"] + row["characters"]
            if a.keyword and not any(a.keyword.casefold() in x.casefold() for x in values):
                continue
        items.append(row)
    return items


def show(items):
    for row in items:
        print("%s\t%s\t%s\t%d\t%s" % (row["relative_path"], row["type"], row["status"],
                                        row["size_bytes"], row["error"] or row["basis"]))
        if row.get("kit_status") is not None:
            print("  " + (" / ".join(map(asset_status.describe, row["kit_status"])) or "未核验"))
    print("共 %d 个包" % len(items))


def query(a, cfg):
    rows = select(a, cfg)
    try:
        table = asset_status.read(asset_status.table_path(cfg))
    except (OSError, ValueError) as exc:
        print("共享状态不可用：" + str(exc), file=sys.stderr)
        for row in rows:
            row["kit_status"] = None
    else:
        for row in rows:
            # 搜索可用短号，核验结果仅按完整目录或精确包路径关联。
            rel = row["relative_path"].casefold()
            keys = sorted({rel, rel.partition("/")[0]})
            row["kit_status"] = [table[key, kind] for key in keys
                                 for kind in asset_status.KINDS if (key, kind) in table]
    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        show(rows)
    return 0


def selected_source(a, cfg):
    if not (a.kit or a.relative_path):
        raise ValueError("请用 --kit 指定编号或用 --relative-path 指定包")
    rows = select(a, cfg)
    if len(rows) != 1:
        show(rows)
        raise ValueError("匹配到多个包，请传精确的 --relative-path" if rows else "未匹配到归档包")
    row = rows[0]
    if row["status"] != "ok":
        raise ValueError("包清单不可用：" + row["error"])
    path = source_dir(a, cfg)
    for part in row["relative_path"].split("/"):
        if not part or part in (".", "..") or any(x in part for x in (":", "\\", "\0")):
            raise ValueError("索引含非法相对路径")
        path = path / part
        if reparse(path.lstat()):
            raise ValueError("源路径包含链接或重解析点")
    st = path.stat()
    if not path.is_file() or path.suffix.lower() not in A.EXTENSIONS or (
            st.st_size, st.st_mtime_ns) != (row["size_bytes"], row["mtime_ns"]):
        raise ValueError("源包已变化或丢失，请刷新索引")
    return path, row

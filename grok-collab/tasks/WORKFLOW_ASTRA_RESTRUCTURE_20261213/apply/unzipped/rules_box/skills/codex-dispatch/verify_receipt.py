"""离线生成证据摘要并核验回执。仅访问指定的任务目录，不发通知或改变锁。"""
import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "JSON 字段重复")
    return obj


def started(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(dt.utcoffset() is not None, "开始时间必须含时区")
    return dt.timestamp()


def local_file(root, name, since=None):
    require(nonempty(name), "缺少路径")
    rel = Path(name)
    require(not rel.anchor and ".." not in rel.parts and ":" not in name,
            "只接受任务根内的相对路径")
    path = (root / rel).resolve(strict=True)
    require(root in path.parents, "路径越出任务目录")
    require(path.is_file(), "要求普通文件")
    if since is not None:
        require(path.stat().st_mtime >= since, "回执或证据早于本轮，请提供本轮复核记录")
    return path


def evidence(root, check, name, since=None):
    require(nonempty(check), "缺少检查名")
    path = local_file(root, name, since)
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(block)
    return {"check": check, "path": path.relative_to(root).as_posix(), "sha256": sha.hexdigest()}


def validate_ask(data):
    questions = data.get("ask")
    require("result" not in data and isinstance(questions, list) and 1 <= len(questions) <= 3,
            "待答须独立于 EXIT 且含 1–3 问")
    ids = set()
    for item in questions:
        require(isinstance(item, dict) and all(nonempty(item.get(k))
                for k in ("id", "title", "facts", "after")), "待答字段缺失")
        require(len(item["title"]) <= 30 and len(item["facts"].splitlines()) <= 3,
                "待答标题或事实超出长度")
        require(item["after"] in ("同会话续接", "新会话按 BRIEF"), "待答接续方式无效")
        require(item["id"] not in ids, "待答编号重复")
        ids.add(item["id"])
        options, index = item.get("options"), item.get("recommend")
        require(isinstance(options, list) and 2 <= len(options) <= 4 and all(map(nonempty, options))
                and len({s.strip() for s in options}) == len(options), "选项缺失或重复")
        require(type(index) is int and 0 <= index < len(options), "推荐索引越界")
    return {"state": "waiting_ask", "count": len(ids)}


def recheck(args):
    def read_json(name):
        path = local_file(args.root, name)
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)

    prior = read_json(args.baseline)
    current = read_json(args.context)
    require(isinstance(prior, dict) and isinstance(current, dict)
            and prior.get("context") == current, "复用上下文不一致")
    require(all(nonempty(current.get(k)) for k in ("task", "version", "scope", "tools")),
            "复用范围、版本、工具说明或任务缺失")
    for key in ("input_sha256", "code_sha256", "spec_sha256"):
        digest = current.get(key)
        require(nonempty(digest) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                "复用上下文缺完整 SHA256")
    records = prior.get("evidence")
    require(prior.get("result") == "PASS" and isinstance(records, list) and records,
            "只复核先前 PASS 的证据")
    verified = []
    for item in records:
        require(isinstance(item, dict), "旧证据项无效")
        actual = evidence(args.root, item.get("check"), item.get("path"))
        require(actual["sha256"] == item.get("sha256"), "旧证据内容已变")
        verified.append(actual)
    return {"context": current, "rechecked": verified}


def verify(args):
    since = started(args.started)
    receipt = local_file(args.root, args.file, since)
    data = json.loads(receipt.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    require(isinstance(data, dict), "回执须为 JSON 对象")
    if args.ask:
        require(not args.require, "ASK 不检查 EXIT 的证据项")
        return validate_ask(data)

    require(nonempty(args.session) and nonempty(args.stage)
            and data.get("session") == args.session and data.get("stage") == args.stage,
            "会话或阶段不匹配")
    result, records = data.get("result"), data.get("evidence")
    require(result in ("PASS", "FAIL") and isinstance(records, list) and "ask" not in data,
            "EXIT 结构无效")
    if result == "PASS":
        require(records and not args.pending_ask, "未结 ASK 或 PASS 缺证据")
    seen = set()
    for index, item in enumerate(records):
        require(isinstance(item, dict), "证据项须为对象")
        actual = evidence(args.root, item.get("check"), item.get("path"), since)
        require((args.root / actual["path"]) != receipt, "回执不能作为自身证据")
        require(actual["sha256"] == item.get("sha256"), f"第 {index + 1} 项 SHA256 不符")
        seen.add(actual["check"])
    if result == "PASS":
        require(not set(args.require).difference(seen), "缺少要求的检查项")
    return {"result": result, "count": len(records)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    hashes = actions.add_parser("hash", help="生成 evidence 数组")
    hashes.add_argument("--root", required=True, type=Path, help="任务根目录")
    hashes.add_argument("spec", nargs="+", metavar="检查名=相对路径")
    reuse = actions.add_parser("recheck", help="按本轮可信上下文复核旧证据")
    reuse.add_argument("--root", required=True, type=Path, help="任务根目录")
    reuse.add_argument("--baseline", required=True, help="含原上下文和已核证据的基线 JSON")
    reuse.add_argument("--context", required=True, help="本次重新取得的上下文 JSON")
    validator = actions.add_parser("verify", help="核验单份 EXIT 或 ASK")
    validator.add_argument("--root", required=True, type=Path, help="任务根目录")
    validator.add_argument("--started", required=True, help="带时区的 ISO 8601 实际开始时间")
    validator.add_argument("--session", help="EXIT 的预期会话")
    validator.add_argument("--stage", help="EXIT 的预期阶段")
    validator.add_argument("--require", action="append", default=[], help="PASS 必备的检查名，可重复")
    modes = validator.add_mutually_exclusive_group()
    modes.add_argument("--ask", action="store_true", help="只检查 ASK 的时间及格式")
    modes.add_argument("--pending-ask", action="store_true", help="有未结问题，不接受 PASS")
    validator.add_argument("file", help="回执相对路径")
    args = parser.parse_args()
    try:
        args.root = args.root.resolve(strict=True)
        require(args.root.is_dir(), "任务根目录无效")
        if args.action == "hash":
            records = []
            for spec in args.spec:
                check, _, name = spec.partition("=")
                records.append(evidence(args.root, check, name))
            print(json.dumps(records, ensure_ascii=False))
        elif args.action == "recheck":
            print(json.dumps(recheck(args), ensure_ascii=False))
        else:
            verdict = verify(args)
            print(json.dumps({"valid": True, **verdict}))
            return int(verdict.get("result") == "FAIL")
        return 0
    except (OSError, ValueError, RuntimeError, OverflowError) as exc:
        # 文件系统异常可能包含本地完整路径。仅回传错误种类和必要说明。
        reason = str(exc) if type(exc) is ValueError and len(exc.args) == 1 else type(exc).__name__
        print(json.dumps({"valid": False, "error": reason}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

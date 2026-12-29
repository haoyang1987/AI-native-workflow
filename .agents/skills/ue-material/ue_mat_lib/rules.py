"""从知识包的三级标题读取原文，检查规格卡里的每一次引用。"""
import argparse
import re
import sys
from pathlib import Path

from .config import HERE, load_config, pick

FILES = ("creative-playbook.md", "ue-production-lessons.md")
HEADING = re.compile(r"^### ((?:UE|CP)-[0-9]{2,})[ \t]+(.+)$", re.M)
REFERENCE = re.compile(r"(?<![a-zA-Z0-9_-])(?:UE|CP)-[0-9]+(?![a-zA-Z0-9_-])")


def knowledge_dir(cfg, explicit=None):
    """安装目录内的副本和解压包均优先于另一个版本的工作流仓库。"""
    if explicit:
        return Path(explicit).expanduser()
    for root in (HERE, HERE.parent.parent.parent):
        # 若同一包只剩流程文档，也应报告损坏，避免悄悄切换到其他版本。
        if (root / "knowledge").is_dir() or (root / "workflow/lines/ue.md").is_file():
            return root / "knowledge"
    repo = pick(None, cfg, "repo_root")
    if repo:
        return Path(repo).expanduser() / "knowledge"
    raise FileNotFoundError("找不到知识包，请重新安装完整团队包或配置 repo_root")


def catalog(cfg, explicit=None):
    folder = knowledge_dir(cfg, explicit)
    result = {}
    for name in FILES:
        entries = HEADING.findall((folder / name).read_text(encoding="utf-8-sig"))
        if not entries:
            raise ValueError("没有规则标题：" + name)
        for key, title in entries:
            if key in result:
                raise ValueError("知识包规则编号重复：" + key)
            result[key] = title.strip()
    return result


def quote(key, titles):
    if key not in titles:
        raise ValueError("知识包没有规则：" + key)
    return key + "：" + titles[key]


def expand(text, titles, check=False):
    """原地保留行文与 Markdown 标记。遇到旧引文拒绝猜测其结束位置。"""
    def replace(m):
        key = m.group()
        expected = quote(key, titles)
        if text.startswith(expected, m.start()):
            return key
        if check or re.match(r"[`*_]*[ \t]*[：:]", text[m.end():]):
            line = text.count("\n", 0, m.start()) + 1
            raise ValueError("第 %d 行请使用「%s」。旧引文请先删至只剩编号再填充。" % (line, expected))
        return expected

    return REFERENCE.sub(replace, text)


def add_parser(sub):
    group = sub.add_parser("rule", help="查询知识包、展开或校验规格卡引用")
    commands = group.add_subparsers(dest="action", required=True)
    for action in ("show", "fill", "check"):
        p = commands.add_parser(action)
        p.add_argument("--knowledge", help="指定包含两张规则表的 knowledge 目录")
        p.add_argument("--config", default=argparse.SUPPRESS)
        if action == "show":
            p.add_argument("ids", nargs="+")
        else:
            p.add_argument("--input", type=Path, required=True)
            if action == "fill":
                p.add_argument("--out", type=Path, help="输出规格卡，省略时打印")
        p.set_defaults(func=run)


def run(a):
    try:
        cfg, _, _, error = load_config(a.config)
        if error:
            raise ValueError(error)
        titles = catalog(cfg, a.knowledge)
        if a.action == "show":
            print("\n".join(quote(k, titles) for k in a.ids))
        else:
            text = expand(a.input.read_text(encoding="utf-8-sig"), titles, a.action == "check")
            if a.action == "check":
                print("PASS 规格卡原文一致，引用 %d 处" % len(REFERENCE.findall(text)))
            elif a.out:
                a.out.write_text(text, encoding="utf-8")
            else:
                print(text, end="")
    except (OSError, ValueError) as exc:
        print("错误：" + str(exc), file=sys.stderr)
        return 2
    return 0

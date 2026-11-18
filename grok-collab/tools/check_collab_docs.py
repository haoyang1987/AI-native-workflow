#!/usr/bin/env python3
"""检查 grok-collab 现行说明的相对链接，以及旧型号是否还被写成现行档位。

退出码 0 表示现行文件通过。历史任务记录里的旧型号只计数，不算失败。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COLLAB = ROOT / "grok-collab"

CURRENT = [
    COLLAB / "OVERVIEW.md",
    COLLAB / "SYNC_BOUNDARY.md",
    COLLAB / "CLEANUP_MAP.md",
    COLLAB / "digest/daily/FORMAT.md",
    COLLAB / "tasks/README.md",
    COLLAB / "tasks/_rules/AGENTS.md",
    COLLAB / "tasks/_rules/README.md",
    COLLAB / "tasks/_rules/TRIAL_20261118.md",
    COLLAB / "tasks/_rules/CHANGELOG.md",
    COLLAB / "tasks/_rules/skills/codex-dispatch/SKILL.md",
    COLLAB / "tasks/_rules/skills/layout-first/SKILL.md",
    COLLAB / "tasks/_rules/skills/task-card-sync/SKILL.md",
]

# 这些文件允许出现旧型号，但必须和「不再执行」写在一起，或者只出现在变更记录里。
HISTORICAL_OK = {
    COLLAB / "tasks/_rules/CHANGELOG.md",
    COLLAB / "CLEANUP_MAP.md",
    COLLAB / "SYNC_BOUNDARY.md",
}

OLD_MODEL = re.compile(r"6\.1\s*sol|6\.1\s*terra|gpt-6\.1|ultra fast", re.I)
ALLOW_OLD = re.compile(r"不再|作废|归档|取代|旧句|旧文|历史|不执行|快照")
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
STATUSES = ["待批准", "已批准未启动", "执行中", "受阻", "待验收", "已交付"]

errors: list[str] = []


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


for path in CURRENT:
    if not path.is_file():
        errors.append(f"缺少现行文件：{rel(path)}")
        continue
    text = path.read_text(encoding="utf-8")
    if "\\n" in text or "\\r" in text:
        errors.append(f"{rel(path)} 含字面量转义换行")
    for match in LINK.finditer(text):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("/"):
            errors.append(f"{rel(path)} 的链接是本机绝对路径，仓库里打不开：{target}")
            continue
        path_part, _, _frag = target.partition("#")
        if not path_part:
            continue
        resolved = (path.parent / path_part).resolve()
        if not resolved.is_file():
            errors.append(f"{rel(path)} 的链接不存在：{target}")
    if path in HISTORICAL_OK:
        continue
    for lineno, line in enumerate(text.splitlines(), 1):
        if OLD_MODEL.search(line) and not ALLOW_OLD.search(line):
            errors.append(f"{rel(path)}:{lineno} 把旧型号写成现行：{line.strip()}")

trial = (COLLAB / "tasks/_rules/TRIAL_20261118.md").read_text(encoding="utf-8")
for word in STATUSES:
    if word not in trial:
        errors.append(f"试用约定缺少状态：{word}")
if "不是已经上线的自动状态系统" not in trial:
    errors.append("试用约定没有写明状态记录还不是自动系统")
if "没有模型级账单" not in trial:
    errors.append("试用约定没有禁止在没有账单时宣称模型花费")
agents = (COLLAB / "tasks/_rules/AGENTS.md").read_text(encoding="utf-8")
if "6.2 astra" not in agents or "6.2 sol" not in agents:
    errors.append("AGENTS §6.1 没有写上 6.2 astra / 6.2 sol")
if not (COLLAB / "archive/OVERVIEW_20261022.md").is_file():
    errors.append("缺少归档的 2026-10-22 交接长文")
if not (COLLAB / "tasks/_rules/archive/handoff_chatgpt_20261023.md").is_file():
    errors.append("缺少归档的 2026-10-23 接手说明")
if (COLLAB / "tasks/_handoff_chatgpt_20261023.md").exists():
    errors.append("旧接手说明仍在 tasks 根目录")

snapshot_hits = 0
for path in COLLAB.rglob("*"):
    if not path.is_file() or path.suffix.lower() not in {".md", ".txt"}:
        continue
    if path in CURRENT or "archive" in path.parts:
        continue
    try:
        body = path.read_text(encoding="utf-8")
    except UnicodeError:
        continue
    snapshot_hits += len(OLD_MODEL.findall(body))

print(f"现行文件 {len(CURRENT)} 份已检查")
print(f"任务历史或快照中的旧型号出现次数（允许，未改写）：{snapshot_hits}")
if errors:
    print(f"失败 {len(errors)} 项：")
    for item in errors:
        print(f"- {item}")
    sys.exit(1)
print("通过")

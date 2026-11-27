#!/usr/bin/env python3
"""Generate the read-only AI BOARD S2 data model.

The parser only reads task cards, the current RUNNING.lock, STATUS/BRIEF files,
and EXIT flags.  It never writes into the task root.
"""
from __future__ import annotations

import argparse
import glob
import html
import json
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Iterable

TZ = timezone(timedelta(hours=8))
STALE_MIN = 90
CARD_STALE_DAYS = 5
DEFAULT_ROOT = "/workspace/tasks"
STAGE_ORDER = ["信息", "选题", "方案", "布局图", "Codex制作", "门禁", "创意审", "浩洋实拖", "已交付", "暂停"]
STATUS_COLUMNS = ["Codex 运行中", "等浩洋", "已交付", "暂停", "其他进行中"]
GROUP_ORDER = ["K1", "K2", "NEO", "孵化", "发行提效", "AI应用", "学习"]


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except (OSError, UnicodeError):
        return ""


def clean(value: Any, limit: int = 220) -> str | None:
    if value is None:
        return None
    text = re.sub(r"\*\*|`", "", str(value)).strip()
    text = re.sub(r"^[-*]\s*", "", text).strip()
    return text if len(text) <= limit else text[:limit].rstrip() + "…"


def public_text(value: str | None) -> str:
    """Keep excerpts safe for a local read-only page and preview artifacts."""
    text = str(value or "")
    text = re.sub(r"(^|[\s`\"'(])(?:[A-Za-z]:\\|/c/|/Users/|/home/)[^\s\"']+", lambda match: match.group(1) + "[本机路径已隐藏]", text, flags=re.I)
    text = re.sub(r"https?://[^\s\"']+", "[链接已隐藏]", text, flags=re.I)
    text = re.sub(r"token\s*=\s*[^\s&]+", "token=[已隐藏]", text, flags=re.I)
    return text


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    text = str(value).strip()
    match = re.search(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?", text)
    if not match:
        match = re.search(r"\d{4}-\d{2}-\d{2}[ ]\d{2}:\d{2}(?::\d{2})?", text)
    if not match:
        return None
    token = match.group(0).replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(token)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=TZ)


def iso(value: datetime | None) -> str | None:
    return value.astimezone(TZ).isoformat(timespec="seconds") if value else None


def file_time(path: Path) -> datetime:
    return datetime.fromtimestamp(path.stat().st_mtime, TZ)


def relative_path(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.name


def first_field(text: str, names: Iterable[str], head: int = 80) -> str | None:
    lines = text.splitlines()[:head]
    wanted = list(names)
    for name in wanted:
        pattern = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?" + re.escape(name) + r"(?:\*\*)?\s*[：:]\s*(.+)$")
        for line in lines:
            match = pattern.match(line)
            if match:
                return clean(match.group(1))
    return None


def section_first(text: str, title_re: str) -> str | None:
    lines = text.splitlines()
    heading = re.compile(r"^#{1,4}\s*" + title_re)
    for index, line in enumerate(lines):
        if heading.search(line):
            for following in lines[index + 1 :]:
                if following.startswith("#"):
                    break
                if following.strip():
                    return clean(following, 300)
    return None


def section_items(text: str, title_re: str) -> list[str]:
    lines = text.splitlines()
    heading = re.compile(r"^#{1,4}\s*" + title_re)
    result: list[str] = []
    for index, line in enumerate(lines):
        if heading.search(line):
            for following in lines[index + 1 :]:
                if following.startswith("#"):
                    break
                if following.strip():
                    result.append(clean(following, 300) or "")
    return result


def parse_kv(path: Path) -> dict[str, str]:
    text = read_text(path)
    values: dict[str, str] = {}
    for line in text.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            values.setdefault(key, value.strip())
    return values


def parse_int(value: str | None) -> int | None:
    if value is None:
        return None
    match = re.search(r"-?\d+", str(value))
    return int(match.group(0)) if match else None


def norm_state(raw: str | None) -> str | None:
    if raw is None or not str(raw).strip():
        return None
    value = str(raw).strip().lower()
    if re.search(r"awaiting[_ -]?haoyang|awaiting.*playtest|等浩洋|待浩洋|拍板", value):
        return "awaiting"
    if re.search(r"finished[_ -]?fail|fail|blocked", value):
        return "finished_fail"
    if re.search(r"finished[_ -]?pass|pass|done|complete", value):
        return "finished_pass"
    if re.search(r"delivered|交付", value):
        return "delivered"
    if re.search(r"stopped|stop|paused|暂停|叫停", value):
        return "stopped"
    if re.search(r"running|active|进行", value):
        return "running"
    return "未知"


def parse_lock(path: Path | None) -> dict[str, str] | None:
    if path is None or not path.is_file():
        return None
    parsed = parse_kv(path)
    return parsed if parsed else {}


def lock_state_raw(lock: dict[str, str] | None) -> str | None:
    if not lock:
        return None
    return lock.get("state") or lock.get("status")


def lock_heartbeat(lock: dict[str, str] | None) -> datetime | None:
    if not lock:
        return None
    for key in ("heartbeat", "pc_lock_heartbeat", "updated"):
        value = parse_iso(lock.get(key))
        if value:
            return value
    return None


def pid_of(lock: dict[str, str] | None) -> str | None:
    if not lock:
        return None
    for key in ("pid", "wrapper_pid", "pc_wrapper_pid", "codex_pid", "cmd_pid"):
        if lock.get(key):
            return lock[key]
    return None


def extract_versions(text: str) -> list[str]:
    patterns = [
        r"(?<![A-Za-z0-9])S\d+(?:r\d+|[a-z]\d*|\.\d+)?(?![A-Za-z0-9])",
        r"(?<![A-Za-z0-9])v\d+(?:\.\d+){0,3}[a-z]?(?![A-Za-z0-9])",
        r"(?<![A-Za-z0-9])r\d+(?:\.\d+)?(?![A-Za-z0-9])",
    ]
    found: list[str] = []
    for pattern in patterns:
        for match in re.findall(pattern, text, flags=re.I):
            token = match.strip()
            if token and token not in found:
                found.append(token)
    return found


def derive_version(current: str | None, exit_paths: list[Path], task_dir: Path) -> str | None:
    if current:
        return current
    candidates: list[tuple[float, str]] = []
    for path in exit_paths:
        candidates.extend((path.stat().st_mtime, token) for token in extract_versions(path.name))
    for path in task_dir.rglob("*"):
        if path.is_dir() and path.name.lower().startswith("out_"):
            candidates.extend((path.stat().st_mtime, token) for token in extract_versions(path.name))
    if not candidates:
        return None
    return max(candidates, key=lambda item: item[0])[1]


def version_chain(current: str | None, lock: dict[str, str] | None, task_dir: Path, exit_paths: list[Path]) -> list[str]:
    values: list[str] = []
    def add(value: str | None) -> None:
        if not value:
            return
        for token in extract_versions(value):
            if token not in values:
                values.append(token)
    add(current)
    add(lock.get("version") if lock else None)
    for path in exit_paths:
        add(path.name)
    for path in task_dir.rglob("*"):
        if path.name.lower().startswith("out_") or ".bak" in path.name.lower() or path.name.lower().startswith("running.lock"):
            add(path.name)
    return values


def project_of(task_id: str, text: str) -> str | None:
    project = first_field(text, ["项目"], head=35)
    if project:
        if "孵化" in project:
            return "孵化"
        return project
    for prefix, value in (("K2_", "K2"), ("K1_", "K1"), ("INC_", "孵化"), ("NEO", "NEO"), ("ECHO", "Echo"), ("AI_", "AI应用")):
        if task_id.startswith(prefix):
            return value
    return None


def group_of(task_id: str, text: str) -> str:
    explicit = first_field(text, ["组"], head=45)
    if explicit:
        normalized = explicit.replace("AI 应用", "AI应用").replace("新孵化", "孵化")
        if normalized in GROUP_ORDER:
            return normalized
    mapping = {
        "K1_CLIP_WINRATE": "K1",
        "K2_001A01": "K2",
        "K2_002P01": "K2",
        "K2_003P01": "K2",
        "K2_004P01": "K2",
        "K2_005A01": "K2",
        "K2_SCN01": "K2",
        "KOA_18149U01": "K2",
        "INC_B_VID01": "孵化",
        "AI_BOARD": "AI应用",
        "AI_APP_LANDSCAPE": "AI应用",
        "SLG_INTEL": "AI应用",
        "ECHO_MERGE": "学习",
    }
    return mapping.get(task_id, "未分组")


def stage_of(state4: str, summary: str) -> str | None:
    if state4 == "暂停":
        return "暂停"
    if state4 == "已完成":
        return "已交付"
    for pattern, stage in (
        (r"实拖", "浩洋实拖"),
        (r"创意|静音|素材审", "创意审"),
        (r"硬门|门禁|gate", "门禁"),
        (r"Codex|改包|灰模|在做|建模|RUNNING|截图", "Codex制作"),
        (r"布局", "布局图"),
        (r"方案", "方案"),
        (r"选题", "选题"),
        (r"信息|采集", "信息"),
    ):
        if re.search(pattern, summary, re.I):
            return stage
    return None


def latest_status(task_dir: Path) -> Path | None:
    files = [path for path in task_dir.rglob("STATUS*.md") if path.is_file() and ".bak" not in path.name.lower()]
    return max(files, key=lambda path: path.stat().st_mtime) if files else None


def exit_files(task_dir: Path) -> list[Path]:
    files = []
    for path in task_dir.rglob("EXIT*"):
        if not path.is_file():
            continue
        name = path.name.lower()
        if ".tmp" in name or ".bak" in name:
            continue
        files.append(path)
    return sorted(files, key=lambda path: (path.stat().st_mtime, path.as_posix()))


def exit_info(path: Path | None, root: Path, task_dir: Path) -> tuple[dict[str, Any] | None, str | None]:
    if path is None:
        return None, None
    text = read_text(path)
    first = next((line.strip() for line in text.splitlines() if line.strip()), "")
    upper = (first + " " + text[:500]).upper()
    first_u = first.upper()
    # 首行有明确结论就以首行为准；否则在正文里找，但排除「0 fail」「fail=0」这类计数写法
    body_u = re.sub(r"\b0\s*FAIL(S|ED)?\b|\bFAIL(S|ED)?\s*[=:]\s*0\b", "", upper)
    if re.search(r"\bFAIL\b", first_u) and not re.search(r"\b0\s*FAIL", first_u):
        verdict = "FAIL"
    elif re.search(r"\bPASS\b", first_u):
        verdict = "PASS"
    elif re.search(r"\bFAIL\b|失败|不过", body_u):
        verdict = "FAIL"
    elif re.search(r"\bPASS\b|通过", upper):
        verdict = "PASS"
    elif re.search(r"\bDONE\b|完成", upper):
        verdict = "DONE"
    else:
        verdict = "DONE"
    if re.search(r"capacity|满载|BLOCKED[_:]?CAPACITY|重试", upper, re.I):
        reason = "capacity"
    elif re.search(r"hard[_ -]?gate|硬门|gate", upper, re.I):
        reason = "hard_gate"
    elif re.search(r"status[_ -]?missing|status.*missing|状态.*缺", upper, re.I):
        reason = "status_missing"
    elif re.search(r"creative|创意|静音", upper, re.I):
        reason = "creative"
    else:
        reason = "other"
    rel = relative_path(path, root)
    session_match = re.search(r"(?:session|会话)\s*[=:：]\s*([0-9a-fA-F-]{8,})", text)
    session = session_match.group(1) if session_match else None
    return {
        "verdict": verdict,
        "reason_class": reason,
        "file": rel,
        "at": iso(file_time(path)),
        "summary": clean(first, 220) or None,
        "session": session,
    }, session


def decision_since(card_text: str, card_mtime: datetime, status_path: Path | None, exits: list[Path]) -> tuple[datetime, str]:
    raw = first_field(card_text, ["等拍板自"], head=80)
    parsed = parse_iso(raw)
    if parsed:
        return parsed, "field"
    candidates = [card_mtime]
    if status_path:
        candidates.append(file_time(status_path))
    candidates.extend(file_time(path) for path in exits)
    return max(candidates), "mtime"


def one_line_summary(card_text: str, status_path: Path | None, exit_path: Path | None, status_text: str | None) -> str:
    if status_path:
        text = read_text(status_path)
        for line in text.splitlines():
            line = line.strip()
            if line and not line.startswith("#") and not line.startswith("---"):
                return public_text(clean(line, 120)) or "等待确认"
    if exit_path:
        first = next((line.strip() for line in read_text(exit_path).splitlines() if line.strip()), "")
        if first:
            return public_text(clean(first, 120)) or "等待确认"
    return public_text(clean(status_text, 120) or clean(section_first(card_text, r"结论|目标"), 120)) or "等待确认"


def minutes_since(now: datetime, then: datetime | None) -> int | None:
    if then is None:
        return None
    return max(0, int((now - then).total_seconds() // 60))


def compact_age(minutes: int | None) -> str:
    if minutes is None:
        return "—"
    if minutes < 60:
        return f"{minutes} 分钟"
    if minutes < 1440:
        return f"{minutes // 60} 小时"
    return f"{minutes // 1440} 天"


def classify_task(
    *,
    status_text: str | None,
    run_norm: str | None,
    run_raw: str | None,
    age_min: int | None,
    exit_latest: dict[str, Any] | None,
    lock_mtime: datetime | None,
    exit_mtime: datetime | None,
    capacity_retries: int | None,
    session_mismatch: bool,
) -> tuple[str, list[tuple[str, str]]]:
    status = status_text or ""
    reasons: list[tuple[str, str]] = []
    if run_norm == "running" and age_min is not None and age_min > STALE_MIN:
        reasons.append(("heartbeat_timeout", f"心跳已 {compact_age(age_min)}，超过 {STALE_MIN} 分钟"))
    if capacity_retries is not None and capacity_retries >= 1 and run_norm == "running":
        reasons.append(("capacity_retry", f"满载重试 {capacity_retries} 轮且仍在运行"))
    if exit_latest and exit_latest.get("verdict") == "FAIL":
        if lock_mtime is None or exit_mtime is None or exit_mtime >= lock_mtime:
            reasons.append(("exit_fail", "最新 EXIT 为 FAIL，尚无更新锁或新版本"))
    if session_mismatch:
        reasons.append(("session_mismatch", "RUNNING.lock 与最新 EXIT 会话不符"))
    if reasons:
        return "异常", reasons
    if (run_raw and re.search(r"AWAITING[_ -]?HAOYANG", run_raw, re.I)) or run_norm == "awaiting":
        return "等你拍板", []
    if exit_latest and exit_latest.get("verdict") in {"PASS", "DONE"} and not re.search(r"已交付|已完成|完成|已暂停", status):
        return "等你拍板", []
    if re.search(r"待浩洋|等浩洋", status):
        return "等你拍板", []
    if run_norm == "running" and age_min is not None and age_min <= STALE_MIN:
        return "运行中", []
    if re.search(r"已交付|已完成|完成", status) or run_norm == "delivered":
        return "已完成", []
    if re.search(r"暂停|叫停", status) or run_norm == "stopped":
        return "暂停", []
    return "其他进行中", []


def task_directories(root: Path) -> list[Path]:
    result = []
    if not root.exists():
        return result
    for path in root.iterdir():
        if not path.is_dir() or path.name.startswith((".", "_")):
            continue
        if (path / "TASK.md").is_file():
            result.append(path)
    return sorted(result, key=lambda path: path.name)


def generate(root: Path, out_dir: Path, now: datetime) -> dict[str, Any]:
    tasks: list[dict[str, Any]] = []
    alerts: list[dict[str, Any]] = []
    for task_dir in task_directories(root):
        task_id = task_dir.name
        card_path = task_dir / "TASK.md"
        card_text = read_text(card_path)
        status_text = first_field(card_text, ["状态"], head=120) or section_first(card_text, r"状态")
        current_field = first_field(card_text, ["当前版本"], head=100)
        direct_lock_path = task_dir / "RUNNING.lock"
        lock = parse_lock(direct_lock_path)
        lock_mtime = file_time(direct_lock_path) if direct_lock_path.is_file() else None
        exits = exit_files(task_dir)
        latest_exit_path = exits[-1] if exits else None
        latest_exit, exit_session = exit_info(latest_exit_path, root, task_dir)
        exit_mtime = file_time(latest_exit_path) if latest_exit_path else None
        current_version = derive_version(current_field, exits, task_dir)
        chain = version_chain(current_version, lock, task_dir, exits)
        raw_state = lock_state_raw(lock)
        state_norm = norm_state(raw_state)
        heartbeat = lock_heartbeat(lock)
        heartbeat_src = "field" if heartbeat else None
        if lock is not None and heartbeat is None and lock_mtime is not None:
            heartbeat = lock_mtime
            heartbeat_src = "mtime"
        age_min = minutes_since(now, heartbeat)
        retries = parse_int((lock or {}).get("capacity_retries"))
        if retries is None and lock and (lock.get("capacity") or lock.get("retries")):
            retries = parse_int(lock.get("capacity") or lock.get("retries"))
        lock_session = (lock or {}).get("session")
        session_mismatch = bool(lock_session and exit_session and lock_session != exit_session)
        state4, state_reasons = classify_task(
            status_text=status_text,
            run_norm=state_norm,
            run_raw=raw_state,
            age_min=age_min,
            exit_latest=latest_exit,
            lock_mtime=lock_mtime,
            exit_mtime=exit_mtime,
            capacity_retries=retries,
            session_mismatch=session_mismatch,
        )
        status_column = {
            "运行中": "Codex 运行中",
            "等你拍板": "等浩洋",
            "已完成": "已交付",
            "暂停": "暂停",
        }.get(state4, "其他进行中")
        latest_status_path = latest_status(task_dir)
        relevant_files = [card_path]
        if direct_lock_path.is_file():
            relevant_files.append(direct_lock_path)
        relevant_files.extend(path for path in task_dir.rglob("STATUS*.md") if path.is_file() and ".bak" not in path.name.lower())
        relevant_files.extend(path for path in task_dir.rglob("BRIEF*.md") if path.is_file() and ".bak" not in path.name.lower())
        relevant_files.extend(exits)
        updated_at = max((file_time(path) for path in relevant_files), default=file_time(card_path))
        card_age_days = max(0, int((now - file_time(card_path)).total_seconds() // 86400))
        since, since_src = decision_since(card_text, file_time(card_path), latest_status_path, exits)
        summary = one_line_summary(card_text, latest_status_path, latest_exit_path, status_text)
        owner = first_field(card_text, ["负责人"], head=100)
        next_step = section_first(card_text, r"下一步") or first_field(card_text, ["下一步"], head=160)
        group = group_of(task_id, card_text)
        project = project_of(task_id, card_text)
        run = {
            "pid": pid_of(lock),
            "session": lock_session,
            "host": (lock or {}).get("host") or (lock or {}).get("machine"),
            "hop": parse_int((lock or {}).get("hop")),
            "heartbeat_at": iso(heartbeat),
            "heartbeat_src": heartbeat_src,
            "age_min": age_min,
            "state_raw": raw_state,
            "state_norm": state_norm,
            "capacity_retries": retries,
            "lock_file": "RUNNING.lock" if lock is not None else None,
        }
        lock_v1 = None
        if lock is not None:
            lock_v1 = {
                "state": raw_state,
                "session": lock_session,
                "pid": pid_of(lock),
                "heartbeat_at": iso(heartbeat),
                "heartbeat_age_min": age_min,
                "residual": bool(state4 == "异常" and any(kind == "heartbeat_timeout" for kind, _ in state_reasons)),
            }
        decision = {
            "since": iso(since),
            "since_src": since_src,
            "one_line": summary,
            "card_link": f"tasks/{task_id}/TASK.md",
            "session_short": lock_session[:8] if lock_session else None,
            "feishu_pushed": bool(re.search(r"飞书\s*message_id|om_[A-Za-z0-9]", card_text)),
        }
        tb = {"identifier": None, "status": None, "lease_phase": None, "last_event_at": None}
        stuck_role = None
        if state4 == "异常":
            stuck_role = (lock or {}).get("owner") or (lock or {}).get("stage") or owner
        exit_flags = [relative_path(path, root) for path in exits]
        task_alerts: list[dict[str, Any]] = []
        for kind, reason in state_reasons:
            evidence = latest_exit.get("file") if kind == "exit_fail" and latest_exit else ("RUNNING.lock" if lock is not None else (exit_flags[-1] if exit_flags else "TASK.md"))
            alert_item = {
                "type": kind,
                "task_id": task_id,
                "text": reason,
                "age_min": age_min if kind in {"heartbeat_timeout", "capacity_retry"} else minutes_since(now, exit_mtime),
                "stuck_role": stuck_role,
                "evidence_file": evidence,
            }
            task_alerts.append(alert_item)
            alerts.append(alert_item)
        if card_age_days >= CARD_STALE_DAYS:
            alerts.append({
                "type": "card_stale",
                "task_id": task_id,
                "text": f"TASK.md 已 {card_age_days} 天未更新",
                "age_min": card_age_days * 1440,
                "stuck_role": owner,
                "evidence_file": "TASK.md",
            })
        task = {
            # v1 fields retained
            "id": task_id,
            "project": project,
            "status_column": status_column,
            "stage": stage_of(state4, " ".join(filter(None, [status_text, current_version, next_step]))),
            "version": current_field,
            "owner": owner,
            "next_step": next_step,
            "status_text": status_text,
            "updated_at": iso(updated_at),
            "stale_days": card_age_days,
            "lock": lock_v1,
            "latest_status": (
                {
                    "file": relative_path(latest_status_path, root),
                    "mtime": iso(file_time(latest_status_path)),
                    "excerpt": public_text(read_text(latest_status_path).strip()[:400]),
                }
                if latest_status_path
                else None
            ),
            "task_md_path": f"/workspace/tasks/{task_id}/TASK.md",
            "needs_haoyang": state4 == "等你拍板",
            "pending_decisions": section_items(card_text, r"待浩洋(?:决定|拍板)")[:12],
            "exit_flags": exit_flags,
            # S2 additions
            "group": group,
            "state4": state4,
            "version_current": current_version,
            "version_chain": chain,
            "run": run,
            "exit_latest": ({key: value for key, value in latest_exit.items() if key != "session"} if latest_exit else {"verdict": None, "reason_class": None, "file": None, "at": None}),
            "taskboard_id": first_field(card_text, ["taskboard"], head=80),
            "decision": decision,
            "tb": tb,
            "stuck_role": stuck_role,
            "alerts": task_alerts,
        }
        tasks.append(task)

    counts = {column: sum(task["status_column"] == column for task in tasks) for column in STATUS_COLUMNS}
    state_counts = {state: sum(task["state4"] == state for task in tasks) for state in ["异常", "等你拍板", "运行中", "已完成", "暂停", "其他进行中"]}
    group_counts = {group: sum(task["group"] == group for task in tasks) for group in GROUP_ORDER}
    data = {
        "schema_version": 2,
        "generated_at": iso(now),
        "source_root": root.as_posix(),
        "stage_order": STAGE_ORDER,
        "status_columns": STATUS_COLUMNS,
        "counts": counts,
        "state_counts": state_counts,
        "group_order": GROUP_ORDER,
        "group_counts": group_counts,
        "taskboard": {"status": "未接入"},
        "tasks": tasks,
        "alerts": alerts,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate AI BOARD S2 data.json")
    parser.add_argument("--root", default=DEFAULT_ROOT, help="task root")
    parser.add_argument("--out-dir", default="out_S2", help="output directory")
    parser.add_argument("--now", default=None, help="ISO8601 time with timezone")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    now = parse_iso(args.now) if args.now else datetime.now(TZ)
    if now is None:
        raise SystemExit("--now must be ISO8601")
    data = generate(Path(args.root), Path(args.out_dir), now)
    print(json.dumps({
        "out": str(Path(args.out_dir) / "data.json"),
        "schema_version": data["schema_version"],
        "total": len(data["tasks"]),
        "state_counts": data["state_counts"],
        "groups": data["group_counts"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

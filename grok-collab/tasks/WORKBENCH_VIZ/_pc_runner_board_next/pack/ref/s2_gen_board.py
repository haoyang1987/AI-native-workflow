#!/usr/bin/env python3
"""Generate the read-only AI BOARD S3 data model.

S3 keeps the S2 fields for consumers that already use them and adds the
pipeline position, dwell time, next actor, and every RUNNING*.lock record.
The task root is read-only; only the requested output directory is written.
"""
from __future__ import annotations

import argparse
import json
import re
import tempfile
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Iterable

TZ = timezone(timedelta(hours=8))
STALE_MIN = 90
CARD_STALE_DAYS = 5
DEFAULT_ROOT = "/workspace/tasks"
PIPELINE_STEPS = ["布局图待审", "Codex制作", "EXIT自测", "创意审", "等浩洋实拖/拍板", "未知"]
NEXT_ACTORS = ["浩洋", "创意", "Codex", "Jarvis", "Web", "未知"]
STAGE_ORDER = ["信息", "选题", "方案", "布局图", "Codex制作", "门禁", "创意审", "浩洋实拖", "已交付", "暂停"]
STATUS_COLUMNS = ["Codex 运行中", "等浩洋", "已交付", "暂停", "其他进行中"]
GROUP_ORDER = ["K1", "K2", "NEO", "孵化", "发行提效", "AI应用", "学习"]
LOCK_RE = re.compile(r"^RUNNING.*\.lock$", re.I)
CARD_LINK_RE = re.compile(r"^tasks/[A-Za-z0-9_-]+/TASK\.md$")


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
    """Hide local machine paths and URLs from the read-only preview."""
    text = str(value or "")
    text = re.sub(
        r"(^|[\s`\"'(])(?:[A-Za-z]:\\|/c/|/Users/|/home/)[^\s\"']+",
        lambda match: match.group(1) + "[本机路径已隐藏]",
        text,
        flags=re.I,
    )
    text = re.sub(r"https?://[^\s\"']+", "[链接已隐藏]", text, flags=re.I)
    text = re.sub(r"token\s*=\s*[^\s&]+", "token=[已隐藏]", text, flags=re.I)
    return text


def parse_iso(value: str | None) -> datetime | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    if re.fullmatch(r"\d{9,14}", text):
        try:
            return datetime.fromtimestamp(int(text), TZ)
        except (OverflowError, OSError, ValueError):
            return None
    match = re.search(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?",
        text,
    )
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
    try:
        return datetime.fromtimestamp(path.stat().st_mtime, TZ)
    except (OSError, ValueError):
        return datetime.now(TZ)


def relative_path(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.name


def first_field(text: str, names: Iterable[str], head: int = 80) -> str | None:
    lines = text.splitlines()[:head]
    for name in names:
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
    if not text.strip():
        return {}
    if text.lstrip().startswith("{"):
        try:
            obj = json.loads(text)
            if isinstance(obj, dict):
                return {str(key): str(value) for key, value in obj.items() if value is not None}
        except json.JSONDecodeError:
            pass
    values: dict[str, str] = {}
    pattern = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_.-]*)\s*(?:=|:)\s*(.*?)\s*$")
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith(("#", ";")):
            continue
        match = pattern.match(line)
        if match:
            values[match.group(1)] = match.group(2).strip()
    return values


def parse_int(value: Any) -> int | None:
    if value is None:
        return None
    match = re.search(r"-?\d+", str(value))
    return int(match.group(0)) if match else None


def norm_state(raw: str | None) -> str | None:
    if raw is None or not str(raw).strip():
        return None
    value = str(raw).strip().lower()
    if re.search(r"waiting[_ -]?ask|awaiting[_ -]?haoyang|awaiting.*playtest|等浩洋|待浩洋|拍板", value):
        return "waiting_ask"
    if re.search(r"finished[_ -]?fail|fail|blocked|error|失败|错误", value):
        return "finished_fail"
    if re.search(r"finished[_ -]?pass|pass|done|complete|通过|完成", value):
        return "finished_pass"
    if re.search(r"delivered|交付", value):
        return "delivered"
    if re.search(r"stopped|stop|paused|暂停|叫停", value):
        return "stopped"
    if re.search(r"running|active|进行|codex|render|build|制作|工作", value):
        return "running"
    return "unknown"


def lock_state_raw(lock: dict[str, str] | None) -> str | None:
    if not lock:
        return None
    return lock.get("state") or lock.get("status") or lock.get("phase")


def lock_heartbeat(lock: dict[str, str] | None) -> datetime | None:
    if not lock:
        return None
    for key in (
        "heartbeat_at",
        "heartbeat",
        "pc_lock_heartbeat",
        "updated_at",
        "updated",
        "last_heartbeat",
        "last_seen",
        "mtime",
    ):
        parsed = parse_iso(lock.get(key))
        if parsed:
            return parsed
    return None


def lock_started(lock: dict[str, str] | None) -> datetime | None:
    if not lock:
        return None
    for key in ("started_at", "started", "start_at", "created_at", "header_at"):
        parsed = parse_iso(lock.get(key))
        if parsed:
            return parsed
    return None


def pid_of(lock: dict[str, str] | None) -> str | None:
    if not lock:
        return None
    for key in ("pid", "wrapper_pid", "pc_wrapper_pid", "codex_pid", "cmd_pid"):
        if lock.get(key):
            return str(lock[key])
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
    try:
        children = task_dir.rglob("*")
    except OSError:
        children = []
    for path in children:
        if path.is_dir() and path.name.lower().startswith("out_"):
            candidates.extend((path.stat().st_mtime, token) for token in extract_versions(path.name))
    return max(candidates, key=lambda item: item[0])[1] if candidates else None


def version_chain(current: str | None, locks: list[Path], task_dir: Path, exit_paths: list[Path]) -> list[str]:
    values: list[str] = []

    def add(value: str | None) -> None:
        if not value:
            return
        for token in extract_versions(value):
            if token not in values:
                values.append(token)

    add(current)
    for path in locks + exit_paths:
        add(path.name)
    try:
        children = task_dir.rglob("*")
    except OSError:
        children = []
    for path in children:
        name = path.name.lower()
        if name.startswith("out_") or ".bak" in name or name.startswith("running"):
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


CAPACITY_RED_ROUNDS = 6
CAPACITY_RED_MIN = 60


def _usable_file(path: Path) -> bool:
    name = path.name.lower()
    # merge 2026-11-05：prev_ / .prev 是留证的旧 EXIT，已被取代，不参与判定
    return path.is_file() and not name.startswith("prev_") and not any(token in name for token in (".bak", ".tmp", ".stale", ".prev", "_prev"))


def latest_status(task_dir: Path) -> Path | None:
    try:
        files = [path for path in task_dir.rglob("STATUS*.md") if _usable_file(path) and not _in_copy_dir(path, task_dir)]
    except OSError:
        files = []
    return max(files, key=lambda path: path.stat().st_mtime) if files else None


# merge 2026-11-05 规则：EXIT 扫描排除解压/快照副本目录。任务目录下的相对路径中，
# 任一级目录名（不分大小写）属于 COPY_DIRS 即跳过——这些是 zip 解压或快照拷贝，
# 不是该任务的现场结论，哪怕 mtime 更新也不参与判定。
COPY_DIRS = {"extracted", "unz", "unzip", "unzipped", "unpacked", "tasks_snapshot"}


def is_copy_dir_name(name: str) -> bool:
    """r4：不分大小写，等于名单词、以「词_」开头、或以「_词」结尾即算副本目录（REGATE_unz、unz_old）；
    不带分隔符的（unzipper_tool）不算。EXIT 与 STATUS 扫描共用。"""
    n = name.lower()
    return any(n == w or n.startswith(w + "_") or n.endswith("_" + w) for w in COPY_DIRS)


def _in_copy_dir(path: Path, task_dir: Path) -> bool:
    try:
        parts = path.relative_to(task_dir).parts[:-1]
    except ValueError:
        parts = path.parts[:-1]
    return any(is_copy_dir_name(part) for part in parts)


def exit_files(task_dir: Path) -> list[Path]:
    try:
        files = [path for path in task_dir.rglob("EXIT*") if _usable_file(path) and not _in_copy_dir(path, task_dir)]
    except OSError:
        files = []
    return sorted(files, key=lambda path: (path.stat().st_mtime, path.as_posix()))


def running_lock_files(task_dir: Path) -> list[Path]:
    """Return task-level RUNNING*.lock files, excluding backup/temp/stale copies."""
    try:
        candidates = task_dir.iterdir()
    except OSError:
        return []
    result = []
    for path in candidates:
        name = path.name
        if path.is_file() and LOCK_RE.fullmatch(name) and _usable_file(path):
            result.append(path)
    return sorted(result, key=lambda path: path.name.lower())


JSON_VERDICT_KEYS = ("verdict", "status", "result")


def verdict_word(value: str) -> str | None:
    """r5 口径：含 FAIL（含 DONE FAIL）→ FAIL；含 PASS（含 DONE PASS）→ PASS；单 DONE → DONE。"""
    u = re.sub(r"\b0\s*FAIL(S|ED)?\b|\bFAIL(S|ED)?\s*[=:]\s*0\b", "", str(value).upper())
    if re.search(r"\bFAIL(ED|URE)?\b|失败|未通过", u):
        return "FAIL"
    if re.search(r"\bPASS(ED)?\b|通过", u):
        return "PASS"
    if re.search(r"\bDONE\b|完成", u):
        return "DONE"
    return None


def exit_info_json(path: Path, root: Path, text: str) -> tuple[dict[str, Any] | None, str | None]:
    """r5：EXIT_*.json 与 .flag 同列按 mtime 取最新；判定取顶层 verdict/status/result 之一（按此顺序）。
    都没有或值认不出 → verdict=UNKNOWN，不参与 PASS/FAIL 冲突比较。"""
    try:
        data = json.loads(text.lstrip("\ufeff"))
    except Exception:
        data = None
    key = val = None
    if isinstance(data, dict):
        low = {str(k).lower(): v for k, v in data.items()}
        for k in JSON_VERDICT_KEYS:
            if k in low and isinstance(low[k], (str, bool)):
                key, val = k, low[k]
                break
    if isinstance(val, bool):
        verdict = "PASS" if val else "FAIL"
    else:
        verdict = verdict_word(val) if val is not None else None
    session = data.get("session") if isinstance(data, dict) and isinstance(data.get("session"), str) else None
    return {
        "verdict": verdict or "UNKNOWN",
        "reason_class": "other",
        "file": relative_path(path, root),
        "at": iso(file_time(path)),
        "summary": f"json {key}={val}" if key else "json 无 verdict/status/result 字段",
        "session": session,
        "json_key": key,
    }, session


def exit_info(path: Path | None, root: Path) -> tuple[dict[str, Any] | None, str | None]:
    if path is None:
        return None, None
    text = read_text(path)
    if path.suffix.lower() == ".json":
        return exit_info_json(path, root, text)
    first = next((line.strip() for line in text.splitlines() if line.strip()), "")
    first_upper = first.upper()
    body_upper = (first + " " + text[:500]).upper()
    # The first non-empty line is the EXIT contract.  Later notes may mention
    # an earlier failed retry and must not overwrite an explicit PASS/FAIL.
    # s2 failfix 口径：首行定 PASS/FAIL；正文剔掉「0 fail」「fail=0」计数写法
    first_nz = re.sub(r"\b0\s*FAIL(S|ED)?\b|\bFAIL(S|ED)?\s*[=:]\s*0\b", "", first_upper)
    body_upper = re.sub(r"\b0\s*FAIL(S|ED)?\b|\bFAIL(S|ED)?\s*[=:]\s*0\b", "", body_upper)
    if re.search(r"\bFAIL\b|失败|不过|错误|未通过", first_nz):
        verdict = "FAIL"
    elif re.search(r"\bPASS\b|通过", first_upper):
        verdict = "PASS"
    elif re.search(r"\bDONE\b|完成", first_upper):
        verdict = "DONE"
    elif re.search(r"\bFAIL\b|失败|不过|错误|未通过", body_upper):
        verdict = "FAIL"
    elif re.search(r"\bPASS\b|通过", body_upper):
        verdict = "PASS"
    elif re.search(r"\bDONE\b|完成", body_upper):
        verdict = "DONE"
    else:
        verdict = "DONE"
    if re.search(r"capacity|满载|BLOCKED[_:]?CAPACITY|重试", body_upper, re.I):
        reason = "capacity"
    elif re.search(r"hard[_ -]?gate|硬门|gate", body_upper, re.I):
        reason = "hard_gate"
    elif re.search(r"status[_ -]?missing|status.*missing|状态.*缺", body_upper, re.I):
        reason = "status_missing"
    elif re.search(r"creative|创意|静音", body_upper, re.I):
        reason = "creative"
    else:
        reason = "other"
    session_match = re.search(r"(?:session|会话)\s*[=:：]\s*([0-9a-fA-F-]{8,})", text)
    session = session_match.group(1) if session_match else None
    return {
        "verdict": verdict,
        "reason_class": reason,
        "file": relative_path(path, root),
        "at": iso(file_time(path)),
        "summary": clean(first, 220) or None,
        "session": session,
    }, session


def decision_since(card_text: str, card_mtime: datetime, status_path: Path | None, exits: list[Path]) -> tuple[datetime, str]:
    raw = first_field(card_text, ["等拍板自", "当前步时间", "阶段时间", "pipeline_at"], head=100)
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
        for line in read_text(status_path).splitlines():
            line = line.strip()
            if line and not line.startswith(("#", "---")):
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


def build_run(path: Path, root: Path, now: datetime) -> dict[str, Any]:
    fields = parse_kv(path)
    raw_state = lock_state_raw(fields)
    state_norm = norm_state(raw_state)
    # §6.1: an old lock without state is treated as running.
    if state_norm is None:
        state_norm = "running"
    heartbeat = lock_heartbeat(fields) or file_time(path)
    heartbeat_src = "field" if lock_heartbeat(fields) else "mtime"
    started = lock_started(fields)
    retries = None
    for key in ("capacity_retries", "capacity_retry", "retries", "retry"):
        retries = parse_int(fields.get(key))
        if retries is not None:
            break
    capacity_marker = bool(re.search(r"capacity|满载|blocked[_ -]?capacity", " ".join(fields.values()), re.I))
    hop = parse_int(fields.get("hop"))
    # 首次满载时间：只认锁里的 capacity_first_at（r4：不拿 started / mtime 推算）
    cap_first = parse_iso(fields.get("capacity_first_at"))
    cap_first_src = "capacity_first_at" if cap_first else None
    run: dict[str, Any] = {
        "lock_file": path.name,
        "file": relative_path(path, root),
        "fields": fields,
        "state_raw": raw_state,
        "state_norm": state_norm,
        "phase": fields.get("phase"),
        "pid": pid_of(fields),
        "session": fields.get("session"),
        "host": fields.get("host") or fields.get("machine"),
        "hop": 0 if hop is None else hop,
        "heartbeat_at": iso(heartbeat),
        "heartbeat_src": heartbeat_src,
        "age_min": minutes_since(now, heartbeat),
        "started_at": iso(started),
        "capacity_retries": retries,
        "capacity_marker": capacity_marker,
        "capacity_first_at": iso(cap_first) if (retries or capacity_marker) else None,
        "capacity_first_src": cap_first_src if (retries or capacity_marker) else None,
        "capacity_since_min": minutes_since(now, cap_first) if (cap_first and (retries or capacity_marker)) else None,
        "is_primary": False,
        "_heartbeat_dt": heartbeat,
        "_started_dt": started,
        "_mtime_dt": file_time(path),
    }
    return run


def primary_run(runs: list[dict[str, Any]]) -> dict[str, Any] | None:
    if not runs:
        return None
    active = [run for run in runs if run.get("state_norm") == "running"]
    candidates = active or runs
    selected = max(candidates, key=lambda run: run.get("_heartbeat_dt") or datetime.min.replace(tzinfo=TZ))
    for run in runs:
        run["is_primary"] = run is selected
    return selected


def public_run(run: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in run.items() if not key.startswith("_")}


def status_verdict(status_path: Path | None, card_status: str | None) -> str | None:
    text = read_text(status_path) if status_path else (card_status or "")
    head = "\n".join(text.splitlines()[:24])
    # 与 exit_info 同口径：剔掉「0 fail」「fail=0」这类计数写法
    head = re.sub(r"\b0\s*FAIL(S|ED)?\b|\bFAIL(S|ED)?\s*[=:]\s*0\b", "", head, flags=re.I)
    matches = list(re.finditer(r"\b(PASS|FAIL|DONE)\b|通过|失败|未通过|完成", head, re.I))
    if not matches:
        return None
    # STATUS files commonly start with a preflight PASS and end with the
    # actual conclusion.  The last explicit verdict in the current excerpt
    # is therefore the useful one.
    token = matches[-1].group(0).lower()
    if token in {"fail", "失败", "未通过"}:
        return "FAIL"
    if token in {"pass", "通过"}:
        return "PASS"
    return "DONE"


def classify_task(
    *,
    status_text: str | None,
    run: dict[str, Any] | None,
    age_min: int | None,
    latest_exit: dict[str, Any] | None,
    lock_mtime: datetime | None,
    exit_mtime: datetime | None,
    conflict: bool,
    missing_exit: bool,
) -> tuple[str, list[tuple[str, str]]]:
    status = status_text or ""
    reasons: list[tuple[str, str]] = []
    run_norm = run.get("state_norm") if run else None
    if run_norm == "running" and age_min is not None and age_min > STALE_MIN:
        reasons.append(("heartbeat_timeout", f"心跳已 {compact_age(age_min)}，超过 {STALE_MIN} 分钟"))
    soft: list[tuple[str, str]] = []
    if run_norm == "running" and run and ((run.get("capacity_retries") or 0) >= 1 or run.get("capacity_marker")):
        # 满载两级（Jarvis 2026-11-05 r4）：有 capacity_first_at → 满 6 轮或满 60 分钟为红；
        # 没有该字段 → 只看是否满 6 轮。其余为黄「满载重试中」，仍算运行中
        retries = run.get("capacity_retries")
        since = run.get("capacity_since_min")
        n = retries if retries is not None else "?"
        if (retries is not None and retries >= CAPACITY_RED_ROUNDS) or (since is not None and since >= CAPACITY_RED_MIN):
            reasons.append(("capacity_retry", f"满载重试 {n} 轮、距首次满载 {compact_age(since)}，仍未起来"))
        else:
            soft.append(("capacity_retrying", f"满载重试中 {n} 轮（距首次满载 {compact_age(since)}）" if since is not None else f"满载重试中 {n} 轮（锁无 capacity_first_at，只按轮数判）"))
    if latest_exit and latest_exit.get("verdict") == "FAIL" and (
        run is None or lock_mtime is None or exit_mtime is None or exit_mtime >= lock_mtime
    ):
        reasons.append(("exit_fail", "最新 EXIT 为 FAIL，尚无更新结果"))
    if conflict:
        reasons.append(("status_exit_conflict", "STATUS 与 EXIT 结论冲突"))
    if missing_exit:
        reasons.append(("missing_exit", "当前步骤要求 EXIT 自测，但未找到有效 EXIT"))
    if run and run.get("session") and latest_exit and latest_exit.get("session") and run["session"] != latest_exit["session"]:
        reasons.append(("session_mismatch", "RUNNING 锁与最新 EXIT 会话不符"))
    if reasons:
        return "异常", reasons + soft
    # merge 2026-11-05：新鲜的 running 锁（心跳晚于最新 EXIT）优先于卡片文字/旧 EXIT
    hb = run.get("_heartbeat_dt") if run else None
    if run_norm == "running" and age_min is not None and age_min <= STALE_MIN and (exit_mtime is None or (hb and hb >= exit_mtime)):
        return "运行中", soft
    if run_norm == "waiting_ask" or re.search(r"待浩洋|等浩洋|等你拍板|拍板|实拖", status):
        return "等你拍板", []
    if latest_exit and latest_exit.get("verdict") in {"PASS", "DONE"} and not re.search(r"已交付|已完成|已暂停|暂停", status):
        return "等你拍板", []
    if run_norm == "running" and age_min is not None and age_min <= STALE_MIN:
        return "运行中", soft
    if re.search(r"已交付|已完成|完成", status) or run_norm == "delivered":
        return "已完成", []
    if re.search(r"暂停|叫停", status) or run_norm == "stopped":
        return "暂停", []
    return "其他进行中", []


def infer_pipeline_step(
    *,
    card_text: str,
    status_text: str | None,
    status_file_text: str,
    run: dict[str, Any] | None,
    latest_exit: dict[str, Any] | None,
    next_step: str | None,
    state4: str,
) -> tuple[str, str]:
    signal = "\n".join(filter(None, [status_text, status_file_text[:1200], next_step, first_field(card_text, ["状态行"], head=80)]))
    run_norm = run.get("state_norm") if run else None
    if run_norm == "waiting_ask" or re.search(r"等浩洋|待浩洋|等你拍板|实拖|拍板", signal):
        return "等浩洋实拖/拍板", "浩洋"
    if run_norm == "running":
        return "Codex制作", "Codex"
    if re.search(r"布局图?\s*(待审|待看|审|确认)|布局示意图.*(待|审)|待.*布局", signal):
        return "布局图待审", "浩洋"
    if re.search(r"EXIT\s*(自测|检查)|等\s*EXIT|待\s*EXIT|EXIT缺|缺\s*EXIT", signal, re.I):
        return "EXIT自测", "Codex"
    if latest_exit and latest_exit.get("verdict") == "FAIL":
        return "EXIT自测", "Codex"
    if re.search(r"创意|静音|素材审", signal, re.I):
        return "创意审", "创意"
    if latest_exit and latest_exit.get("verdict") in {"PASS", "DONE"}:
        if re.search(r"已交付|已完成|完成", signal):
            return "等浩洋实拖/拍板", "浩洋"
        return "创意审", "创意"
    if re.search(r"Codex|改包|灰模|建模|渲染|截图|制作", signal, re.I):
        return "Codex制作", "Codex"
    return "未知", "未知"


def pipeline_time(
    *,
    step: str,
    card_text: str,
    card_mtime: datetime,
    status_path: Path | None,
    latest_exit_path: Path | None,
    run: dict[str, Any] | None,
    exits: list[Path],
) -> datetime:
    explicit = first_field(card_text, ["当前步时间", "阶段时间", "步骤时间", "pipeline_at", "dwell_since"], head=120)
    if explicit:
        parsed = parse_iso(explicit)
        if parsed:
            return parsed
    if step == "Codex制作" and run and run.get("_started_dt"):
        return run["_started_dt"]
    if step == "EXIT自测" and latest_exit_path:
        return file_time(latest_exit_path)
    if step in {"创意审", "等浩洋实拖/拍板"} and latest_exit_path:
        return file_time(latest_exit_path)
    if status_path:
        return file_time(status_path)
    if exits:
        return file_time(exits[-1])
    return card_mtime


def task_directories(root: Path) -> list[Path]:
    if not root.exists():
        return []
    result = []
    try:
        children = root.iterdir()
    except OSError:
        return []
    for path in children:
        if path.is_dir() and not path.name.startswith((".", "_")) and (path / "TASK.md").is_file():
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
        lock_paths = running_lock_files(task_dir)
        runs_internal = [build_run(path, root, now) for path in lock_paths]
        primary = primary_run(runs_internal)
        latest_status_path = latest_status(task_dir)
        status_file_text = read_text(latest_status_path) if latest_status_path else ""
        exits = exit_files(task_dir)
        latest_exit_path = exits[-1] if exits else None
        latest_exit, exit_session = exit_info(latest_exit_path, root)
        exit_mtime = file_time(latest_exit_path) if latest_exit_path else None
        lock_mtime = primary.get("_mtime_dt") if primary else None
        current_version = derive_version(current_field, exits, task_dir)
        chain = version_chain(current_version, lock_paths, task_dir, exits)
        age_min = primary.get("age_min") if primary else None
        status_v = status_verdict(latest_status_path, status_text)
        exit_v = latest_exit.get("verdict") if latest_exit else None
        # r5：DONE 与 PASS 视为一致；UNKNOWN（json 无判定字段）不参与比较
        _norm = lambda v: "PASS" if v in {"PASS", "DONE"} else v
        conflict = bool(status_v and exit_v and exit_v != "UNKNOWN" and _norm(status_v) != _norm(exit_v))
        if latest_exit and latest_exit.get("verdict") == "FAIL" and re.search(r"已交付|已完成|PASS|通过", status_file_text[:800], re.I):
            conflict = True
        missing_exit = bool(
            not latest_exit
            and re.search(r"等\s*EXIT|待\s*EXIT|EXIT\s*(自测|检查)|EXIT自测|缺\s*EXIT", "\n".join(filter(None, [status_text, status_file_text, section_first(card_text, r"下一步") or ""])), re.I)
        )
        state4, state_reasons = classify_task(
            status_text=status_text,
            run=primary,
            age_min=age_min,
            latest_exit=latest_exit,
            lock_mtime=lock_mtime,
            exit_mtime=exit_mtime,
            conflict=conflict,
            missing_exit=missing_exit,
        )
        status_column = {
            "运行中": "Codex 运行中",
            "等你拍板": "等浩洋",
            "已完成": "已交付",
            "暂停": "暂停",
        }.get(state4, "其他进行中")
        next_step = section_first(card_text, r"下一步") or first_field(card_text, ["下一步"], head=160)
        step, next_actor = infer_pipeline_step(
            card_text=card_text,
            status_text=status_text,
            status_file_text=status_file_text,
            run=primary,
            latest_exit=latest_exit,
            next_step=next_step,
            state4=state4,
        )
        dwell_at = pipeline_time(
            step=step,
            card_text=card_text,
            card_mtime=file_time(card_path),
            status_path=latest_status_path,
            latest_exit_path=latest_exit_path,
            run=primary,
            exits=exits,
        )
        dwell_min = minutes_since(now, dwell_at)
        owner = first_field(card_text, ["负责人"], head=100)
        group = group_of(task_id, card_text)
        project = project_of(task_id, card_text)
        relevant_files = [card_path] + lock_paths + exits
        if latest_status_path:
            relevant_files.append(latest_status_path)
        try:
            relevant_files.extend(path for path in task_dir.rglob("BRIEF*.md") if _usable_file(path))
        except OSError:
            pass
        updated_at = max((file_time(path) for path in relevant_files), default=file_time(card_path))
        card_age_days = max(0, int((now - file_time(card_path)).total_seconds() // 86400))
        since, since_src = decision_since(card_text, file_time(card_path), latest_status_path, exits)
        summary = one_line_summary(card_text, latest_status_path, latest_exit_path, status_text)
        exit_flags = [relative_path(path, root) for path in exits]
        task_alerts: list[dict[str, Any]] = []
        for kind, reason in state_reasons:
            if kind in {"heartbeat_timeout", "capacity_retry", "capacity_retrying"} and primary:
                evidence = primary["file"]
                alert_age = primary.get("age_min")
            elif kind in {"status_exit_conflict", "missing_exit"}:
                evidence = relative_path(latest_status_path, root) if latest_status_path else "TASK.md"
                alert_age = minutes_since(now, file_time(latest_status_path)) if latest_status_path else None
            elif kind == "exit_fail" and latest_exit:
                evidence = latest_exit["file"]
                alert_age = minutes_since(now, exit_mtime)
            else:
                evidence = primary["file"] if primary else (exit_flags[-1] if exit_flags else "TASK.md")
                alert_age = age_min
            alert_item = {
                "type": kind,
                "level": "yellow" if kind == "capacity_retrying" else "red",
                "task_id": task_id,
                "text": reason,
                "age_min": alert_age,
                "stuck_role": (primary or {}).get("phase") or (primary or {}).get("host") or owner,
                "evidence_file": evidence,
            }
            task_alerts.append(alert_item)
            alerts.append(alert_item)
        if card_age_days >= CARD_STALE_DAYS:
            stale = {
                "type": "card_stale",
                "task_id": task_id,
                "text": f"TASK.md 已 {card_age_days} 天未更新",
                "age_min": card_age_days * 1440,
                "stuck_role": owner,
                "evidence_file": "TASK.md",
            }
            task_alerts.append(stale)
            alerts.append(stale)
        run_public = public_run(primary) if primary else {
            "pid": None,
            "session": None,
            "host": None,
            "hop": None,
            "heartbeat_at": None,
            "heartbeat_src": None,
            "age_min": None,
            "state_raw": None,
            "state_norm": None,
            "capacity_retries": None,
            "lock_file": None,
        }
        lock_v1 = None
        if primary:
            lock_v1 = {
                "state": primary.get("state_raw"),
                "session": primary.get("session"),
                "pid": primary.get("pid"),
                "heartbeat_at": primary.get("heartbeat_at"),
                "heartbeat_age_min": primary.get("age_min"),
                "residual": any(kind == "heartbeat_timeout" for kind, _ in state_reasons),
            }
        decision = {
            "since": iso(since),
            "since_src": since_src,
            "one_line": summary,
            "card_link": f"tasks/{task_id}/TASK.md",
            "session_short": ((primary or {}).get("session") or "")[:8] or None,
            "feishu_pushed": bool(re.search(r"飞书\s*message_id|om_[A-Za-z0-9]", card_text)),
        }
        latest_status_record = (
            {
                "file": relative_path(latest_status_path, root),
                "mtime": iso(file_time(latest_status_path)),
                "excerpt": public_text(status_file_text.strip()[:400]),
            }
            if latest_status_path
            else None
        )
        task = {
            # S2 fields retained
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
            "latest_status": latest_status_record,
            "task_md_path": f"/workspace/tasks/{task_id}/TASK.md",
            "needs_haoyang": state4 == "等你拍板",
            "pending_decisions": section_items(card_text, r"待浩洋(?:决定|拍板)")[:12],
            "exit_flags": exit_flags,
            "group": group,
            "state4": state4,
            "version_current": current_version,
            "version_chain": chain,
            "run": run_public,
            "exit_latest": ({key: value for key, value in latest_exit.items() if key != "session"} if latest_exit else {"verdict": None, "reason_class": None, "file": None, "at": None}),
            "taskboard_id": first_field(card_text, ["taskboard"], head=80),
            "decision": decision,
            "tb": {"identifier": None, "status": None, "lease_phase": None, "last_event_at": None},
            "stuck_role": ((primary or {}).get("phase") or (primary or {}).get("host") or owner) if state4 == "异常" else None,
            "alerts": task_alerts,
            # S3 additions
            "pipeline_step": step,
            "dwell_min": dwell_min,
            "next_actor": next_actor,
            "runs": [public_run(run) for run in runs_internal],
        }
        tasks.append(task)

    counts = {column: sum(task["status_column"] == column for task in tasks) for column in STATUS_COLUMNS}
    state_counts = {state: sum(task["state4"] == state for task in tasks) for state in ["异常", "等你拍板", "运行中", "已完成", "暂停", "其他进行中"]}
    group_counts = {group: sum(task["group"] == group for task in tasks) for group in GROUP_ORDER}
    pipeline_counts = {step: sum(task["pipeline_step"] == step for task in tasks) for step in PIPELINE_STEPS}
    data = {
        "schema_version": 3,
        "generated_at": iso(now),
        "source_root": root.as_posix(),
        "stage_order": STAGE_ORDER,
        "status_columns": STATUS_COLUMNS,
        "counts": counts,
        "state_counts": state_counts,
        "group_order": GROUP_ORDER,
        "group_counts": group_counts,
        "pipeline_steps": PIPELINE_STEPS,
        "pipeline_counts": pipeline_counts,
        "tasks": tasks,
        "alerts": alerts,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def validate_card_links(data: dict[str, Any], build_dir: Path | None = None, require_html: bool = False) -> list[str]:
    """Validate the md link contract and, optionally, rendered TASK.html files."""
    errors: list[str] = []
    for task in data.get("tasks", []):
        task_id = str(task.get("id", "?"))
        link = task.get("decision", {}).get("card_link")
        if not isinstance(link, str) or not CARD_LINK_RE.fullmatch(link):
            errors.append(f"{task_id}: card_link 格式非法")
            continue
        if require_html:
            if build_dir is None:
                errors.append(f"{task_id}: 缺少 build_dir")
            else:
                html_link = link[:-3] + "html"
                if not (build_dir / html_link).is_file():
                    errors.append(f"{task_id}: 缺少 {html_link}")
    return errors


def _fixture_task(root: Path, task_id: str, *, body: str = "", status: str | None = None, lock_files: dict[str, str] | None = None, status_file: str | None = None, exits: dict[str, str] | None = None) -> None:
    task_dir = root / task_id
    task_dir.mkdir(parents=True, exist_ok=True)
    task = f"# {task_id}\n- 编号：{task_id}\n- 项目：AI应用\n- 负责人：Web\n- 状态：{status or '进行中'}\n\n## 下一步\n{body or '待补'}\n"
    (task_dir / "TASK.md").write_text(task, encoding="utf-8")
    for name, content in (lock_files or {}).items():
        (task_dir / name).write_text(content, encoding="utf-8")
    if status_file is not None:
        (task_dir / "STATUS_current.md").write_text(status_file, encoding="utf-8")
    for name, content in (exits or {}).items():
        (task_dir / name).write_text(content, encoding="utf-8")


def run_selftest(out_dir: Path, now: datetime | None = None) -> dict[str, Any]:
    """Run the ten S3 counterexamples and write a compact evidence report."""
    now = now or datetime.now(TZ)
    cases: list[dict[str, Any]] = []

    def case(case_id: str, description: str, passed: bool, evidence: str) -> None:
        cases.append({"id": case_id, "description": description, "passed": bool(passed), "evidence": evidence})

    with tempfile.TemporaryDirectory(prefix="ai_board_s3_selftest_") as temp:
        root = Path(temp)
        # 1. Missing EXIT
        _fixture_task(root, "CASE_MISSING_EXIT", body="等待 EXIT 自测", status="Codex制作")
        data = generate(root, root / "o1", now)
        case("missing_exit", "状态要求 EXIT 但没有 EXIT 文件", any(a["type"] == "missing_exit" for a in data["alerts"]), "alerts.type=missing_exit")
        # 2. Residual lock older than 90 minutes
        _fixture_task(root, "CASE_STALE_LOCK", lock_files={"RUNNING_old.lock": "state=running\nheartbeat=2026-11-05T09:00:00+08:00\n"})
        data = generate(root, root / "o2", now)
        stale = next((t for t in data["tasks"] if t["id"] == "CASE_STALE_LOCK"), {})
        case("stale_lock", "running 锁心跳超过 90 分钟", any(a["type"] == "heartbeat_timeout" for a in stale.get("alerts", [])), "alerts.type=heartbeat_timeout")
        # 3. waiting_ask is not residual
        _fixture_task(root, "CASE_WAITING_ASK", lock_files={"RUNNING_wait.lock": "state=waiting_ask\nheartbeat=2026-11-05T08:00:00+08:00\n"})
        data = generate(root, root / "o3", now)
        waiting = next((t for t in data["tasks"] if t["id"] == "CASE_WAITING_ASK"), {})
        case("waiting_ask", "waiting_ask 超时不计残留", waiting.get("state4") == "等你拍板" and not any(a["type"] == "heartbeat_timeout" for a in waiting.get("alerts", [])), "state4=等你拍板; no heartbeat_timeout")
        # 4. Capacity retry
        _fixture_task(root, "CASE_CAPACITY", lock_files={"RUNNING_capacity.lock": "state=running\ncapacity_retries=2\nheartbeat=2026-11-05T11:50:00+08:00\n"})
        data = generate(root, root / "o4", now)
        capacity = next((t for t in data["tasks"] if t["id"] == "CASE_CAPACITY"), {})
        case("capacity_retry", "running 锁记录满载重试", any(a["type"] in {"capacity_retry", "capacity_retrying"} for a in capacity.get("alerts", [])), "alerts.type=capacity_retry")
        # 5. STATUS vs EXIT conflict
        _fixture_task(root, "CASE_CONFLICT", status_file="PASS\n", exits={"EXIT_case.flag": "S3 FAIL\nevidence=x\n"})
        data = generate(root, root / "o5", now)
        conflict = next((t for t in data["tasks"] if t["id"] == "CASE_CONFLICT"), {})
        case("status_exit_conflict", "STATUS 与 EXIT 结论相反", any(a["type"] == "status_exit_conflict" for a in conflict.get("alerts", [])), "alerts.type=status_exit_conflict")
        # 6. Unknown pipeline
        _fixture_task(root, "CASE_UNKNOWN", status="待补", body="待补")
        data = generate(root, root / "o6", now)
        unknown = next((t for t in data["tasks"] if t["id"] == "CASE_UNKNOWN"), {})
        case("unknown", "无法推出当前步骤时标未知", unknown.get("pipeline_step") == "未知" and unknown.get("next_actor") == "未知", "pipeline_step=未知")
        # 7. Multiple RUNNING_* files are all retained
        _fixture_task(root, "CASE_MULTI_LOCK", lock_files={"RUNNING_a.lock": "state=running\nheartbeat=2026-11-05T11:00:00+08:00\n", "RUNNING_b.lock": "state=running\nheartbeat=2026-11-05T11:20:00+08:00\n"})
        data = generate(root, root / "o7", now)
        multi = next((t for t in data["tasks"] if t["id"] == "CASE_MULTI_LOCK"), {})
        case("multiple_running", "多个 RUNNING_* 锁全部进入 runs[]", len(multi.get("runs", [])) == 2 and multi.get("run", {}).get("lock_file") == "RUNNING_b.lock", "runs[] length=2; newest running is primary")
        # 8. No top-level taskboard key
        case("no_taskboard", "S3 顶层不再输出 taskboard", "taskboard" not in data, "top-level taskboard absent")
        # 9. Invalid card_link is rejected
        invalid = {"tasks": [{"id": "CASE_BAD_LINK", "decision": {"card_link": "bad/link"}}]}
        case("invalid_card_link", "card_link 不符合 render_cards 输入正则", bool(validate_card_links(invalid)), "validate_card_links rejects bad/link")
        # 10. Missing TASK.html after rendering is rejected
        valid = {"tasks": [{"id": "CASE_HTML", "decision": {"card_link": "tasks/CASE_HTML/TASK.md"}}]}
        with tempfile.TemporaryDirectory(prefix="ai_board_s3_html_") as html_temp:
            case("missing_task_html", "render 后缺对应 TASK.html", bool(validate_card_links(valid, Path(html_temp), require_html=True)), "validate_card_links(require_html=True)")

    report = {"schema_version": 3, "generated_at": iso(now), "total": len(cases), "passed": sum(1 for item in cases if item["passed"]), "cases": cases}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "selftest_counterexamples.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    log = [f"{item['id']}: {'PASS' if item['passed'] else 'FAIL'} — {item['evidence']}" for item in cases]
    (out_dir / "selftest_counterexamples.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    return report


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate AI BOARD S3 data.json")
    parser.add_argument("--root", default=DEFAULT_ROOT, help="task root")
    parser.add_argument("--out-dir", default="out_S3", help="output directory")
    parser.add_argument("--now", default=None, help="ISO8601 time with timezone")
    parser.add_argument("--selftest", action="store_true", help="run the ten S3 counterexamples")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    now = parse_iso(args.now) if args.now else datetime.now(TZ)
    if now is None:
        raise SystemExit("--now must be ISO8601")
    if args.selftest:
        report = run_selftest(Path(args.out_dir), now)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if report["passed"] != report["total"]:
            raise SystemExit(1)
        return
    data = generate(Path(args.root), Path(args.out_dir), now)
    print(json.dumps({
        "out": str(Path(args.out_dir) / "data.json"),
        "schema_version": data["schema_version"],
        "total": len(data["tasks"]),
        "state_counts": data["state_counts"],
        "pipeline_counts": data["pipeline_counts"],
        "groups": data["group_counts"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

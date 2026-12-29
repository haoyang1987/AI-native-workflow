#!/usr/bin/env python3
"""从只读任务卡及既有运行证据生成指挥台 v4 数据。"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import re
import tempfile
from dataclasses import dataclass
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
    text = re.sub(r"\*\*|`", "", public_text(str(value))).strip()
    text = re.sub(r"^[-*]\s*", "", text).strip()
    return text if len(text) <= limit else text[:limit].rstrip() + "…"


# 字段白名单挡住锁里的私有配置；自由文本另做脱敏，处理紧邻中文标点的路径。
PRIVATE_KEY = r"(?:workdir|machine[_-]?id|(?:access[_-]?|refresh[_-]?|auth[_-]?|api[_-]?)?token|api[_-]?key|client[_-]?secret|password|passwd|cookie|authorization|credential|private[_-]?key)"


def public_text(value: str | None) -> str:
    text = str(value or "")
    text = re.sub(r"(?is)-----BEGIN [^-\n]*PRIVATE KEY-----.*?(?:-----END [^-\n]*PRIVATE KEY-----|$)", "[已隐藏]", text)
    text = re.sub(r"(?i)\b(?:https?|file|ssh|ftp|wss?)://[^\s<>\"'，；。）]+", "[链接已隐藏]", text)
    text = re.sub(r"(?i)\b(?:Bearer|Basic)\s+[A-Za-z0-9._~+/=-]+", "[已隐藏]", text)
    text = re.sub(r"(?i)(?<![A-Za-z0-9_])[\"']?" + PRIVATE_KEY + r"[\"']?\s*[:=：]\s*(?:\"[^\"\n]*\"|'[^'\n]*'|[^\n,，；;）}]+)", "[已隐藏]", text)
    text = re.sub(r"(?i)(?:[a-z]:[\\/]|\\\\[^\\/\s]+[\\/]|~[\\/]|(?<![a-zA-Z0-9_.-])/(?:[a-zA-Z0-9_.-]+/)+)(?:[^\s<>\"'\x60，；（）]+|[ ](?=[a-zA-Z0-9_.-]+[\\/]))*", "[路径已隐藏]", text)
    return re.sub(r"(?i)\b(?:sk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9_]{12,}|github_pat_[\w]+|AKIA[A-Z0-9]{16}|xox[baprs]-[\w-]+|eyJ[\w-]+\.[\w-]+\.[\w-]+)\b", "[已隐藏]", text)


def scrub(value: Any, private_values: set[str]) -> Any:
    if isinstance(value, str):
        for secret in private_values:
            value = value.replace(secret, "[已隐藏]")
        return public_text(value)
    if isinstance(value, list):
        return [scrub(item, private_values) for item in value]
    if isinstance(value, dict):
        return {key: scrub(item, private_values) for key, item in value.items()}
    return value


def parse_iso(value: str | None) -> datetime | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    if re.fullmatch(r"\d{9,14}", text):
        try:
            number = int(text)
            return datetime.fromtimestamp(number / 1000 if len(text) >= 13 else number, TZ)
        except (OverflowError, OSError, ValueError):
            return None
    match = re.search(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?",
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
        pattern = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?" + re.escape(name) + r"(?:\*\*)?\s*[：:=]\s*(.+)$", re.I)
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
    for key in ("started_at", "started", "start_at", "created_at", "header_at", "header_ok_at", "start_time"):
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


GOOD = {"PASS", "DONE"}
RECEIPT = re.compile(r"启动收据|入队收据|非核验完成|(?:^|[_-])START(?:[._-]|$)", re.I)
GATE_FILE = re.compile(r"(?:^|[_.-])(?:validation|validate|gate|regate|selftest|checks?|machine[_-]gate)(?:[_.-]|$)", re.I)
RESULT_FIELDS = ["verdict", "result", "结果", "本阶段结论", "结论", "当前一步", "status"]
PRIVATE_FIELDS = re.compile(PRIVATE_KEY, re.I)


def result_word(value: Any, *, explicit: bool = False) -> str | None:
    if isinstance(value, bool):
        return "PASS" if value else "FAIL"
    text = re.sub(r"[*\x60]|(?:\b0\s+fails?\b|\bfail(?:ures|s)?\s*[=:]\s*0\b)", "", str(value or ""), flags=re.I).strip()
    for clause in re.split(r"[，,。；;｜|\n]", text):
        clause = clause.strip(" .：:")
        if re.search(r"旧|历史|转述|未改|上(?:一轮|一趟|次)|不预称|非核验|待确认|是否|尚未|如果|若|不代表|失败(?:面板|画面|界面)", clause):
            continue
        if re.search(r"(?:^|[\s:=：])(?:FAIL(?:ED)?|BLOCKED)(?:$|[\s:(：])|(?:自检|核验|检查|门禁|构建|测试|结果)(?:失败|未通过)$", clause, re.I):
            return "FAIL"
        if re.search(r"(?:^|[\s:=：])PASS(?:ED)?(?:$|[\s:(：])|(?:自检|核验|检查|门禁|构建|测试|校验)(?:已)?通过$", clause, re.I):
            return "PASS"
        if re.search(r"(?:^|[\s:=：])DONE(?:$|[\s:(：])|(?:制作|部署|截图|构建|自测)(?:已)?完成$", clause, re.I):
            return "DONE"
        if explicit:
            exact = {"失败": "FAIL", "未通过": "FAIL", "通过": "PASS", "完成": "DONE", "已完成": "DONE", "success": "PASS"}
            if clause.lower() in exact:
                return exact[clause.lower()]
    return None


def status_result(text: str, filename: str) -> tuple[str | None, str | None]:
    lines = [line.strip() for line in text.splitlines()[:32] if line.strip()]
    if RECEIPT.search(filename) or any(RECEIPT.search(line) for line in lines[:3]):
        return None, "启动收据"
    for name in RESULT_FIELDS:
        field = first_field(text, [name], head=32) or section_first(text, re.escape(name) + r"(?:\s|$)")
        if field:
            return result_word(field, explicit=True), clean(field, 150)
    for line in lines[:5]:
        if line.startswith(("#", "---")) or re.match(r"^(?:[-*]\s*)?(?:session|stage|phase|会话|阶段)\s*[:=：]", line, re.I):
            continue
        return result_word(line, explicit=True), clean(line, 150)
    return None, None


@dataclass
class Record:
    path: Path
    kind: str
    at: datetime
    session: str | None
    stage: str | None
    verdict: str | None
    summary: str | None
    key: str | None = None
    reason: str = "other"


def stage_key(value: str | None) -> str:
    return re.sub(r"[\s_.-]", "", value or "").casefold()


def from_filename(path: Path) -> str | None:
    name = re.sub(r"\.FAIL_.*$|\.validation$|[_-]START$", "", path.stem, flags=re.I)
    match = re.match(r"^(?:EXIT|STATUS|GATE|VALIDATION)[_-](.+)$", name, re.I)
    return match[1] if match and match[1].lower() not in {"current", "latest", "final", "report"} else None


def evidence_file(path: Path, kind: str) -> Record:
    text = read_text(path)
    obj: dict[str, Any] = {}
    if path.suffix.lower() == ".json":
        try:
            blob = json.loads(text)
            if isinstance(blob, dict):
                obj = {str(k).lower(): v for k, v in blob.items()}
        except ValueError:
            pass
    def field(*keys: str) -> str | None:
        return next((v for k in keys if isinstance((v := obj.get(k)), str) and v.strip()), None) or first_field(text, keys)
    session = field("session", "session_id", "会话")
    stage = field("stage", "阶段", "phase") or from_filename(path)
    at = parse_iso(field("completed_at", "validated_at", "finished_at", "reported_at", "exit_at")) or file_time(path)
    key = None
    if kind == "status":
        verdict, summary = status_result(text, path.name)
    elif path.suffix.lower() == ".json":
        key = next((k for k in ["verdict", "status", "result", "passed"] if isinstance(obj.get(k), (bool, str))), None)
        verdict = result_word(obj.get(key), explicit=True) if key else None
        summary = f"{key}={verdict}" if key and verdict else None
    else:
        first = next((line.strip() for line in text.splitlines() if line.strip()), "")
        verdict = result_word(first, explicit=True)
        summary = clean(first, 160)
    reason = "other"
    if kind == "exit":
        for token, pattern in (("capacity", r"capacity|满载"), ("hard_gate", r"hard[_ -]?gate|硬门"), ("status_missing", r"status.*missing|状态.*缺"), ("creative", r"creative|创意")):
            if re.search(pattern, (summary or "") + " " + str(obj.get("reason_class", "")), re.I):
                reason = token
                break
    return Record(path, kind, at, session, stage, verdict, summary, key, reason)


def same_attempt(left: Record, right: Record, task_dir: Path) -> bool:
    if left.session and right.session and left.session.casefold() != right.session.casefold():
        return False
    if left.stage and right.stage and stage_key(left.stage) != stage_key(right.stage):
        return False
    return bool(left.path == right.path or (left.session and right.session) or (left.stage and right.stage)
                or (left.path.parent == right.path.parent != task_dir))


def records_in(task_dir: Path) -> list[Record]:
    records = []
    for folder, dirs, names in os.walk(task_dir, followlinks=False):
        dirs[:] = [name for name in dirs if not is_copy_dir_name(name) and not name.startswith(".")
                   and not getattr(os.path, "isjunction", lambda p: False)(Path(folder) / name) and not (Path(folder) / name).is_symlink()]
        for name in names:
            path = Path(folder) / name
            lower = name.lower()
            if lower.startswith("status") and lower.endswith(".md"):
                kind = "status"
            elif lower.endswith((".json", ".md", ".txt", ".flag")) and GATE_FILE.search(name) and (not lower.startswith("exit") or ".validation." in lower):
                kind = "gate"
            elif lower.startswith("exit"):
                kind = "exit"
            else:
                continue
            if not path.is_symlink() and _usable_file(path):
                records.append(evidence_file(path, kind))
    records.sort(key=lambda e: (e.at, e.kind == "exit", e.path.as_posix()))
    return records


def valid_exits(records: list[Record], task_dir: Path) -> list[Record]:
    good = [r for r in records if r.kind == "status" and r.verdict in GOOD]
    result = []
    for record in records:
        if record.kind != "exit":
            continue
        if record.verdict == "FAIL" and re.search(r"\.FAIL_[^.]+\.flag$", record.path.name, re.I):
            # 没有会话的历史重试旗不是新的官方终态。具名的无关会话不能取代它。
            if any(s.at > record.at and (same_attempt(record, s, task_dir) or not record.session and not s.session) for s in good):
                continue
        result.append(record)
    return result


def linked_run(record: Record, run: dict[str, Any]) -> bool:
    if run["_started_dt"] and record.at < run["_started_dt"]:
        return False
    if run["session"] and record.session:
        if run["session"].casefold() != record.session.casefold():
            return False
        return not (run["stage"] and record.stage and stage_key(run["stage"]) != stage_key(record.stage))
    return bool(run["stage"] and record.stage and stage_key(run["stage"]) == stage_key(record.stage))


def exit_public(record: Record | None, root: Path) -> dict[str, Any]:
    value = {"verdict": None, "reason_class": None, "file": None, "at": None}
    if record:
        value.update(verdict=record.verdict or "UNKNOWN", reason_class=record.reason, file=relative_path(record.path, root),
                     at=iso(record.at), summary=record.summary)
        if record.path.suffix.lower() == ".json":
            value["json_key"] = record.key
    return value


MACHINES = {"company-pc": "公司 PC BJQJPC-0853", "home-pc": "家里电脑 Haoyang", "mac": "Mac"}
ALIASES = {"bjqjpc-0853": "company-pc", "win-gbfb1h6d049": "company-pc", "haoyang-home-pc": "home-pc",
           "家里电脑 haoyang": "home-pc", "haoyang-mac": "mac"}
TIME_FIELDS = set("heartbeat heartbeat_at updated_at updated last_heartbeat last_seen mtime pc_lock_heartbeat started started_at start_at start_time created_at header_at header_ok_at deadline deadline_at capacity_first_at capacity_last_at switched_at".split())
PUBLIC_LOCK_KEYS = TIME_FIELDS | set("state status phase stage host machine exec_machine hop pid wrapper_pid pc_wrapper_pid codex_pid cmd_pid session session_id capacity_retries capacity_retry retries retry previous_host".split())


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
    fields = {key.lower(): value for key, value in fields.items()}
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
    capacity_marker = bool(fields.get("capacity_first_at") or re.search(r"capacity|满载", " ".join(fields.get(k, "") for k in ("state", "status", "phase", "stage", "reason", "last_error")), re.I))
    hop = parse_int(fields.get("hop"))
    # 首次满载时间：只认锁里的 capacity_first_at（r4：不拿 started / mtime 推算）
    cap_first = parse_iso(fields.get("capacity_first_at"))
    cap_first_src = "capacity_first_at" if cap_first else None
    run: dict[str, Any] = {
        "lock_file": path.name,
        "file": relative_path(path, root),
        "fields": {k: v for k, v in fields.items() if k in PUBLIC_LOCK_KEYS},
        "_private": {v for k, v in fields.items() if PRIVATE_FIELDS.search(k) and len(v) >= 4},
        "stage": fields.get("stage") or (fields.get("phase") if norm_state(fields.get("phase")) in {None, "unknown"} else None),
        "deadline": iso(parse_iso(fields.get("deadline") or fields.get("deadline_at"))),
        "machine_slot": next((ALIASES[h.casefold().strip()] for k in ("host", "machine", "exec_machine") if (h := fields.get(k)) and h.casefold().strip() in ALIASES), None),
        "state_raw": raw_state,
        "state_norm": state_norm,
        "phase": fields.get("phase"),
        "pid": pid_of(fields),
        "session": fields.get("session") or fields.get("session_id"),
        "host": fields.get("host") or fields.get("machine") or fields.get("exec_machine"),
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
    for key in TIME_FIELDS.intersection(run["fields"]):
        run["fields"][key] = iso(parse_iso(fields[key]))
    return run


def public_run(run: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in run.items() if not key.startswith("_")}


PAUSED = re.compile(r"已暂停|暂停|叫停|已放弃|须浩洋开口再恢复")
REVIEW = re.compile(r"(?:待|等|等待)(?:用户|人工|浩洋)?(?:验收|实拖验收)|等待核收|机器门(?:已)?通过")
DECISION = re.compile(r"待拍板|等(?:你|待)?拍板|待浩洋|等浩洋|须浩洋决定|待决策|待审阅|等你拍板")
ACCEPTED = re.compile(r"(?:用户|浩洋|人工)(?:已)?(?:验收|核收)(?:已)?通过|(?<![待未])验收通过|已交付|目标(?:已)?达成")
RECEIVED = re.compile(r"核收(?:官方)?(?:已)?(?:通过|\s*PASS)|已(?:独立|只读)?(?:核收|回收)(?:官方)?[^。；\n]{0,20}(?:通过|PASS)|等(?:机上线|机器上线|上线)再核|等核收|待核收|已放弃", re.I)
CONDITIONAL = re.compile(r"尚未|还未|未曾|并未|不预称|未(?:获|经|完成|交付|达成)|不(?:代表|等于|视为|算)|并非|是否|若|如果|待.*后|目标为|不能|禁止|不得|尚待|还需|不再|未收到|待(?:用户|人工|浩洋)?验收(?:通过)?|(?:验收通过|已交付|目标达成)(?:后|时|才|方可)")


def asserted(pattern: re.Pattern[str], text: str) -> bool:
    return any(pattern.search(clause) and not CONDITIONAL.search(clause)
               for clause in re.split(r"[，,。；;\n]", text))


def card_outcome(text: str, status: str, mtime: datetime) -> dict[str, Any]:
    # 历史记录只认最近一段有日期的进展，约束、条件及未来验收要求不能当成收口。
    dated = list(re.finditer(r"(?m)^##\s+([^\n]*?20\d\d-\d\d-\d\d[^\n]*)$", text))
    updates = []
    for match in dated:
        when = parse_iso(match[1])
        if when:
            body = re.split(r"(?m)^##\s", text[match.end():], maxsplit=1)[0]
            updates.append((when, match[1] + "\n" + body))
    newest = max(updates, key=lambda u: u[0], default=None)
    explicit = first_field(text, ["验收结论", "交付结论", "核收结论"]) or ""
    current = status + "\n" + explicit
    receipt_text = current + ("\n" + newest[1] if newest else "")
    waiting_review = bool(REVIEW.search(status))
    closed = asserted(ACCEPTED, current)
    closed_at = parse_iso(first_field(text, ["验收时间", "交付时间", "收口时间"])) or parse_iso(status)
    if newest and asserted(ACCEPTED, newest[1]) and not (waiting_review or DECISION.search(status) or PAUSED.search(status)):
        closed, closed_at = True, closed_at or newest[0]
    if waiting_review:
        closed = False
    return {"closed": closed, "closed_at": closed_at if closed else None, "paused": bool(PAUSED.search(status)),
            "decision": bool(DECISION.search(status)), "review": waiting_review,
            "receipt": asserted(RECEIVED, receipt_text), "mtime": mtime}


def assess_run(run: dict[str, Any], exits: list[Record], outcome: dict[str, Any], now: datetime) -> None:
    running = run["state_norm"] == "running"
    end = next((e for e in reversed(exits) if run["session"] and e.session == run["session"]
                and linked_run(e, run) and e.at >= run["_heartbeat_dt"]), None)
    run["_terminal"] = end
    card_after = outcome["mtime"] >= (run["_started_dt"] or run["_heartbeat_dt"])
    card_stop = card_after and (outcome["receipt"] or outcome["closed"] or outcome["paused"])
    run["_quiet"] = bool(running and (end and end.verdict in GOOD or card_stop))
    run["_timed_out"] = now - run["_heartbeat_dt"] > timedelta(minutes=STALE_MIN)
    run["occupies"] = bool(running and not run["_quiet"] and not end and not run["_timed_out"])


def primary_run(runs: list[dict[str, Any]]) -> dict[str, Any] | None:
    if not runs:
        return None
    primary = max(runs, key=lambda r: (r["occupies"], r["state_norm"] == "running" and not r["_quiet"], r["_heartbeat_dt"]))
    primary["is_primary"] = True
    return primary


def make_alert(task_id: str, kind: str, scope: str, level: str, text: str, evidence: str,
               age: int | None, role: str | None) -> dict[str, Any]:
    return {"task_id": task_id, "type": kind, "scope": scope, "level": level, "text": text,
            "evidence_file": evidence, "age_min": age, "stuck_role": role}


def run_alerts(task_id: str, run: dict[str, Any], exits: list[Record]) -> list[dict[str, Any]]:
    if run["state_norm"] != "running":
        return []
    result = []
    def add(kind: str, scope: str, level: str, message: str) -> None:
        result.append(make_alert(task_id, kind, scope, level, message, run["file"], run["age_min"], run["stage"] or run["host"]))
    if run["_quiet"]:
        add("heartbeat_timeout" if run["_timed_out"] else "lock_uncleared", "hygiene", "yellow", "锁未清理，已有收口或停止记录")
        return result
    if run["_terminal"]:
        return result
    if run["_timed_out"]:
        add("heartbeat_timeout", "home", "red", f"心跳已超过 {STALE_MIN} 分钟，未见本趟收口")
    if run["capacity_retries"] or run["capacity_marker"]:
        retries, since = run["capacity_retries"], run["capacity_since_min"]
        duration = f" · 距首次满载 {since} 分钟" if since is not None else ""
        rounds = f"{retries} 轮" if retries is not None else "轮数未写"
        if (retries or 0) >= CAPACITY_RED_ROUNDS or (since or 0) >= CAPACITY_RED_MIN:
            add("capacity_retry", "home", "red", "满载已达换机门槛 · " + rounds + duration)
        else:
            add("capacity_retrying", "archive", "yellow", "满载重试中 · " + rounds + duration)
    if run["_started_dt"] and run["session"] and exits:
        last = exits[-1]
        if last.session and last.session != run["session"] and last.at >= run["_started_dt"]:
            add("session_mismatch", "hygiene", "yellow", "开工后出现另一会话的 EXIT")
    return result


def classify_task(run: dict[str, Any] | None, outcome: dict[str, Any], alerts: list[dict[str, Any]],
                  gate_passed: bool, pending: list[str]) -> tuple[str, str | None]:
    if run and run["occupies"]:
        return "运行中", None
    if any(a["scope"] == "home" for a in alerts):
        return "异常", None
    if outcome["paused"] or run and run["state_norm"] == "stopped":
        return "暂停", None
    if outcome["review"]:
        return "等你拍板", "review"
    if outcome["decision"] or run and run["state_norm"] == "waiting_ask":
        return "等你拍板", "decision"
    if outcome["closed"]:
        return "已完成", None
    if pending:
        return "等你拍板", "decision"
    if gate_passed or run and run["state_norm"] == "finished_pass":
        return "等你拍板", "review"
    return "其他进行中", None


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


ARTIFACT_LABELS = {"draft": "独立稿", "screenshot": "截图", "gate": "机器门证据", "playable": "可试玩／成片"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp"}
REVIEW_EXT = IMAGE_EXT | {".html", ".htm", ".txt", ".md", ".mp4", ".webm"}


def declared_files(source: Path, task_dir: Path) -> list[tuple[str, Path]]:
    found = []
    for line in read_text(source).splitlines():
        if not re.search(r"独立稿|审阅稿|截图|对照图|机器门证据|试玩|成片|产物|evidence\s*=", line, re.I):
            continue
        match = re.search(r"\[[^\]]*\]\(([^)]+)\)", line)
        if not match:
            match = re.search(r"(?:evidence\s*=|[:：])\s*[\x60\"']?([^\x60\"'\s，；]+)", line, re.I)
        if not match:
            continue
        raw = match[1].strip("<>\x60")
        if re.search(r"^(?:/|\\|[A-Za-z][\w+.-]*:)|\\|[?#]", raw):
            continue
        for base in (source.parent, task_dir):
            path = (base / raw).resolve()
            if path.is_relative_to(task_dir.resolve()) and path.is_file():
                break
        else:
            continue
        ext = path.suffix.lower()
        if ext not in REVIEW_EXT or path.name.lower() in {"task.md", "status.md"} or re.search(r"stdout|stderr|^status[_-]|^exit[_-]", path.name, re.I):
            continue
        if ext in IMAGE_EXT:
            kind = "screenshot"
        elif ext in {".mp4", ".webm"} or re.search(r"试玩|成片", line):
            kind = "playable"
        elif re.search(r"独立稿|审阅稿|产物", line):
            kind = "draft"
        else:
            continue
        found.append((kind, path))
    return found


def artifacts_for(task_dir: Path, out: Path, sources: list[Path], gates: list[Record],
                  secrets: set[str]) -> list[dict[str, Any]]:
    rows = []
    dest = out / "artifacts" / task_dir.name
    def row(kind: str, label: str, filename: str | None, **extra: Any) -> None:
        url = f"artifacts/{task_dir.name}/{filename}" if filename else None
        rows.append({"kind": kind, "label": label, "url": url, "missing": None if url else "无", **extra})

    for i, g in enumerate(gates, 1):
        dest.mkdir(parents=True, exist_ok=True)
        name = f"gate-{i}.json"
        # 公开副本只含判定与来源名，原始 JSON 中的配置和凭据不会被复制。
        public = scrub({"file": g.path.name, "stage": g.stage, "verdict": g.verdict, "at": iso(g.at)}, secrets)
        (dest / name).write_text(json.dumps(public, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        row("gate", "机器门校验", name, verdict=g.verdict, at=iso(g.at))

    candidates = dict.fromkeys(item for src in sources for item in declared_files(src, task_dir))
    for i, (kind, path) in enumerate(candidates, 1):
        if path.stat().st_size > 8 * 1024 * 1024:
            continue
        ext = path.suffix.lower()
        name = f"{kind}-{i}{ext}"
        excerpt = None
        dest.mkdir(parents=True, exist_ok=True)
        if ext in {".md", ".txt"}:
            text = scrub(read_text(path), secrets)
            name = f"{kind}-{i}.txt"
            (dest / name).write_text(text, encoding="utf-8")
            excerpt = clean("\n".join(v.strip() for v in text.splitlines() if v.strip() and not v.startswith("#")), 240)
        elif ext in {".html", ".htm"}:
            text = read_text(path)
            # 只接收可独立打开的本地单文件；含私有值或依赖其他资源的包不制造坏入口。
            if not text or text != scrub(text, secrets) or re.search(r'''(?:src|href)\s*=\s*["'](?!#|data:)|(?:fetch|import)\s*\(''', text, re.I):
                continue
            (dest / name).write_text(text, encoding="utf-8")
        else:
            shutil.copyfile(path, dest / name)
        row(kind, ARTIFACT_LABELS[kind], name, excerpt=excerpt)
    for kind, label in ARTIFACT_LABELS.items():
        if not any(r["kind"] == kind for r in rows):
            row(kind, label, None)
    return rows


def events_for(run: dict[str, Any] | None, records: list[Record], root: Path) -> list[dict[str, Any]]:
    events = []
    def add(kind: str, at: str | None, label: str, detail: str | None, file: str, verdict: str | None = None) -> None:
        events.append({"kind": kind, "at": at, "label": label, "detail": detail, "file": file, "verdict": verdict})
    if run:
        if run["started_at"]:
            add("start", run["started_at"], "锁记录开工", run["stage"], run["file"])
        fields = run["fields"]
        if fields.get("switched_at"):
            add("switch", fields["switched_at"], "换机", run["host"], run["file"])
        if run["capacity_retries"] or run["capacity_marker"]:
            detail = f"锁记 {run['capacity_retries']} 轮" if run["capacity_retries"] is not None else None
            add("capacity", fields.get("capacity_last_at") or run["capacity_first_at"], "满载重试", detail, run["file"])
    for record in records:
        label = {"status": "STATUS", "exit": "官方 EXIT", "gate": "机器门校验"}[record.kind]
        add(record.kind, iso(record.at), label, record.summary, relative_path(record.path, root), record.verdict)
    return sorted(events, key=lambda e: (e["at"] is None, e["at"] or ""))


def occupancy(task_id: str, run: dict[str, Any], stage: str | None) -> dict[str, Any]:
    return {"task_id": task_id, "host": run["host"], "stage": run["stage"] or stage, "started_at": run["started_at"],
            "heartbeat_at": run["heartbeat_at"], "heartbeat_age_min": run["age_min"], "deadline": run["deadline"],
            "capacity_retries": run["capacity_retries"], "capacity_marker": run["capacity_marker"]}


def generate(root: Path, out_dir: Path, now: datetime) -> dict[str, Any]:
    tasks: list[dict[str, Any]] = []
    alerts: list[dict[str, Any]] = []
    slots: dict[str | None, list[dict[str, Any]]] = {k: [] for k in [*MACHINES, None]}
    recent = []
    for task_dir in task_directories(root):
        task_id = task_dir.name
        if not CARD_LINK_RE.fullmatch(f"tasks/{task_id}/TASK.md"):
            raise ValueError("任务编号无法生成符合契约的卡片链接")
        card = task_dir / "TASK.md"
        text = read_text(card)
        mtime = file_time(card)
        status = first_field(text, ["状态", "状态行"], head=120) or section_first(text, r"状态")
        outcome = card_outcome(text, status or "", mtime)
        records = records_in(task_dir)
        exits = valid_exits(records, task_dir)
        candidates = [r for r in records if r.kind != "exit" or r in exits]
        lock_paths = running_lock_files(task_dir)
        runs = [build_run(p, root, now) for p in lock_paths]
        secrets = set().union(*(r["_private"] for r in runs))
        for run in runs:
            assess_run(run, exits, outcome, now)
        primary = primary_run(runs)
        if primary and primary["state_norm"] == "running":
            attempt = [r for r in candidates if linked_run(r, primary)]
        elif candidates:
            anchor = candidates[-1]
            attempt = [r for r in candidates if same_attempt(r, anchor, task_dir)]
        else:
            attempt = []
        current_exit = next((r for r in reversed(attempt) if r.kind == "exit" and r.verdict), None)
        current_status = next((r for r in reversed(attempt) if r.kind == "status"), None)
        gates = [r for r in attempt if r.kind == "gate"]
        latest_status = next((r for r in reversed(records) if r.kind == "status"), None)
        latest_status_path = latest_status.path if latest_status else None
        latest_exit = exits[-1] if exits else None
        task_alerts = [a for r in runs for a in run_alerts(task_id, r, exits)]
        owner = first_field(text, ["负责人"], head=100)
        def hard(kind: str, message: str, path: Path) -> None:
            task_alerts.append(make_alert(task_id, kind, "home", "red", message, relative_path(path, root),
                                          minutes_since(now, file_time(path)), owner))
        if current_exit:
            settled_later = (outcome["closed"] or outcome["receipt"] or outcome["paused"]) and mtime > current_exit.at
            if not settled_later:
                if current_exit.verdict == "FAIL":
                    hard("exit_fail", "最新有效 EXIT 为 FAIL，尚无更新结果", current_exit.path)
                if (current_status and current_status.verdict and same_attempt(current_status, current_exit, task_dir)
                        and (current_status.verdict in GOOD) != (current_exit.verdict in GOOD)):
                    hard("status_exit_conflict", "本趟 STATUS 与 EXIT 的结论相反", current_status.path)
        next_step = section_first(text, r"下一步") or first_field(text, ["下一步"], head=160)
        expects_exit = re.search(r"(?:等|缺|待)\s*EXIT|EXIT\s*(?:缺失|自测|检查)",
                                 "\n".join(filter(None, [status, next_step, current_status.summary if current_status else None])), re.I)
        if (expects_exit and not any(r.kind == "exit" for r in attempt) and not (primary and (primary["occupies"] or primary["state_norm"] == "waiting_ask"))
                and not (outcome["receipt"] or outcome["closed"] or outcome["paused"])):
            hard("missing_exit", "当前步骤需要 EXIT，尚未找到本趟结论", current_status.path if current_status else card)
        pending = section_items(text, r"待浩洋(?:决定|拍板)|待拍板")[:12]
        gate_passed = bool(current_exit and current_exit.verdict in GOOD or gates and gates[-1].verdict in GOOD
                           or current_status and current_status.verdict in GOOD and re.search(r"机器门|门禁|自检|校验", current_status.summary or ""))
        state, waiting = classify_task(primary, outcome, task_alerts, gate_passed, pending)
        activity = [(mtime, card)] + [(max(r.at, file_time(r.path)), r.path) for r in candidates]
        activity.extend((r["_heartbeat_dt"], root / r["file"]) for r in runs if r["state_norm"] == "running")
        activity_at, activity_src = max(activity, key=lambda pair: pair[0])
        days = max(0, (now - activity_at).days)
        if days >= CARD_STALE_DAYS:
            task_alerts.append(make_alert(task_id, "card_stale", "archive", "info", f"最近一次相关活动距今 {days} 天",
                                          relative_path(activity_src, root), minutes_since(now, activity_at), owner))
        if state == "已完成" and outcome["closed_at"] and timedelta(0) <= now - outcome["closed_at"] <= timedelta(days=1):
            recent.append({"task_id": task_id, "at": iso(outcome["closed_at"])})
        current_field = first_field(text, ["当前版本"], head=100)
        exit_paths = [r.path for r in exits]
        version = derive_version(current_field, exit_paths, task_dir)
        current_file = current_status.path if current_status else None
        current_exit_data = exit_public(current_exit, root) if current_exit else None
        step, actor = infer_pipeline_step(card_text=text, status_text=status, status_file_text=current_status.summary or "" if current_status else "",
                                          run=primary if primary and not primary["_quiet"] else None,
                                          latest_exit=current_exit_data, next_step=next_step, state4=state)
        dwell = pipeline_time(step=step, card_text=text, card_mtime=mtime, status_path=current_file,
                              latest_exit_path=current_exit.path if current_exit else None, run=primary, exits=exit_paths)
        since, since_src = decision_since(text, mtime, latest_status_path, exit_paths)
        group = group_of(task_id, text)
        column = {"运行中": "Codex 运行中", "等你拍板": "等浩洋", "已完成": "已交付", "暂停": "暂停"}.get(state, "其他进行中")
        task_stage = primary["stage"] if primary else None
        evidence_stage = next((r.stage for r in reversed(attempt) if r.stage), None)
        for run in runs:
            if run["occupies"]:
                run_stage = evidence_stage if run is primary else None
                slots[run["machine_slot"]].append(scrub(occupancy(task_id, run, run_stage), secrets))
        brief_times = [file_time(p) for p in task_dir.glob("BRIEF*.md") if _usable_file(p)]
        updated = max([activity_at, *brief_times])
        card_link = f"tasks/{task_id}/TASK.md"
        decision_line = (pending[0] if pending else first_field(text, ["决策点", "待拍板"])) or (status if outcome["decision"] else None)
        artifact_sources = [r.path for r in attempt if r.kind in {"status", "exit"}]
        if not primary or not primary["_started_dt"] or mtime >= primary["_started_dt"]:
            artifact_sources.append(card)
        public_primary = public_run(primary) if primary else dict.fromkeys(
            ["pid", "session", "host", "hop", "heartbeat_at", "heartbeat_src", "age_min", "state_raw", "state_norm", "capacity_retries", "lock_file"])
        lock = None if not primary else {
            "state": primary["state_raw"], "session": primary["session"], "pid": primary["pid"], "heartbeat_at": primary["heartbeat_at"],
            "heartbeat_age_min": primary["age_min"], "residual": bool(primary["state_norm"] == "running" and primary["_timed_out"])}
        task = {
            "id": task_id, "project": project_of(task_id, text), "status_column": column,
            "stage": stage_of(state, " ".join(filter(None, [status, version, next_step]))),
            "version": current_field, "owner": owner, "next_step": next_step, "status_text": status, "updated_at": iso(updated),
            "stale_days": days, "lock": lock, "latest_status": ({"file": relative_path(latest_status.path, root),
                "mtime": iso(file_time(latest_status.path)), "excerpt": public_text(read_text(latest_status.path))[:400]} if latest_status else None),
            "task_md_path": card_link, "needs_haoyang": waiting is not None, "pending_decisions": pending,
            "exit_flags": [relative_path(r.path, root) for r in records if r.kind == "exit"],
            "group": group, "state4": state, "version_current": version,
            "version_chain": version_chain(version, lock_paths, task_dir, exit_paths),
            "run": public_primary, "exit_latest": exit_public(latest_exit, root), "taskboard_id": first_field(text, ["taskboard"]),
            "decision": {"since": iso(since), "since_src": since_src, "one_line": decision_line, "card_link": card_link,
                         "session_short": ((primary or {}).get("session") or "")[:8] or None,
                         "feishu_pushed": bool(re.search(r"飞书\s*message_id|om_[A-Za-z0-9]", text))},
            "tb": dict.fromkeys(["identifier", "status", "lease_phase", "last_event_at"]),
            "stuck_role": next((a["stuck_role"] for a in task_alerts if a["scope"] == "home"), None),
            "alerts": task_alerts, "pipeline_step": step, "dwell_min": minutes_since(now, dwell), "next_actor": actor,
            "runs": [public_run(r) for r in runs], "events": events_for(primary, attempt, root),
            "artifacts": artifacts_for(task_dir, out_dir, artifact_sources, gates, secrets), "waiting_kind": waiting,
            "machine_slot": primary["machine_slot"] if primary and primary["occupies"] else None,
            "goal": first_field(text, ["一句话目标", "目标"]) or section_first(text, r"(?:一句话)?目标"),
            "constraints": section_items(text, r"约束|冻结项") or ([v] if (v := first_field(text, ["约束", "冻结项"])) else []),
            "current_stage": task_stage or evidence_stage, "closed_at": iso(outcome["closed_at"]) if state == "已完成" else None,
        }
        task = scrub(task, secrets)
        tasks.append(task)
        alerts.extend(task["alerts"])

    machines = []
    for key, name in MACHINES.items():
        taken = sorted(slots[key], key=lambda v: (v["heartbeat_at"], v["task_id"]), reverse=True)
        unique = {}
        for item in taken:
            unique.setdefault(item["task_id"], item)
        members = list(unique.values())
        machines.append({"id": key, "display_name": name, "occupancy": members[0] if members else None, "extras": members[1:]})
    def counts(key: str, choices: list[str]) -> dict[str, int]:
        return {v: sum(t[key] == v for t in tasks) for v in choices}
    data = {
        "schema_version": 4, "generated_at": iso(now), "source_root": "tasks", "stage_order": STAGE_ORDER,
        "status_columns": STATUS_COLUMNS, "counts": counts("status_column", STATUS_COLUMNS),
        "state_counts": counts("state4", ["异常", "等你拍板", "运行中", "已完成", "暂停", "其他进行中"]),
        "group_order": GROUP_ORDER, "group_counts": counts("group", GROUP_ORDER),
        "pipeline_steps": PIPELINE_STEPS, "pipeline_counts": counts("pipeline_step", PIPELINE_STEPS),
        "tasks": tasks, "alerts": alerts, "machines": machines, "unmapped_runs": slots[None],
        "home_alerts": [a for a in alerts if a["scope"] == "home" and a["level"] == "red"],
        "hygiene_alerts": [a for a in alerts if a["scope"] == "hygiene"],
        "recent_closed": sorted(recent, key=lambda row: row["at"], reverse=True)[:3],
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
        if not isinstance(link, str) or not CARD_LINK_RE.fullmatch(link) or link != f"tasks/{task_id}/TASK.md":
            errors.append(f"{task_id}: card_link 格式非法")
            continue
        if require_html:
            if build_dir is None:
                errors.append(f"{task_id}: 缺少 build_dir")
            else:
                html_link = link[:-3] + ".html"
                if not (build_dir / html_link).is_file():
                    errors.append(f"{task_id}: 缺少 {html_link}")
    return errors


STALE_CASES = {
    "AI_APP_LANDSCAPE": ("报告已交，等浩洋决定后续两项", "确认是否跟进工具试用"),
    "AI_BOARD": ("等浩洋拍板", "确认首页的信息优先级"),
    "INC_B_VID01": ("已暂停，须浩洋开口再恢复", None),
    "K1_CLIP_WINRATE": ("等浩洋定下一步", "决定是否进入下一轮采样"),
    "K2_001A01": ("S2 暂停", None),
    "K2_002P01": ("已暂停", None),
    "K2_003P01": ("K2B 已暂停，停止催实拖", None),
    "K2_004P01": ("已暂停，浩洋叫停", None),
    "K2_005A01": ("已暂停", None),
    "K2_SCN01": ("已批，排队等待环境", None),
    "KOA_18149U01": ("已排在前两项之后，尚未派发", None),
    "NETPUB_GATE_COURSE": ("全稿已交，待浩洋审阅", "审阅全稿后确定发布范围"),
    "WWW_OVERSEAS_CREATIVE": ("S0 待验收，本卡不预称完成", None),
}


def make_fixtures(base: Path, now: datetime) -> tuple[Path, Path]:
    audit, synthetic = base / "snapshot" / "tasks", base / "synthetic" / "tasks"
    for root in (audit, synthetic):
        root.mkdir(parents=True, exist_ok=False)

    def put(root: Path, task: str, name: str, content: str | dict, age: float = 0) -> None:
        path = root / task / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(content, ensure_ascii=False, indent=2) if isinstance(content, dict) else content)
        if not LOCK_RE.fullmatch(path.name):
            stamp = (now - timedelta(minutes=age)).timestamp()
            os.utime(path, (stamp, stamp))

    def card(root: Path, task: str, status: str = "进行中", age: float = 10, extra: str = "") -> None:
        put(root, task, "TASK.md", f"# {task}\n- 状态：{status}\n{extra}\n", age)

    def at(minutes: float) -> str:
        return iso(now - timedelta(minutes=minutes))

    def lock(root: Path, task: str, heartbeat: float, file: str = "RUNNING.lock", **fields: Any) -> None:
        data = {"state": "running", "heartbeat": at(heartbeat), **fields}
        put(root, task, file, "\n".join(f"{key}={value}" for key, value in data.items()) + "\n")

    days = 1440
    for i, (task, (status, choice)) in enumerate(STALE_CASES.items()):
        extra = "## 待浩洋拍板\n- " + choice if choice else ""
        if task == "WWW_OVERSEAS_CREATIVE":
            extra = ("- 当前版本：S0\n- 目标：审阅海外创意样稿，确认首轮试读范围。\n"
                     "## 约束\n- 本轮只审阅样稿。\n## 下一步\n由浩洋核对样稿与机器门证据。\n")
        card(audit, task, status, (7 + i % 7) * days, extra)
    web = "WEB_GAME_AI_RESKIN"
    card(audit, web, "核验已入队", days, "- 当前版本：v0.3\n- 目标：核对本趟换皮预览的交付证据。")
    lock(audit, web, 2 + 20 / 60, started_at=at(24), session="verify-new", stage="VERIFY_MAC",
         machine="haoyang-mac", workdir=r"C:\private-fixture\board", machineId="private-machine-canary", api_token="private-token-canary")
    put(audit, web, "verify/STATUS_VERIFY_MAC_START.md", "# VERIFY_MAC 启动收据\n入队，非核验完成。\nsession=verify-new\nstage=VERIFY_MAC\n", 1 + 40 / 60)
    put(audit, web, "modify/EXIT_MODIFY_PC.json", {"session": "modify-old", "stage": "MODIFY_PC", "result": "FAIL"}, 21 * 60 + 18)
    residual = "K2_007A01"
    card(audit, residual, "RG5 已核收通过，等浩洋决定下一步", days + 15 * 60, "## 待浩洋拍板\n- 环境释放后是否进入 RG6")
    lock(audit, residual, 4078, started_at=at(4190), host="WIN-GBFB1H6D049", exec_machine="BJQJPC-0853", session="rg5-run", stage="RG5")
    put(audit, residual, "greybox_rg5/STATUS.md", "# RG5\nRG5 制作与 G5 自检通过，failures=0。\nsession=rg5-run\nstage=RG5\n\nS10 失败面板遮挡中央区域。\n", 2794)
    put(audit, residual, "greybox_rg5/EXIT_RG5.json", {"result": "PASS", "session": "rg5-run", "stage": "RG5", "completed_at": at(4060)}, 2794)
    put(audit, residual, "greybox_rg5/EXIT_RG5.validation.json", {"verdict": "PASS", "session": "rg5-run", "stage": "RG5", "validated_at": at(4059)}, 2794)
    put(audit, "K2_002P01", "runner/EXIT_k2002_v37_build.FAIL_20261102_034930.flag", "EXIT FAIL BLOCKED all capacity 36 rounds", 24 * days + 18)
    put(audit, "K2_002P01", "STATUS_v3_7.md", "# v3.7\n改包、构建、自测与截图已完成。\n", 24 * days)
    lock(audit, "K2_002P01", 20 * days, state="AWAITING_HAOYANG_PLAYTEST")
    put(audit, "NETPUB_GATE_COURSE", "preview/EXIT_full.json", {"result": "PASS"}, 469)
    put(audit, "NETPUB_GATE_COURSE", "preview/STATUS_full.md", "# 全稿\n结果：PASS\n", 470)
    echo = "ECHO_MERGE"
    card(audit, echo, "已交付", 3 * days, f"- 交付时间：{at(3 * days)}")
    put(audit, echo, "deploy/STATUS_DEPLOY.md", "# 结果\n部署完成，自检通过。官方是否 PASS 等独立核收。\n\n旧 FAIL 旗未改。\n", 6 * days)
    put(audit, echo, "deploy/EXIT_DEPLOY.json", {"status": "PASS"}, 6 * days)
    www = "WWW_OVERSEAS_CREATIVE"
    put(audit, www, "S0/独立稿.txt", "海外创意试读稿\n\n开场先展示同一场景中的选择，再交代选择带来的结果。\n审阅重点为场景是否清楚、结果是否能被读懂。\n", 8 * days)
    put(audit, www, "S0/STATUS_S0.md", "# 样稿审阅\n结果：自检通过\nstage=S0\n独立稿：[试读稿](独立稿.txt)\n", 8 * days)
    put(audit, www, "S0/EXIT_S0.json", {"result": "success", "stage": "S0"}, 8 * days - 1)
    put(audit, www, "S0/EXIT_S0.validation.json", {"verdict": "PASS", "stage": "S0", "validated_at": at(8 * days - 2)}, 8 * days - 2)

    def running(task: str, minutes: float = 2, **kw: Any) -> None:
        card(synthetic, task, age=300)
        lock(synthetic, task, minutes, **kw)
    running("CASE_TIMEOUT", 90 + 1 / 60, host="BJQJPC-0853")
    running("CASE_RETRY", host="haoyang-home-pc", capacity_retries=2, capacity_first_at=at(17), stage="BUILD",
            started_at=at(25), deadline=at(-40))
    running("CASE_SIX", capacity_retries=6, host="BJQJPC-0853")
    running("CASE_HOUR", capacity_retries=1, capacity_first_at=at(60))
    running("CASE_NO_FIRST", capacity_retries=2, started_at=at(180), host="家里电脑 Haoyang")
    running("CASE_EXACT_90", 90, host="unmapped-station")
    running("CASE_WAIT", 2000, state="waiting_ask")
    card(synthetic, "CASE_CONFLICT")
    put(synthetic, "CASE_CONFLICT", "STATUS.md", "# 构建\nverdict=PASS\nsession=the-same\n", 17)
    put(synthetic, "CASE_CONFLICT", "EXIT.json", {"session": "the-same", "result": "FAIL"}, 15)
    card(synthetic, "CASE_PHASE")
    put(synthetic, "CASE_PHASE", "a/STATUS_CHECK.md", "# 核验\n当前一步：FAIL\n", 17)
    put(synthetic, "CASE_PHASE", "b/EXIT_CHECK.flag", "EXIT PASS\n", 15)
    card(synthetic, "CASE_REVIEW", "待验收，本卡不预称完成", extra="- 当前版本：v1.0")
    put(synthetic, "CASE_REVIEW", "gate_CHECK.json", {"verdict": "PASS", "stage": "CHECK"}, 10)
    card(synthetic, "CASE_MISSING", "待 EXIT 自测")
    card(synthetic, "CASE_UNKNOWN", "待补")
    card(synthetic, "CASE_MULTI", age=270)
    lock(synthetic, "CASE_MULTI", 14, "RUNNING_a.lock", host="opaque", exec_machine="WIN-GBFB1H6D049")
    lock(synthetic, "CASE_MULTI", 1, "RUNNING_b.lock", host="BJQJPC-0853", stage="VERIFY", started_at=at(12))
    running("CASE_MISMATCH", session="current", stage="BUILD", started_at=at(40))
    put(synthetic, "CASE_MISMATCH", "EXIT.json", {"session": "another", "result": "FAIL"}, 5)
    card(synthetic, "CASE_SUPERSEDED")
    put(synthetic, "CASE_SUPERSEDED", "a/EXIT_BUILD.json", {"session": "old-one", "result": "FAIL"}, 100)
    put(synthetic, "CASE_SUPERSEDED", "b/STATUS_BUILD.md", "verdict=PASS\nsession=new-one\n", 10)
    card(synthetic, "CASE_RECEIPT", "等机上线再核", age=100)
    lock(synthetic, "CASE_RECEIPT", 200, host="haoyang-mac")
    running("CASE_FOREIGN_CLOSE", 400, session="unfinished", stage="BUILD", started_at=at(450))
    put(synthetic, "CASE_FOREIGN_CLOSE", "EXIT.json", {"session": "somebody-else", "result": "PASS"}, 200)
    running("CASE_OLD_TIMESTAMP", session="fresh", started_at=at(40))
    put(synthetic, "CASE_OLD_TIMESTAMP", "EXIT.json", {"session": "old", "result": "FAIL", "completed_at": at(120)}, 1)
    for i, minutes in enumerate((80, 160, 240, 300, 1500)):
        card(synthetic, f"CASE_CLOSED_{i}", "浩洋验收通过，已交付", age=minutes, extra=f"- 交付时间：{at(minutes)}")
    card(synthetic, "CASE_NEGATED", "尚未验收通过，本阶段不预称完成")
    card(synthetic, "CASE_SECRET", "进行中", extra="- 负责人：Web")
    lock(synthetic, "CASE_SECRET", 1, stage="local", machineId="private-fixture-uuid", password="<REDACTED>",
         workdir=r"D:\fixture-private\project", other="private-fixture-unknown")
    put(synthetic, "CASE_SECRET", "STATUS_local.md", "# 进展\nstage=local\n结果：检查中\n地址：https://fixture.invalid/private\n路径：/Users/hidden/fixture\n备注：private-fixture-secret\n", 2)
    put(synthetic, "NO_CARD", "EXIT.json", {"result": "PASS"})
    return audit, synthetic


def run_selftest(out_dir: Path, now: datetime, fixture_dir: Path | None = None) -> dict[str, Any]:
    def run(base: Path) -> dict[str, Any]:
        audit, synthetic = make_fixtures(base, now)
        sample = generate(audit, base / "snapshot" / "build", now)
        positive = generate(synthetic, base / "synthetic" / "build", now)
        snap = {t["id"]: t for t in sample["tasks"]}
        cases = {t["id"]: t for t in positive["tasks"]}
        checks = []
        def check(name: str, ok: bool, evidence: Any) -> None:
            checks.append({"id": name, "passed": bool(ok), "evidence": evidence})
        def kinds(row: dict[str, Any], scope: str | None = None) -> list[str]:
            return [a["type"] for a in row["alerts"] if scope is None or a["scope"] == scope]
        web = snap["WEB_GAME_AI_RESKIN"]
        home, office, mac = sample["home_alerts"], sample["machines"][0], sample["machines"][2]
        check("snapshot_1700", not home and sample["generated_at"] == iso(now), {"generated_at": sample["generated_at"], "home_alerts": home})
        check("web_game_ai_reskin", web["state4"] == "运行中" and mac["occupancy"]["task_id"] == web["id"]
              and sample["state_counts"]["运行中"] >= 1 and not {"status_exit_conflict", "session_mismatch"}.intersection(kinds(web)),
              [web["state4"], mac["occupancy"]["task_id"], web["run"]["age_min"]])
        check("receipt_timeline", all(e["kind"] != "exit" and not e["verdict"] for e in web["events"])
              and any(e["detail"] == "启动收据" for e in web["events"]), web["events"])
        k2 = snap["K2_007A01"]
        check("k2_007a01", office["occupancy"] is None and not kinds(k2, "home") and k2["state4"] != "异常"
              and "heartbeat_timeout" in kinds(k2, "hygiene"), [k2["state4"], kinds(k2, "hygiene"), office["occupancy"]])
        for task_id in STALE_CASES:
            t = snap[task_id]
            check("stale_" + task_id, t["state4"] != "异常" and not kinds(t, "home"), [t["state4"], t["stale_days"], kinds(t, "archive")])
        old = snap["K2_002P01"]
        check("superseded_flag", old["exit_latest"]["file"] is None and len(old["exit_flags"]) == 1 and old["state4"] == "暂停",
              {"historical": old["exit_flags"], "effective": old["exit_latest"]["file"]})
        check("status_nouns", not kinds(snap["ECHO_MERGE"], "home") and not kinds(k2, "home"), ["旧 FAIL 旗未改", "失败面板"])
        check("relevant_activity", snap["NETPUB_GATE_COURSE"]["stale_days"] == 0, snap["NETPUB_GATE_COURSE"]["stale_days"])
        for name, kind in (("CASE_TIMEOUT", "heartbeat_timeout"), ("CASE_SIX", "capacity_retry"), ("CASE_HOUR", "capacity_retry"),
                           ("CASE_CONFLICT", "status_exit_conflict"), ("CASE_PHASE", "status_exit_conflict"),
                           ("CASE_MISSING", "missing_exit"), ("CASE_FOREIGN_CLOSE", "heartbeat_timeout")):
            check(name.lower(), kind in kinds(cases[name], "home"), kinds(cases[name], "home"))
        check("exit_fail", "exit_fail" in kinds(cases["CASE_CONFLICT"], "home"), kinds(cases["CASE_CONFLICT"], "home"))
        for name in ("CASE_RETRY", "CASE_NO_FIRST"):
            t = cases[name]
            check(name.lower(), t["state4"] == "运行中" and any(a["level"] == "yellow" and a["type"] == "capacity_retrying" for a in t["alerts"])
                  and not kinds(t, "home"), [t["state4"], kinds(t)])
        check("ninety_inclusive", cases["CASE_EXACT_90"]["state4"] == "运行中", cases["CASE_EXACT_90"]["run"]["age_min"])
        wait = cases["CASE_WAIT"]
        check("waiting_ask", wait["waiting_kind"] == "decision" and wait["state4"] == "等你拍板" and not kinds(wait, "home"),
              [wait["state4"], wait["waiting_kind"]])
        t = cases["CASE_REVIEW"]
        check("machine_review", t["state4"] != "已完成" and t["waiting_kind"] == "review" and not kinds(t, "home")
              and any(a["url"] for a in t["artifacts"] if a["kind"] == "gate"), [t["state4"], t["waiting_kind"]])
        check("no_negative_completion", cases["CASE_NEGATED"]["state4"] != "已完成", cases["CASE_NEGATED"]["state4"])
        check("unknown_pipeline", cases["CASE_UNKNOWN"]["pipeline_step"] == "未知" and cases["CASE_UNKNOWN"]["next_actor"] == "未知", "未知")
        multi = cases["CASE_MULTI"]
        check("multiple_locks", len(multi["runs"]) == 2 and multi["run"]["lock_file"] == "RUNNING_b.lock"
              and all(r["machine_slot"] == "company-pc" for r in multi["runs"]), [r["lock_file"] for r in multi["runs"]])
        company = positive["machines"][0]
        check("slot_extras", company["occupancy"]["task_id"] == "CASE_MULTI" and [r["task_id"] for r in company["extras"]] == ["CASE_SIX"],
              [company["occupancy"]["task_id"], [r["task_id"] for r in company["extras"]]])
        check("unknown_host", len(positive["machines"]) == 3 and any(r["task_id"] == "CASE_EXACT_90" for r in positive["unmapped_runs"]), "3 个槽位")
        check("newer_foreign_exit", kinds(cases["CASE_MISMATCH"], "hygiene") == ["session_mismatch"] and cases["CASE_MISMATCH"]["state4"] == "运行中",
              kinds(cases["CASE_MISMATCH"]))
        check("older_exit_copy", not kinds(cases["CASE_OLD_TIMESTAMP"]) and cases["CASE_OLD_TIMESTAMP"]["state4"] == "运行中", kinds(cases["CASE_OLD_TIMESTAMP"]))
        check("separate_sessions", not kinds(cases["CASE_SUPERSEDED"], "home"), kinds(cases["CASE_SUPERSEDED"]))
        check("pending_recovery", not kinds(cases["CASE_RECEIPT"], "home") and not cases["CASE_RECEIPT"]["run"]["occupies"], kinds(cases["CASE_RECEIPT"]))
        check("recent_closed", [r["task_id"] for r in positive["recent_closed"]] == [f"CASE_CLOSED_{i}" for i in range(3)], positive["recent_closed"])
        check("only_task_cards", "NO_CARD" not in cases, "无 TASK.md 的夹具未入列")
        check("schema4_contract", sample["schema_version"] == 4 and "taskboard" not in sample and not validate_card_links(sample), "v4 · 每卡 TASK.md")
        bad = {"tasks": [{"id": "CASE_LINK", "decision": {"card_link": "bad/link"}}]}
        check("invalid_card_link", bool(validate_card_links(bad)), validate_card_links(bad))
        valid = {"tasks": [{"id": "CASE_LINK", "decision": {"card_link": "tasks/CASE_LINK/TASK.md"}}]}
        missing = validate_card_links(valid, base / "absent-build", require_html=True)
        check("missing_task_html", bool(missing), missing)
        serialized = json.dumps([sample, positive], ensure_ascii=False)
        hidden = ["private-fixture", "fixture-private", "private-machine-canary", "private-token-canary",
                  "fixture.invalid", "/Users/hidden", "workdir", "machineId", str(base.resolve())]
        check("public_fields", not any(v.lower() in serialized.lower() for v in hidden), "检查两组 JSON 全树及 runs[].fields")
        report = {"schema_version": 4, "generated_at": iso(now), "total": len(checks), "pass": all(c["passed"] for c in checks), "cases": checks}
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "selftest_counterexamples.log").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return report

    if fixture_dir is not None:
        return run(fixture_dir)
    with tempfile.TemporaryDirectory(prefix="board-fixtures-") as folder:
        return run(Path(folder))


def main() -> None:
    parser = argparse.ArgumentParser(description="生成只读指挥台 v4 数据")
    parser.add_argument("--root", default=DEFAULT_ROOT)
    parser.add_argument("--out-dir", default="out")
    parser.add_argument("--now", help="ISO8601，含时区")
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--fixture-dir", type=Path, help="保留两组自测夹具，指定全新目录")
    args = parser.parse_args()
    now = parse_iso(args.now) if args.now else datetime.now(TZ)
    if now is None:
        parser.error("--now 不是有效的 ISO8601 时间")
    if args.selftest:
        report = run_selftest(Path(args.out_dir), now, args.fixture_dir)
        print(json.dumps({"total": report["total"], "failed": [c["id"] for c in report["cases"] if not c["passed"]]}, ensure_ascii=False))
        raise SystemExit(0 if report["pass"] else 1)
    data = generate(Path(args.root), Path(args.out_dir), now)
    print(json.dumps({"schema_version": 4, "total": len(data["tasks"]), "state_counts": data["state_counts"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()

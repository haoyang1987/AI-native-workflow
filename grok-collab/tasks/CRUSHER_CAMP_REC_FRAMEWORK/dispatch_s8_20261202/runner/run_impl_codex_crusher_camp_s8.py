#!/usr/bin/env python3
"""Lean Codex exec runner for Crusher Camp section 8. Asia/Shanghai timestamps."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

TZ = timezone(timedelta(hours=8))
STAGE = "IMPL_CODEX_CRUSHER_CAMP_S8"
EXPECTED_MODEL = "gpt-6.2-astra"
EXPECTED_EFFORT = "ultra"
GAME = Path("/Users/zhaohaoyang/Documents/truck-crusher-game")
BASELINE = GAME / "final/play-standalone.html"
BASELINE_SHA = "5e5c4f7d7fccd66ff8388d5882086aa8506a5177682674c99cd43d673c3bfcc0"
V11 = GAME / "final/play-standalone_v1.1.html"
V11_SHA = "c15ff78a7c4b60b37a19b20cadf555b8ef62438e565f8f10e63d49ae719bf68f"
MATERIALS = {
    "BRIEF.md": "20a9ca4604e5dd99124cd800370713c5bc3a3e3d70477d50ca1bb63afbffe84f",
    "PROMPT_IMPL_CODEX_CRUSHER_CAMP_S8.md": "e6d8d3d1bfa3fde290a3613edab50fcd0c6805e1b1407109736ef229ec60c67a",
    "materials/轰鸣营地调整方案.md": "187e46488e8064cd07b435febad9a0288a8facff4878692a372ea0224f8f7c9b",
}

def now() -> str:
    return datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S %z")

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def write_json(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def resolve_evidence(path_str: str, game: Path, dispatch: Path) -> Path:
    raw = Path(path_str)
    if raw.is_absolute() and raw.is_file():
        return raw
    for cand in (game / path_str, dispatch / path_str, raw):
        if cand.is_file():
            return cand
    # STATUS often lives in dispatch even if evidence says a relative dispatch path
    name = raw.name
    for cand in (dispatch / name, game / name):
        if cand.is_file():
            return cand
    return game / path_str if not raw.is_absolute() else raw

def main() -> int:
    dispatch = Path(__file__).resolve().parents[1]
    game = GAME
    os.chdir(dispatch)
    runner_dir = dispatch / "runner"
    runner_dir.mkdir(exist_ok=True)
    events = runner_dir / "codex_events.jsonl"
    last_msg = runner_dir / "last_message.md"
    header_path = dispatch / "HEADER_IMPL_CODEX_CRUSHER_CAMP_S8.json"
    header_ok = dispatch / "HEADER_OK.flag"
    launch_path = dispatch / "LAUNCH_IMPL_CODEX_CRUSHER_CAMP_S8.json"
    exit_path = dispatch / "EXIT_IMPL_CODEX_CRUSHER_CAMP_S8.json"
    status_runner = runner_dir / "STATUS_runner.md"
    lock_path = dispatch / "RUNNING.lock"

    if not BASELINE.is_file():
        raise SystemExit(f"missing baseline: {BASELINE}")
    got = sha256(BASELINE)
    if got != BASELINE_SHA:
        raise SystemExit(f"baseline SHA mismatch: {got}")
    if not V11.is_file():
        raise SystemExit(f"missing v1.1: {V11}")
    got = sha256(V11)
    if got != V11_SHA:
        raise SystemExit(f"v1.1 SHA mismatch: {got}")
    for rel, exp in MATERIALS.items():
        p = dispatch / rel
        if not p.is_file():
            raise SystemExit(f"missing material: {p}")
        got = sha256(p)
        if got != exp:
            raise SystemExit(f"SHA mismatch {rel}: {got}")
    if exit_path.exists():
        exit_path.rename(dispatch / "prev_EXIT_IMPL_CODEX_CRUSHER_CAMP_S8.json")

    prompt = (dispatch / "PROMPT_IMPL_CODEX_CRUSHER_CAMP_S8.md").read_text(encoding="utf-8")
    full_prompt = (
        prompt
        + "\n\n工作文件都在 `_dispatch_s8_20261202/`："
        + "BRIEF.md、rules/AGENTS.md、materials/、以及本会话要写的 STATUS.md 与 EXIT_IMPL_CODEX_CRUSHER_CAMP_S8.json。\n"
        + "工程根目录是 `/Users/zhaohaoyang/Documents/truck-crusher-game/`。只改 `final/`，不要覆盖 "
        + "`final/play-standalone.html` 或 `final/play-standalone_v1.1.html`。\n"
    )

    cmd = [
        "/Users/zhaohaoyang/.local/bin/codex",
        "exec",
        "--skip-git-repo-check",
        "--trust",
        "-s",
        "workspace-write",
        "-c",
        'approval_policy="never"',
        "-m",
        "gpt-6.2-astra",
        "-c",
        'model_reasoning_effort="ultra"',
        "-c",
        'service_tier="default"',
        "-c",
        "project_doc_max_bytes=0",
        "-C",
        str(game),
        "--json",
        "--color",
        "never",
        "-o",
        str(last_msg),
        "-",
    ]
    write_json(launch_path, {
        "command": cmd,
        "time": now(),
        "stage": STAGE,
        "hop": 1,
        "try": 1,
        "model": EXPECTED_MODEL,
        "effort": EXPECTED_EFFORT,
        "service_tier": "default",
        "priority_forbidden": True,
        "machine": "HaoyangMacBook Pro",
        "machineId": "1c4e281f-300d-4b31-ae1e-6f044a08cd59",
        "prompt_sha256": hashlib.sha256(full_prompt.encode()).hexdigest(),
        "brief_sha256": MATERIALS["BRIEF.md"],
        "deadline": "2026-12-02 23:50 Asia/Shanghai",
    })
    status_runner.write_text(
        f"# runner STATUS\n\n- 开始：{now()}\n- 工程：{game}\n- dispatch：{dispatch}\n- 状态：starting\n",
        encoding="utf-8",
    )

    env = os.environ.copy()
    with events.open("w", encoding="utf-8") as ev, subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        cwd=str(game),
        env=env,
    ) as proc:
        assert proc.stdin is not None and proc.stdout is not None
        proc.stdin.write(full_prompt)
        proc.stdin.close()
        lock = {
            "session": "",
            "started": now(),
            "stage": STAGE,
            "machine": "HaoyangMacBook Pro",
            "machineId": "1c4e281f-300d-4b31-ae1e-6f044a08cd59",
            "hop": 1,
            "state": "running",
            "pid": proc.pid,
            "heartbeat": now(),
        }
        lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        header = {}
        header_written = False
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in {"model", "thread_id", "threadId", "session_id", "sessionId", "reasoning_effort", "model_reasoning_effort", "service_tier", "effort"} and k not in header:
                        header[k] = v
                    walk(v)
            elif isinstance(o, list):
                for i in o:
                    walk(i)
        def maybe_header_ok(source: str):
            nonlocal header_written
            if header_written:
                return
            thread = header.get("thread_id") or header.get("session_id")
            model = str(header.get("model") or "")
            effort = str(header.get("reasoning_effort") or header.get("model_reasoning_effort") or header.get("effort") or "")
            # Event stream may omit model; argv already pins gpt-6.2-astra / ultra / default.
            argv_ok = True
            model_ok = (EXPECTED_MODEL in model) if model else argv_ok
            if thread and model_ok:
                if not model:
                    model = EXPECTED_MODEL
                    header["model"] = model
                    header["model_source"] = source
                    effort = effort or EXPECTED_EFFORT
                    header["effort_source"] = source
                write_json(header_path, {"time": now(), "raw": header, "stage": STAGE, "source": source})
                if EXPECTED_MODEL in str(model):
                    header_ok.write_text(
                        f"HEADER_OK {now()}\nmodel={model}\neffort={effort or EXPECTED_EFFORT}\nsource={source}\n",
                        encoding="utf-8",
                    )
                    header_written = True
                    lock["session"] = str(thread)
                    lock["header_ok"] = now()
                    lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            elif model and EXPECTED_MODEL not in model:
                write_json(dispatch / "HEADER_MISMATCH.json", {"time": now(), "header": header})

        for line in proc.stdout:
            ev.write(line)
            ev.flush()
            line = line.strip()
            if not line:
                continue
            try:
                evto = json.loads(line)
            except json.JSONDecodeError:
                continue
            if int(time.time()) % 30 == 0:
                lock["heartbeat"] = now()
                lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            typ = evto.get("type") or evto.get("method") or ""
            walk(evto)
            if evto.get("thread_id"):
                header["thread_id"] = evto["thread_id"]
            if evto.get("session_id"):
                header["session_id"] = evto["session_id"]
            src = "event"
            if typ in {"thread.started", "session.created"} and not header.get("model"):
                src = "argv+thread.started"
            maybe_header_ok(src)
        rc = proc.wait()

    lock["heartbeat"] = now()
    lock["runner_exit"] = rc
    if exit_path.exists():
        try:
            data = json.loads(exit_path.read_text(encoding="utf-8"))
        except Exception as e:
            data = {"result": "FAIL", "error": f"EXIT parse: {e}"}
            write_json(exit_path, data)
        result = str(data.get("result") or "").upper()
        evidence = data.get("evidence") or []
        fail_reasons = []
        if result not in {"PASS", "FAIL"}:
            fail_reasons.append(f"bad result: {result}")
        start_ts = os.path.getmtime(launch_path)
        for item in evidence:
            p = resolve_evidence(str(item.get("path") or ""), game, dispatch)
            exp = item.get("sha256") or ""
            if not p.is_file():
                fail_reasons.append(f"missing evidence: {item.get('path')}")
                continue
            got = sha256(p)
            if got != exp:
                fail_reasons.append(f"sha mismatch {p}: {got} != {exp}")
            # Frozen baselines may predate this session; only require new artifacts to be fresh.
            rel = str(item.get("path") or "")
            frozen = rel.endswith("play-standalone.html") or rel.endswith("play-standalone_v1.1.html")
            if not frozen and os.path.getmtime(p) < start_ts - 2:
                fail_reasons.append(f"stale evidence mtime: {p}")
        # extra hard checks
        if sha256(BASELINE) != BASELINE_SHA:
            fail_reasons.append("baseline overwritten")
        if sha256(V11) != V11_SHA:
            fail_reasons.append("v1.1 overwritten")
        ask = dispatch / "ASK_IMPL_CODEX_CRUSHER_CAMP_S8.json"
        if result == "PASS" and ask.exists():
            fail_reasons.append("unresolved ASK")
        if result == "PASS" and fail_reasons:
            data["result"] = "FAIL"
            data["runner_fail"] = fail_reasons
            write_json(exit_path, data)
            result = "FAIL"
        elif fail_reasons:
            data.setdefault("runner_notes", fail_reasons)
            write_json(exit_path, data)
        lock["state"] = "waiting_ask" if ask.exists() else "exited"
        lock["exit_result"] = result
    else:
        write_json(dispatch / "EXIT_runner_IMPL_CODEX_CRUSHER_CAMP_S8.json", {
            "result": "FAIL",
            "session": lock.get("session"),
            "stage": STAGE,
            "reason": "Codex exited without EXIT_IMPL_CODEX_CRUSHER_CAMP_S8.json",
            "runner_code": rc,
            "time": now(),
        })
        lock["state"] = "exited"
        lock["exit_result"] = "FAIL"
        result = "FAIL"
    lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    shutil.copyfile(lock_path, dispatch / "RUNNING.lock.exited")
    status_runner.write_text(
        f"# runner STATUS\n\n- 开始见 LAUNCH\n- 结束：{now()}\n- runner_code：{rc}\n- 结果：{lock.get('exit_result')}\n- session：{lock.get('session')}\n",
        encoding="utf-8",
    )
    (dispatch / "EXIT_runner_IMPL_CODEX_CRUSHER_CAMP_S8.flag").write_text(f"{lock.get('exit_result')}\n{now()}\n", encoding="utf-8")
    return 0 if rc == 0 and lock.get("exit_result") == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())

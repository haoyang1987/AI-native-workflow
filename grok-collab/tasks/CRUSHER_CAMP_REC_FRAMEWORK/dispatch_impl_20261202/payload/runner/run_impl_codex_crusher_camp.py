#!/usr/bin/env python3
"""Lean Codex exec runner for Crusher Camp impl. Asia/Shanghai timestamps."""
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
STAGE = "IMPL_CODEX_CRUSHER_CAMP"
EXPECTED_MODEL = "gpt-6.2-astra"
EXPECTED_EFFORT = "ultra"
BASELINE = Path("/Users/zhaohaoyang/Documents/truck-crusher-game/final/play-standalone.html")
BASELINE_SHA = "5e5c4f7d7fccd66ff8388d5882086aa8506a5177682674c99cd43d673c3bfcc0"
MATERIALS = {
    "BRIEF.md": "48023cb3e451445b04e0c80cbc0c0c85ab449e8a4c382b63d4521c70be825693",
    "PROMPT_IMPL_CODEX_CRUSHER_CAMP.md": "979eaa906e7c1337297949b65af180684a5decfdb50ec36e13af42dcb7d9970f",
    "materials/轰鸣营地调整方案.md": "187e46488e8064cd07b435febad9a0288a8facff4878692a372ea0224f8f7c9b",
    "materials/FRAMEWORK_GAP.md": "7bfd53bd0e9dc40eb81c6f25c480a618aaa4a24786211bf5902df8ea4376c186",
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

def main() -> int:
    dispatch = Path(__file__).resolve().parents[1]
    game = Path("/Users/zhaohaoyang/Documents/truck-crusher-game")
    os.chdir(dispatch)
    runner_dir = dispatch / "runner"
    runner_dir.mkdir(exist_ok=True)
    events = runner_dir / "codex_events.jsonl"
    last_msg = runner_dir / "last_message.md"
    header_path = dispatch / "HEADER_IMPL_CODEX_CRUSHER_CAMP.json"
    header_ok = dispatch / "HEADER_OK.flag"
    launch_path = dispatch / "LAUNCH_IMPL_CODEX_CRUSHER_CAMP.json"
    exit_path = dispatch / "EXIT_IMPL_CODEX_CRUSHER_CAMP.json"
    status_runner = runner_dir / "STATUS_runner.md"
    lock_path = dispatch / "RUNNING.lock"

    # preflight
    if not BASELINE.is_file():
        raise SystemExit(f"missing baseline: {BASELINE}")
    got = sha256(BASELINE)
    if got != BASELINE_SHA:
        raise SystemExit(f"baseline SHA mismatch: {got}")
    for rel, exp in MATERIALS.items():
        p = dispatch / rel
        if not p.is_file():
            raise SystemExit(f"missing material: {p}")
        got = sha256(p)
        if got != exp:
            raise SystemExit(f"SHA mismatch {rel}: {got}")
    if exit_path.exists():
        prev = dispatch / f"prev_EXIT_IMPL_CODEX_CRUSHER_CAMP.json"
        exit_path.rename(prev)

    prompt = (dispatch / "PROMPT_IMPL_CODEX_CRUSHER_CAMP.md").read_text(encoding="utf-8")
    # Keep the prompt pointed at local BRIEF; Codex cwd is the game root so mention dispatch paths.
    full_prompt = (
        prompt
        + "\n\n工作文件都在 `_dispatch_impl_20261202/`："
        + "BRIEF.md、rules/AGENTS.md、materials/、以及本会话要写的 STATUS.md 与 EXIT_IMPL_CODEX_CRUSHER_CAMP.json。\n"
        + "工程根目录是 `/Users/zhaohaoyang/Documents/truck-crusher-game/`。只改 `final/`，不要覆盖 `final/play-standalone.html`。\n"
    )

    cmd = [
        "/Users/zhaohaoyang/.local/bin/codex",
        "exec",
        "--ignore-user-config",
        "--skip-git-repo-check",
        "--trust",
        "-s",
        "workspace-write",
        "-a",
        "never",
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
        "deadline": "2026-12-02 21:40 Asia/Shanghai",
    })
    status_runner.write_text(
        f"# runner STATUS\n\n- 开始：{now()}\n- 工程：{game}\n- dispatch：{dispatch}\n- 状态：starting\n",
        encoding="utf-8",
    )

    env = os.environ.copy()
    # do not run /usage; do not change login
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
            # refresh heartbeat occasionally
            if int(time.time()) % 30 == 0:
                lock["heartbeat"] = now()
                lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            # collect likely header fields
            def walk(o):
                if isinstance(o, dict):
                    for k, v in o.items():
                        if k in {"model", "thread_id", "threadId", "session_id", "sessionId", "reasoning_effort", "model_reasoning_effort", "service_tier", "effort"} and k not in header:
                            header[k] = v
                        walk(v)
                elif isinstance(o, list):
                    for i in o:
                        walk(i)
            typ = evto.get("type") or evto.get("method") or ""
            walk(evto)
            if evto.get("thread_id"):
                header["thread_id"] = evto["thread_id"]
            if evto.get("session_id"):
                header["session_id"] = evto["session_id"]
            if not header_written and (header.get("model") or header.get("thread_id") or typ in {"thread.started", "session.created", "event"}):
                # write preliminary header as soon as we have model or thread
                if header.get("model") or header.get("thread_id") or header.get("session_id"):
                    write_json(header_path, {
                        "time": now(),
                        "raw": header,
                        "stage": STAGE,
                    })
                    model = str(header.get("model") or "")
                    effort = str(header.get("reasoning_effort") or header.get("model_reasoning_effort") or header.get("effort") or "")
                    ok = (EXPECTED_MODEL in model) and (not effort or EXPECTED_EFFORT in effort.lower())
                    # If effort not yet visible but model matches, still record; HEADER_OK only when model matches.
                    if EXPECTED_MODEL in model:
                        header_ok.write_text(f"HEADER_OK {now()}\nmodel={model}\neffort={effort or 'pending'}\n", encoding="utf-8")
                        header_written = True
                        lock["session"] = str(header.get("thread_id") or header.get("session_id") or "")
                        lock["header_ok"] = now()
                        lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    elif model and EXPECTED_MODEL not in model:
                        # wrong model: do not HEADER_OK
                        write_json(dispatch / "HEADER_MISMATCH.json", {"time": now(), "header": header})
        rc = proc.wait()

    # closeout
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
            p = Path(item.get("path") or "")
            exp = item.get("sha256") or ""
            if not p.is_file():
                fail_reasons.append(f"missing evidence: {p}")
                continue
            got = sha256(p)
            if got != exp:
                fail_reasons.append(f"sha mismatch {p}: {got} != {exp}")
            if os.path.getmtime(p) < start_ts - 2:
                fail_reasons.append(f"stale evidence mtime: {p}")
        if result == "PASS" and fail_reasons:
            data["result"] = "FAIL"
            data["runner_fail"] = fail_reasons
            write_json(exit_path, data)
            result = "FAIL"
        elif fail_reasons and result != "PASS":
            data.setdefault("runner_notes", fail_reasons)
            write_json(exit_path, data)
        lock["state"] = "waiting_ask" if (dispatch / "ASK_IMPL_CODEX_CRUSHER_CAMP.json").exists() else "exited"
        lock["exit_result"] = result
    else:
        # no EXIT: write FAIL flag for parent, keep original absence visible via runner EXIT
        write_json(dispatch / "EXIT_runner_IMPL_CODEX_CRUSHER_CAMP.json", {
            "result": "FAIL",
            "session": lock.get("session"),
            "stage": STAGE,
            "reason": "Codex exited without EXIT_IMPL_CODEX_CRUSHER_CAMP.json",
            "runner_code": rc,
            "time": now(),
        })
        lock["state"] = "exited"
        lock["exit_result"] = "FAIL"
        result = "FAIL"
    lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # snapshot exited lock
    shutil.copyfile(lock_path, dispatch / "RUNNING.lock.exited")
    status_runner.write_text(
        f"# runner STATUS\n\n- 开始见 LAUNCH\n- 结束：{now()}\n- runner_code：{rc}\n- 结果：{lock.get('exit_result')}\n- session：{lock.get('session')}\n",
        encoding="utf-8",
    )
    (dispatch / "EXIT_runner_IMPL_CODEX_CRUSHER_CAMP.flag").write_text(f"{lock.get('exit_result')}\n{now()}\n", encoding="utf-8")
    return 0 if rc == 0 and lock.get("exit_result") == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())

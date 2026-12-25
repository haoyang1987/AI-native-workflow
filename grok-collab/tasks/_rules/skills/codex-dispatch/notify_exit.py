#!/usr/bin/env python3
"""Notify Jarvis after a Codex runner validates EXIT or ASK.

Reads the webhook URL and sender secret from a local config directory,
never from this repo. Does not print secrets. Payload is only task id,
EXIT/ASK path, result, and dispatcher name.

Default config dir:
  macOS/Linux: ~/.config/codex-dispatch/
  Windows: %USERPROFILE%\\.config\\codex-dispatch\\
Files: webhook_url (one line), webhook_sender.secret (one line).
Override with CODEX_EXIT_WEBHOOK_DIR, or CODEX_EXIT_WEBHOOK_URL and
CODEX_EXIT_WEBHOOK_SECRET_FILE.

Dedup: before POST, claims task-dir marker _notify_dispatch.sent with
key task|abspath|mtime_ns|result. Same key from runner or session notify
is sent at most once. Pass --force to bypass.
"""
from __future__ import annotations

import argparse
import hmac
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SENT_NAME = "_notify_dispatch.sent"


def _config_dir() -> Path:
    override = os.environ.get("CODEX_EXIT_WEBHOOK_DIR")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".config" / "codex-dispatch"


def _load_url_and_secret() -> tuple[str, str]:
    url = os.environ.get("CODEX_EXIT_WEBHOOK_URL", "").strip()
    secret_file = os.environ.get("CODEX_EXIT_WEBHOOK_SECRET_FILE", "").strip()
    cfg = _config_dir()
    if not url:
        url = (cfg / "webhook_url").read_text(encoding="utf-8").strip()
    if not secret_file:
        secret_file = str(cfg / "webhook_sender.secret")
    secret = <REDACTED>"utf-8").strip()
    if not url or not secret:
        raise SystemExit("exit_notify: missing webhook url or sender secret")
    return url, secret


def _task_root_for(path: Path) -> Path:
    p = path.resolve()
    if p.parent.name.lower() == "review":
        return p.parent.parent
    return p.parent


def _event_key(task: str, path: Path, result: str) -> str:
    try:
        mtime_ns = path.stat().st_mtime_ns
    except Exception:
        mtime_ns = 0
    return f"{task}|{path.resolve()}|{mtime_ns}|{result}"


def _already_or_claim(task: str, path: Path, result: str, force: bool) -> bool:
    """Return True if we should send. Claims the event key when sending."""
    if force:
        return True
    root = _task_root_for(path)
    key = _event_key(task, path, result)
    marker = root / SENT_NAME
    try:
        if marker.is_file():
            lines = marker.read_text(encoding="utf-8", errors="replace").splitlines()
            if key in lines:
                print(f"exit_notify: skip duplicate {path.name}")
                return False
        # also honor runner _notify.txt success for same EXIT mtime
        notify_txt = root / "_notify.txt"
        if notify_txt.is_file() and path.is_file():
            text = notify_txt.read_text(encoding="utf-8", errors="replace")
            ok = ("http 200" in text) or ("http 201" in text) or ("NOTIFY_OK" in text)
            if ok and notify_txt.stat().st_mtime + 1 >= path.stat().st_mtime:
                print(f"exit_notify: skip already in _notify.txt")
                return False
        marker.parent.mkdir(parents=True, exist_ok=True)
        with marker.open("a", encoding="utf-8") as fh:
            fh.write(key + "\n")
        return True
    except Exception as exc:
        print(f"exit_notify: dedup warn {exc}", file=sys.stderr)
        return True


def notify(task: str, result: str, path: str, dispatcher: str) -> int:
    url, secret = <REDACTED>
    body = json.dumps(
        {
            "task": task,
            "result": result,
            "exit_path": path,
            "dispatcher": dispatcher,
        },
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8")
    ts = str(int(time.time()))
    digest = hmac.new(
        secret.encode("utf-8"),
        f"{ts}.".encode("utf-8") + body,
        hashlib.sha256,
    ).hexdigest()
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Stripe-Signature": f"t={ts},v1={digest}",
            "User-Agent": "codex-exit-notify/1",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status
    except urllib.error.HTTPError as exc:
        return exc.code


def main() -> int:
    parser = argparse.ArgumentParser(description="Notify Jarvis that a Codex dispatch has EXIT or ASK")
    parser.add_argument("--task", required=True, help="task id or dispatch name")
    parser.add_argument("--result", required=True, help="PASS, FAIL, PARTIAL, or ASK")
    parser.add_argument("--path", required=True, help="EXIT or ASK file path")
    parser.add_argument("--dispatcher", default="Jarvis", help="dispatching role name")
    parser.add_argument("--force", action="store_true", help="bypass dedup marker")
    args = parser.parse_args()
    try:
        path = Path(args.path)
        if not _already_or_claim(args.task, path, args.result, args.force):
            return 0
        status = notify(args.task, args.result, args.path, args.dispatcher)
    except FileNotFoundError:
        print("exit_notify: local webhook config not found", file=sys.stderr)
        return 2
    except SystemExit as exc:
        if exc.code:
            print(str(exc.code) if not str(exc.code).isdigit() else exc, file=sys.stderr)
        return 2
    print(f"exit_notify: http {status}")
    return 0 if status in (200, 201, 202, 204) else 1


if __name__ == "__main__":
    raise SystemExit(main())

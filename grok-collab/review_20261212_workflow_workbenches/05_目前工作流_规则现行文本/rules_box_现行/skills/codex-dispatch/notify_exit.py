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
    secret = Path(secret_file).read_text(encoding="utf-8").strip()
    if not url or not secret:
        raise SystemExit("exit_notify: missing webhook url or sender secret")
    return url, secret


def notify(task: str, result: str, path: str, dispatcher: str) -> int:
    url, secret = _load_url_and_secret()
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
    args = parser.parse_args()
    try:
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

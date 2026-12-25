"""Coalesce closely spaced live preflights for identical local tools (400 ms TTL)."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import time
import uuid
from control import HERE, write

BIN = Path.home()/".local/bin"
PROBE = HERE.parent / "preflight" / "preflight-check"


def uptime():
    # Apple's Python 3.9 time.monotonic() has a per-interpreter epoch.
    return time.clock_gettime(time.CLOCK_MONOTONIC) if hasattr(time, 'clock_gettime') else time.monotonic()


def profile(contract):
    if contract["kind"] == "aggregate" and any(
            path.lower().endswith(".mp4") for path in contract["inputs"]["files"]):
        return "probe"
    return contract["kind"]


def options(contract):
    args = ["--offline", "--profile", profile(contract)]
    actions = contract.get("actions", [])
    if "ignis" in actions:
        args.append("--ignis")
    if "creative" in actions or "aesthetic" in actions:
        args.append("--agy")
    return args


def browsers():
    if os.getenv("CHROME_BIN"):
        return [Path(os.environ["CHROME_BIN"])]
    cache = Path.home()/".cache/puppeteer/chrome-headless-shell"
    return sorted(cache.glob("*/chrome-headless-shell-mac-*/chrome-headless-shell")) + [
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")]


def fingerprint(contract):
    kind = profile(contract)
    args = options(contract)
    items = [args, sys.version, sqlite3.sqlite_version]
    targets = [sys.executable, PROBE]
    if kind in ("playable","matrix"):
        targets.extend([shutil.which("node"), *browsers(), HERE.parents[1]/"package-lock.json",
                        HERE.parents[1]/"node_modules/esbuild/package.json"])
    if kind in ("matrix","probe"):
        targets.extend([BIN/"ffprobe", BIN/"media-tools.sha256", shutil.which("ffprobe")])
    if kind == "matrix":
        targets.extend([BIN/"ffmpeg", shutil.which("ffmpeg"), shutil.which("swiftc"), "/usr/sbin/netstat"])
    for name in ("ignis", "agy"):
        if "--"+name in args:
            targets.extend([BIN/name, shutil.which(name)])
    for target in targets:
        if target:
            try:
                p = Path(target).resolve(strict=True)
                stat = p.stat()
                items.append((str(p),stat.st_dev,stat.st_ino,stat.st_size,stat.st_mode,
                              stat.st_mtime_ns,stat.st_ctime_ns))
                continue
            except OSError:
                pass
        items.append(None)
    return hashlib.sha256(json.dumps(items).encode()).hexdigest()


def inspect_tools(contract, key, limit=.98):
    try:
        result = subprocess.run([sys.executable, str(PROBE), *options(contract)], capture_output=True,
                                timeout=max(.01,limit))
        report = json.loads(result.stdout)
        if profile(contract) in ("matrix", "playable") and HERE.parent.name == "packages":
            root = HERE.parents[1]
            spec = root/"examples/k2-007p01/game.spec.json"
            package = root/"node_modules/esbuild/package.json"
            checks = dict(chrome=any(p.is_file() and os.access(p, os.X_OK) for p in browsers()),
                          spec=spec.is_file(), esbuild=package.is_file() and
                          json.loads(package.read_bytes())["version"] ==
                          json.loads((root/"package-lock.json").read_bytes())["packages"]["node_modules/esbuild"]["version"])
            report["checks"]["build"] = dict(checks, ok=all(checks.values()))
            report["ok"] = report["ok"] and all(checks.values())
        report["ok"] = (result.returncode == 0 and report.get("ok") is True
                        and report.get("profile") == profile(contract)
                        and report.get("mode") == "offline" and fingerprint(contract) == key)
        return report
    except (subprocess.TimeoutExpired,OSError,ValueError,KeyError,TypeError):
        return {"ok":False, "error":"offline preflight unavailable"}


def preflight(con, contract):
    start = uptime()
    key, owner = fingerprint(contract), uuid.uuid4().hex
    while True:
        now = uptime()
        if now-start >= .98:
            return False, {"ok":False, "error":"deadline waiting for shared live preflight"}
        with write(con):
            con.execute("""CREATE TABLE IF NOT EXISTS admission (
                        key TEXT PRIMARY KEY, owner TEXT, started REAL, finished REAL, report TEXT)""")
            row = con.execute("SELECT * FROM admission WHERE key=?", (key,)).fetchone()
            # Monotonic time is local to a boot. Negative ages cannot be reused.
            if row and row["finished"] and 0 <= now-row["finished"] <= .4:
                report = json.loads(row["report"])
                report["shared_age_ms"] = round((now-row["finished"])*1000,2)
                return report["ok"], report
            if not row or row["finished"] or not 0 <= now-row["started"] < 1.1:
                con.execute("DELETE FROM admission WHERE started<? OR started>?",(now-600,now))
                con.execute("INSERT OR REPLACE INTO admission VALUES(?,?,?,NULL,NULL)", (key,owner,now))
                break
        time.sleep(.01)
    report = inspect_tools(contract,key,.98-(uptime()-start))
    report["ok"] = report["ok"] and uptime()-start<1.0
    with write(con):
        con.execute("UPDATE admission SET finished=?, report=? WHERE key=? AND owner=?",
                    (uptime(),json.dumps(report),key,owner))
    return report["ok"], report

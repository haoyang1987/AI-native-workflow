"""Coalesce closely spaced live preflights for identical local tools (400 ms TTL)."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
import uuid
from control import write

BIN = Path.home()/".local/bin"
TOOLS = "node python3 ffmpeg ffprobe ignis agy codex adclaw-cli gh".split()


def uptime():
    # Apple's Python 3.9 time.monotonic() has a per-interpreter epoch.
    return time.clock_gettime(time.CLOCK_MONOTONIC)


def fingerprint():
    items = []
    targets = [shutil.which(name) for name in TOOLS]
    targets.extend((BIN/"preflight-check", BIN/"media-tools.sha256", "/usr/sbin/netstat"))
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


def preflight(con):
    start = uptime()
    key, owner = fingerprint(), uuid.uuid4().hex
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
    try:
        result = subprocess.run([BIN/"preflight-check", "--offline"], capture_output=True,
                                timeout=max(.01,.98-(uptime()-start)))
        report = json.loads(result.stdout)
        report["ok"] = (result.returncode == 0 and report.get("ok") is True
                        and fingerprint()==key and uptime()-start<1.0)
    except (subprocess.TimeoutExpired,OSError,ValueError):
        report = {"ok":False, "error":"offline preflight unavailable"}
    with write(con):
        con.execute("UPDATE admission SET finished=?, report=? WHERE key=? AND owner=?",
                    (uptime(),json.dumps(report),key,owner))
    return report["ok"], report

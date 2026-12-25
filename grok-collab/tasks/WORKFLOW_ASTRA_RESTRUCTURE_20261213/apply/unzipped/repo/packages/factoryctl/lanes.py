"""Detached scheduler with four job process groups and durable retry deadlines."""
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time
from process_identity import birth
from control import ACTIVE, DB, HERE, connect, event, job_dir, lookup, receipt, write

LANES = 4
RETRIES = (30, 60)


def signal_group(row, sig):
    # A group can survive its leader. Its number cannot be reused while it exists.
    current = birth(row["pid"])
    if current is not None and current != row["birth"]:
        return
    try:
        os.killpg(row["pid"], sig)
    except ProcessLookupError:
        pass


def spawn(mode, *args):
    return subprocess.Popen([sys.executable, str(HERE / "factoryctl"), mode, *args],
                            cwd=HERE, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL, start_new_session=True, close_fds=True)


def ensure_scheduler(con):
    """Called under the transaction that makes new/replayed work visible."""
    row = con.execute("SELECT pid,birth FROM scheduler").fetchone()
    if row and row["birth"] and birth(row["pid"]) == row["birth"]:
        return
    proc = spawn("_schedule")
    identity = birth(proc.pid)
    if not identity:
        raise RuntimeError("could not identify scheduler")
    con.execute("INSERT OR REPLACE INTO scheduler VALUES(1,?,?)", (proc.pid, identity))


def cleanup(job, incomplete=False):
    base = job_dir(job)
    names = ["tmp", "work"]
    if incomplete:
        names.append("staging")
    for name in names:
        path = base / name
        if path.is_symlink():
            path.unlink()
        elif path.exists():
            shutil.rmtree(path)


def scheduler():
    con = connect()
    workers = []
    while True:
        workers = [proc for proc in workers if proc.poll() is None]
        abandoned = []
        with write(con):
            me = con.execute("SELECT pid,birth FROM scheduler").fetchone()
            if not me or me["pid"] != os.getpid() or me["birth"] != birth(os.getpid()):
                return
            for row in con.execute("SELECT * FROM jobs WHERE pid IS NOT NULL").fetchall():
                if birth(row["pid"]) == row["birth"]:
                    if row["status"] == "cancelled" and time.time() - row["heartbeat"] > 0.4:
                        signal_group(row, signal.SIGKILL)
                    continue
                signal_group(row, signal.SIGKILL)
                job = row["id"]
                if row["status"] != "cancelled":
                    con.execute("UPDATE jobs SET status='failed_verify',stage='worker_lost' WHERE id=?", (job,))
                    event(con, job, "worker_lost", "ambiguous attempt requires human inspection")
                elif row["stage"] != "cancel_pending":
                    con.execute("UPDATE jobs SET stage='cancel_pending' WHERE id=?",(job,))
                if row["status"] != "cancelled":
                    abandoned.append(job)
                con.execute("UPDATE jobs SET pid=NULL,birth=NULL WHERE id=?", (job,))
            occupied = con.execute("SELECT count(*) FROM jobs WHERE pid IS NOT NULL").fetchone()[0]
            available = con.execute("""SELECT id FROM jobs WHERE status='queued' AND due<=?
                                       ORDER BY created LIMIT ?""", (time.time(), LANES-occupied)).fetchall()
            for row in available:
                job = row["id"]
                proc = spawn("_work", job)
                identity = birth(proc.pid)
                if not identity:
                    raise RuntimeError("could not identify new worker")
                workers.append(proc)
                con.execute("""UPDATE jobs SET status='running',stage='starting',pid=?,birth=?,
                               heartbeat=?,starts=starts+1 WHERE id=?""", (proc.pid, identity, time.time(), job))
                event(con, job, "claimed")
            cancelled = [r["id"] for r in con.execute(
                "SELECT id FROM jobs WHERE pid IS NULL AND stage='cancel_pending'")]
            pending = cancelled or con.execute("SELECT 1 FROM jobs WHERE pid IS NOT NULL OR status='queued' LIMIT 1").fetchone()
            if not pending:
                con.execute("DELETE FROM scheduler")
        for job in abandoned:
            cleanup(job)
        for job in cancelled:
            cleanup(job, incomplete=True)
            con.execute("UPDATE jobs SET stage='cancelled' WHERE id=? AND stage='cancel_pending'", (job,))
        if not pending:
            return
        time.sleep(0.25 if available else 0.65)


def worker(job):
    from identity import identify
    con = connect()
    with write(con):
        row = lookup(con, job)
        if row["status"] != "running" or row["pid"] != os.getpid():
            return
        contract = row["contract"]
        starts = row["starts"]
        event(con, job, "pipeline_started")
    base = job_dir(job)
    reason, manifest_sha = "pipeline_failed", None
    rc = 1
    local_only = False
    try:
        info = identify(json.loads(contract))
        if info["execution_sha256"] != row["digest"]:
            raise ValueError("execution identity changed; inspect before resubmission")
        local_only = not info["max_units"]
        for name in ("work", "tmp", "staging"):
            (base / name).mkdir(mode=0o700, exist_ok=True)
        contract_path = base / "contract.json"
        contract_path.write_text(contract + "\n")
        env = {**os.environ, "FACTORYCTL_DB": str(DB), "FACTORYCTL_JOB_ID": job,
               "TMPDIR": str(base / "tmp")}
        with (base / "pipeline.log").open("ab", buffering=0) as log:
            proc = subprocess.Popen([sys.executable, str(HERE / "pipelines/run.py"),
                                     "--contract", str(contract_path), "--job-dir", str(base)],
                                    env=env, cwd=HERE.parents[1], stdout=log, stderr=subprocess.STDOUT)
            start = time.monotonic()
            while True:
                try:
                    rc = proc.wait(timeout=5)
                    break
                except subprocess.TimeoutExpired:
                    con.execute("UPDATE jobs SET heartbeat=? WHERE id=? AND pid=? AND status!='cancelled'",
                                (time.time(), job, os.getpid()))
                    if time.monotonic() - start >= 3600:
                        # Keep ownership for the scheduler to reap the whole process group.
                        log.write(b"pipeline watchdog expired after one hour\n")
                        os.killpg(os.getpgrp(), signal.SIGKILL)
        if rc == 0:
            if identify(json.loads(contract)) != info:
                raise ValueError("execution identity changed during pipeline")
            _, _, manifest_sha = receipt(job)
        else:
            reason = f"pipeline_exit_{rc}"
    except Exception as exc:
        rc = 1
        reason = "invalid_staging" if isinstance(exc, (ValueError, AttributeError)) else "worker_error"
        with (base / "pipeline.log").open("a") as log:
            print(f"{type(exc).__name__}: {reason}", file=log)
    if rc != 75 or starts > len(RETRIES) or not local_only:
        cleanup(job)
    with write(con):
        row = lookup(con, job)
        if row["status"] not in ACTIVE or row["pid"] != os.getpid():
            return
        if rc == 75 and starts <= len(RETRIES) and local_only:
            seconds = RETRIES[starts-1]
            state, label, due = "queued", f"backoff_{seconds}s", time.time()+seconds
        elif rc == 0:
            state, label, due = "ready_for_review", "staging", 0
        else:
            state, label, due = "failed_verify", reason, 0
        con.execute("""UPDATE jobs SET status=?,stage=?,due=?,pid=NULL,birth=NULL,
                       heartbeat=NULL,manifest_sha=? WHERE id=?""", (state, label, due, manifest_sha, job))
        event(con, job, state, label)

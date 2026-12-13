"""SQLite state, staging receipts and worker-owned progress updates."""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import time

HERE = Path(__file__).resolve().parent
DB = Path(os.environ.get("FACTORYCTL_DB", Path.home() / ".local/share/ainw-factory/factoryctl.sqlite")).expanduser().resolve()
ACTIVE = ("running", "verifying", "aesthetic_review")
READY = ("ready_for_review", "approved")


def lock_file(guard):
    """The caller owns a dedicated lock file and closes it to release the lock."""
    if os.name == "nt":
        import msvcrt
        guard.seek(0)
        msvcrt.locking(guard.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(guard, fcntl.LOCK_EX)


def inspect_db():
    """Never bootstrap a database, create a scheduler, or initialize WAL files."""
    if not DB.is_file():
        raise ValueError("no existing job database")
    wal = Path(str(DB) + "-wal")
    live = wal.is_file()
    if live and not Path(str(DB) + "-shm").is_file():
        raise ValueError("incomplete WAL state; explicit database recovery required")
    # mode=ro alone can recreate WAL sidecars on a closed database. Never
    # use immutable on a live WAL: it would overlook uncheckpointed records.
    flags = "?mode=ro" if live else "?mode=ro&immutable=1"
    con = sqlite3.connect(DB.as_uri() + flags, uri=True, isolation_level=None, timeout=2)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA query_only=ON")
    return con


def connect():
    DB.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    con = sqlite3.connect(str(DB), timeout=5, isolation_level=None)
    con.row_factory = sqlite3.Row
    if not con.execute("PRAGMA user_version").fetchone()[0]:
        # Two concurrent first submissions may both see a new database.
        for attempt in range(8):
            try:
                mode = con.execute("PRAGMA journal_mode=WAL").fetchone()[0]
                break
            except sqlite3.OperationalError:
                if attempt == 7:
                    raise
                time.sleep(0.015)
        if mode.lower() != "wal":
            raise ValueError("WAL unavailable")
        con.executescript("""
            BEGIN IMMEDIATE;
            CREATE TABLE IF NOT EXISTS jobs (
              id TEXT PRIMARY KEY, idem TEXT UNIQUE NOT NULL, digest TEXT NOT NULL,
              contract TEXT NOT NULL, status TEXT NOT NULL, stage TEXT NOT NULL,
              created REAL NOT NULL, due REAL NOT NULL DEFAULT 0,
              starts INTEGER DEFAULT 0, pid INTEGER, birth TEXT, heartbeat REAL,
              manifest_sha TEXT);
            CREATE TABLE IF NOT EXISTS events (
              job TEXT NOT NULL, time REAL NOT NULL, event TEXT NOT NULL, detail TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS scheduler (singleton INTEGER PRIMARY KEY, pid INTEGER, birth TEXT);
            CREATE TABLE IF NOT EXISTS tokens (
              hash TEXT PRIMARY KEY, job TEXT NOT NULL, manifest_sha TEXT NOT NULL,
              expires REAL NOT NULL);
            PRAGMA user_version=1;
            COMMIT;
        """)
    return con


@contextmanager
def write(con):
    con.execute("BEGIN IMMEDIATE")
    try:
        yield
        con.commit()
    except BaseException:
        con.rollback()
        raise


def event(con, job, name, detail=""):
    con.execute("INSERT INTO events VALUES(?,?,?,?)", (job, time.time(), name, detail))


def lookup(con, job):
    row = con.execute("SELECT * FROM jobs WHERE id=?", (job,)).fetchone()
    if row is None:
        raise ValueError("unknown job")
    return row


def job_dir(job):
    return DB.parent / "jobs" / job


def content_sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def receipt(job, check_index=True):
    staging = job_dir(job) / "staging"
    manifest = staging / "READY_FOR_REVIEW.json"
    gallery = staging / "staging_contact_sheet.html"
    for path, limit in ((manifest, 10_000), (gallery, 500_000)):
        if path.resolve() != path or not path.is_file() or not 0 < path.stat().st_size < limit:
            raise ValueError("missing, oversized or invalid staging file: " + path.name)
    content = manifest.read_bytes()
    record = json.loads(content)
    if (record.get("job_id"), record.get("batch_id"), record.get("staging_only")) != (job, job, True):
        raise ValueError("invalid staging identity or scope")
    if check_index:
        names = [record["gallery"], record["detail"]]
        if record.get("media_index"):
            names.append(record["media_index"])
        index = record["index"]
        if (names[0] != gallery.name or len(set(names)) != len(names) or
                any(Path(name).name != name for name in names) or not isinstance(index, list) or
                len(index) != len(names)):
            raise ValueError("invalid staging index")
        expected = {staging / name for name in names}
        for entry in index:
            path = Path(entry["path"])
            if path not in expected or path.resolve() != path or path.stat().st_size != entry["bytes"]:
                raise ValueError("staging index metadata mismatch")
            if content_sha(path) != entry["sha256"]:
                raise ValueError("indexed staging content changed")
            expected.remove(path)
        if record.get("media_index"):
            seen = set()
            for item in json.loads((staging / record["media_index"]).read_bytes()):
                rel = Path(item["path"])
                path = staging / rel
                if rel.is_absolute() or path in seen or path.resolve() != path or not path.is_file():
                    raise ValueError("invalid staged media path")
                info = path.stat()
                if (info.st_size, info.st_mtime_ns) != (item["bytes"], item["mtime_ns"]):
                    raise ValueError("staged media changed since verification")
                if content_sha(path) != item.get("sha256"):
                    raise ValueError("staged media hash mismatch")
                seen.add(path)
            if not seen:
                raise ValueError("empty media index")
    return manifest, gallery, hashlib.sha256(content).hexdigest()


def stage(status, detail):
    if status not in ACTIVE or not isinstance(detail, str) or len(detail.encode()) > 96:
        raise ValueError("invalid stage or stage name is over 96 bytes")
    job = os.environ["FACTORYCTL_JOB_ID"]
    con = connect()
    try:
        with write(con):
            row = lookup(con, job)
            if row["pid"] != os.getpgrp() or row["status"] not in ACTIVE:
                raise ValueError("worker no longer owns this job")
            con.execute("UPDATE jobs SET status=?,stage=?,heartbeat=? WHERE id=?",
                        (status, detail, time.time(), job))
            event(con, job, status, detail)
    finally:
        con.close()

#!/usr/bin/env python3
"""After notification, measure one existing job from its persisted events."""
import argparse
from contextlib import closing
import json
import math
from pathlib import Path
import sqlite3
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "factoryctl"))
from control import READY, inspect_db


def measure(job):
    # One snapshot, including while a WAL writer is active. No scheduler or CLI.
    with closing(inspect_db()) as db:
        db.execute("BEGIN")
        row = db.execute("SELECT status,stage FROM jobs WHERE id=?", (job,)).fetchone()
        if not row:
            raise ValueError("Unknown job")
        state = row["status"]
        if state not in (*READY, "failed_preflight", "failed_verify", "cancelled") or row["stage"] == "cancel_pending":
            raise ValueError("No completed receipt yet")
        # Never export contracts, idempotency keys or free-form event details.
        events = db.execute("""SELECT time,event,detail='failed_preflight'
                               FROM events WHERE job=? ORDER BY rowid""", (job,)).fetchall()

    if not events or events[0][1] != "submitted":
        raise ValueError("Missing submission event")
    start = previous = events[0][0]
    terminal = end = approved = None
    queued = 0
    waiting = True
    timeline = []
    for at, name, preflight_failed in events:
        if not isinstance(at, (float, int)) or not math.isfinite(at) or at < previous:
            raise ValueError("Event clock is inconsistent")
        if waiting and end is None:
            queued += at - previous
        previous = at
        timeline.append([at, name])
        if name == "claimed":
            waiting = False
        elif name == "queued":
            waiting = True
        if name == "approved":
            approved = at
            break
        if name == "submitted" and preflight_failed:
            terminal = "failed_preflight"
        elif name == "worker_lost":
            terminal = "failed_verify"
        elif name in ("ready_for_review", "failed_verify", "cancelled"):
            terminal = name
        else:
            continue
        if end is not None or (waiting and terminal not in ("failed_preflight", "cancelled")):
            raise ValueError("Inconsistent queue or terminal evidence")
        end = at

    expected = "ready_for_review" if state in READY else state
    if end is None or terminal != expected or (state == "approved") != (approved is not None):
        raise ValueError("Missing or inconsistent terminal evidence")
    return {
        "job_id": job, "status": {"job_id": job, "status": state, "stage": row["stage"]},
        "interval": ["submitted", terminal],
        "wall_s": round(end - start, 3), "queued_s": round(queued, 3),
        "approval_delay_s": None if approved is None else round(approved - end, 3),
        "submit_ms": None, "replay": None, "events": timeline,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--job-id", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args, extras = parser.parse_known_args()
    if extras:
        parser.error("Only --job-id and --out are supported")
    try:
        evidence = measure(args.job_id)
        with args.out.open("x", encoding="utf-8") as stream:
            json.dump(evidence, stream, indent=2, ensure_ascii=False, allow_nan=False)
            stream.write("\n")
    except ValueError as error:
        parser.error(str(error))
    except FileExistsError:
        parser.error("Use a fresh evidence path")
    except (OSError, sqlite3.Error):
        parser.error("Cannot read the job database or write the evidence file")
    print(json.dumps({key: evidence[key] for key in ("job_id", "status", "wall_s", "queued_s")}))
    return int(evidence["status"]["status"] not in READY)


if __name__ == "__main__":
    raise SystemExit(main())

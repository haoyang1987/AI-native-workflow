"""Run consecutive checks; include interpreter startup and process exit."""
import json
from pathlib import Path
import subprocess
import time
import argparse

parser = argparse.ArgumentParser(allow_abbrev=False)
parser.add_argument('--online', action='store_true', help='Include live Ignis limits only with authorization')
args = parser.parse_args()
rows = []
for flags in [["--offline"]] * 5 + ([["--online"]] * 3 if args.online else []):
    start = time.perf_counter()
    proc = subprocess.run([Path.home() / ".local/bin/preflight-check", *flags],
                          capture_output=True, check=False)
    result = json.loads(proc.stdout)
    rows.append(dict(mode=result["mode"], local_ms=result["local_ms"],
                     online_ms=result["online_ms"], exit=proc.returncode,
                     external_ms=round((time.perf_counter() - start) * 1000, 2),
                     checks={k: v["ok"] for k, v in result["checks"].items()},
                     elapsed_ms=result["elapsed_ms"],
                     probe_ms={k:v["ms"] for k,v in result["checks"].items() if "ms" in v},
                     media=result["checks"]["media"].get("timings"),
                     limits_source=result["checks"].get("ignis_limits",{}).get("source")))
print(json.dumps(rows, indent=2))
raise SystemExit(int(any(row["exit"] or row["mode"] == "offline" and
                         row["external_ms"] >= 350 for row in rows)))

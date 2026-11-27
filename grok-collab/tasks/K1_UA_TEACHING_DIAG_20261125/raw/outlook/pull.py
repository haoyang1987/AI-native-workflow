"""两路执行同一份 SQL；调用、返回和时间戳分文件记录。"""
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
SH = dt.timezone(dt.timedelta(hours=8))
AD = "/Users/zhaohaoyang/.local/bin/adclaw-cli"
DL = "/Users/zhaohaoyang/.local/bin/datalens"

def run(sql_path, source):
    sql = sql_path.read_text().strip()
    if source == "AdClaw":
        cmd = [AD, "query", "funplus-data", "--file", str(sql_path), "--json"]
    else:
        cmd = [DL, "sql", sql, "--max-rows", "10000", "--json"]
    stem = sql_path.stem + "." + source
    started = dt.datetime.now(SH)
    p = subprocess.run(cmd, capture_output=True, env={**os.environ, "NO_COLOR":"1"})
    (BASE / (stem + ".raw")).write_bytes(p.stdout)
    (BASE / (stem + ".stderr")).write_bytes(p.stderr)
    ended = dt.datetime.now(SH)
    record = dict(argv=cmd, start=started.isoformat(), end=ended.isoformat(), exit_code=p.returncode,
                  sql_sha256=hashlib.sha256(sql_path.read_bytes()).hexdigest())
    try:
        response=json.loads(p.stdout[p.stdout.index(b'{'):])
        if source == "AdClaw":
            sc = response.get("data",{}).get("structuredContent",{})
            rows=sc.get("data", [])
            record.update(ok=response.get("ok") is True and sc.get("success") is True,
                          metadata={k:v for k,v in sc.items() if k not in ["data","columns","sql","raw_description","rows"]})
        else:
            rows=response.get("rows",[])
            record.update(ok="rows" in response and not response.get("error"),
                          metadata={k:v for k,v in response.items() if k not in ["rows","columns","sql"]})
        record["rows_returned"] = len(rows)
    except Exception as exc:
        record.update(ok=False, parse_problem=str(exc))
    (BASE / (stem+".run.json")).write_text(json.dumps(record, ensure_ascii=False, indent=2)+"\n")
    print(stem, {k:v for k,v in record.items() if k not in ("argv","sql_sha256","metadata")}, flush=True)

if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(run,BASE / (name+".sql"), src) for name in sys.argv[1:] for src in ["AdClaw","DataLens"]]
        for future in futures: future.result()

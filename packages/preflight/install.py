"""Validate and atomically install the exact executable inode tested on macOS."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

source = Path(__file__).with_name("preflight-check")
destination = Path.home() / ".local/bin/preflight-check"
with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".preflight-stage-", delete=False) as temp:
    temp.write(source.read_bytes())
    candidate = Path(temp.name)
try:
    candidate.chmod(0o755)
    start = time.perf_counter()
    first = subprocess.run([candidate, "--offline"], capture_output=True)
    external_ms = round((time.perf_counter() - start) * 1000, 2)
    result = json.loads(first.stdout)
    if first.returncode or not result["ok"]:
        raise RuntimeError("Staged offline checks failed: " + first.stdout.decode())
    digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
    inode = candidate.stat().st_ino
    os.replace(candidate, destination)
    print(json.dumps({"installed": str(destination), "sha256": digest,
                      "candidate_first_exec_ms": external_ms, "candidate_local_ms": result["local_ms"],
                      "candidate_exit": first.returncode, "same_inode_after_rename": destination.stat().st_ino == inode}))
finally:
    candidate.unlink(missing_ok=True)

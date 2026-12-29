#!/bin/bash
# Jarvis 已批 S3 BRIEF；由 Web 启。
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_ai_board_s3.tgz"; D="$ROOT/ai_board_s3"
echo "NOTE leave alone: echo_merge echo_s5a_design and their RUNNING*.lock"
if [ -e "$D" ]; then echo "REFUSE: $D already exists (will not overwrite). Abort."; exit 3; fi
[ -f "$TGZ" ] || { echo NO_TGZ; exit 1; }
echo "TGZ_SHA $(sha256sum "$TGZ" | awk '{print $1}')"
mkdir -p "$D" && tar -xzf "$TGZ" -C "$D" && echo "UNPACKED into $D"
mkdir -p "$D/runner/logs" "$D/out_S3"
# Windows sha256sum may print 'hash *path' — normalize EXPECTED to tolerate via --ignore-missing? use python verify
python "$D/runner/gate_s3.py" selftest > "$D/runner/logs/gate_selftest_prestart.log" 2>&1 || { echo ABORT_SELFTEST; tail -20 "$D/runner/logs/gate_selftest_prestart.log"; exit 2; }
python - <<'PY' || exit 4
from pathlib import Path
import hashlib, re
seg=Path(r"/c/Users/Admin/Documents/Codex/ai_board_s3")
exp=seg/"runner/EXPECTED_SHA.txt"
bad=[]
for line in exp.read_text(encoding="utf-8").splitlines():
    line=line.strip()
    if not line: continue
    m=re.match(r"^([0-9a-fA-F]{64})\s+\*?(.+)$", line)
    if not m: bad.append("parse "+line); continue
    h,rel=m.group(1).lower(), m.group(2).strip()
    p=seg/rel
    if not p.is_file(): bad.append("missing "+rel); continue
    got=hashlib.sha256(p.read_bytes()).hexdigest()
    if got!=h: bad.append(f"mismatch {rel}")
print("EXPECTED_OK", "bad="+str(bad[:5]))
raise SystemExit(1 if bad else 0)
PY
# BRIEF hard check
python - <<'PY' || exit 5
from pathlib import Path, hashlib
h=__import__('hashlib').sha256(Path(r"/c/Users/Admin/Documents/Codex/ai_board_s3/in/BRIEF_AI_BOARD_S3.md").read_bytes()).hexdigest()
want="b6c54732f99911f4434739e6f22753a73ed7e618ec2e02ae93117e949e98b4a5"
print("BRIEF", h)
raise SystemExit(0 if h==want else 1)
PY
bash "$D/runner/_start_s3.sh"
sleep 8
echo "=== early runner log ==="; cat "$D/runner/logs/ai_board_s3.runner.log" 2>/dev/null | tail -40
echo "=== nohup ==="; cat "$D/runner/logs/s3_home.nohup.out" 2>/dev/null
[ -f "$D/RUNNING_AI_BOARD_S3.lock" ] && { echo "=== LOCK ==="; cat "$D/RUNNING_AI_BOARD_S3.lock"; }

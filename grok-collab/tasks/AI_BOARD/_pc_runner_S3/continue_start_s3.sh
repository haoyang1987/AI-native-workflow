#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/ai_board_s3
cd "$D" || exit 1
echo "NOTE echo locks:"; ls -la /c/Users/Admin/Documents/Codex/echo_merge/RUNNING_S4c.lock /c/Users/Admin/Documents/Codex/echo_s5a_design/RUNNING_S5a_r2.lock
python - <<'PY'
from pathlib import Path
h=__import__('hashlib').sha256(Path('in/BRIEF_AI_BOARD_S3.md').read_bytes()).hexdigest()
want='b6c54732f99911f4434739e6f22753a73ed7e618ec2e02ae93117e949e98b4a5'
print('BRIEF', h, 'OK' if h==want else 'MISMATCH')
raise SystemExit(0 if h==want else 1)
PY
mkdir -p runner/logs out_S3
python runner/gate_s3.py selftest > runner/logs/gate_selftest_prestart.log 2>&1
rc=$?
echo SELFTEST_RC=$rc
tail -5 runner/logs/gate_selftest_prestart.log
[ $rc -eq 0 ] || exit 2
python - <<'PY'
from pathlib import Path
import hashlib, re
seg=Path('.')
exp=seg/'runner/EXPECTED_SHA.txt'
bad=[]
for line in exp.read_text(encoding='utf-8').splitlines():
    line=line.strip()
    if not line: continue
    m=re.match(r'^([0-9a-fA-F]{64})\s+\*?(.+)$', line)
    if not m: bad.append('parse '+line); continue
    h,rel=m.group(1).lower(), m.group(2).strip()
    p=seg/rel
    if not p.is_file(): bad.append('missing '+rel); continue
    got=hashlib.sha256(p.read_bytes()).hexdigest()
    if got!=h: bad.append(f'mismatch {rel}')
print('EXPECTED_OK' if not bad else 'EXPECTED_BAD', bad[:5])
raise SystemExit(1 if bad else 0)
PY
bash runner/_start_s3.sh
sleep 12
echo '=== LOCK ==='; cat RUNNING_AI_BOARD_S3.lock 2>/dev/null || echo NO_LOCK
echo '=== nohup ==='; cat runner/logs/s3_home.nohup.out 2>/dev/null
echo '=== runner log ==='; tail -60 runner/logs/ai_board_s3.runner.log 2>/dev/null
echo '=== wrapper pid file ==='; cat runner/logs/s3_home.wrapper.pid 2>/dev/null
echo '=== procs ==='; ps -ef | grep -E 'run_seg_home_s3|run_s3_home|codex' | grep -v grep

#!/bin/bash
set -e
export PATH="/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:/c/Program Files/Git/usr/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
TS=$(date +%Y%m%d_%H%M%S)
ls runner/run_seg_home.sh.bak_pre_s3_* >/dev/null 2>&1 || cp -f runner/run_seg_home.sh "runner/run_seg_home.sh.bak_pre_s3_${TS}"
python runner/patch_gate_s3.py
bash runner/_rebuild_expected_s3.sh
python - <<'PY'
from pathlib import Path
files = [
  'runner/run_s3_home.sh','runner/_start_s3.sh','runner/_rebuild_expected_s3.sh',
  'runner/prompt_S3.md','runner/run_seg_home.sh','runner/EXPECTED_SHA_S3.txt',
  'runner/gate_s3.snippet','runner/patch_gate_s3.py','runner/apply_s3_prep.sh',
  'BRIEF_ECHO_MERGE_S3.md'
]
for f in files:
  p = Path(r'C:/Users/Admin/Documents/Codex/echo_merge') / f
  if not p.exists():
    print('MISSING', f); continue
  b = p.read_bytes()
  if b'\r' in b:
    p.write_bytes(b.replace(b'\r\n', b'\n').replace(b'\r', b'\n'))
    print('LF_FIXED', f)
  else:
    print('LF_OK', f)
PY
chmod +x runner/run_s3_home.sh runner/_start_s3.sh runner/_rebuild_expected_s3.sh runner/apply_s3_prep.sh
echo '====GATE_GREP===='
grep -n 'GATE\|s3_\|ECHO_MERGE_S3\|S3 PASS\|s2\|S2 PASS' runner/run_seg_home.sh | head -100
echo '====BRIEF===='
sha256sum BRIEF_ECHO_MERGE_S3.md
echo '====BASE_MATCH===='
grep -E '06047e5cd632|89069ca73056' runner/EXPECTED_SHA_S3.txt dist/site/build.sha256 || true
echo '====EXPECTED_COUNT===='
wc -l runner/EXPECTED_SHA_S3.txt
echo APPLY_DONE

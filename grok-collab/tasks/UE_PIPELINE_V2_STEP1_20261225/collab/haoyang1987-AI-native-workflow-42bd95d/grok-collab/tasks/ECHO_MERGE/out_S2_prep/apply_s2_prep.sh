#!/bin/bash
set -e
export PATH="/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:/c/Program Files/Git/usr/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
TS=$(date +%Y%m%d_%H%M%S)
if [ ! -f runner/run_seg_home.sh.bak_pre_s2_* ]; then
  cp -f runner/run_seg_home.sh "runner/run_seg_home.sh.bak_pre_s2_${TS}"
fi
# always keep one bak if none exists matching; also backup current if already patched? keep simple:
ls runner/run_seg_home.sh.bak_pre_s2_* >/dev/null 2>&1 || cp -f runner/run_seg_home.sh "runner/run_seg_home.sh.bak_pre_s2_${TS}"
python runner/patch_gate_s2.py
bash runner/_rebuild_expected_s2.sh
python - <<'PY'
from pathlib import Path
files = [
  'runner/run_s2_home.sh','runner/_start_s2.sh','runner/_rebuild_expected_s2.sh',
  'runner/prompt_S2.md','runner/run_seg_home.sh','runner/EXPECTED_SHA_S2.txt'
]
for f in files:
  p = Path(r'C:/Users/Admin/Documents/Codex/echo_merge') / f
  b = p.read_bytes()
  if b'\r' in b:
    p.write_bytes(b.replace(b'\r\n', b'\n').replace(b'\r', b'\n'))
    print('LF_FIXED', f)
  else:
    print('LF_OK', f)
PY
chmod +x runner/run_s2_home.sh runner/_start_s2.sh runner/_rebuild_expected_s2.sh
echo '====GATE_GREP===='
grep -n 'GATE\|s2_\|ECHO_MERGE_S2\|S2 PASS\|s1b\|S1a PASS' runner/run_seg_home.sh | head -80
echo '====BRIEF===='
sha256sum BRIEF_ECHO_MERGE_S2.md refs/xhs_comic_vocab_ref_unit31.png
echo '====BASE_MATCH===='
grep -E 'c682a4b45f17|012b649f07be|73496179f36c' runner/EXPECTED_SHA_S2.txt || true
echo '====EXPECTED_COUNT===='
wc -l runner/EXPECTED_SHA_S2.txt
echo APPLY_DONE

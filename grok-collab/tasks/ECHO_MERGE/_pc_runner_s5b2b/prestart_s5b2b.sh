#!/bin/bash
# S5b-2b 启动前：核三底座 zip、解 base/s5b2a + base/s5b1 + base/s4d(webp)、种 out_S5b_2b、node 基线、清单、门禁自检、沙箱 python 实测
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5b2b
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
if [ -f RUNNING_S5b2b.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S5b2b.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S5b2b; fi
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5b2b|run_s5b2b_home' && fail s5b2b_proc_alive
echo NO_S5b2b_PROCS
sha256sum -c runner/BASE_ZIP_SHA.txt || fail base_zip_sha
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h in/BRIEF_ECHO_MERGE_S5b2b.md)" = "$B" ] || fail brief_sha
grep -q "$B" runner/prompt_S5b2b.md || fail prompt_brief_sha
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s5b2b.sh','runner/run_s5b2b_home.sh','runner/_start_s5b2b.sh','runner/wait_header_s5b2b.sh','runner/prompt_S5b2b.md','runner/gate_s5b_2b.py']:
    p=Path(f)
    if not p.exists(): print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
[ $? -eq 0 ] || fail runner_files_missing
chmod +x runner/*.sh; bash -n runner/run_seg_home_s5b2b.sh || fail runner_syntax
if [ ! -d base/s5b2a/out_S5b_2a ]; then
  python - <<'PY' || exit 1
import zipfile,re
z=zipfile.ZipFile('in/box_sync_echo_S5b2a.zip'); n=[x for x in z.namelist() if x.startswith('out_S5b_2a/') and not x.endswith('/')]
for x in n: z.extract(x,'base/s5b2a')
z2=zipfile.ZipFile('in/box_sync_echo_S5b_1.zip'); m=[x for x in z2.namelist() if x.startswith('out_S5b_1/') and not x.endswith('/')]
for x in m: z2.extract(x,'base/s5b1')
z3=zipfile.ZipFile('in/box_sync_echo_S4d.zip'); w=[x for x in z3.namelist() if re.match(r'dist/s4[^/]*/comics/[^/]+\.webp$',x)]
for x in w: z3.extract(x,'base/s4d')
print('BASE_EXTRACTED s5b2a',len(n),'s5b1',len(m),'s4d_webp',len(w))
PY
  ( cd base && find s5b2a s5b1 s4d -type f | sort | xargs -d '\n' sha256sum ) > runner/BASE_SHA256SUMS.txt
fi
( cd base && sha256sum -c ../runner/BASE_SHA256SUMS.txt > /dev/null ) || fail base_sums
[ "$(h base/s5b2a/out_S5b_2a/src/app/styles.css)" = 8115a4f867b30f8f4c6d9bfb3ec6adc86a96ab01cf57f5521a1239f83d8827a4 ] || fail s5b2a_css_sha
[ "$(h base/s5b2a/out_S5b_2a/dist/ECHO_MERGE_S5b2a_v0.1.html)" = 216a69521c6e45df6efb1278b22618a13bb96445f4dd2cd9817bffe121c1e4e8 ] || fail s5b2a_html_sha
echo BASE_FILES=$(wc -l < runner/BASE_SHA256SUMS.txt) S5B2A_CSS_HTML_OK
if [ ! -d out_S5b_2b ]; then cp -r base/s5b2a/out_S5b_2a out_S5b_2b && cp -r base/s4d/dist/. out_S5b_2b/dist/ && echo OUT_SEEDED || fail seed; else echo OUT_EXISTS; fi
if [ ! -s runner/logs/node_baseline_S5b2b.tap ]; then ( cd out_S5b_2b && node --test --test-reporter=tap "tests/**/*.test.mjs" ) > runner/logs/node_baseline_S5b2b.tap 2>runner/logs/node_baseline_S5b2b.err; fi
echo NODE_BASELINE pass=$(grep -cE '^ok [0-9]+ - ' runner/logs/node_baseline_S5b2b.tap) fail=$(grep -cE '^not ok [0-9]+ - ' runner/logs/node_baseline_S5b2b.tap)
[ "$(grep -cE '^ok [0-9]+ - ' runner/logs/node_baseline_S5b2b.tap)" -ge 24 ] || fail node_baseline_too_low
( cd in && sha256sum BRIEF_ECHO_MERGE_S5b2b.md box_sync_echo_S5b2a.zip box_sync_echo_S5b_1.zip box_sync_echo_S4d.zip > SHA256SUMS )
sha256sum runner/run_seg_home_s5b2b.sh runner/run_s5b2b_home.sh runner/_start_s5b2b.sh runner/gate_s5b_2b.py runner/prompt_S5b2b.md runner/BRIEF_SHA.txt runner/BASE_ZIP_SHA.txt runner/BASE_SHA256SUMS.txt runner/logs/node_baseline_S5b2b.tap > runner/RUNNER_SHA256SUMS.txt
sha256sum runner/RUNNER_SHA256SUMS.txt runner/prompt_S5b2b.md runner/gate_s5b_2b.py runner/run_seg_home_s5b2b.sh runner/BRIEF_SHA.txt runner/BASE_SHA256SUMS.txt in/SHA256SUMS in/BRIEF_ECHO_MERGE_S5b2b.md in/box_sync_echo_S5b2a.zip in/box_sync_echo_S5b_1.zip in/box_sync_echo_S4d.zip > runner/EXPECTED_SHA_S5b2b.txt
sha256sum -c runner/EXPECTED_SHA_S5b2b.txt > runner/logs/expected_s5b2b_verify.txt 2>&1 || fail expected_verify
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s5b2b_verify.txt)
python runner/gate_s5b_2b.py selftest > runner/logs/gate_selftest_prestart_s5b2b.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s5b2b.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s5b2b.log
codex sandbox -c sandbox_mode=workspace-write -- 'C:\Users\Admin\Documents\Codex\_tools\python312\python.exe' runner/gate_s5b_2b.py selftest 2>&1 | tail -1 | grep -q 'SELFTEST_RESULT=PASS' && echo SANDBOX_PYTHON_OK || fail sandbox_python
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || fail "skill_missing_$s"; echo "SKILL_OK $s"; done
grep -q '"slug": *"gpt-6.1-sol"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
echo PRESTART_OK

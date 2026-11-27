#!/bin/bash
# S5b-3 启动前：核 S5b-2b PASS zip、解 base/s5b2b（处理 out_S5b_2b/ 或 x/out_S5b_2b/ 嵌套）、种 out_S5b_3、node 基线、清单、门禁自检、沙箱 python 实测
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5b3
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
if [ -f RUNNING_S5b3.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S5b3.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S5b3; fi
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5b3|run_s5b3_home' && fail s5b3_proc_alive
echo NO_S5b3_PROCS
sha256sum -c runner/BASE_ZIP_SHA.txt || fail base_zip_sha
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h in/BRIEF_ECHO_MERGE_S5b3.md)" = "$B" ] || fail brief_sha
grep -q "$B" runner/prompt_S5b3.md || fail prompt_brief_sha
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s5b3.sh','runner/run_s5b3_home.sh','runner/_start_s5b3.sh','runner/wait_header_s5b3.sh','runner/prompt_S5b3.md','runner/gate_s5b_3.py']:
    p=Path(f)
    if not p.exists(): print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
[ $? -eq 0 ] || fail runner_files_missing
chmod +x runner/*.sh; bash -n runner/run_seg_home_s5b3.sh || fail runner_syntax
if [ ! -d base/s5b2b/src ]; then
  python - <<'PY'
import zipfile
from pathlib import Path
z=zipfile.ZipFile('in/box_sync_echo_S5b2b_fix.zip')
n=0
for x in z.namelist():
    if x.endswith('/'): continue
    rel=None
    for pref in ('x/out_S5b_2b/','out_S5b_2b/'):
        if x.startswith(pref):
            rel=x[len(pref):]; break
    if not rel: continue
    dest=Path('base/s5b2b')/rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(z.read(x)); n+=1
print('BASE_EXTRACTED s5b2b', n)
if not Path('base/s5b2b/src/app/styles.css').is_file():
    raise SystemExit('extract_no_styles')
PY
  [ $? -eq 0 ] || fail extract
  ( cd base && find s5b2b -type f | sort | xargs -d '\n' sha256sum ) > runner/BASE_SHA256SUMS.txt
fi
( cd base && sha256sum -c ../runner/BASE_SHA256SUMS.txt > /dev/null ) || fail base_sums
[ "$(h base/s5b2b/src/app/styles.css)" = 8115a4f867b30f8f4c6d9bfb3ec6adc86a96ab01cf57f5521a1239f83d8827a4 ] || fail s5b2b_css_sha
[ "$(h base/s5b2b/dist/ECHO_MERGE_S5b2a_v0.1.html)" = 216a69521c6e45df6efb1278b22618a13bb96445f4dd2cd9817bffe121c1e4e8 ] || fail s5b2b_html_sha
[ "$(h base/s5b2b/SPACING_MEASURE_S5b2b.md)" = 43c129c6f1ceec7a6a324c9da7abdeb13a3a587c8564dc81be31047c9a03e56a ] || fail s5b2b_measure_sha
echo BASE_FILES=$(wc -l < runner/BASE_SHA256SUMS.txt) S5B2B_CSS_HTML_MEASURE_OK
if [ ! -d out_S5b_3 ]; then cp -r base/s5b2b out_S5b_3 && echo OUT_SEEDED || fail seed; else echo OUT_EXISTS; fi
if [ ! -s runner/logs/node_baseline_S5b3.tap ]; then ( cd out_S5b_3 && node --test --test-reporter=tap "tests/**/*.test.mjs" ) > runner/logs/node_baseline_S5b3.tap 2>runner/logs/node_baseline_S5b3.err; fi
echo NODE_BASELINE pass=$(grep -cE '^ok [0-9]+ - ' runner/logs/node_baseline_S5b3.tap) fail=$(grep -cE '^not ok [0-9]+ - ' runner/logs/node_baseline_S5b3.tap)
[ "$(grep -cE '^ok [0-9]+ - ' runner/logs/node_baseline_S5b3.tap)" -ge 20 ] || fail node_baseline_too_low
( cd in && sha256sum BRIEF_ECHO_MERGE_S5b3.md box_sync_echo_S5b2b_fix.zip > SHA256SUMS )
sha256sum runner/run_seg_home_s5b3.sh runner/run_s5b3_home.sh runner/_start_s5b3.sh runner/gate_s5b_3.py runner/prompt_S5b3.md runner/BRIEF_SHA.txt runner/BASE_ZIP_SHA.txt runner/BASE_SHA256SUMS.txt runner/logs/node_baseline_S5b3.tap > runner/RUNNER_SHA256SUMS.txt
sha256sum runner/RUNNER_SHA256SUMS.txt runner/prompt_S5b3.md runner/gate_s5b_3.py runner/run_seg_home_s5b3.sh runner/BRIEF_SHA.txt runner/BASE_SHA256SUMS.txt in/SHA256SUMS in/BRIEF_ECHO_MERGE_S5b3.md in/box_sync_echo_S5b2b_fix.zip > runner/EXPECTED_SHA_S5b3.txt
sha256sum -c runner/EXPECTED_SHA_S5b3.txt > runner/logs/expected_s5b3_verify.txt 2>&1 || fail expected_verify
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s5b3_verify.txt)
python runner/gate_s5b_3.py selftest > runner/logs/gate_selftest_prestart_s5b3.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s5b3.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s5b3.log
codex sandbox -c sandbox_mode=workspace-write -- 'C:\Users\Admin\Documents\Codex\_tools\python312\python.exe' runner/gate_s5b_3.py selftest 2>&1 | tail -1 | grep -q 'SELFTEST_RESULT=PASS' && echo SANDBOX_PYTHON_OK || fail sandbox_python
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || fail "skill_missing_$s"; echo "SKILL_OK $s"; done
grep -q '"slug": *"gpt-6.1-sol"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
echo PRESTART_OK

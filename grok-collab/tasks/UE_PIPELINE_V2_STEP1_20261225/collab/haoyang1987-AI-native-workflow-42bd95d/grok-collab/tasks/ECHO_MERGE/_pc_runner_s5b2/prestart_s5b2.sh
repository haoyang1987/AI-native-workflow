#!/bin/bash
# S5b-2 启动前：核两底座 zip、解 base/s4d + base/s5b1、种 out_S5b_2、node 基线、生成 BASE/in/RUNNER/EXPECTED 清单、门禁自检
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5b2
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
if [ -f RUNNING_S5b2.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S5b2.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S5b2; fi
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5b2|run_s5b2_home' && fail s5b2_proc_alive
echo NO_S5b2_PROCS
sha256sum -c runner/BASE_ZIP_SHA.txt || fail base_zip_sha
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h in/BRIEF_ECHO_MERGE_S5b2.md)" = "$B" ] || fail brief_sha
grep -q "$B" runner/prompt_S5b2.md || fail prompt_brief_sha
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s5b2.sh','runner/run_s5b2_home.sh','runner/_start_s5b2.sh','runner/wait_header_s5b2.sh','runner/prompt_S5b2.md','runner/gate_s5b_2.py']:
    p=Path(f)
    if not p.exists(): print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
[ $? -eq 0 ] || fail runner_files_missing
chmod +x runner/*.sh; bash -n runner/run_seg_home_s5b2.sh || fail runner_syntax
if [ ! -d base/s4d ] || [ ! -d base/s5b1/out_S5b_1 ]; then
  python - <<'PY' || exit 1
import zipfile
z=zipfile.ZipFile('in/box_sync_echo_S4d.zip'); n=[x for x in z.namelist() if not x.startswith('runner/') and not x.endswith('/')]
for x in n: z.extract(x,'base/s4d')
z2=zipfile.ZipFile('in/box_sync_echo_S5b_1.zip'); m=[x for x in z2.namelist() if x.startswith('out_S5b_1/') and not x.endswith('/')]
for x in m: z2.extract(x,'base/s5b1')
print('BASE_EXTRACTED s4d',len(n),'s5b1',len(m))
PY
  ( cd base && find s4d s5b1 -type f | sort | xargs -d '\n' sha256sum ) > runner/BASE_SHA256SUMS.txt
fi
( cd base && sha256sum -c ../runner/BASE_SHA256SUMS.txt > /dev/null ) || fail base_sums
[ "$(h base/s5b1/out_S5b_1/mockups/styles.css)" = e99b5a806f741242c64a1373ff776d7e47e81fa6cf54407ec6c4f4ae8e5d75f7 ] || fail s5b1_css_sha
echo BASE_FILES=$(wc -l < runner/BASE_SHA256SUMS.txt) S5B1_CSS_OK
if [ ! -d out_S5b_2 ]; then
  cp -r base/s4d out_S5b_2 && find out_S5b_2 -iname '*.pdf' -delete && mkdir -p out_S5b_2/runner && \
  python -c "import zipfile;open('out_S5b_2/runner/text_layer_titles.json','wb').write(zipfile.ZipFile('in/box_sync_echo_S4d.zip').read('runner/text_layer_titles.json'))" && echo OUT_SEEDED || fail seed
else echo OUT_EXISTS; fi
if [ ! -s runner/logs/node_baseline_S5b2.tap ]; then ( cd out_S5b_2 && node --test --test-reporter=tap "tests/**/*.test.mjs" ) > runner/logs/node_baseline_S5b2.tap 2>runner/logs/node_baseline_S5b2.err; fi
echo NODE_BASELINE pass=$(grep -cE '^ok [0-9]+ - ' runner/logs/node_baseline_S5b2.tap) fail=$(grep -cE '^not ok [0-9]+ - ' runner/logs/node_baseline_S5b2.tap)
[ "$(grep -cE '^ok [0-9]+ - ' runner/logs/node_baseline_S5b2.tap)" -ge 20 ] || fail node_baseline_too_low
( cd in && sha256sum BRIEF_ECHO_MERGE_S5b2.md box_sync_echo_S4d.zip box_sync_echo_S5b_1.zip > SHA256SUMS )
sha256sum runner/run_seg_home_s5b2.sh runner/run_s5b2_home.sh runner/_start_s5b2.sh runner/gate_s5b_2.py runner/prompt_S5b2.md runner/BRIEF_SHA.txt runner/BASE_ZIP_SHA.txt runner/BASE_SHA256SUMS.txt runner/logs/node_baseline_S5b2.tap > runner/RUNNER_SHA256SUMS.txt
sha256sum runner/RUNNER_SHA256SUMS.txt runner/prompt_S5b2.md runner/gate_s5b_2.py runner/run_seg_home_s5b2.sh runner/BRIEF_SHA.txt runner/BASE_SHA256SUMS.txt in/SHA256SUMS in/BRIEF_ECHO_MERGE_S5b2.md in/box_sync_echo_S4d.zip in/box_sync_echo_S5b_1.zip > runner/EXPECTED_SHA_S5b2.txt
sha256sum -c runner/EXPECTED_SHA_S5b2.txt > runner/logs/expected_s5b2_verify.txt 2>&1 || fail expected_verify
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s5b2_verify.txt)
python runner/gate_s5b_2.py selftest > runner/logs/gate_selftest_prestart_s5b2.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s5b2.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s5b2.log
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || fail "skill_missing_$s"; echo "SKILL_OK $s"; done
grep -q '"slug": *"gpt-6.1-sol"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
grep -Ei service_tier ~/.codex/config.toml || echo "SERVICE_TIER=default(config 未设；runner 传 -c service_tier=default)"
echo PRESTART_OK

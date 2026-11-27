#!/bin/bash
# S5b-1 启动前：核底座 zip、解 base/、复制 out_S5b_1、生成 BASE_SHA256SUMS / in SHA256SUMS / RUNNER_SHA256SUMS / EXPECTED，门禁自检
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5b
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
if [ -f RUNNING_S5b.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S5b.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S5b; fi
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5b|run_s5b_home' && fail s5b_proc_alive
echo NO_S5b_PROCS
sha256sum -c runner/BASE_ZIP_SHA.txt || fail base_zip_sha
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h in/BRIEF_ECHO_MERGE_S5b.md)" = "$B" ] || fail brief_sha
grep -q "$B" runner/prompt_S5b_1.md || fail prompt_brief_sha
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s5b.sh','runner/run_s5b_home.sh','runner/_start_s5b.sh','runner/wait_header_s5b.sh','runner/prompt_S5b_1.md','runner/gate_s5b_1.py']:
    p=Path(f)
    if not p.exists(): print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
[ $? -eq 0 ] || fail runner_files_missing
chmod +x runner/*.sh; bash -n runner/run_seg_home_s5b.sh || fail runner_syntax
# 底座解包（已存在则核，不覆盖）
if [ ! -d base/out_S5a_r2 ]; then
  python - <<'PY' || exit 1
import zipfile
z=zipfile.ZipFile('in/box_sync_echo_S5a_r2_fin_20261105.zip')
names=[n for n in z.namelist() if n.startswith('out_S5a_r2/')]
for n in names: z.extract(n,'base')
print('BASE_EXTRACTED',len(names))
PY
  ( cd base && find out_S5a_r2 -type f | sort | xargs -d '\n' sha256sum ) > runner/BASE_SHA256SUMS.txt
fi
( cd base && sha256sum -c ../runner/BASE_SHA256SUMS.txt > /dev/null ) || fail base_sums
echo BASE_FILES=$(wc -l < runner/BASE_SHA256SUMS.txt)
# out_S5b_1 初始=base 复制（已有产物则不覆盖，补开走早门跳过逻辑）
if [ ! -d out_S5b_1 ]; then cp -r base/out_S5a_r2 out_S5b_1 && rm -rf out_S5b_1/fin_evidence && rm -f out_S5b_1/EXIT_ECHO_MERGE_S5a_r2.flag && echo OUT_SEEDED; else echo OUT_EXISTS; fi
( cd in && sha256sum BRIEF_ECHO_MERGE_S5b.md box_sync_echo_S5a_r2_fin_20261105.zip > SHA256SUMS )
sha256sum runner/run_seg_home_s5b.sh runner/run_s5b_home.sh runner/_start_s5b.sh runner/gate_s5b_1.py runner/prompt_S5b_1.md runner/BRIEF_SHA.txt runner/BASE_ZIP_SHA.txt runner/BASE_SHA256SUMS.txt > runner/RUNNER_SHA256SUMS.txt
sha256sum runner/RUNNER_SHA256SUMS.txt runner/prompt_S5b_1.md runner/gate_s5b_1.py runner/run_seg_home_s5b.sh runner/BRIEF_SHA.txt runner/BASE_SHA256SUMS.txt in/SHA256SUMS in/BRIEF_ECHO_MERGE_S5b.md in/box_sync_echo_S5a_r2_fin_20261105.zip > runner/EXPECTED_SHA_S5b_1.txt
sha256sum -c runner/EXPECTED_SHA_S5b_1.txt > runner/logs/expected_s5b_1_verify.txt 2>&1 || fail expected_verify
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s5b_1_verify.txt)
python runner/gate_s5b_1.py selftest > runner/logs/gate_selftest_prestart_s5b_1.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s5b_1.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s5b_1.log
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || fail "skill_missing_$s"; echo "SKILL_OK $s"; done
grep -q '"slug": *"gpt-6.1-sol"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
grep -Ei service_tier ~/.codex/config.toml || echo "SERVICE_TIER=default(config 未设；runner 传 -c service_tier=default)"
echo PRESTART_OK

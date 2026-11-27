#!/bin/bash
# S5a r2 启动前：旧产物改 prev_（不覆盖）、核 SHA、写清单、门禁自检
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5a_design
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
if [ -f RUNNING_S5a_r2.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S5a_r2.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S5a_r2; fi
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5a|run_s5a_r2_home' && fail s5a_proc_alive
echo NO_S5a_PROCS
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h in_r2/BRIEF_ECHO_MERGE_S5a_r2.md)" = "$B" ] || fail brief_sha
grep -q "$B" runner/prompt_S5a_r2.md || fail prompt_brief_sha
[ "$(h in_r2/S5a_resp_issues.md)" = c2e3fe61b31c17b74f008cb93e2eb9ebd9f89935e55b9ed3fce7e8f2e4a17eeb ] || fail issues_sha
( cd in && shasum -a 256 -c SHA256SUMS > /dev/null ) || fail in_sums
( cd in_r2 && shasum -a 256 -c SHA256SUMS > /dev/null ) || fail in_r2_sums
# 旧产物改 prev_（不覆盖）
if [ -d out_S5a ]; then [ -e prev_out_S5a_r1 ] && fail prev_out_exists_and_out_S5a_exists; mv out_S5a prev_out_S5a_r1 && echo MOVED out_S5a-prev_out_S5a_r1; fi
[ -d prev_out_S5a_r1 ] || fail prev_out_missing
[ -f box_sync_echo_S5a.zip ] && mv box_sync_echo_S5a.zip prev_box_sync_echo_S5a_r1.zip.bak && echo MOVED_ZIP
[ -f runner/EXIT_runner_echo_S5a.flag ] && mv runner/EXIT_runner_echo_S5a.flag runner/EXIT_runner_echo_S5a_prev_r1.flag && echo MOVED_R1_RUNNER_EXIT
[ -f RUNNING.lock ] && { op=$(sed -n 's/^pid=//p' RUNNING.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail "old_r1_lock_live_$op"; mv RUNNING.lock runner/logs/RUNNING.lock.r1_stale; echo MOVED_R1_LOCK; }
[ -e out_S5a_r2 ] && { [ -n "$(ls -A out_S5a_r2 2>/dev/null)" ] && fail out_S5a_r2_not_empty; }
mkdir -p out_S5a_r2
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s5a_r2.sh','runner/run_s5a_r2_home.sh','runner/_start_s5a_r2.sh','runner/wait_header_s5a_r2.sh','runner/prompt_S5a_r2.md','runner/gate_s5a_r2.py']:
    p=Path(f)
    if not p.exists(): print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
[ $? -eq 0 ] || fail runner_files_missing
chmod +x runner/*.sh
bash -n runner/run_seg_home_s5a_r2.sh || fail runner_syntax
find prev_out_S5a_r1 -type f | sort | xargs -d '\n' sha256sum > runner/PREV_R1_SHA256SUMS.txt
echo PREV_R1_FILES=$(wc -l < runner/PREV_R1_SHA256SUMS.txt)
sha256sum runner/run_seg_home_s5a_r2.sh runner/run_s5a_r2_home.sh runner/_start_s5a_r2.sh runner/gate_s5a_r2.py runner/prompt_S5a_r2.md runner/BRIEF_SHA.txt runner/PREV_R1_SHA256SUMS.txt > runner/RUNNER_SHA256SUMS.txt
sha256sum runner/RUNNER_SHA256SUMS.txt runner/prompt_S5a_r2.md runner/gate_s5a_r2.py runner/run_seg_home_s5a_r2.sh runner/BRIEF_SHA.txt runner/PREV_R1_SHA256SUMS.txt in/SHA256SUMS in_r2/SHA256SUMS in_r2/BRIEF_ECHO_MERGE_S5a_r2.md in_r2/S5a_resp_issues.md in/RULES_AGENTS_s6.md > runner/EXPECTED_SHA_S5a_r2.txt
sha256sum -c runner/EXPECTED_SHA_S5a_r2.txt > runner/logs/expected_s5a_r2_verify.txt 2>&1 || fail expected_verify
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s5a_r2_verify.txt)
python runner/gate_s5a_r2.py selftest > runner/logs/gate_selftest_prestart_s5a_r2.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s5a_r2.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s5a_r2.log
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || fail "skill_missing_$s"; echo "SKILL_OK $s"; done
grep -q '"slug": *"gpt-6-astra"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
grep -Ei service_tier ~/.codex/config.toml || echo "SERVICE_TIER=default(config 未设；runner 传 -c service_tier=default)"
echo PRESTART_OK

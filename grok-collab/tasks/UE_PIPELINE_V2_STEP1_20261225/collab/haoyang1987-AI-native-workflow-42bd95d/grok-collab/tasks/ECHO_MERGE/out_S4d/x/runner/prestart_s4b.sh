#!/bin/bash
# S4b 启动前检查
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_merge; C=/c/Users/Admin/Documents/Codex
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
[ "$(h BRIEF_ECHO_MERGE_S4b.md)" = 8ed20ba158ae738fd2b23ffa0a31d6003a7a013df978bd50e4cbb8b19f140784 ] || fail brief_sha
[ "$(h dist/ECHO_MERGE_S4_v0.1.html)" = 6a1d4aa337d2470ee60be30655b5512ccf391bcbe55f002c09b81de401681c85 ] || fail s4_html_sha
[ "$(h $C/materials_purchased_20261104.zip)" = ac55799214ef82efe6455bf4bb09dc26db88573e6df5be1afb2be3a49d9e66f9 ] || fail materials_zip_sha
n=$(find $C/materials_purchased -type f | wc -l); [ "$n" = 56 ] || fail "materials_count_$n"
[ -f "$C/eng-echo/echo-type/public/wordbooks/kaoyan-outline.json" ] || fail outline_missing
echo "ASSERT_OK brief/s4_html/zip/count56/outline"
if [ -f RUNNING_S4b.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S4b.lock|tr -d '\r'); echo "PC_LOCK_EXISTS pid=$op"; cat RUNNING_S4b.lock; kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S4b; fi
if ps -ef | grep -v grep | grep -qE 'run_seg_home_s4b|echo_S4b'; then ps -ef | grep -v grep | grep -E 'run_seg_home_s4b|echo_S4b'; fail s4b_proc_alive; fi
echo NO_S4b_PROCS
# 严禁误杀其他任务；仅自检存在
for other in echo_s5a_design k2b_v0_2_12 ai_board_s2; do echo "OTHER_DIR_OK $other=$(test -d $C/$other && echo yes || echo no)"; done
for f in EXIT_ECHO_MERGE_S4b.flag runner/EXIT_runner_echo_S4b.flag; do [ -f "$f" ] && echo "OLD_EXIT_PRESENT $f (runner 会改名 prev_)"; done
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s4b.sh','runner/run_s4b_home.sh','runner/_start_s4b.sh','runner/prestart_s4b.sh','runner/wait_header_s4b.sh','runner/prompt_S4b.md','runner/gate_s4b.py']:
    p=Path(f)
    if not p.exists():
        print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
chmod +x runner/run_seg_home_s4b.sh runner/run_s4b_home.sh runner/_start_s4b.sh runner/wait_header_s4b.sh runner/prestart_s4b.sh
python runner/gate_s4b.py matsums write "$D" || fail matsums_write
python runner/gate_s4b.py selftest > runner/logs/gate_selftest_prestart_s4b.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s4b.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s4b.log; grep -c '^SELFTEST OK' runner/logs/gate_selftest_prestart_s4b.log
tmp=$(mktemp)
sha256sum BRIEF_ECHO_MERGE_S4b.md dist/ECHO_MERGE_S4_v0.1.html > "$tmp"
if [ -f runner/INPUTS_SHA256SUMS.txt ]; then grep '  inputs/' runner/INPUTS_SHA256SUMS.txt >> "$tmp" || true; fi
sha256sum runner/s4b_in/AGENTS.md runner/s4b_in/codex-dispatch.SKILL.md runner/prompt_S4b.md runner/gate_s4b.py runner/run_seg_home_s4b.sh runner/run_s4b_home.sh runner/MATERIALS_SHA256SUMS_S4b.txt ../materials_purchased_20261104.zip >> "$tmp"
mv "$tmp" runner/EXPECTED_SHA_S4b.txt
sha256sum -c runner/EXPECTED_SHA_S4b.txt > runner/logs/expected_s4b_verify.txt 2>&1 || { cat runner/logs/expected_s4b_verify.txt; fail expected_verify; }
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s4b_verify.txt) lines=$(wc -l < runner/EXPECTED_SHA_S4b.txt)
python runner/gate_s4b.py matsums check "$D" | tail -2
echo CODEX=$(command -v codex); codex --version 2>&1 | tail -1
grep -q '"slug": *"gpt-6-astra"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
if grep -Eiq '^[[:space:]]*service_tier' ~/.codex/config.toml 2>/dev/null; then echo "NOTE config has service_tier (runner -c service_tier=default overrides)"; grep -Ei service_tier ~/.codex/config.toml || true; else echo "SERVICE_TIER=default(config 未设)"; fi
echo PRESTART_OK

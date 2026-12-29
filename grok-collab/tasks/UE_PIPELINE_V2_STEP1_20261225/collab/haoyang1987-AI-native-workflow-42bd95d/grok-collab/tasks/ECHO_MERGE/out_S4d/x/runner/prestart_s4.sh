#!/bin/bash
# S4 启动前检查：SHA 断言、重建 EXPECTED、资料清单、BOM 反例自检、防重复启动。任何一项不过 exit 非 0，不启动。
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_merge; C=/c/Users/Admin/Documents/Codex
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
[ "$(h BRIEF_ECHO_MERGE_S4.md)" = 48c7bc595d9a9802a79e45c06bf5f34ee09d5669fd2210485059952f89ebd3b6 ] || fail brief_sha
[ "$(h dist/ECHO_MERGE_S3_v0.1.html)" = 488a5936902c8371e955dfce868c8e75106ccd2f9ed739597b1cec1d8e3c6ae0 ] || fail s3_html_sha
grep -q ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b dist/site/build.sha256 || fail s3_site_build
[ "$(h $C/materials_purchased_20261104.zip)" = ac55799214ef82efe6455bf4bb09dc26db88573e6df5be1afb2be3a49d9e66f9 ] || fail materials_zip_sha
n=$(find $C/materials_purchased -type f | wc -l); [ "$n" = 56 ] || fail "materials_count_$n"
echo "ASSERT_OK brief/s3_html/s3_build/zip/count56"
# 防重复启动
if [ -f RUNNING.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING.lock|tr -d '\r'); echo "PC_LOCK_EXISTS pid=$op"; cat RUNNING.lock; kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK; fi
if ps -ef | grep -v grep | grep -qE 'run_seg_home_s4|echo_S4'; then ps -ef | grep -v grep | grep -E 'run_seg_home_s4|echo_S4'; fail s4_proc_alive; fi
echo NO_S4_PROCS
for f in EXIT_ECHO_MERGE_S4.flag runner/EXIT_runner_echo_S4.flag; do [ -f "$f" ] && echo "OLD_EXIT_PRESENT $f (runner 会改名 prev_)"; done
# LF
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s4.sh','runner/run_s4_home.sh','runner/_start_s4.sh','runner/prestart_s4.sh','runner/wait_header_s4.sh','runner/prompt_S4.md','runner/gate_s4.py']:
    p=Path(f); b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
chmod +x runner/run_seg_home_s4.sh runner/run_s4_home.sh runner/_start_s4.sh runner/wait_header_s4.sh
python runner/gate_s4.py matsums write "$D" || fail matsums_write
python runner/gate_s4.py selftest > runner/logs/gate_selftest_prestart_s4.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s4.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s4.log; grep -c '^SELFTEST OK' runner/logs/gate_selftest_prestart_s4.log
tmp=$(mktemp)
sha256sum BRIEF_ECHO_MERGE_S4.md dist/ECHO_MERGE_S3_v0.1.html dist/site/build.sha256 > "$tmp"
grep '  inputs/' runner/INPUTS_SHA256SUMS.txt >> "$tmp" || fail inputs_lines
sha256sum runner/s4_in/AGENTS.md runner/s4_in/codex-dispatch.SKILL.md runner/prompt_S4.md runner/gate_s4.py runner/run_seg_home_s4.sh runner/run_s4_home.sh runner/MATERIALS_SHA256SUMS_S4.txt ../materials_purchased_20261104.zip >> "$tmp"
mv "$tmp" runner/EXPECTED_SHA_S4.txt
sha256sum -c runner/EXPECTED_SHA_S4.txt > runner/logs/expected_s4_verify.txt 2>&1 || { cat runner/logs/expected_s4_verify.txt; fail expected_verify; }
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s4_verify.txt) lines=$(wc -l < runner/EXPECTED_SHA_S4.txt)
python runner/gate_s4.py matsums check "$D" | tail -2
echo CODEX=$(command -v codex); codex --version 2>&1 | tail -1
grep -q '"slug": *"gpt-6-astra"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
grep -Eiq '^[[:space:]]*service_tier' ~/.codex/config.toml && { grep -Ei service_tier ~/.codex/config.toml; fail service_tier_set_in_config; } || echo "SERVICE_TIER=default(config 未设)"
echo PRESTART_OK

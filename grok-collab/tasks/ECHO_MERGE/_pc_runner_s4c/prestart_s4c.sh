#!/bin/bash
# S4c 启动前检查（照抄 prestart_s4b.sh 改名）
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_merge; C=/c/Users/Admin/Documents/Codex
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | cut -c1-64; }
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h BRIEF_ECHO_MERGE_S4c.md)" = "$B" ] || fail brief_s4c_sha
grep -q "$B" runner/prompt_S4c.md || fail prompt_brief_sha
[ "$(h BRIEF_ECHO_MERGE_S4b.md)" = 8ed20ba158ae738fd2b23ffa0a31d6003a7a013df978bd50e4cbb8b19f140784 ] || fail brief_s4b_sha
[ "$(h dist/ECHO_MERGE_S4_v0.1.html)" = 6a1d4aa337d2470ee60be30655b5512ccf391bcbe55f002c09b81de401681c85 ] || fail s4_html_sha
[ "$(h dist/ECHO_MERGE_S4b_v0.1.html)" = c8ac6685841265d6c0f20926f502f83f6fa0dd8a770a1c2c7556412d5fcd7fcb ] || fail s4b_html_sha
[ "$(h box_sync_echo_S4b.zip)" = f36d973199bb71dc77219eb770b2843e334861434de78379a12fd129552ae352 ] || fail s4b_zip_sha
[ "$(h $C/materials_purchased_20261104.zip)" = ac55799214ef82efe6455bf4bb09dc26db88573e6df5be1afb2be3a49d9e66f9 ] || fail materials_zip_sha
n=$(find $C/materials_purchased -type f | wc -l); [ "$n" = 56 ] || fail "materials_count_$n"
[ "$(h runner/s4c_in/S4b_wordbank_topic_check.md)" = 3f88bd0b89b9d176705bf0b12ac90927c471231d12a08f0eb12a21ea4b519c2c ] || fail diag_sha
[ -f out/s4b_words.json ] && [ -f out/s4b_comics.json ] || fail s4b_out_missing
[ -f dist/ECHO_MERGE_S4c_v0.1.html ] && fail s4c_html_already_exists
echo "ASSERT_OK brief_s4c/brief_s4b/s4_html/s4b_html/s4b_zip/materials_zip/count56/diag"
if [ -f RUNNING_S4c.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S4c.lock|tr -d '\r'); echo "PC_LOCK_EXISTS pid=$op"; cat RUNNING_S4c.lock; kill -0 "${op:-0}" 2>/dev/null && fail "lock_live_pid_$op"; echo PC_LOCK_STALE; else echo NO_PC_LOCK_S4c; fi
if ps -ef | grep -v grep | grep -qE 'run_seg_home_s4c|run_s4c_home'; then ps -ef | grep -v grep | grep -E 'run_seg_home_s4c|run_s4c_home'; fail s4c_proc_alive; fi
echo NO_S4c_PROCS
for f in EXIT_ECHO_MERGE_S4c.flag runner/EXIT_runner_echo_S4c.flag; do [ -f "$f" ] && echo "OLD_EXIT_PRESENT $f (runner 会改名 prev_)"; done
python - <<'PY'
from pathlib import Path
for f in ['runner/run_seg_home_s4c.sh','runner/run_s4c_home.sh','runner/_start_s4c.sh','runner/prestart_s4c.sh','runner/wait_header_s4c.sh','runner/fin_only_s4c.sh','runner/prompt_S4c.md','runner/gate_s4c.py']:
    p=Path(f)
    if not p.exists(): print('MISSING', f); raise SystemExit(1)
    b=p.read_bytes()
    if b'\r' in b: p.write_bytes(b.replace(b'\r\n',b'\n')); print('LF_FIXED',f)
PY
[ $? -eq 0 ] || fail runner_files_missing
chmod +x runner/*.sh
bash -n runner/run_seg_home_s4c.sh || fail runner_syntax
python runner/gate_s4c.py matsums write "$D" || fail matsums_write
python runner/gate_s4c.py frozen write "$D" || fail frozen_write
python runner/gate_s4c.py selftest > runner/logs/gate_selftest_prestart_s4c.log 2>&1 || { cat runner/logs/gate_selftest_prestart_s4c.log; fail gate_selftest; }
tail -1 runner/logs/gate_selftest_prestart_s4c.log; grep -c '^SELFTEST OK' runner/logs/gate_selftest_prestart_s4c.log
sha256sum BRIEF_ECHO_MERGE_S4c.md BRIEF_ECHO_MERGE_S4b.md dist/ECHO_MERGE_S4_v0.1.html dist/ECHO_MERGE_S4b_v0.1.html box_sync_echo_S4b.zip out/s4b_words.json out/s4b_comics.json \
  runner/s4c_in/AGENTS_s6.md runner/s4c_in/codex-dispatch.SKILL.md runner/s4c_in/S4b_wordbank_topic_check.md runner/prompt_S4c.md runner/gate_s4c.py runner/run_seg_home_s4c.sh runner/run_s4c_home.sh \
  runner/MATERIALS_SHA256SUMS_S4c.txt runner/FROZEN_SHA_S4c.txt runner/INPUTS_SHA256SUMS.txt ../materials_purchased_20261104.zip > runner/EXPECTED_SHA_S4c.txt.tmp && mv runner/EXPECTED_SHA_S4c.txt.tmp runner/EXPECTED_SHA_S4c.txt
sha256sum -c runner/EXPECTED_SHA_S4c.txt > runner/logs/expected_s4c_verify.txt 2>&1 || { cat runner/logs/expected_s4c_verify.txt; fail expected_verify; }
echo EXPECTED_OK=$(grep -c ': OK' runner/logs/expected_s4c_verify.txt) lines=$(wc -l < runner/EXPECTED_SHA_S4c.txt)
( shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt > /dev/null 2>&1 ) && echo INPUTS_OK || fail inputs_sums
python runner/gate_s4c.py matsums check "$D" | tail -2
python runner/gate_s4c.py frozen check "$D" | tail -2
echo CODEX=$(command -v codex); codex --version 2>&1 | tail -1
grep -q '"slug": *"gpt-6-astra"' ~/.codex/models_cache.json && echo MODEL_IN_CACHE || fail model_not_in_cache
if grep -Eiq '^[[:space:]]*service_tier' ~/.codex/config.toml 2>/dev/null; then echo "NOTE config has service_tier:"; grep -Ei service_tier ~/.codex/config.toml; else echo "SERVICE_TIER=default(config 未设)"; fi
echo PRESTART_OK

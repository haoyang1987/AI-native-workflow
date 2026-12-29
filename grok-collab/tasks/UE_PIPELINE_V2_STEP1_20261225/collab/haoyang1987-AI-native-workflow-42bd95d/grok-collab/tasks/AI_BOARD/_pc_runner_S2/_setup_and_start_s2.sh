#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_ai_board_s2.tgz"; D="$ROOT/ai_board_s2"
if [ -e "$D" ]; then echo "REFUSE: $D already exists (will not overwrite). Abort."; exit 3; fi
echo "TGZ_SHA $(shasum -a 256 "$TGZ" | cut -c1-64)"
mkdir -p "$D" && tar -xzf "$TGZ" -C "$D" && echo "UNPACKED into $D"
mkdir -p "$D/runner/logs" "$D/out_S2"
python "$D/runner/gate_s2.py" selftest > "$D/runner/logs/gate_selftest_prestart.log" 2>&1; rc=$?
echo "PRE_SELFTEST_RC=$rc"; tail -2 "$D/runner/logs/gate_selftest_prestart.log"
[ $rc -ne 0 ] && { echo "ABORT gate selftest fail"; exit 2; }
( cd "$D" && shasum -a 256 -c runner/EXPECTED_SHA.txt ) > "$D/runner/logs/preflight_expected_prestart.log" 2>&1 || { echo "ABORT sha"; cat "$D/runner/logs/preflight_expected_prestart.log" | grep -v ': OK'; exit 4; }
echo "PRE_SHA_OK $(grep -c ': OK' "$D/runner/logs/preflight_expected_prestart.log") files"
bash "$D/runner/_start_s2.sh"
sleep 8
echo "=== early runner log ==="; cat "$D/runner/logs/ai_board_s2.runner.log" 2>/dev/null
echo "=== nohup ==="; cat "$D/runner/logs/ai_board_s2.nohup.out" 2>/dev/null
[ -f "$D/RUNNING.lock" ] && { echo "=== LOCK ==="; cat "$D/RUNNING.lock"; }

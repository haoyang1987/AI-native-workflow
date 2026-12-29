#!/bin/bash
set -euo pipefail
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"
TGZ="$ROOT/_staging_ai_board_s1r2.tgz"
D="$ROOT/ai_board_s1r2"
if [ -d "$D" ]; then
  echo "REFUSE: $D already exists (will not overwrite). Abort."
  exit 3
fi
mkdir -p "$D"
tar -xzf "$TGZ" -C "$D"
echo "UNPACKED into $D"
mkdir -p "$D/runner/logs" "$D/out_S1r2"
ls -la "$D" "$D/in" "$D/runner" | head -80
python "$D/runner/gate_s1r2.py" selftest > "$D/runner/logs/gate_selftest_prestart.log" 2>&1
rc=$?
echo "PRE_SELFTEST_RC=$rc"
tail -8 "$D/runner/logs/gate_selftest_prestart.log"
if [ $rc -ne 0 ]; then echo "ABORT gate selftest fail"; exit 2; fi
( cd "$D" && shasum -a 256 -c runner/EXPECTED_SHA.txt ) | tee "$D/runner/logs/preflight_expected_prestart.log"
bash "$D/runner/_start_s1r2.sh"
sleep 2
echo "=== wrapper pid ==="
cat "$D/runner/logs/ai_board_s1r2.wrapper.pid"
echo "=== early nohup ==="
cat "$D/runner/logs/ai_board_s1r2.nohup.out" 2>/dev/null || true
sleep 5
echo "=== early runner log ==="
if [ -f "$D/runner/logs/ai_board_s1r2.runner.log" ]; then
  head -60 "$D/runner/logs/ai_board_s1r2.runner.log"
else
  echo "runner.log not yet"
fi
if [ -f "$D/RUNNING.lock" ]; then echo "=== LOCK ==="; cat "$D/RUNNING.lock"; fi

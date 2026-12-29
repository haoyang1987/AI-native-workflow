#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/ai_board_s2"
cd "$D" || exit 1
mkdir -p runner/logs
if [ -f "$D/RUNNING.lock" ]; then op=$(sed -n 's/^pid=//p' "$D/RUNNING.lock"|tr -d '\r'); if kill -0 "${op:-0}" 2>/dev/null; then echo "ALREADY_RUNNING pid=$op"; exit 9; fi; fi
nohup /bin/bash "$D/runner/run_seg_home_s2.sh" \
  "$D" "ai_board_s2" "gpt-6-astra" "max" \
  "runner/prompt_ai_board_s2.md" "runner/EXPECTED_SHA.txt" \
  "out_S2/EXIT_AI_BOARD_S2.flag" \
  > "$D/runner/logs/ai_board_s2.nohup.out" 2>&1 < /dev/null &
echo $! > "$D/runner/logs/ai_board_s2.wrapper.pid"
echo STARTED_PID=$(cat "$D/runner/logs/ai_board_s2.wrapper.pid") WINPID=$(cat /proc/$(cat "$D/runner/logs/ai_board_s2.wrapper.pid")/winpid 2>/dev/null) $(date '+%Y-%m-%dT%H:%M:%S+08:00')

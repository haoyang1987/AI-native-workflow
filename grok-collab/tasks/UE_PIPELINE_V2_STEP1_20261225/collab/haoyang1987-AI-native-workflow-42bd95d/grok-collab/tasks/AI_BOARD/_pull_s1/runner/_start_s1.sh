#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/ai_board_s1"
cd "$D" || exit 1
mkdir -p runner/logs
if [ -f "$D/RUNNING.lock" ]; then op=$(sed -n 's/^pid=//p' "$D/RUNNING.lock"|tr -d '\r'); if kill -0 "${op:-0}" 2>/dev/null; then echo "ALREADY_RUNNING pid=$op"; exit 9; fi; fi
nohup /bin/bash "$D/runner/run_seg_home.sh" \
  "$D" "ai_board_s1" "gpt-6-astra" "max" \
  "runner/prompt_ai_board_s1.md" "runner/EXPECTED_SHA.txt" \
  "out_S1/EXIT_AI_BOARD_S1.flag" "s1" \
  > "$D/runner/logs/ai_board_s1.nohup.out" 2>&1 < /dev/null &
echo $! > "$D/runner/logs/ai_board_s1.wrapper.pid"
echo STARTED_PID=$(cat "$D/runner/logs/ai_board_s1.wrapper.pid") $(date '+%Y-%m-%dT%H:%M:%S+08:00')

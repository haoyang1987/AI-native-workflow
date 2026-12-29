#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/echo_s5a_design"
cd "$D" || exit 1
mkdir -p runner/logs
if [ -f "$D/RUNNING.lock" ]; then op=$(sed -n 's/^pid=//p' "$D/RUNNING.lock"|tr -d '\r'); if kill -0 "${op:-0}" 2>/dev/null; then echo "ALREADY_RUNNING pid=$op"; exit 9; fi; fi
if ps -ef | grep -v grep | grep -q run_seg_home_s5a; then echo ALREADY_RUNNING_PROC; exit 9; fi
nohup /bin/bash "$D/runner/run_seg_home_s5a.sh" \
  "$D" "echo_S5a" "gpt-6-astra" "max" \
  "runner/prompt_S5a.md" "runner/EXPECTED_SHA_S5a.txt" \
  "out_S5a/EXIT_ECHO_MERGE_S5a.flag" \
  > "$D/runner/logs/echo_S5a.nohup.out" 2>&1 < /dev/null &
echo $! > "$D/runner/logs/echo_S5a.wrapper.pid"
echo STARTED_PID=$(cat "$D/runner/logs/echo_S5a.wrapper.pid") WINPID=$(cat /proc/$(cat "$D/runner/logs/echo_S5a.wrapper.pid")/winpid 2>/dev/null) $(date '+%Y-%m-%dT%H:%M:%S+08:00')

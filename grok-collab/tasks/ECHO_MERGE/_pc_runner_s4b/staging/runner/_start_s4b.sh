#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/echo_merge"
cd "$D" || exit 1
mkdir -p runner/logs
if [ -f "$D/RUNNING_S4b.lock" ]; then op=$(sed -n 's/^pid=//p' "$D/RUNNING_S4b.lock"|tr -d '\r'); if kill -0 "${op:-0}" 2>/dev/null; then echo "ALREADY_RUNNING pid=$op"; exit 9; fi; fi
if ps -ef | grep -v grep | grep -qE 'run_seg_home_s4b|run_s4b_home'; then echo ALREADY_RUNNING_PROC; exit 9; fi
nohup /bin/bash "$D/runner/run_s4b_home.sh" > "$D/runner/logs/s4b_home.nohup.out" 2>&1 < /dev/null &
echo $! > "$D/runner/logs/s4b_home.wrapper.pid"
echo STARTED_PID=$(cat "$D/runner/logs/s4b_home.wrapper.pid") $(date '+%Y-%m-%dT%H:%M:%S+08:00')

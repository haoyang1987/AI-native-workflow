#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/echo_merge"
cd "$D" || exit 1
mkdir -p runner/logs
nohup /bin/bash "$D/runner/run_s1b_home.sh" > "$D/runner/logs/s1b_home.nohup.out" 2>&1 &
echo $! > "$D/runner/logs/s1b_home.wrapper.pid"
echo STARTED_PID=$(cat "$D/runner/logs/s1b_home.wrapper.pid")
sleep 2
ps -p $(cat "$D/runner/logs/s1b_home.wrapper.pid") -o pid,etime,command || true
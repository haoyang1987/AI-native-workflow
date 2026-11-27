#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/echo_merge"; X="/c/Users/Admin/Documents/Codex/_runner_exec/echo_S4c"
cd "$D" || exit 1
mkdir -p runner/logs "$X"
if [ -f "$D/RUNNING_S4c.lock" ]; then op=$(sed -n 's/^pid=//p' "$D/RUNNING_S4c.lock"|tr -d '\r'); if kill -0 "${op:-0}" 2>/dev/null; then echo "ALREADY_RUNNING pid=$op"; exit 9; fi; fi
if ps -ef | grep -v grep | grep -qE 'run_seg_home_s4c|run_s4c_home'; then echo ALREADY_RUNNING_PROC; exit 9; fi
cp -f runner/run_seg_home_s4c.sh runner/gate_s4c.py "$X/" && chmod +x "$X/run_seg_home_s4c.sh"
echo "EXEC_COPY $(sha256sum "$X/run_seg_home_s4c.sh" | cut -c1-16) $(sha256sum "$X/gate_s4c.py" | cut -c1-16)"
nohup /bin/bash "$D/runner/run_s4c_home.sh" > "$D/runner/logs/s4c_home.nohup.out" 2>&1 < /dev/null &
WP=$!; disown $WP 2>/dev/null
echo $WP > "$D/runner/logs/s4c_home.wrapper.pid"
echo STARTED_PID=$WP WINPID=$(cat /proc/$WP/winpid 2>/dev/null) $(date '+%Y-%m-%dT%H:%M:%S+08:00')

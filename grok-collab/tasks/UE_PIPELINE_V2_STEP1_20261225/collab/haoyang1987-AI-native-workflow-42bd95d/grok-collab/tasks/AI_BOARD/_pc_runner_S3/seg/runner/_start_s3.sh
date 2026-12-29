#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/ai_board_s3"; X="/c/Users/Admin/Documents/Codex/_runner_exec/ai_board_S3"
cd "$D" || exit 1
mkdir -p runner/logs "$X"
if [ -f "$D/RUNNING_AI_BOARD_S3.lock" ]; then op=$(sed -n 's/^pid=//p' "$D/RUNNING_AI_BOARD_S3.lock"|tr -d '\r'); if kill -0 "${op:-0}" 2>/dev/null; then echo "ALREADY_RUNNING pid=$op"; exit 9; fi; fi
# 拒碰 ECHO
for alien in /c/Users/Admin/Documents/Codex/echo_merge/RUNNING_S4c.lock /c/Users/Admin/Documents/Codex/echo_s5a_design/RUNNING_S5a_r2.lock; do
  [ -f "$alien" ] && echo "NOTE leave alone $alien"
done
if ps -ef | grep -v grep | grep -qE 'run_seg_home_s3|run_s3_home'; then echo ALREADY_RUNNING_PROC; exit 9; fi
cp -f runner/run_seg_home_s3.sh runner/gate_s3.py "$X/" && cp -f in/render_cards.py "$X/render_cards.py" && chmod +x "$X/run_seg_home_s3.sh"
echo "EXEC_COPY $(sha256sum "$X/run_seg_home_s3.sh" | cut -c1-16) $(sha256sum "$X/gate_s3.py" | cut -c1-16)"
nohup /bin/bash "$D/runner/run_s3_home.sh" > "$D/runner/logs/s3_home.nohup.out" 2>&1 < /dev/null &
WP=$!; disown $WP 2>/dev/null
echo $WP > "$D/runner/logs/s3_home.wrapper.pid"
echo STARTED_PID=$WP WINPID=$(cat /proc/$WP/winpid 2>/dev/null) $(date '+%Y-%m-%dT%H:%M:%S+08:00')

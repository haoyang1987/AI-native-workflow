#!/bin/bash
export PATH="/usr/bin:/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge; cd "$D"
R=runner/logs/echo_S4b.runner.log; WPID=$(cat runner/logs/s4b_home.wrapper.pid 2>/dev/null)
echo WRAPPER_PID=$WPID
for i in $(seq 1 40); do
  if [ -f "$R" ] && grep -q 'HEADER r' "$R"; then echo HEADER_SEEN; break; fi
  if [ -f "$R" ] && grep -qE 'EXIT FAIL|PREFLIGHT_SHA FAIL|GATE_SELFTEST FAIL|RETRYABLE capacity|REJECT' "$R"; then echo EARLY_EVENT; break; fi
  kill -0 "$WPID" 2>/dev/null || { echo WRAPPER_DEAD; break; }
  sleep 15
done
echo "=== runner.log"; cat "$R" 2>/dev/null
echo "=== lock"; cat RUNNING_S4b.lock 2>/dev/null
echo "=== nohup"; cat runner/logs/s4b_home.nohup.out 2>/dev/null
echo "=== err head"; head -c 2000 runner/logs/codex_echo_S4b.err.log 2>/dev/null; echo
echo "=== procs"; ps -ef | grep -v grep | grep -E 'run_seg_home_s4b|run_s4b_home|echo_S4b' || true
echo WAIT_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

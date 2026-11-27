#!/bin/bash
export PATH="/usr/bin:/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_s5a_design; cd "$D"
R=runner/logs/echo_S5a.runner.log; WPID=$(cat runner/logs/echo_S5a.wrapper.pid 2>/dev/null)
echo WRAPPER_PID=$WPID
for i in $(seq 1 24); do
  if [ -f "$R" ] && grep -q 'HEADER r' "$R"; then echo HEADER_SEEN; break; fi
  if [ -f "$R" ] && grep -qE 'EXIT FAIL|PREFLIGHT|GATE_SELFTEST FAIL|RETRYABLE capacity' "$R" && grep -qE 'FAIL|RETRYABLE' "$R"; then echo EARLY_EVENT; break; fi
  kill -0 "$WPID" 2>/dev/null || { echo WRAPPER_DEAD; break; }
  sleep 15
done
echo "=== runner.log"; cat "$R" 2>/dev/null
echo "=== lock"; cat RUNNING.lock 2>/dev/null
echo "=== nohup"; cat runner/logs/echo_S5a.nohup.out 2>/dev/null
echo "=== err head"; head -c 1500 runner/logs/codex_echo_S5a.err.log 2>/dev/null; echo
echo "=== procs"; ps -ef | grep -v grep | grep -E 'run_seg_home_s5a|echo_s5a_design'
echo WAIT_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

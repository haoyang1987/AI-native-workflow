#!/bin/bash
export PATH="/usr/bin:/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
WPID=$(cat runner/logs/s3_home.wrapper.pid 2>/dev/null || echo missing)
echo WRAPPER_PID=$WPID
for i in $(seq 1 40); do
  echo "--- poll $i $(date '+%Y-%m-%d %H:%M:%S %z') ---"
  if [ -f RUNNING.lock ]; then echo LOCK:; cat RUNNING.lock; fi
  ls -lt runner/logs | head -20
  for f in runner/logs/s3_home.nohup.out runner/logs/*echo_S3* runner/logs/*S3*; do
    [ -f "$f" ] || continue
    echo "FILE $f"
    tail -n 40 "$f" 2>/dev/null
  done
  err=$(ls -1t runner/logs/*echo_S3*.err 2>/dev/null | head -1)
  rlog=$(ls -1t runner/logs/*echo_S3*.log 2>/dev/null | head -1)
  if [ -n "$err" ]; then echo ERRFILE=$err; tail -n 60 "$err"; fi
  if [ -n "$rlog" ]; then echo RLOG=$rlog; grep -E 'HEADER|PREFLIGHT|EXIT|FAIL|session|model=' "$rlog" | tail -40; fi
  if [ -n "$rlog" ] && grep -q 'HEADER r' "$rlog"; then
    echo HEADER_SEEN_IN_RLOG
    grep -E 'HEADER|PREFLIGHT|session' "$rlog"
    break
  fi
  if [ -n "$rlog" ] && grep -q 'PREFLIGHT_SHA FAIL\|Fin FAIL\|EXIT FAIL' "$rlog"; then
    echo EARLY_FAIL
    cat "$rlog"
    break
  fi
  if ! kill -0 "$WPID" 2>/dev/null; then
    echo WRAPPER_DEAD
    cat runner/logs/s3_home.nohup.out 2>/dev/null || true
    ls -lt runner/logs | head -30
    break
  fi
  sleep 6
done
echo WAIT_DONE

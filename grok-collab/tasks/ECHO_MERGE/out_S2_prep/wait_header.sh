#!/bin/bash
export PATH="/usr/bin:/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
WPID=$(cat runner/logs/s2_home.wrapper.pid 2>/dev/null || echo missing)
echo WRAPPER_PID=$WPID
# wait up to ~180s for HEADER
for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30; do
  echo "--- poll $i $(date '+%Y-%m-%d %H:%M:%S %z') ---"
  if [ -f RUNNING.lock ]; then echo LOCK:; cat RUNNING.lock; fi
  ls -lt runner/logs | head -20
  # find newest S2 related logs
  for f in runner/logs/s2_home.nohup.out runner/logs/*echo_S2* runner/logs/*S2*; do
    [ -f "$f" ] || continue
    echo "FILE $f"
    tail -n 40 "$f" 2>/dev/null
  done
  # also search HEADER in logs
  if grep -R "HEADER" runner/logs/*echo_S2* runner/logs/s2_home.nohup.out 2>/dev/null | tail -5; then
    :
  fi
  if grep -R "HEADER r" runner/logs 2>/dev/null | grep -i echo_S2 | tail -5; then
    echo FOUND_HEADER_CANDIDATE
  fi
  # check err logs specifically - run_seg names them
  err=$(ls -1t runner/logs/*echo_S2*.err 2>/dev/null | head -1)
  rlog=$(ls -1t runner/logs/*echo_S2*.log 2>/dev/null | head -1)
  if [ -n "$err" ]; then echo ERRFILE=$err; tail -n 60 "$err"; fi
  if [ -n "$rlog" ]; then echo RLOG=$rlog; grep -E 'HEADER|PREFLIGHT|EXIT|FAIL|session|model=' "$rlog" | tail -30; fi
  if grep -R "HEADER r" runner/logs 2>/dev/null | grep -E 'echo_S2|s2_home' >/tmp/hdr_s2.txt 2>/dev/null; then
    if grep -q 'model=gpt-6-astra' /tmp/hdr_s2.txt 2>/dev/null || grep -q 'HEADER r' "$rlog" 2>/dev/null; then
      echo HEADER_SEEN
      grep -E 'HEADER' "$rlog" 2>/dev/null
      break
    fi
  fi
  if [ -n "$rlog" ] && grep -q 'HEADER r' "$rlog"; then
    echo HEADER_SEEN_IN_RLOG
    grep -E 'HEADER|PREFLIGHT|session' "$rlog"
    break
  fi
  # fail fast if preflight failed
  if [ -n "$rlog" ] && grep -q 'PREFLIGHT_SHA FAIL\|Fin FAIL\|EXIT FAIL' "$rlog"; then
    echo EARLY_FAIL
    cat "$rlog"
    break
  fi
  # check if wrapper still alive
  if ! kill -0 "$WPID" 2>/dev/null; then
    echo WRAPPER_DEAD
    # dump nohup
    cat runner/logs/s2_home.nohup.out 2>/dev/null || true
    ls -lt runner/logs | head -30
    # still try last logs
    rlog=$(ls -1t runner/logs/*echo_S2* 2>/dev/null | head -5)
    echo FILES=$rlog
    break
  fi
  sleep 6
done
echo WAIT_DONE

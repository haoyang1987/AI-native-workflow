#!/usr/bin/env bash
set +e
SEG="/c/Users/Admin/Documents/Codex/echo_merge"
R="$SEG/runner"
echo "=== NOW ==="
date "+%Y-%m-%d %H:%M:%S %z"
echo "=== PC LOCK ==="
if [ -f "$SEG/RUNNING_S4b.lock" ]; then cat "$SEG/RUNNING_S4b.lock"; else echo "NO_PC_LOCK"; fi
echo
echo "=== CODEX EXIT ==="
if [ -f "$SEG/EXIT_ECHO_MERGE_S4b.flag" ]; then cat "$SEG/EXIT_ECHO_MERGE_S4b.flag"; else echo "NO_CODEX_EXIT"; fi
echo
echo "=== RUNNER EXIT ==="
if [ -f "$R/EXIT_runner_echo_S4b.flag" ]; then cat "$R/EXIT_runner_echo_S4b.flag"; else echo "NO_RUNNER_EXIT"; fi
echo
echo "=== PIDS ==="
for f in "$R/logs/s4b_home.wrapper.pid" "$R/logs/codex_echo_S4b.pid"; do
  echo "-- $f"
  if [ -f "$f" ]; then cat "$f"; else echo missing; fi
done
echo
echo "=== kill -0 ==="
kill -0 12240 2>/dev/null && echo wrapper_12240=alive || echo wrapper_12240=dead
kill -0 12283 2>/dev/null && echo codex_12283=alive || echo codex_12283=dead
if [ -f "$R/logs/s4b_home.wrapper.pid" ]; then
  WP=$(tr -d " \r\n" < "$R/logs/s4b_home.wrapper.pid")
  kill -0 "$WP" 2>/dev/null && echo "wrapper_pidfile_${WP}=alive" || echo "wrapper_pidfile_${WP}=dead"
fi
if [ -f "$R/logs/codex_echo_S4b.pid" ]; then
  CP=$(tr -d " \r\n" < "$R/logs/codex_echo_S4b.pid")
  kill -0 "$CP" 2>/dev/null && echo "codex_pidfile_${CP}=alive" || echo "codex_pidfile_${CP}=dead"
fi
echo
echo "=== ZIP ==="
ls -la "$SEG/box_sync_echo_S4b.zip" 2>/dev/null || echo no_zip
echo
echo "=== STATUS if any ==="
ls -la "$SEG"/STATUS*S4b* "$SEG"/STATUS_ECHO_MERGE_S4b* 2>/dev/null || echo no_status
echo
echo "=== RUNNER LOG TAIL ==="
if [ -f "$R/logs/echo_S4b.runner.log" ]; then
  tail -n 100 "$R/logs/echo_S4b.runner.log"
else
  echo NO_LOG
fi
echo
echo "=== KEY GREP ==="
if [ -f "$R/logs/echo_S4b.runner.log" ]; then
  grep -E "ATTEMPT_END|RETRYABLE capacity|WAIT 600s|EXIT|ASK|HEADER|ALL_DONE|BLOCKED_capacity|FAIL echo|PASS echo|capacity #" "$R/logs/echo_S4b.runner.log" | tail -n 80
fi

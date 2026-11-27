#!/bin/bash
BASE='/c/Users/Admin/Documents/Codex/echo_merge'
echo '=== PROCESS ==='
kill -0 2407 2>/dev/null && echo 'wrapper_bash 2407 ALIVE' || echo 'wrapper_bash 2407 DEAD'
kill -0 9632 2>/dev/null && echo 'codex_bash 9632 ALIVE' || echo 'codex_bash 9632 DEAD'
powershell.exe -NoProfile -Command "try { Get-Process -Id 20900 | Select-Object Id,ProcessName | Format-List } catch { 'PID 20900 DEAD' }"
powershell.exe -NoProfile -Command "try { Get-Process -Id 9632 | Select-Object Id,ProcessName | Format-List } catch { 'PID 9632 DEAD' }"
echo '=== RUNNER LOG TAIL ==='
tail -n 50 "$BASE/runner/logs/echo_S4.runner.log"
echo '=== CAPACITY LINES ==='
grep -E 'ATTEMPT_END|RETRYABLE|WAIT 600|HEADER |capacity|CAPACITY|EXIT' "$BASE/runner/logs/echo_S4.runner.log" | tail -n 25
echo '=== RUNNER STATUS HEAD ==='
head -n 40 "$BASE/runner/STATUS_runner_echo_S4.md" 2>/dev/null || echo 'no STATUS'
echo '=== EPOCH NOW ==='
date +%s
echo '=== HEARTBEAT AGE ==='
HB=$(grep '^heartbeat_epoch=' "$BASE/RUNNING.lock" | cut -d= -f2)
NOW=$(date +%s)
echo "heartbeat_epoch=$HB now=$NOW age_sec=$((NOW-HB))"

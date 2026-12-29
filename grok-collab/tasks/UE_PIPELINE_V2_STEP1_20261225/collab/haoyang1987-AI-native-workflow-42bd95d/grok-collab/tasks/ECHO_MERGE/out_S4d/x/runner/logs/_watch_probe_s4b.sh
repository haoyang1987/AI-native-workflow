#!/bin/bash
BASE=/c/Users/Admin/Documents/Codex/echo_merge
WPIDF=$BASE/runner/logs/s4b_home.wrapper.pid
CPIDF=$BASE/runner/logs/codex_echo_S4b.pid
echo === WRAPPER ===
if [ -f "$WPIDF" ]; then WPID=$(tr -d '\r\n' < "$WPIDF"); echo wrapper_pid=$WPID; if kill -0 "$WPID" 2>/dev/null; then echo wrapper_alive=1; ps -p "$WPID" -o pid,ppid,cmd 2>/dev/null || true; else echo wrapper_alive=0; fi; else echo NO_WRAPPER_PID; fi
echo === CODEX ===
if [ -f "$CPIDF" ]; then CPID=$(tr -d '\r\n' < "$CPIDF"); echo codex_pid=$CPID; if kill -0 "$CPID" 2>/dev/null; then echo codex_alive=1; ps -p "$CPID" -o pid,ppid,cmd 2>/dev/null || true; else echo codex_alive=0; fi; else echo NO_CODEX_PID; fi
echo === RELATED ===
ps aux 2>/dev/null | grep -E 'echo_S4b|run_seg_home_s4b|run_s4b_home|codex.*S4b' | grep -v grep || echo NO_RELATED_PS
echo === HEARTBEAT_AGE ===
HB=$(grep -E '^heartbeat_epoch=' "$BASE/RUNNING_S4b.lock" 2>/dev/null | cut -d= -f2 | tr -d '\r')
NOW=$(date +%s)
if [ -n "$HB" ]; then echo heartbeat_epoch=$HB now=$NOW age_s=$((NOW-HB)); else echo NO_HB; fi
echo === CAPACITY ===
grep -E 'capacity|RETRYABLE|WAIT 600|ATTEMPT_END|EXIT|ALL_DONE|ASK' "$BASE/runner/logs/echo_S4b.runner.log" 2>/dev/null | tail -n 20 || echo NO_CAP_LINES
echo === NOW ===
date '+%Y-%m-%d %H:%M:%S %z'

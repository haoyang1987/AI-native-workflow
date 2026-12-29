#!/bin/bash
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D" || exit 1
echo "=== lock ==="
cat RUNNING_S4b.lock 2>/dev/null
echo "=== wrapper pid file ==="
cat runner/logs/s4b_home.wrapper.pid 2>/dev/null
echo "=== runner.log ==="
cat runner/logs/echo_S4b.runner.log 2>/dev/null
echo "=== session file ==="
cat runner/logs/session_echo_S4b.txt 2>/dev/null
echo "=== nohup ==="
cat runner/logs/s4b_home.nohup.out 2>/dev/null
echo "=== err head ==="
head -c 2500 runner/logs/codex_echo_S4b.err.log 2>/dev/null; echo
echo "=== procs ==="
ps -ef | grep -v grep | grep -E 'run_seg_home_s4b|run_s4b_home|echo_S4b|codex' | head -30
echo "=== BRIEF sha ==="
sha256sum BRIEF_ECHO_MERGE_S4b.md 2>/dev/null
echo "=== k2b lock still ==="
ls -la /c/Users/Admin/Documents/Codex/k2b_v0_2_12/RUNNING.lock 2>/dev/null
echo DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

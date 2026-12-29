#!/usr/bin/env bash
set +e
SEG="/c/Users/Admin/Documents/Codex/echo_merge"
R="$SEG/runner"
echo "=== NOW ==="; date "+%Y-%m-%d %H:%M:%S %z"
echo "=== runner log wc/mtime/tail ==="
ls -la "$R/logs/echo_S4b.runner.log"
wc -l "$R/logs/echo_S4b.runner.log"
tail -n 25 "$R/logs/echo_S4b.runner.log"
echo
echo "=== gate_full / node_test / STATUS_runner ==="
ls -la "$R/logs/gate_full_echo_S4b.log" "$R/logs/node_test_after_echo_S4b.txt" "$R/STATUS_runner_echo_S4b.md" 2>&1
echo "--- gate_full ---"
tail -n 40 "$R/logs/gate_full_echo_S4b.log" 2>/dev/null || echo NO_GATE_FULL
echo "--- node_test ---"
tail -n 30 "$R/logs/node_test_after_echo_S4b.txt" 2>/dev/null || echo NO_NODE_TEST
echo "--- STATUS_runner ---"
cat "$R/STATUS_runner_echo_S4b.md" 2>/dev/null || echo NO_STATUS_RUNNER
echo
echo "=== EXIT runner mtime/content first line ==="
ls -la "$R/EXIT_runner_echo_S4b.flag" "$SEG/EXIT_ECHO_MERGE_S4b.flag" 2>&1
head -1 "$R/EXIT_runner_echo_S4b.flag"
head -1 "$SEG/EXIT_ECHO_MERGE_S4b.flag"
echo
echo "=== zip? ==="
ls -la "$SEG/box_sync_echo_S4b.zip" 2>&1 || echo no
echo
echo "=== process tree for bash/node/python/codex ==="
# Git Bash ps
ps -ef 2>/dev/null | head -5
ps -ef 2>/dev/null | grep -E 'bash|node|python|codex|gate_s4b|run_seg' | grep -v grep | head -40
echo "--- powershell Get-CimInstance ---"
powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'bash|node|python|codex' } | Select-Object ProcessId,ParentProcessId,Name,CommandLine | Format-List" 2>/dev/null | head -120
echo
echo "=== lock ==="
ls -la "$SEG/RUNNING_S4b.lock" 2>&1 || echo NO_LOCK
echo
echo "=== any prev EXIT renamed ==="
ls -la "$R"/EXIT_runner_echo_S4b*.flag "$SEG"/EXIT_ECHO_MERGE_S4b*.flag 2>&1

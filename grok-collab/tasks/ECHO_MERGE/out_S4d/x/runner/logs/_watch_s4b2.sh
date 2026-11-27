#!/usr/bin/env bash
set +e
SEG="/c/Users/Admin/Documents/Codex/echo_merge"
R="$SEG/runner"
echo "=== CODEX EXIT FILE hex/head ==="
xxd -l 256 "$SEG/EXIT_ECHO_MERGE_S4b.flag" 2>/dev/null || od -An -tx1 -N 256 "$SEG/EXIT_ECHO_MERGE_S4b.flag"
echo "--- raw ---"
cat -A "$SEG/EXIT_ECHO_MERGE_S4b.flag"
echo
echo "=== RUNNER EXIT FILE ==="
ls -la "$R/EXIT_runner_echo_S4b.flag" 2>/dev/null
xxd -l 256 "$R/EXIT_runner_echo_S4b.flag" 2>/dev/null || od -An -tx1 -N 256 "$R/EXIT_runner_echo_S4b.flag"
echo "--- raw ---"
cat -A "$R/EXIT_runner_echo_S4b.flag"
echo
echo "=== PROCESSES related ==="
ps aux 2>/dev/null | grep -E 'echo_S4b|s4b|gate_s4b|run_seg_home_s4b|run_s4b' | grep -v grep || true
tasklist //FI "IMAGENAME eq bash.exe" 2>/dev/null | head -20
tasklist //FI "IMAGENAME eq node.exe" 2>/dev/null | head -20
echo
echo "=== LOG SIZE / AFTER ATTEMPT ==="
wc -l "$R/logs/echo_S4b.runner.log"
tail -n 30 "$R/logs/echo_S4b.runner.log"
echo
echo "=== last_msg head ==="
head -n 40 "$R/logs/last_msg_echo_S4b.txt" 2>/dev/null || echo no_last_msg
echo
echo "=== STATUS head ==="
head -n 80 "$SEG/STATUS_ECHO_MERGE_S4b.md"
echo
echo "=== dist/out/shots present? ==="
ls -la "$SEG/dist/ECHO_MERGE_S4b_v0.1.html" 2>/dev/null || echo no_html
ls -la "$SEG/out/s4b_counts.json" "$SEG/shots/s4b_shots.json" 2>/dev/null || echo missing_json
ls -la "$SEG"/box_sync* 2>/dev/null || echo no_box_sync
ls -la "$R"/logs/*.log 2>/dev/null | tail -20
echo
echo "=== err log tail ==="
tail -n 40 "$R/logs/codex_echo_S4b.err.log" 2>/dev/null || echo no_err
echo
echo "=== ALL_DONE / EXIT / gate in logs ==="
grep -nE "ALL_DONE|EXIT|gate|GATE|zip|box_sync|FAIL|PASS echo|BLOCKED" "$R/logs/echo_S4b.runner.log" | tail -40

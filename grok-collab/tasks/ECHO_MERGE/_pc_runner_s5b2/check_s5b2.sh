#!/bin/bash
D=/c/Users/Admin/Documents/Codex/echo_s5b2; cd "$D"
echo "NOW $(date '+%Y-%m-%dT%H:%M:%S+08:00')"
grep -E 'HEADER|SKILLS|RETRYABLE|ATTEMPT|TIMEOUT|EXIT|GATE|CODEX_DONE|ZIPCHECK|ASK|EARLY' runner/logs/echo_S5b2.runner.log | tail -15
echo "=== lock"; grep -E '^(state|phase|heartbeat|capacity)' RUNNING_S5b2.lock 2>/dev/null
echo "=== out"; ls -la out_S5b_2/STATUS_ECHO_MERGE_S5b2.md out_S5b_2/EXIT_ECHO_MERGE_S5b2.flag out_S5b_2/SPACING_MEASURE_S5b2.md out_S5b_2/dist/ECHO_MERGE_S5b2_v0.1.html out_S5b_2/shots/s5b2_* 2>&1 | sed 's/^.*Admin 197121//'
ls ASK_* 2>/dev/null
echo "=== flag"; cat runner/EXIT_runner_echo_S5b2.flag 2>/dev/null
echo "=== procs"; ps -ef | grep -v grep | grep -cE 'run_seg_home_s5b2|codex.js exec'

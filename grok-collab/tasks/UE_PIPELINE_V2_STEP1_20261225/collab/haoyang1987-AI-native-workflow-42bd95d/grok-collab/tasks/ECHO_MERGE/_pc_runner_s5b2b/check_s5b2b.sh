#!/bin/bash
D=/c/Users/Admin/Documents/Codex/echo_s5b2b; cd "$D"
echo "NOW $(date '+%Y-%m-%dT%H:%M:%S+08:00')"
grep -E 'HEADER|SKILLS|RETRYABLE|ATTEMPT|TIMEOUT|EXIT|GATE|CODEX_DONE|ZIPCHECK|ASK|EARLY' runner/logs/echo_S5b2b.runner.log | tail -15
echo "=== lock"; grep -E '^(state|phase|heartbeat|capacity)' RUNNING_S5b2b.lock 2>/dev/null
echo "=== out"; ls -la out_S5b_2b/STATUS_ECHO_MERGE_S5b2b.md out_S5b_2b/EXIT_ECHO_MERGE_S5b2b.flag out_S5b_2b/SPACING_MEASURE_S5b2b.md  out_S5b_2b/shots/s5b2b_* 2>&1 | sed 's/^.*Admin 197121//'
ls ASK_* 2>/dev/null
echo "=== flag"; cat runner/EXIT_runner_echo_S5b2b.flag 2>/dev/null
echo "=== procs"; ps -ef | grep -v grep | grep -cE 'run_seg_home_s5b2b|codex.js exec'

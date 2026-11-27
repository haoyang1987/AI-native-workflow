#!/bin/bash
# 单测：S5b runner 模板硬超时必须为 60（与 BRIEF/锁一致），且 3601s 触发、170 不触发
set -euo pipefail
ROOT=$(cd "$(dirname "$0")" && pwd)
TMPL="$ROOT/run_seg_home_s5b.sh.tmpl_cap"
BAK="$ROOT/run_seg_home_s5b.sh.tmpl_cap.bak"
grep -q 'TIMEOUT_MIN=60' "$TMPL"
! grep -q 'TIMEOUT_MIN=170' "$TMPL"
grep -q 'TIMEOUT_MIN=170' "$BAK"
bash -n "$TMPL"
# 3601s elapsed：60 触发，170 不触发
out=$(bash -lc 'TIMEOUT_MIN=60; st=$(( $(date +%s) - 3601 )); if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then echo T60; else echo N60; fi; TIMEOUT_MIN=170; if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then echo T170; else echo N170; fi')
echo "$out" | grep -qx T60
echo "$out" | grep -qx N170
echo "PASS test_timeout_min_s5b (TIMEOUT_MIN=60)"

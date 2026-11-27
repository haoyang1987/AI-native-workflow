#!/bin/bash
# 修 preflight（Git sha256sum 输出 '*' 二进制标记）后重开；Codex 未启动过，无会话
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_s5a_design; cd "$D" || exit 1
echo "RUN_SEG_SHA $(sha256sum runner/run_seg_home_s5a_r2.sh | cut -c1-64)"
grep -c 'grep -Eq' runner/run_seg_home_s5a_r2.sh
mkdir -p runner/logs/prev_preflight_fail_1013 && mv runner/logs/*echo_S5a_r2* runner/logs/prev_preflight_fail_1013/ 2>/dev/null
[ -f runner/EXIT_runner_echo_S5a_r2.flag ] && mv runner/EXIT_runner_echo_S5a_r2.flag runner/EXIT_runner_echo_S5a_r2_prev_preflight_fail_1013.flag
[ -f box_sync_echo_S5a_r2.zip ] && mv box_sync_echo_S5a_r2.zip prev_box_sync_echo_S5a_r2_preflight_fail_1013.zip.bak
ls out_S5a_r2 | wc -l
/bin/bash runner/prestart_s5a_r2.sh || { echo ABORT_PRESTART; exit 2; }
/bin/bash runner/_start_s5a_r2.sh || { echo ABORT_START; exit 3; }
echo RESTART_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

#!/bin/bash
# 由 _start_s5b2.sh 用 setsid nohup 起；执行 SEG 外副本 _runner_exec/echo_S5b2/
D="/c/Users/Admin/Documents/Codex/echo_s5b2"; X="/c/Users/Admin/Documents/Codex/_runner_exec/echo_S5b2"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
exec /bin/bash "$X/run_seg_home_s5b2.sh" "$D" "echo_S5b2" "gpt-6.1-sol" "max" "runner/prompt_S5b2.md" "runner/EXPECTED_SHA_S5b2.txt" "out_S5b_2/EXIT_ECHO_MERGE_S5b2.flag"

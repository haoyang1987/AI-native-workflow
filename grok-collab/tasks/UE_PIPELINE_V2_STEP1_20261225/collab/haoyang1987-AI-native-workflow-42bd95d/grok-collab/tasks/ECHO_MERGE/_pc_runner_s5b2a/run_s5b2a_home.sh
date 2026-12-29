#!/bin/bash
# 由 _start_s5b2a.sh 用 setsid nohup 起；执行 SEG 外副本 _runner_exec/echo_S5b2a/
D="/c/Users/Admin/Documents/Codex/echo_s5b2a"; X="/c/Users/Admin/Documents/Codex/_runner_exec/echo_S5b2a"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
exec /bin/bash "$X/run_seg_home_s5b2a.sh" "$D" "echo_S5b2a" "gpt-6.1-sol" "max" "runner/prompt_S5b2a.md" "runner/EXPECTED_SHA_S5b2a.txt" "out_S5b_2a/EXIT_ECHO_MERGE_S5b2a.flag"

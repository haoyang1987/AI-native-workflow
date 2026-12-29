#!/bin/bash
# 由 _start_s5a_r2.sh 用 nohup 起；执行 SEG 外的执行副本（防 runner 文件被改导致半路语法错）
D="/c/Users/Admin/Documents/Codex/echo_s5a_design"; X="/c/Users/Admin/Documents/Codex/_runner_exec/echo_S5a_r2"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
exec /bin/bash "$X/run_seg_home_s5a_r2.sh" "$D" "echo_S5a_r2" "gpt-6-astra" "max" "runner/prompt_S5a_r2.md" "runner/EXPECTED_SHA_S5a_r2.txt" "out_S5a_r2/EXIT_ECHO_MERGE_S5a_r2.flag"

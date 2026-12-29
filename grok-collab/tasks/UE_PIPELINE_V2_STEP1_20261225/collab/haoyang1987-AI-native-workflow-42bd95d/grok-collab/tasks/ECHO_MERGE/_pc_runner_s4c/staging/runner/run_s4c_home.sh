#!/bin/bash
# 由 _start_s4c.sh 用 nohup 起；执行 SEG 外的执行副本（防 Codex 改 runner 文件导致半路语法错）
D="/c/Users/Admin/Documents/Codex/echo_merge"; X="/c/Users/Admin/Documents/Codex/_runner_exec/echo_S4c"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
exec /bin/bash "$X/run_seg_home_s4c.sh" "$D" "echo_S4c" "gpt-6-astra" "max" "runner/prompt_S4c.md" "runner/EXPECTED_SHA_S4c.txt" "EXIT_ECHO_MERGE_S4c.flag"

#!/bin/bash
D="/c/Users/Admin/Documents/Codex/echo_merge"; X="/c/Users/Admin/Documents/Codex/_runner_exec/echo_S4d"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
exec /bin/bash "$X/run_seg_home_s4d.sh" "$D" "echo_S4d" "gpt-6-astra" "max" "runner/prompt_S4d.md" "runner/EXPECTED_SHA_S4d.txt" "EXIT_ECHO_MERGE_S4d.flag"

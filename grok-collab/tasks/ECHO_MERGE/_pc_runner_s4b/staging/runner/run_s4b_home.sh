#!/bin/bash
D="/c/Users/Admin/Documents/Codex/echo_merge"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
exec /bin/bash "$D/runner/run_seg_home_s4b.sh" "$D" "echo_S4b" "gpt-6-astra" "max" "runner/prompt_S4b.md" "runner/EXPECTED_SHA_S4b.txt" "EXIT_ECHO_MERGE_S4b.flag"

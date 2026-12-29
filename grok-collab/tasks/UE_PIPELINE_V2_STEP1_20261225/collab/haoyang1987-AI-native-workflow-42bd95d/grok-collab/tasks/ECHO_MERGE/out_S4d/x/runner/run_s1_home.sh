#!/bin/bash
D="/c/Users/Admin/Documents/Codex/echo_merge"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/usr/bin:/bin:$PATH"
exec /bin/bash "$D/runner/run_seg_home.sh" "$D" "echo_S1a" "gpt-6-astra" "max" "runner/prompt_S1a.md" "runner/EXPECTED_SHA.txt" "EXIT_ECHO_MERGE_S1.flag" "s1a"

#!/bin/bash
D="/c/Users/Admin/Documents/Codex/echo_merge"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:$PATH"
exec /bin/bash "$D/runner/run_seg_home.sh" "$D" "echo_S3" "gpt-6-astra" "max" "runner/prompt_S3.md" "runner/EXPECTED_SHA_S3.txt" "EXIT_ECHO_MERGE_S3.flag" "s3"

#!/bin/bash
D="/c/Users/Admin/Documents/Codex/ai_board_s3"; X="/c/Users/Admin/Documents/Codex/_runner_exec/ai_board_S3"
cd "$D" || exit 1
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
exec /bin/bash "$X/run_seg_home_s3.sh" "$D" "ai_board_s3" "gpt-6-astra" "max" "runner/prompt_ai_board_s3.md" "runner/EXPECTED_SHA.txt" "EXIT_AI_BOARD_S3.flag"

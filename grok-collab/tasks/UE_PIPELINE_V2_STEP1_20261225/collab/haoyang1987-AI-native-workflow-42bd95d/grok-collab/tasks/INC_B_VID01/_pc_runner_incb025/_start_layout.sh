#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
D="/c/Users/Admin/Documents/Codex/incb025_layout"
cd "$D" || exit 1
mkdir -p runner/logs
# clear any stale EXIT names already handled by run_seg; just start
nohup /bin/bash "$D/runner/run_seg_home.sh" \
  "$D" \
  "incb025_layout" \
  "gpt-6.1-sol" \
  "max" \
  "runner/prompt_incb025_layout.md" \
  "runner/EXPECTED_SHA.txt" \
  "out/EXIT_incb025_layout.flag" \
  "layout" \
  > "$D/runner/logs/incb025_layout.nohup.out" 2>&1 &
echo $! > "$D/runner/logs/incb025_layout.wrapper.pid"
echo STARTED_PID=$(cat "$D/runner/logs/incb025_layout.wrapper.pid")
sleep 2
ps -p $(cat "$D/runner/logs/incb025_layout.wrapper.pid") -o pid,etime,command || true

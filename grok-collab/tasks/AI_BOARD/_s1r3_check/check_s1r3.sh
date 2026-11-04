#!/bin/bash
D=/c/Users/Admin/Documents/Codex/ai_board_s1r3
echo "NOW $(date '+%Y-%m-%dT%H:%M:%S%z')"
echo "---MSYS ps (4877/4911)---"
ps -ef | awk '$2==4877||$2==4911||$3==4877||$3==4911'
echo "---MSYS ps all---"
ps -ef
echo "---LS---"
ls -la "$D" "$D/runner" "$D/runner/logs" "$D/out_S1r3" 2>&1
echo "---PC LOCK---"; cat "$D/RUNNING.lock" 2>&1
echo "---RUNNER LOG tail---"; tail -n 40 "$D/runner/logs/ai_board_s1r3.runner.log" 2>&1
echo "---ERR tail---"; tail -n 40 "$D/runner/logs/codex_ai_board_s1r3.err.log" 2>&1
echo "---session---"; cat "$D/runner/logs/session_ai_board_s1r3.txt" 2>&1
echo "---codex pid file---"; cat "$D/runner/logs/codex_ai_board_s1r3.pid" "$D/runner/logs/ai_board_s1r3.wrapper.pid" 2>&1
echo "---S2 residue---"; ls -d /c/Users/Admin/Documents/Codex/*ai_board* /c/Users/Admin/Documents/Codex/*AI_BOARD* 2>&1

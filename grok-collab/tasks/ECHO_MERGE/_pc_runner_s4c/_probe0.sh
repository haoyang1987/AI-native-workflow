#!/bin/bash
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
C=/c/Users/Admin/Documents/Codex
echo "=== procs"; ps -ef | grep -v grep | grep -Ei 'codex|run_seg|bash' | head -30
echo "=== S4b runner.log tail"; tail -25 $C/echo_merge/runner/logs/echo_S4b.runner.log
echo "=== S4b nohup"; cat $C/echo_merge/runner/logs/s4b_home.nohup.out | tail -10
echo "=== S5a runner.log tail"; tail -15 $C/echo_s5a_design/runner/logs/echo_S5a.runner.log
echo "=== S5a runner EXIT"; cat $C/echo_s5a_design/runner/EXIT_runner_echo_S5a.flag
echo "=== echo_merge dist/out"; ls -la $C/echo_merge/dist $C/echo_merge/out $C/echo_merge/tests $C/echo_merge/scripts $C/echo_merge/src | head -80
echo "=== sha zip"; sha256sum $C/echo_merge/box_sync_echo_S4b.zip $C/echo_merge/dist/ECHO_MERGE_S4b_v0.1.html $C/echo_merge/dist/ECHO_MERGE_S4_v0.1.html $C/echo_merge/BRIEF_ECHO_MERGE_S4b.md
echo "=== s5a in"; ls -la $C/echo_s5a_design/in $C/echo_s5a_design/out_S5a/frames $C/echo_s5a_design/out_S5a/mockups | head -60
echo "=== s5a_mockups grep file:///"; grep -l 'file:///' $C/echo_s5a_design/out_S5a/mockups/* 2>/dev/null | head
echo "=== codex"; export PATH="/c/Users/Admin/AppData/Roaming/npm:$PATH"; codex --version; grep -c '"slug": *"gpt-6-astra"' ~/.codex/models_cache.json; grep -i service_tier ~/.codex/config.toml || echo no_tier
command -v setsid; which python node; python --version
echo "=== AGENTS"; ls -la $C/echo_merge/runner/s4b_in
date

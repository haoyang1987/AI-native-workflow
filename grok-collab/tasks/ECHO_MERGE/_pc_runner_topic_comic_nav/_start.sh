#!/bin/bash
set -eu
SEG="${1:-/c/Users/Admin/Documents/Codex/echo_topic_comic_nav}"
SRC="$(cd "$(dirname "$0")" && pwd)"
EXD="/c/Users/Admin/Documents/Codex/_runner_exec/topic_comic_nav_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$EXD" "$SEG/runner/logs"
cp -f "$SRC/run_seg_home_topic_comic_nav.sh" "$EXD/"
cp -f "$SRC/gate_topic_comic_nav.py" "$EXD/"
chmod +x "$EXD/run_seg_home_topic_comic_nav.sh"
# also keep a copy under SEG/runner for inspection (exec still from EXD)
cp -f "$SRC/run_seg_home_topic_comic_nav.sh" "$SEG/runner/"
cp -f "$SRC/gate_topic_comic_nav.py" "$SEG/runner/"
nohup "$EXD/run_seg_home_topic_comic_nav.sh" "$SEG" > "$SEG/runner/logs/nohup_start.out" 2>&1 &
echo "STARTED wrapper_bash_pid=$! exec=$EXD seg=$SEG"

#!/bin/bash
# 把 runner 拷到 SEG 外的 _runner_exec/<tag>_<ts>/ 再 nohup，避免 set -e 下自拷失败。
set -u
SEG="${1:?SEG_DIR}"
SRC="$(cd "$(dirname "$0")" && pwd)"
TS=$(date +%Y%m%d_%H%M%S)
EXEC="/c/Users/Admin/Documents/Codex/_runner_exec/comic_scene_style_${TS}"
mkdir -p "$EXEC" "$SEG/runner/logs" "$SEG/out" "$SEG/work"
cp -f "$SRC/run_seg_home_comic_scene_style.sh" "$EXEC/"
cp -f "$SRC/gate_comic_scene_style.py" "$EXEC/"
chmod +x "$EXEC/run_seg_home_comic_scene_style.sh"
LOG="$SEG/runner/logs/start_nohup.log"
nohup "$EXEC/run_seg_home_comic_scene_style.sh" "$SEG" >> "$LOG" 2>&1 &
echo "STARTED wrapper_pid=$! exec=$EXEC seg=$SEG log=$LOG $(date '+%Y-%m-%dT%H:%M:%S+08:00')"

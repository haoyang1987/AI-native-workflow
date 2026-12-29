#!/bin/bash
# 2026-11-03 并行化（AGENTS §6 新规）：S1a 已用 run_s1_parallel.sh 单独启动；串行段②调用到这里一律跳过，不调 run_seg.sh（避免改名 EXIT / 重复启动）。原文件：run_s1.sh.bak_serial_20261103
echo "SEG2_SKIPPED_PARALLEL $(date '+%Y-%m-%dT%H:%M:%S+08:00') args=$*" >> "$HOME/Documents/Codex/_serial_20261103/logs/serial.log"
exit 0

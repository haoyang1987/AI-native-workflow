#!/bin/bash
# 串行 runner：段① incb025_layout（gpt-6.1-sol/max）→ EXIT 落盘 → 段② echo S1a（gpt-6-astra/max）。
# 启动：cd ~/Documents/Codex/_serial_20261103 && nohup caffeinate -i /bin/bash run_serial.sh > logs/serial.nohup.out 2>&1 &
H="$HOME/Documents/Codex"; SD="$H/_serial_20261103"; mkdir -p "$SD/logs"; ML="$SD/logs/serial.log"
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
echo $$ > "$SD/logs/serial.pid"
echo "SERIAL_START $(now) pid=$$ ppid=$PPID" >> "$ML"
if [ "${SKIP_SEG1:-0}" != 1 ]; then
  echo "SEG1_START $(now)" >> "$ML"
  /bin/bash "$H/incb025_layout/runner/run_seg.sh" "$H/incb025_layout" incb025_layout gpt-6.1-sol max runner/prompt_incb025_layout.md runner/EXPECTED_SHA.txt out/EXIT_incb025_layout.flag layout
  rc=$?; echo "SEG1_END $(now) rc=$rc exit_flag=$(ls "$H/incb025_layout/runner/"EXIT_runner_incb025_layout*.flag 2>/dev/null|tr '\n' ' ') first=[$(head -1 "$H/incb025_layout/runner/EXIT_runner_incb025_layout.flag" 2>/dev/null)]" >> "$ML"
else echo "SEG1_SKIPPED $(now)" >> "$ML"; fi
echo "SEG2_START $(now)" >> "$ML"
/bin/bash "$H/echo_merge/runner/run_s1.sh" S1a gpt-6-astra max
rc=$?; echo "SEG2_END $(now) rc=$rc first=[$(head -1 "$H/echo_merge/runner/EXIT_runner_echo_S1a.flag" 2>/dev/null)]" >> "$ML"
echo "SERIAL_DONE $(now)" >> "$ML"

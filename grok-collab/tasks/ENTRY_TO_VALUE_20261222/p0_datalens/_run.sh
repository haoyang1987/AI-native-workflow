#!/bin/bash
d="/Users/zhaohaoyang/Documents/Codex/2026-12-22/entry_to_value_p0_datalens"
task="ENTRY_TO_VALUE_P0_DATALENS_20261222"
cd "$d" || exit 1
{
  echo "start=$(date -Iseconds)"
  echo "runner_pid=$$"
} > "$d/_exec_start.txt"
codex exec -s danger-full-access -m gpt-6.3-astra -c model_reasoning_effort=ultra -c approval_policy='"never"' --skip-git-repo-check -C "$d" -o "$d/_last.txt" - < "$d/_prompt.txt" > "$d/_exec.log" 2> "$d/_exec.err"
code=$?
echo "exit=$code end=$(date -Iseconds)" > "$d/_exec_exit.txt"
result=FAIL
src=none
if [ -f "$d/EXIT.txt" ]; then
  line=$(grep -E '^[[:space:]]*result[[:space:]]*=[[:space:]]*(PASS|FAIL|PARTIAL|ASK)[[:space:]]*$' "$d/EXIT.txt" | tail -1)
  if [ -n "$line" ]; then
    result=$(echo "$line" | sed -E 's/.*=[[:space:]]*//')
    src='EXIT.txt result line'
  else
    result=FAIL
    src='EXIT.txt without result line'
  fi
else
  src='no EXIT.txt'
fi
if [ "$code" -ne 0 ]; then result=FAIL; fi
n=$(python3 /Users/zhaohaoyang/.config/codex-dispatch/notify_exit.py --task "$task" --result "$result" --path "$d/EXIT.txt" --dispatcher Jarvis 2>&1)
echo "notify=$n result=$result source=$src exit=$code at $(date -Iseconds)" > "$d/_notify.txt"

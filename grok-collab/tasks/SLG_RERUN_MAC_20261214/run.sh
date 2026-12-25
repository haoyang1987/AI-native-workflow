#!/bin/bash
set -u
ROOT="/Users/zhaohaoyang/Documents/Codex/2026-12-14/SLG_RERUN_MAC_20261214"
MODEL="gpt-6.3-astra"
EFFORT="persistent"
LOGDIR="$ROOT/logs"
mkdir -p "$LOGDIR" "$ROOT/deliverables"
cd "$ROOT" || exit 2
echo "[$(date '+%Y-%m-%dT%H:%M:%S%z')] START model=$MODEL effort=$EFFORT" >> "$LOGDIR/runner.log"
codex exec -m "$MODEL" -c "model_reasoning_effort=\"$EFFORT\"" -s danger-full-access --skip-git-repo-check - < "$ROOT/PROMPT.txt" > "$LOGDIR/codex_exec.log" 2>&1
RC=$?
echo "[$(date '+%Y-%m-%dT%H:%M:%S%z')] EXIT rc=$RC" >> "$LOGDIR/runner.log"
RESULT=FAIL
if [ "$RC" -eq 0 ]; then RESULT=PASS; fi
if grep -qiE 'reasoning effort:[[:space:]]*persistent' "$LOGDIR/codex_exec.log"; then
  echo "HEADER_EFFORT persistent" >> "$LOGDIR/runner.log"
else
  echo "HEADER_EFFORT_CHECK see log" >> "$LOGDIR/runner.log"
fi
python3 "$HOME/.config/codex-dispatch/notify_exit.py" --task SLG_RERUN_MAC_20261214 --result "$RESULT" --path "$ROOT" --dispatcher Jarvis >> "$LOGDIR/notify.log" 2>&1 || echo "NOTIFY_FAIL" >> "$LOGDIR/runner.log"
echo "$RESULT rc=$RC" > "$LOGDIR/DONE.flag"

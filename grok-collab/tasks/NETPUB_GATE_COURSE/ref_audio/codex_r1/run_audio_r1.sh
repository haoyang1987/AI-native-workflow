#!/bin/bash
set -euo pipefail
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
export LANG=en_US.UTF-8
PROJ="/Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE"
OUT="$PROJ/ref_audio/codex_r1"
CODEX="/Users/zhaohaoyang/.local/bin/codex"
cd "$PROJ"
"$CODEX" exec \
  --skip-git-repo-check \
  -C "$PROJ" \
  -m gpt-6.2-astra \
  -c 'model_reasoning_effort="max"' \
  -c 'approval_policy="never"' \
  -s danger-full-access \
  --json \
  -o "$OUT/LAST_MESSAGE.txt" \
  - < "$OUT/DISPATCH_PROMPT.txt" \
  > "$OUT/runner.jsonl" 2> "$OUT/runner.err.log" &
CPID=$!
echo "$CPID" > "$OUT/runner.pid"
wait "$CPID"
EC=$?
echo "$EC" > "$OUT/runner.exit_code"
date '+%F %T %z' > "$OUT/runner.finished_at"
exit "$EC"

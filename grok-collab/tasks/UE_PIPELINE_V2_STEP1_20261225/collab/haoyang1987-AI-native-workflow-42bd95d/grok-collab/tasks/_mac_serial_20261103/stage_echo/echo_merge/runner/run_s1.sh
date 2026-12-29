#!/bin/bash
# 任务书 §5：run_s1.sh <stage:S1a|S1b> <model> <reasoning_effort>；档位只从参数读，拒绝 priority。
STAGE="$1"; MODEL="$2"; EFFORT="$3"; D="$HOME/Documents/Codex/echo_merge"
case "$STAGE $MODEL $EFFORT" in *priority*|*fast*) echo "拒绝 priority/fast"; exit 2;; esac
[ "$STAGE" = S1a ] || { echo "本 runner 版本只接 S1a（S1b 另配 gate 与 prompt）"; exit 2; }
exec /bin/bash "$D/runner/run_seg.sh" "$D" "echo_$STAGE" "$MODEL" "$EFFORT" "runner/prompt_$STAGE.md" runner/EXPECTED_SHA.txt EXIT_ECHO_MERGE_S1.flag s1a

#!/bin/bash
set -u
WD="/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_3"
EXE="/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"
PY="/usr/bin/python3"
cd "$WD"
# Background official Codex runner. Do not steal foreground, do not unlock, do not send keys.
# Do not kill unrelated processes.
exec "$PY" -u "$WD/runner/run_implement_v1_3_effect_3.py" \
  --model gpt-6.2-sol \
  --effort max \
  --tier default \
  --codex-exe "$EXE"

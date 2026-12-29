#!/bin/bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
EXPECTED="/Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_revise_techplan_v1_2"
PREFERRED="/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"
PY="/usr/bin/python3"
RUNNER="$SCRIPT_DIR/run_revise_tech_plan.py"

if [ "$ROOT" != "$EXPECTED" ]; then
  echo "refuse to start outside revise v1.2 workdir: $ROOT" >&2
  exit 1
fi
case "$ROOT" in
  /Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_impl|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_impl/*|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_impl_v1_1|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_impl_v1_1/*|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_techplan|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial*|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-27/006_workflow_v2_trial*|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-27/rd_whitebox_editor_eval*|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03*|\
  /Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE*)
    echo "refuse to start inside forbidden workdir: $ROOT" >&2
    exit 1
    ;;
esac
if [ ! -x "$PREFERRED" ]; then
  echo "official Codex missing: $PREFERRED" >&2
  exit 1
fi
if [ ! -x "$PY" ]; then
  echo "python missing: $PY" >&2
  exit 1
fi
if [ ! -f "$RUNNER" ]; then
  echo "run_revise_tech_plan.py missing: $RUNNER" >&2
  exit 1
fi
if [ -f "$ROOT/RUNNING.lock" ] || [ -f "$ROOT/RUNNING_REVISE_TECH_PLAN_v1_2.lock" ]; then
  echo "workdir lock exists; refuse to start second REVISE_TECH_PLAN runner" >&2
  exit 1
fi
VER="$("$PREFERRED" --version | head -n 1)"
case "$VER" in
  "codex-cli 0.171.0-alpha.13.2"*) ;;
  *)
    echo "official version mismatch: $VER" >&2
    exit 1
    ;;
esac

OUT_LOG="$SCRIPT_DIR/start_revise_tech_plan.out.log"
ERR_LOG="$SCRIPT_DIR/start_revise_tech_plan.err.log"
# Launch runner in its own session so the parent can return immediately.
# Do not use rm -rf. Do not use Windows PowerShell. Do not touch company PC processes.
nohup "$PY" -u "$RUNNER" --model gpt-6.2-astra --effort ultra --tier default --codex-exe "$PREFERRED" \
  >"$OUT_LOG" 2>"$ERR_LOG" &
RPID=$!
disown "$RPID" || true
sleep 1
if ! kill -0 "$RPID" 2>/dev/null; then
  echo "runner died immediately; see $ERR_LOG" >&2
  if [ -f "$ERR_LOG" ]; then cat "$ERR_LOG" >&2; fi
  exit 1
fi

"$PY" - "$RPID" "$PREFERRED" "$VER" "$ROOT" <<'PY'
import json, sys, datetime
from pathlib import Path
rpid, official, ver, root = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
tz = datetime.timezone(datetime.timedelta(hours=8))
started = {
    "time": datetime.datetime.now(tz).isoformat(timespec="seconds"),
    "runner_proc_id": int(rpid),
    "official_exe": official,
    "official_version": ver,
    "preferred_official": official,
    "used_preferred": True,
    "workdir": root,
    "stage": "REVISE_TECH_PLAN",
    "hop": 1,
    "model": "gpt-6.2-astra",
    "effort": "ultra",
    "tier": "default",
    "priority_forbidden": True,
    "ignore_user_config": True,
    "ignore_user_config_reason": "user config.toml has model=gpt-6.2-astra, model_reasoning_effort=max, and sandbox_mode=danger-full-access; flag pins astra/ultra/default/workspace-write; global config not modified",
    "arg_line": '-u "%s" --model gpt-6.2-astra --effort ultra --tier default --codex-exe "%s"' % (str(Path(root) / "runner" / "run_revise_tech_plan.py"), official),
    "machine": "HaoyangMacBook Pro",
    "machineId": "1c4e281f-300d-4b31-ae1e-6f044a08cd59",
    "machine_change_reason": "公司 PC 本轮留给 007 RG6，006 修订改在 Mac 新目录开工。",
}
path = Path(root) / "runner" / "START_REVISE_TECH_PLAN_PROCESS.json"
path.write_text(json.dumps(started, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(started, ensure_ascii=False, indent=2))
PY

#!/bin/bash
set -u
EXE="/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"
WD="/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_exec_probe_mac"
cd "$WD"

{
  echo "official_exe=$EXE"
  echo "used_local_bin=false"
  echo "rejected_path=/Users/zhaohaoyang/.local/bin/codex"
  echo "official_version=codex-cli 0.171.0-alpha.13.2"
  echo "official_exe_sha256=e1c3d034b7fd295d160d6ab412357f9c54241c8ed7a2a861f4730b8a4dd88ddb"
  echo "workdir=$WD"
  echo "machine=HaoyangMacBook Pro"
  echo "machineId=1c4e281f-300d-4b31-ae1e-6f044a08cd59"
  echo "user=zhaohaoyang"
  echo "home=/Users/zhaohaoyang"
  echo "flags=--ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-sol -c model_reasoning_effort=\"max\" -c service_tier=\"default\" -c project_doc_max_bytes=0 -C \"$WD\" --json --color never -o last_message.md"
  echo "windows.sandbox_passed=false"
  echo "prompt=Run exactly this shell command and then stop: echo probe. Do not edit, create, or delete any files. Do not install anything. Do not start any other task."
  echo "not_resume=true"
  echo "no_danger_full_access=true"
  echo "no_bypass=true"
  echo "no_priority=true"
  echo "no_global_config_change=true"
  echo "no_implement_session=true"
  echo "purpose=shortest non-implementation codex exec probe while Mac remains locked; success only if echo probe actually runs"
} > command.txt

python3 - <<'PYT' > times.txt
from datetime import datetime, timezone
now = datetime.now().astimezone()
utc = datetime.now(timezone.utc)
print("----- START -----")
print("START_ISO_LOCAL=" + now.isoformat())
print("START_ASIA_SHANGHAI=" + now.isoformat())
print("START_UTC=" + utc.strftime("%Y-%m-%dT%H:%M:%S.%fZ"))
PYT

# Use official exe only. Do not change PATH to prefer ~/.local/bin.
# Do not pass windows.sandbox, danger-full-access, bypass, priority, or --resume.
# Do not modify global config.
"$EXE" exec \
  --ignore-user-config \
  --skip-git-repo-check \
  -s workspace-write \
  -m gpt-6.2-sol \
  -c model_reasoning_effort="max" \
  -c service_tier="default" \
  -c project_doc_max_bytes=0 \
  -C "$WD" \
  --json \
  --color never \
  -o last_message.md \
  "Run exactly this shell command and then stop: echo probe. Do not edit, create, or delete any files. Do not install anything. Do not start any other task." \
  > stdout.log 2> stderr.log
EC=$?
printf '%s\n' "$EC" > exit_code.txt

python3 - <<'PYT' >> times.txt
from datetime import datetime, timezone
now = datetime.now().astimezone()
utc = datetime.now(timezone.utc)
print("----- END -----")
print("END_ISO_LOCAL=" + now.isoformat())
print("END_ASIA_SHANGHAI=" + now.isoformat())
print("END_UTC=" + utc.strftime("%Y-%m-%dT%H:%M:%S.%fZ"))
PYT
exit "$EC"

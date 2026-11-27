#!/bin/bash
# Jarvis 批 sha 且 S4c PASS、底座 SHA 已填、漫画齐后才可执行。本轮禁止启动。
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s4d.tgz"; D="$ROOT/echo_merge"
[ -f "$TGZ" ] || { echo NO_TGZ; exit 1; }
[ -d "$D" ] || { echo NO_ECHO_MERGE; exit 1; }
echo "NOTE leave alone: echo_s5a_design RUNNING_S4c.lock"
TMP=$(mktemp -d); tar -xzf "$TGZ" -C "$TMP"
cp -f "$TMP/BRIEF_ECHO_MERGE_S4d.md" "$D/BRIEF_ECHO_MERGE_S4d.md"
mkdir -p "$D/runner/s4d_in" "$D/runner/logs"
cp -f "$TMP"/runner/*.sh "$TMP"/runner/*.py "$TMP"/runner/*.md "$TMP"/runner/*.txt "$D/runner/" 2>/dev/null
cp -f "$TMP"/runner/s4d_in/* "$D/runner/s4d_in/" 2>/dev/null
rm -rf "$TMP"
/bin/bash "$D/runner/prestart_s4d.sh" || exit 2
/bin/bash "$D/runner/_start_s4d.sh" || exit 3
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s4c.tgz"; D="$ROOT/echo_merge"
[ -f "$TGZ" ] || { echo NO_TGZ; exit 1; }
echo "TGZ=$TGZ SHA=$(shasum -a 256 "$TGZ" | cut -c1-64)"
[ -d "$D" ] || { echo NO_ECHO_MERGE; exit 1; }
echo "NOTE leave alone: echo_s5a_design k2b_* ai_board_*"
TMP=$(mktemp -d); tar -xzf "$TGZ" -C "$TMP"
echo "TGZ_LIST"; find "$TMP" -type f | sed "s|$TMP/||" | sort
[ -f "$D/BRIEF_ECHO_MERGE_S4c.md" ] && { cmp -s "$TMP/BRIEF_ECHO_MERGE_S4c.md" "$D/BRIEF_ECHO_MERGE_S4c.md" || { echo REFUSE_BRIEF_S4c_EXISTS_DIFFERENT; exit 4; }; }
cp -f "$TMP/BRIEF_ECHO_MERGE_S4c.md" "$D/BRIEF_ECHO_MERGE_S4c.md"
mkdir -p "$D/runner/s4c_in" "$D/runner/logs"
cp -f "$TMP"/runner/*.sh "$TMP"/runner/*.py "$TMP"/runner/*.md "$TMP"/runner/BRIEF_SHA.txt "$D/runner/" 2>/dev/null
cp -f "$TMP"/runner/s4c_in/* "$D/runner/s4c_in/"
rm -rf "$TMP"
echo "=== PRESTART ==="
/bin/bash "$D/runner/prestart_s4c.sh" || { echo ABORT_PRESTART; exit 2; }
echo "=== START ==="
/bin/bash "$D/runner/_start_s4c.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

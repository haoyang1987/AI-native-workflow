#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s5a_r2.tgz"; D="$ROOT/echo_s5a_design"
[ -f "$TGZ" ] || { echo NO_TGZ; exit 1; }; [ -d "$D" ] || { echo NO_S5A_DIR; exit 1; }
echo "TGZ_SHA $(shasum -a 256 "$TGZ" | cut -c1-64)"
[ -e "$D/in_r2" ] && { echo "REFUSE in_r2 exists"; exit 3; }
tar -xzf "$TGZ" -C "$D" && echo "UNPACKED into $D"
find "$D/in_r2" -type f | wc -l
/bin/bash "$D/runner/prestart_s5a_r2.sh" || { echo ABORT_PRESTART; exit 2; }
/bin/bash "$D/runner/_start_s5a_r2.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

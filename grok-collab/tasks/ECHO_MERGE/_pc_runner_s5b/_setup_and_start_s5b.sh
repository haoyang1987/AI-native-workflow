#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s5b.tgz"; ZIP="$ROOT/_staging_box_sync_echo_S5a_r2_fin_20261105.zip"; D="$ROOT/echo_s5b"
[ -f "$TGZ" ] && [ -f "$ZIP" ] || { echo NO_STAGING; exit 1; }
echo "TGZ_SHA $(sha256sum "$TGZ" | cut -c1-64)"; echo "ZIP_SHA $(sha256sum "$ZIP" | cut -c1-64)"
[ "$(sha256sum "$ZIP" | cut -c1-64)" = f4a8ff02dfe9bb8f386b514bef2053e173878f6a4d4498fa2a2ec5942bb91fc6 ] || { echo ZIP_SHA_MISMATCH; exit 4; }
[ -e "$D/runner" ] && { echo "REFUSE echo_s5b/runner exists"; exit 3; }
mkdir -p "$D/in" && tar -xzf "$TGZ" -C "$D" && mv "$ZIP" "$D/in/box_sync_echo_S5a_r2_fin_20261105.zip" && echo "UNPACKED into $D"
/bin/bash "$D/runner/prestart_s5b.sh" || { echo ABORT_PRESTART; exit 2; }
/bin/bash "$D/runner/_start_s5b.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

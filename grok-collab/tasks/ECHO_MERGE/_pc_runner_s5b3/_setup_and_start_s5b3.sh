#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s5b3.tgz"; Z1="$ROOT/_staging_box_sync_echo_S5b2b_fix.zip"; D="$ROOT/echo_s5b3"
[ -f "$TGZ" ] && [ -f "$Z1" ] || { echo NO_STAGING; exit 1; }
echo "TGZ_SHA $(sha256sum "$TGZ" | cut -c1-64)"
[ "$(sha256sum "$Z1" | cut -c1-64)" = ac6c326cf9415909e5713d3a4bf433f194b08a91ef92ab0ae947a75f30b7172b ] || { echo S5B2B_ZIP_SHA_MISMATCH; exit 4; }
echo ZIP_SHA_OK S5b2b=ac6c326c
[ -e "$D/runner" ] && { echo "REFUSE echo_s5b3/runner exists"; exit 3; }
mkdir -p "$D/in" && tar -xzf "$TGZ" -C "$D" && mv "$Z1" "$D/in/box_sync_echo_S5b2b_fix.zip" && echo "UNPACKED into $D"
/bin/bash "$D/runner/prestart_s5b3.sh" || { echo ABORT_PRESTART; exit 2; }
/bin/bash "$D/runner/_start_s5b3.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

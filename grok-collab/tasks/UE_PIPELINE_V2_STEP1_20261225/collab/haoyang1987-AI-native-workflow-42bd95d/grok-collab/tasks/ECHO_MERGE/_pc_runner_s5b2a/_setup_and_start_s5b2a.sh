#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s5b2a.tgz"; Z1="$ROOT/_staging_box_sync_echo_S4d.zip"; Z2="$ROOT/_staging_box_sync_echo_S5b_1.zip"; D="$ROOT/echo_s5b2a"
[ -f "$TGZ" ] && [ -f "$Z1" ] && [ -f "$Z2" ] || { echo NO_STAGING; exit 1; }
echo "TGZ_SHA $(sha256sum "$TGZ" | cut -c1-64)"
[ "$(sha256sum "$Z1" | cut -c1-64)" = 7b981b44efbc93419561ff556bb36471446f13c43f1fc68f257b0ab4d7addfe1 ] || { echo S4D_ZIP_SHA_MISMATCH; exit 4; }
[ "$(sha256sum "$Z2" | cut -c1-64)" = 4eba323f26344fe72db3bcd00e77233e9586fe66b933632aa8093e5c2dd4ce46 ] || { echo S5B1_ZIP_SHA_MISMATCH; exit 4; }
echo ZIP_SHA_OK S4d=7b981b44 S5b1=4eba323f
[ -e "$D/runner" ] && { echo "REFUSE echo_s5b2a/runner exists"; exit 3; }
mkdir -p "$D/in" && tar -xzf "$TGZ" -C "$D" && mv "$Z1" "$D/in/box_sync_echo_S4d.zip" && mv "$Z2" "$D/in/box_sync_echo_S5b_1.zip" && echo "UNPACKED into $D"
/bin/bash "$D/runner/prestart_s5b2a.sh" || { echo ABORT_PRESTART; exit 2; }
/bin/bash "$D/runner/_start_s5b2a.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

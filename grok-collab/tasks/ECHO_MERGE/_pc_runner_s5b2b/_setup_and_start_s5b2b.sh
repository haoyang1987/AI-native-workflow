#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s5b2b.tgz"; D="$ROOT/echo_s5b2b"
Z1="$ROOT/echo_s5b2a/box_sync_echo_S5b2a.zip"; Z2="$ROOT/echo_s5b2a/in/box_sync_echo_S5b_1.zip"; Z3="$ROOT/echo_s5b2a/in/box_sync_echo_S4d.zip"
[ -f "$TGZ" ] || { echo NO_STAGING; exit 1; }
echo "TGZ_SHA $(sha256sum "$TGZ" | cut -c1-64)"
[ "$(sha256sum "$Z1" | cut -c1-64)" = 7664379e0e4ff84c982ab4f11f4c8d0b3ec4016affdf1f58453b1b22ba40a0d3 ] || { echo S5B2A_ZIP_SHA_MISMATCH; exit 4; }
[ "$(sha256sum "$Z2" | cut -c1-64)" = 4eba323f26344fe72db3bcd00e77233e9586fe66b933632aa8093e5c2dd4ce46 ] || { echo S5B1_ZIP_SHA_MISMATCH; exit 4; }
[ "$(sha256sum "$Z3" | cut -c1-64)" = 7b981b44efbc93419561ff556bb36471446f13c43f1fc68f257b0ab4d7addfe1 ] || { echo S4D_ZIP_SHA_MISMATCH; exit 4; }
echo ZIP_SHA_OK S5b2a=7664379e S5b1=4eba323f S4d=7b981b44
[ -e "$D/runner" ] && { echo "REFUSE echo_s5b2b/runner exists"; exit 3; }
mkdir -p "$D/in" && tar -xzf "$TGZ" -C "$D" && cp "$Z1" "$Z2" "$Z3" "$D/in/" && echo "UNPACKED into $D"
/bin/bash "$D/runner/prestart_s5b2b.sh" || { echo ABORT_PRESTART; exit 2; }
/bin/bash "$D/runner/_start_s5b2b.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

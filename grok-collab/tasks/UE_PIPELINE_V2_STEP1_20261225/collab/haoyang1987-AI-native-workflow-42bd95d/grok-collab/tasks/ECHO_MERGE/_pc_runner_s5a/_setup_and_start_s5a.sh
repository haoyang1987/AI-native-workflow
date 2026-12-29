#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s5a_design.tgz"; D="$ROOT/echo_s5a_design"
if [ -e "$D" ]; then echo "REFUSE: $D already exists (will not overwrite). Abort."; exit 3; fi
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || { echo "ABORT skill missing $s"; exit 5; }; echo "SKILL_OK $s $(wc -c < $HOME/.codex/skills/$s/SKILL.md)B"; done
echo "TGZ_SHA $(shasum -a 256 "$TGZ" | cut -c1-64)"
mkdir -p "$D" && tar -xzf "$TGZ" -C "$D" && echo "UNPACKED into $D"
mkdir -p "$D/runner/logs" "$D/out_S5a"
find "$D/runner" -maxdepth 1 -type f \( -name '*.sh' -o -name '*.py' \) -exec chmod +x {} \;
python "$D/runner/gate_s5a.py" selftest > "$D/runner/logs/gate_selftest_prestart.log" 2>&1; rc=$?
echo "PRE_SELFTEST_RC=$rc"; tail -1 "$D/runner/logs/gate_selftest_prestart.log"
[ $rc -ne 0 ] && { echo "ABORT gate selftest fail"; exit 2; }
( cd "$D" && shasum -a 256 -c runner/EXPECTED_SHA_S5a.txt ) > "$D/runner/logs/preflight_expected_prestart.log" 2>&1 || { echo "ABORT sha"; grep -v ': OK' "$D/runner/logs/preflight_expected_prestart.log"; exit 4; }
echo "PRE_SHA_OK $(grep -c ': OK' "$D/runner/logs/preflight_expected_prestart.log") files"
grep -Ei service_tier ~/.codex/config.toml || echo "CONFIG service_tier unset (runner 传 -c service_tier=default)"
bash "$D/runner/_start_s5a.sh"
bash "$D/runner/wait_header_s5a.sh"

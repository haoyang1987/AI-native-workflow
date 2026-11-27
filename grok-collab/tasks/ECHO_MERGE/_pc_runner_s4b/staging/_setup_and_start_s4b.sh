#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
ROOT="/c/Users/Admin/Documents/Codex"
# 兼容两种包名
if [ -f "$ROOT/_staging_echo_s4b.tgz" ]; then TGZ="$ROOT/_staging_echo_s4b.tgz"
elif [ -f "$ROOT/_staging_echo_s4b_runner.tgz" ]; then TGZ="$ROOT/_staging_echo_s4b_runner.tgz"
else echo "NO_TGZ"; exit 1; fi
D="$ROOT/echo_merge"
echo "TGZ=$TGZ SHA=$(shasum -a 256 "$TGZ" | cut -c1-64)"
[ -d "$D" ] || { echo NO_ECHO_MERGE; exit 1; }
echo "NOTE leave alone: k2b_v0_2_12 echo_s5a_design"
mkdir -p "$D/runner/logs" "$D/runner/s4b_in"
TMP=$(mktemp -d)
tar -xzf "$TGZ" -C "$TMP"
echo "TGZ_LIST"; find "$TMP" -type f | sed "s|$TMP/||" | sort
# 若包内有 runner/ 子目录则从那里取；否则文件就在包根（直接进 runner）
SRC="$TMP"
[ -d "$TMP/runner" ] && SRC="$TMP/runner"
[ -f "$TMP/BRIEF_ECHO_MERGE_S4b.md" ] && cp -f "$TMP/BRIEF_ECHO_MERGE_S4b.md" "$D/BRIEF_ECHO_MERGE_S4b.md"
[ -f "$SRC/BRIEF_ECHO_MERGE_S4b.md" ] && cp -f "$SRC/BRIEF_ECHO_MERGE_S4b.md" "$D/BRIEF_ECHO_MERGE_S4b.md"
for f in prompt_S4b.md gate_s4b.py run_seg_home_s4b.sh run_s4b_home.sh _start_s4b.sh prestart_s4b.sh wait_header_s4b.sh MATERIALS_SHA256SUMS_S4b.txt BRIEF_SHA.txt EXPECTED_SHA_S4b.txt; do
  [ -f "$SRC/$f" ] && cp -f "$SRC/$f" "$D/runner/$f" && echo "CP runner/$f"
done
mkdir -p "$D/runner/s4b_in"
[ -f "$SRC/s4b_in/AGENTS.md" ] && cp -f "$SRC/s4b_in/AGENTS.md" "$D/runner/s4b_in/AGENTS.md"
[ -f "$SRC/s4b_in/codex-dispatch.SKILL.md" ] && cp -f "$SRC/s4b_in/codex-dispatch.SKILL.md" "$D/runner/s4b_in/codex-dispatch.SKILL.md"
[ -f "$D/runner/INPUTS_SHA256SUMS.txt" ] && echo INPUTS_SUMS_OK || echo INPUTS_SUMS_MISSING_WARN
rm -rf "$TMP"
chmod +x "$D/runner/"*.sh
echo "=== PRESTART ==="
/bin/bash "$D/runner/prestart_s4b.sh" || { echo ABORT_PRESTART; exit 2; }
echo "=== START ==="
/bin/bash "$D/runner/_start_s4b.sh" || { echo ABORT_START; exit 3; }
echo SETUP_DONE $(date '+%Y-%m-%dT%H:%M:%S+08:00')

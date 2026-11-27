#!/bin/bash
set -u
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
ROOT="/c/Users/Admin/Documents/Codex"; TGZ="$ROOT/_staging_echo_s4b_runner.tgz"; D="$ROOT/echo_merge"
echo "TGZ_SHA $(shasum -a 256 "$TGZ" | cut -c1-64)"
# 同步 runner 文件到 echo_merge/runner（不覆盖整个工程）
mkdir -p "$D/runner/logs" "$D/runner/s4b_in"
tar -xzf "$TGZ" -C "$D/runner" && echo "UNPACKED runner into $D/runner"
# BRIEF 到段根
if [ -f "$D/runner/BRIEF_ECHO_MERGE_S4b.md" ]; then cp -f "$D/runner/BRIEF_ECHO_MERGE_S4b.md" "$D/BRIEF_ECHO_MERGE_S4b.md"; fi
find "$D/runner" -maxdepth 1 -type f \( -name '*.sh' -o -name '*.py' \) -exec chmod +x {} \;
bash "$D/runner/prestart_s4b.sh" || { echo ABORT_PRESTART; exit 2; }
bash "$D/runner/_start_s4b.sh"
bash "$D/runner/wait_header_s4b.sh"

#!/bin/bash
# S4d 启动前：底座 SHA + comics_webp 清单；本轮禁止实启。
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_merge; C=/c/Users/Admin/Documents/Codex
DW=C:/Users/Admin/Documents/Codex/echo_merge; CW=C:/Users/Admin/Documents/Codex
cd "$D" || exit 1; mkdir -p runner/logs
fail(){ echo "PRESTART_FAIL $1"; exit 1; }
h(){ sha256sum "$1" | awk '{print $1}'; }
B=$(sed -n 's/^BRIEF_SHA=//p' runner/BRIEF_SHA.txt | tr -d '\r')
[ "$(h BRIEF_ECHO_MERGE_S4d.md)" = "$B" ] || fail brief_s4d_sha
grep -q "$B" runner/prompt_S4d.md || fail prompt_brief_sha
BASE=$(head -1 runner/BASE_S4c_ZIP_SHA.txt | tr -d '\r')
case "$BASE" in ''|*FILL*|__*) fail base_sha_placeholder;; esac
[ -f box_sync_echo_S4c.zip ] || fail base_zip_missing
[ "$(h box_sync_echo_S4c.zip)" = "$BASE" ] || fail base_zip_sha
# webp staging（PC 无 pdftoppm/cwebp，必须已从 box 拷入）
WEBP=""
WEBPW=""
for cand in "$D/dist/s4d/comics" "$C/materials_purchased/comics_webp"; do
  if [ -f "$cand/SHA256SUMS_webp.txt" ]; then WEBP=$cand; break; fi
done
[ -n "$WEBP" ] || fail comics_webp_missing
case "$WEBP" in
  "$D/dist/s4d/comics") WEBPW="$DW/dist/s4d/comics" ;;
  *) WEBPW="$CW/materials_purchased/comics_webp" ;;
esac
( cd "$WEBP" && sha256sum -c SHA256SUMS_webp.txt ) > runner/logs/preflight_webp_s4d.txt 2>&1 || { cat runner/logs/preflight_webp_s4d.txt | tail -20; fail comics_webp_sha; }
# 页数（Windows Python 要 C:/ 路径）
python - <<PY || fail webp_count
from pathlib import Path
import json
root=Path(r"$WEBPW")
man=json.loads((root/"MANIFEST.json").read_text(encoding="utf-8"))
assert man.get("total")==390, man.get("total")
print("WEBP_TOTAL", man["total"])
PY
[ -f RUNNING_S4c.lock ] && { op=$(sed -n 's/^pid=//p' RUNNING_S4c.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail s4c_still_running; }
[ -f /c/Users/Admin/Documents/Codex/echo_s5a_design/RUNNING_S5a_r2.lock ] && echo "NOTE S5a_r2 lock present — do not touch"
if [ -f RUNNING_S4d.lock ]; then op=$(sed -n 's/^pid=//p' RUNNING_S4d.lock|tr -d '\r'); kill -0 "${op:-0}" 2>/dev/null && fail s4d_lock_live; fi
python runner/gate_s4d.py selftest > runner/logs/gate_selftest_prestart_s4d.log 2>&1 || { tail -20 runner/logs/gate_selftest_prestart_s4d.log; fail gate_selftest; }
chmod +x runner/*.sh
bash -n runner/run_seg_home_s4d.sh || fail runner_syntax
echo PRESTART_OK

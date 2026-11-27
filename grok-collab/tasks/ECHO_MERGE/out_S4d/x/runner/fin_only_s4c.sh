#!/bin/bash
# ECHO_MERGE S4c Fin-only（备用：仅当 wrapper 在 ATTEMPT_END 后、gate 前死掉且 Jarvis 拍「只补 Fin」时用；不重开 Codex）
# 用法：bash /c/Users/Admin/Documents/Codex/echo_merge/runner/fin_only_s4c.sh
set -u
SEG_DIR="${1:-/c/Users/Admin/Documents/Codex/echo_merge}"; TAG=echo_S4c; CODEX_EXIT=EXIT_ECHO_MERGE_S4c.flag
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
RD="$SEG_DIR/runner"; LD="$RD/logs"; RLOG="$LD/${TAG}.fin.log"; FLAG="$RD/EXIT_runner_${TAG}.flag"
ZIP="$SEG_DIR/box_sync_${TAG}.zip"; GATEPY="$RD/gate_s4c.py"; LOCK="$SEG_DIR/RUNNING_S4c.lock"
now(){ date "+%Y-%m-%dT%H:%M:%S+08:00"; }
L(){ echo "$1" | tee -a "$RLOG"; }
: > "$RLOG"; L "FIN_ONLY START $(now) seg=$SEG_DIR"
if [ -f "$LOCK" ]; then op=$(sed -n "s/^pid=//p" "$LOCK" | tr -d "\r"); if [ -n "${op:-}" ] && kill -0 "$op" 2>/dev/null; then L "ABORT live wrapper pid=$op"; exit 9; fi; fi
[ -f "$FLAG" ] && mv "$FLAG" "${FLAG%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag" && L "PREV runner EXIT renamed"
SE=$(python -c "import os;print(int(os.path.getmtime('$LD/preflight_$TAG.log')))" 2>/dev/null || echo 0)
gr=0
python "$GATEPY" full "$SEG_DIR" "$SE" > "$LD/gate_full_$TAG.log" 2>&1 || gr=1
cat "$LD/gate_full_$TAG.log" >> "$RLOG"; why=$(sed -n "s/^GATE_WHY=//p" "$LD/gate_full_$TAG.log")
( cd "$SEG_DIR" && node --test "tests/**/*.test.mjs" ) > "$LD/node_test_after_$TAG.txt" 2>&1; nrc=$?
[ $nrc -eq 0 ] || { gr=1; why="$why node_test_fail"; }
( cd "$SEG_DIR" && shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt ) > "$LD/post_inputs_$TAG.log" 2>&1 || { gr=1; why="$why inputs_changed"; }
python "$GATEPY" matsums check "$SEG_DIR" > "$LD/post_materials_$TAG.log" 2>&1 || { gr=1; why="$why materials_changed"; }
python "$GATEPY" frozen check "$SEG_DIR" > "$LD/post_frozen_$TAG.log" 2>&1 || { gr=1; why="$why frozen_changed"; }
L "GATE rc=$gr why=[$why] node=$nrc"
ev="$SEG_DIR/$CODEX_EXIT $SEG_DIR/STATUS_ECHO_MERGE_S4c.md $LD/gate_full_$TAG.log $LD/node_test_after_$TAG.txt"
if [ $gr -eq 0 ]; then line="PASS $TAG codex_exit=0 gate_ok $(now)"; else line="FAIL $TAG gate:${why:-none} $(now)"; fi
{ echo "$line"; echo "evidence=$ev"; echo "runner_log=$RLOG"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "mode=fin_only"; echo "session=$(cat "$LD/session_$TAG.txt" 2>/dev/null || echo 待补)"; } > "$FLAG"
python - "$SEG_DIR" "$TAG" >> "$RLOG" 2>&1 <<"PYZ"
import zipfile, hashlib, sys
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]; zp=seg/f"box_sync_{tag}.zip"
if zp.exists(): zp.unlink()
skip={".pdf",".xlsx",".xls",".jpx",".jp2",".zip",".bak"}; n=0
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if rel.startswith(("inputs/","tmp_","box_sync_")) or "/tmp_" in rel or "node_modules" in rel or "chrome_profile" in rel or rel.endswith(".lock") or "materials_purchased" in rel or f.suffix.lower() in skip: continue
        z.write(f, rel); n+=1
print(f"ZIP {zp} files={n} sha={hashlib.sha256(zp.read_bytes()).hexdigest()}")
PYZ
echo "zip_sha256=$(shasum -a 256 "$ZIP" | cut -c1-64)（zip 内 flag 不含本行）" >> "$FLAG"
rm -f "$LOCK"; L "$line"

#!/bin/bash
# ECHO_MERGE S4b Fin-only (Jarvis 2026-11-05 02:53: no Codex reopen)
# Usage: bash /c/Users/Admin/Documents/Codex/echo_merge/runner/fin_only_s4b.sh
set -u
SEG_DIR="${1:-/c/Users/Admin/Documents/Codex/echo_merge}"
TAG=echo_S4b
CODEX_EXIT=EXIT_ECHO_MERGE_S4b.flag
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/${TAG}.fin.log"; FLAG="$RD/EXIT_runner_${TAG}.flag"; ST="$RD/STATUS_runner_${TAG}_fin.md"
ZIP="$SEG_DIR/box_sync_${TAG}.zip"; GATEPY="$RD/gate_s4b.py"; LOCK="$SEG_DIR/RUNNING_S4b.lock"
now(){ date "+%Y-%m-%dT%H:%M:%S+08:00"; }
L(){ echo "$1" | tee -a "$RLOG"; }
: > "$RLOG"
L "FIN_ONLY START $(now) seg=$SEG_DIR jarvis=fin_only_no_codex_reopen"
if [ -f "$FLAG" ]; then mv "$FLAG" "${FLAG%.flag}_prev_corrupt_$(date +%Y%m%d_%H%M%S).flag"; L "PREV corrupt runner EXIT renamed"; fi
if [ -f "$LOCK" ]; then
  op=$(sed -n "s/^pid=//p" "$LOCK" | tr -d "\r")
  if [ -n "${op:-}" ] && kill -0 "$op" 2>/dev/null; then
    L "ABORT live wrapper pid=$op"; echo "FAIL $TAG fin_blocked_live_pid_$op $(now)" > "$FLAG"; exit 9
  fi
fi
printf "task=ECHO_MERGE_S4b\nstate=fin_only\nstatus=fin_only_gating\npid=%s\nstage=S4b_fin\ntag=%s\nhost=haoyang-home-pc\nmachineId=bf0da956-5960-4ecc-9262-e5ad29506691\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\njarvis_decision=fin_only_no_codex_reopen\n" \
  "$$" "$TAG" "$(now)" "$(now)" "$(date +%s)" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"
mkzip(){
  python - "$SEG_DIR" "$TAG" <<"PYZ"
import zipfile, hashlib, sys
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]
zp=seg/f"box_sync_{tag}.zip"
if zp.exists(): zp.unlink()
skip_ext={".pdf",".xlsx",".xls",".jpx",".jp2",".zip"}
n=0
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if rel.startswith(("inputs/","tmp_","box_sync_")) or "/tmp_" in rel or "node_modules" in rel or "chrome_profile" in rel or rel.endswith("RUNNING.lock") or rel.endswith("RUNNING_S4b.lock") or "materials_purchased" in rel or f.suffix.lower() in skip_ext:
            continue
        z.write(f, rel); n+=1
print(f"ZIP {zp} files={n} size={zp.stat().st_size} sha={hashlib.sha256(zp.read_bytes()).hexdigest()}")
PYZ
}
Fin(){
  local line="$1 $TAG $2 $(now)"
  L "EXIT $line"
  { echo "$line"; echo "evidence=$3"; echo "runner_log=$RLOG"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "mode=fin_only"; echo "session=$(cat "$LD/session_$TAG.txt" 2>/dev/null || echo 01a1a799-24ca-7002-99f7-9534785b4260)"; } > "$FLAG.tmp"
  mkzip >> "$RLOG" 2>&1
  echo "zip_sha256=$(shasum -a 256 "$ZIP" 2>/dev/null|cut -c1-64)" >> "$FLAG.tmp"
  mv "$FLAG.tmp" "$FLAG"
  rm -f "$LOCK"
  echo "$line"; exit 0
}
python "$GATEPY" exitflag "$SEG_DIR/$CODEX_EXIT" > "$LD/fin_codex_exit_$TAG.log" 2>&1
ce=$?
first=$(sed -n "s/^first=\[\(.*\)\]/\1/p" "$LD/fin_codex_exit_$TAG.log" | head -1)
if [ $ce -ne 0 ]; then
  L "ABORT Codex EXIT not S4b PASS first=[$first]"
  Fin FAIL "codex_exit_not_pass" "$SEG_DIR/$CODEX_EXIT $LD/fin_codex_exit_$TAG.log"
fi
L "CODEX_EXIT OK first=[$first]"
L "CODEX_DONE synthetic fin_only $(now)"
gr=0
python "$GATEPY" full "$SEG_DIR" > "$LD/gate_full_$TAG.log" 2>&1 || gr=1
cat "$LD/gate_full_$TAG.log" >> "$RLOG"
why=$(sed -n "s/^GATE_WHY=//p" "$LD/gate_full_$TAG.log")
( cd "$SEG_DIR" && node --test "tests/**/*.test.mjs" ) > "$LD/node_test_after_$TAG.txt" 2>&1
nrc=$?
L "NODE_TEST rc=$nrc $(grep -E "^# (pass|fail)" "$LD/node_test_after_$TAG.txt" | tr "\n" " ")"
[ $nrc -eq 0 ] || { gr=1; why="$why node_test_fail"; }
( cd "$SEG_DIR" && shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt ) > "$LD/post_inputs_$TAG.log" 2>&1 || { gr=1; why="$why inputs_changed"; }
python "$GATEPY" matsums check "$SEG_DIR" > "$LD/post_materials_$TAG.log" 2>&1 || { gr=1; why="$why materials_changed"; }
L "GATE rc=$gr why=[$why]"
{
  echo "# STATUS（runner Fin-only）$TAG"
  echo "- 开始：$(now)|mode=fin_only|no Codex reopen"
  echo "- Codex EXIT: OK"
  echo "- gate: $(tail -1 "$LD/gate_full_$TAG.log")|node_test rc=$nrc|why=$why"
} > "$ST"
ev="$SEG_DIR/$CODEX_EXIT $SEG_DIR/STATUS_ECHO_MERGE_S4b.md $LD/gate_full_$TAG.log $LD/node_test_after_$TAG.txt"
if [ $gr -eq 0 ]; then Fin PASS "codex_exit=0 gate_ok" "$ev"; else Fin FAIL "gate:$why codex_exit=0" "$ev $RLOG"; fi

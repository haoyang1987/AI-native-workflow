#!/bin/bash
# ECHO_MERGE S4c Fin-only（Jarvis 2026-11-05：只修 gate、只补 Fin，不重开 Codex）
# 用法（box）：bash fin_only_s4c.sh /tmp/s4c_fin_root/echo_merge [/path/to/fixed/gate_s4c.py]
# 用法（PC）：bash /c/Users/Admin/Documents/Codex/echo_merge/runner/fin_only_s4c.sh
set -u
SEG_DIR="${1:-/c/Users/Admin/Documents/Codex/echo_merge}"
GATE_FIXED="${2:-}"
TAG=echo_S4c
CODEX_EXIT=EXIT_ECHO_MERGE_S4c.flag
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/${TAG}.fin.log"; FLAG="$RD/EXIT_runner_${TAG}.flag"; ST="$RD/STATUS_runner_${TAG}_fin.md"
# also write fin STATUS to seg root for pull convenience
ST_ROOT="$SEG_DIR/STATUS_runner_echo_S4c_fin.md"
ZIP="$SEG_DIR/box_sync_${TAG}.zip"
if [ -n "$GATE_FIXED" ] && [ -f "$GATE_FIXED" ]; then GATEPY="$GATE_FIXED"; else GATEPY="$RD/gate_s4c.py"; fi
LOCK="$SEG_DIR/RUNNING_S4c.lock"
now(){ date "+%Y-%m-%dT%H:%M:%S+08:00"; }
L(){ echo "$1" | tee -a "$RLOG"; }
: > "$RLOG"
L "FIN_ONLY START $(now) seg=$SEG_DIR gate=$GATEPY jarvis=fin_only_no_codex_reopen"
L "NOTE do_not_touch echo_s5a_design ai_board_s3"
if [ -f "$LOCK" ]; then
  op=$(sed -n "s/^pid=//p" "$LOCK" | tr -d "\r")
  if [ -n "${op:-}" ] && kill -0 "$op" 2>/dev/null; then
    L "ABORT live wrapper pid=$op"; echo "FAIL $TAG fin_blocked_live_pid_$op $(now)" > "$FLAG"; exit 9
  fi
fi
# rename old FAIL runner EXIT
if [ -f "$FLAG" ]; then mv "$FLAG" "${FLAG%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag"; L "PREV runner EXIT renamed"; fi
# pre/post frozen+materials snapshots
PRE_MAT="$LD/fin_pre_materials_$TAG.log"; PRE_FRZ="$LD/fin_pre_frozen_$TAG.log"
POST_MAT="$LD/fin_post_materials_$TAG.log"; POST_FRZ="$LD/fin_post_frozen_$TAG.log"
python3 "$GATEPY" matsums check "$SEG_DIR" > "$PRE_MAT" 2>&1 || { L "ABORT pre materials"; cat "$PRE_MAT" | tee -a "$RLOG"; echo "FAIL $TAG preflight_materials $(now)" > "$FLAG"; exit 2; }
python3 "$GATEPY" frozen check "$SEG_DIR" > "$PRE_FRZ" 2>&1 || { L "ABORT pre frozen"; cat "$PRE_FRZ" | tee -a "$RLOG"; echo "FAIL $TAG preflight_frozen $(now)" > "$FLAG"; exit 2; }
L "PRE materials+frozen OK"
# start_epoch: prefer session start from STATUS/lock-ish; else 0
SE=$(python3 - <<PY
from pathlib import Path
import re, time
# evidence mtimes ~12:19; session started ~10:12
print(0)
PY
)
gr=0
python3 "$GATEPY" exitflag "$SEG_DIR/$CODEX_EXIT" > "$LD/fin_codex_exit_$TAG.log" 2>&1
ce=$?
first=$(sed -n "s/^first=\[\(.*\)\]/\1/p" "$LD/fin_codex_exit_$TAG.log" | head -1)
if [ $ce -ne 0 ]; then
  L "ABORT Codex EXIT not S4c PASS first=[$first]"
  echo "FAIL $TAG codex_exit_not_pass $(now)" > "$FLAG"; exit 3
fi
L "CODEX_EXIT OK first=[$first]"
python3 "$GATEPY" full "$SEG_DIR" "$SE" > "$LD/gate_full_$TAG.log" 2>&1 || gr=1
cat "$LD/gate_full_$TAG.log" >> "$RLOG"
why=$(sed -n "s/^GATE_WHY=//p" "$LD/gate_full_$TAG.log")
( cd "$SEG_DIR" && node --test 'tests/**/*.test.mjs' ) > "$LD/node_test_after_$TAG.txt" 2>&1
nrc=$?
L "NODE_TEST rc=$nrc $(grep -E '^# (pass|fail|tests)' "$LD/node_test_after_$TAG.txt" | tr '\n' ' ')"
[ $nrc -eq 0 ] || { gr=1; why="$why node_test_fail"; }
if [ -f "$SEG_DIR/runner/INPUTS_SHA256SUMS.txt" ]; then
  ( cd "$SEG_DIR" && shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt ) > "$LD/post_inputs_$TAG.log" 2>&1 || { gr=1; why="$why inputs_changed"; }
fi
python3 "$GATEPY" matsums check "$SEG_DIR" > "$POST_MAT" 2>&1 || { gr=1; why="$why materials_changed"; }
python3 "$GATEPY" frozen check "$SEG_DIR" > "$POST_FRZ" 2>&1 || { gr=1; why="$why frozen_changed"; }
L "GATE rc=$gr why=[$why]"
# confusion stats from audit (non-blocking)
python3 - "$SEG_DIR" "$LD/fin_confusion_$TAG.md" <<'PYC'
import json, sys
from pathlib import Path
from collections import Counter
seg=Path(sys.argv[1]); outp=Path(sys.argv[2])
au=json.loads((seg/'out'/'s4c_topic_audit.json').read_bytes().decode('utf-8-sig'))
items=au.get('items') or []
fixed=[a for a in items if a.get('verdict')=='fixed']
# topics_before / topics_after may be lists
pairs=Counter(); before_c=Counter(); after_c=Counter()
for a in fixed:
    tb=a.get('topics_before') or a.get('topicsBefore') or []
    ta=a.get('topics_after') or a.get('topicsAfter') or a.get('topics') or []
    if isinstance(tb,str): tb=[tb]
    if isinstance(ta,str): ta=[ta]
    # pair each before→after as sorted frozensets join
    b=','.join(tb) if isinstance(tb,(list,tuple)) else str(tb)
    af=','.join(ta) if isinstance(ta,(list,tuple)) else str(ta)
    pairs[(b,af)] += 1
    for x in (tb if isinstance(tb,(list,tuple)) else [tb]): before_c[str(x)] += 1
    for x in (ta if isinstance(ta,(list,tuple)) else [ta]): after_c[str(x)] += 1
acc=au.get('accuracy')
lines=[]
lines.append(f"# S4c 抽检 fixed 混淆统计（Fin，非挡门）")
lines.append(f"- audit population={au.get('population')} sample_size={au.get('sample_size')} seed={au.get('seed')} accuracy={acc}")
lines.append(f"- fixed 条数={len(fixed)}（声明约 122 则以产物为准）")
lines.append(f"- 首判一致率={acc} → 未抽检约 95% 中可能有约 {(1-float(acc or 0))*100:.1f}% 同类误差（粗估，非实测）")
lines.append("## 改前类别（fixed 中出现次数）")
for k,v in before_c.most_common(15):
    lines.append(f"- {k}: {v}")
lines.append("## 改后类别（fixed 中出现次数）")
for k,v in after_c.most_common(15):
    lines.append(f"- {k}: {v}")
lines.append("## 前若干对 改前→改后")
for (b,a),v in pairs.most_common(20):
    lines.append(f"- `{b}` → `{a}`: {v}")
outp.write_text('\n'.join(lines)+'\n', encoding='utf-8')
print(f"CONFUSION fixed={len(fixed)} pairs={len(pairs)} written={outp}")
PYC
mkzip(){
  python3 - "$SEG_DIR" "$TAG" <<'PYZ'
import zipfile, hashlib, sys
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]
zp=seg/f"box_sync_{tag}.zip"
if zp.exists(): zp.unlink()
skip={".pdf",".xlsx",".xls",".jpx",".jp2",".zip",".bak"}; n=0
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if rel.startswith(("inputs/","tmp_","box_sync_")) or "/tmp_" in rel or "node_modules" in rel or "chrome_profile" in rel or rel.endswith(".lock") or "materials_purchased" in rel or f.suffix.lower() in skip:
            continue
        z.write(f, rel); n+=1
print(f"ZIP {zp} files={n} size={zp.stat().st_size} sha={hashlib.sha256(zp.read_bytes()).hexdigest()}")
PYZ
}
Fin(){
  local line="$1 $TAG $2 $(now)"
  L "EXIT $line"
  { echo "$line"; echo "evidence=$3"; echo "runner_log=$RLOG"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "mode=fin_only"; echo "session=$(cat "$LD/session_$TAG.txt" 2>/dev/null || echo 01a1a9b9-4e5b-70c2-ae19-957c0df8c063)"; echo "gate_fixed=$GATEPY"; } > "$FLAG.tmp"
  mkzip >> "$RLOG" 2>&1
  echo "zip_sha256=$(sha256sum "$ZIP" 2>/dev/null | awk '{print $1}')" >> "$FLAG.tmp"
  mv "$FLAG.tmp" "$FLAG"
  rm -f "$LOCK"
  echo "$line"
}
# STATUS fin
{
  echo "# STATUS（runner Fin-only）$TAG"
  echo "- 开始：$(now)｜mode=fin_only｜不重开 Codex｜Jarvis 定只修 gate 补 Fin"
  echo "- gate 改前 sha256：1306eb052d8fcb9bb4596455785a9613763ad4b2bf28f93191d4a9807a165fdd"
  echo "- gate 改后（本 Fin 所用）sha256：$(sha256sum "$GATEPY" | awk '{print $1}')"
  echo "- Codex EXIT: OK first=[$first]"
  echo "- pre materials: $(tail -1 "$PRE_MAT")"
  echo "- pre frozen: $(tail -1 "$PRE_FRZ")"
  echo "- gate full: $(tail -1 "$LD/gate_full_$TAG.log")｜why=$why｜node_test rc=$nrc"
  echo "- post materials: $(tail -1 "$POST_MAT")"
  echo "- post frozen: $(tail -1 "$POST_FRZ")"
  echo "- 混淆统计：见 $LD/fin_confusion_$TAG.md（不挡 PASS）"
  echo "- 禁止：未碰 echo_s5a_design / ai_board_s3；未部署未 push"
} > "$ST"
cp -f "$ST" "$ST_ROOT"
cp -f "$LD/fin_confusion_$TAG.md" "$SEG_DIR/fin_confusion_S4c.md" 2>/dev/null || true
ev="$SEG_DIR/$CODEX_EXIT $SEG_DIR/STATUS_ECHO_MERGE_S4c.md $LD/gate_full_$TAG.log $LD/node_test_after_$TAG.txt $ST_ROOT"
if [ $gr -eq 0 ]; then Fin PASS "codex_exit=0 gate_ok" "$ev"; else Fin FAIL "gate:${why:-none} codex_exit=0" "$ev $RLOG"; fi

#!/bin/bash
# COMIC_SCENE_STYLE runner（家里 PC Haoyang）：硬超时自 HEADER_OK 起 90min（无 HEADER 最多等 25min）；满载同档 600s 最多 6 轮后停。
# 用法：run_seg_home_comic_scene_style.sh <SEG_DIR>
# 档位写死 gpt-6-astra / ultra / service_tier=default；拒绝 priority/fast；--disable memories --disable hooks；新会话不 resume。
# 由 _start 拷到 SEG 外 _runner_exec/ 执行；Codex 写 runner EXIT → 门禁 FAIL。
# HEADER 同时解析 stdout（CLOG）和 stderr（ERR）。干净包含 390 张 webp，不含浏览器配置/缓存/数据库。
set -u
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
winpid(){ cat "/proc/$1/winpid" 2>/dev/null; }

SEG_DIR="${1:?SEG_DIR}"
TAG=comic_scene_style
MODEL=gpt-6-astra
EFFORT=ultra
PROMPT=in/prompt_COMIC_SCENE_STYLE.md
CODEX_EXIT=out/EXIT_COMIC_SCENE_STYLE.json
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
CODEX=$(command -v codex || true)
EXD=$(cd "$(dirname "$0")" && pwd)
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD" "$SEG_DIR/out" "$SEG_DIR/work"
RLOG="$LD/$TAG.runner.log"; CLOG="$LD/codex_$TAG.out.log"; ERR="$LD/codex_$TAG.err.log"
FLAG="$RD/EXIT_runner_$TAG.flag"; ST="$RD/STATUS_runner_$TAG.md"
LOCK="$SEG_DIR/RUNNING_COMIC_SCENE_STYLE.lock"
ZIP="$SEG_DIR/box_sync_${TAG}_clean.zip"; SESF="$LD/session_$TAG.txt"; LAST="$LD/last_msg_$TAG.txt"
GATEPY="$EXD/gate_comic_scene_style.py"
MAXCAP=6; MAXOTHER=3; WAIT=600; TIMEOUT_MIN=90; HEADER_WAIT_MIN=25
HBPID=""; CAPFIRST=""; CAPFIRST_EPOCH=""; STATE=running; PHASE=starting; CPID=""; NCAP=0; nOther=0; FIN_DONE=0; STARTED=""
PY=/c/Users/Admin/Documents/Codex/_tools/python312/python.exe
[ -x "$PY" ] || PY=python
BRIEF_SHA=1479d58af14c8329cf67e578c7cb9458dbccd728054f7e7df886c3e84ce2e23d
BASE_SHA=69956cac92268affe44bb90e1b38f5582251e92562a76564b7a25f5a76de0625
STILL_SHA=6ad7d5c0884390e79026b3a4262a200d109e2a4d14ee32a032557fc380cf1f38

L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
killtree(){ local p="$1"; [ -z "$p" ] && return; local w; w=$(winpid "$p"); [ -n "$w" ] && taskkill //F //T //PID "$w" >> "$RLOG" 2>&1; kill "$p" 2>/dev/null; }
cap_first_mark(){ if [ -z "$CAPFIRST" ] && [ -f "$LOCK" ]; then CAPFIRST=$(sed -n 's/^capacity_first_at=//p' "$LOCK" | head -1); CAPFIRST_EPOCH=$(sed -n 's/^capacity_first_epoch=//p' "$LOCK" | head -1); fi; if [ -z "$CAPFIRST" ]; then CAPFIRST=$(now); CAPFIRST_EPOCH=$(date +%s); L "CAPACITY_FIRST_AT $CAPFIRST epoch=$CAPFIRST_EPOCH"; fi; }
write_lock(){ local sess="pending"; [ -s "$SESF" ] && sess=$(cat "$SESF")
  if [ -z "$CAPFIRST" ] && [ -f "$LOCK" ]; then CAPFIRST=$(sed -n 's/^capacity_first_at=//p' "$LOCK" | head -1); CAPFIRST_EPOCH=$(sed -n 's/^capacity_first_epoch=//p' "$LOCK" | head -1); fi
  {
  printf 'task=ECHO_MERGE_COMIC_SCENE_STYLE\nstate=%s\nphase=%s\nsession=%s\npid=%s\nwrapper_pid=%s\nwrapper_winpid=%s\ncodex_pid=%s\ncodex_winpid=%s\nstage=%s\nhop=1\nmodel=%s\neffort=%s\ntier=default\ncapacity_retries=%s\nhost=haoyang-home-pc\nmachineId=bf0da956-5960-4ecc-9262-e5ad29506691\nbrief_sha=%s\nhard_timeout_min=%s\ntimeout_from=HEADER_OK\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\n' \
   "$STATE" "$PHASE" "$sess" "$$" "$$" "$(winpid $$)" "${CPID:-none}" "$( [ -n "$CPID" ] && winpid "$CPID" || echo none)" "$TAG" "$MODEL" "$EFFORT" "$NCAP" "$BRIEF_SHA" "$TIMEOUT_MIN" "$STARTED" "$(now)" "$(date +%s)"
  if [ -n "$CAPFIRST" ]; then printf 'capacity_first_at=%s\ncapacity_first_epoch=%s\n' "$CAPFIRST" "$CAPFIRST_EPOCH"; fi
  } > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"
}
cleanup(){ [ -n "$HBPID" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
on_exit(){ if [ "$FIN_DONE" != 1 ]; then echo "FAIL $TAG wrapper_aborted phase=$PHASE $(now)" > "$FLAG"; echo "EXIT FAIL $TAG wrapper_aborted phase=$PHASE $(now)" >> "$RLOG"; fi; cleanup; }

file_sha(){ "$PY" -c 'import hashlib,sys
h=hashlib.sha256()
with open(sys.argv[1],"rb") as f:
    for c in iter(lambda:f.read(1024*1024), b""):
        h.update(c)
print(h.hexdigest())' "$1"; }

Fin(){
  local line="$1 $TAG $2 $(now)"; L "EXIT $line"
  { echo "$line"
    for e in $3; do
      case "$e" in
        /tmp/*) echo "evidence_rejected_tmp=$e";;
        *) echo "evidence=$e sha256=$(shasum -a 256 "$e" 2>/dev/null|cut -c1-64)";;
      esac
    done
    echo "runner_log=$RLOG"
    echo "codex_err_log=$ERR"
    echo "codex_out_log=$CLOG"
    echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"
    echo "zip=$ZIP"
    echo "model=$MODEL effort=$EFFORT tier=default"
    echo "session=$(cat "$SESF" 2>/dev/null || echo 待补)"
  } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  FIN_DONE=1; mv "$FLAG.tmp" "$FLAG"
  "$PY" - "$SEG_DIR" "$TAG" <<'PYZ' >> "$RLOG" 2>&1
import zipfile, hashlib, sys
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]
# clean delivery pack: complete site + reports, 390 webp, no browser config/cache/db
clean=seg/f"box_sync_{tag}_clean.zip"
ev=seg/f"box_sync_{tag}_evidence.zip"
for zp in (clean, ev):
    if zp.exists(): zp.unlink()
bad_parts=("chrome_topic_qa_", "chrome_profile", "Login Data", "Local State", "IndexedDB", "Service Worker", "GPUCache", "Code Cache", "Local Storage", "Session Storage", "Cookies", "TransportSecurity", "node_modules", "__pycache__")

def is_bad(rel: str) -> bool:
    r=rel.replace("\\","/")
    low=r.lower()
    if any(b.lower() in low for b in bad_parts):
        return True
    if rel.endswith(".lock") or rel.endswith(".bak"):
        return True
    return False

# clean pack
added=0
with zipfile.ZipFile(clean,"w",zipfile.ZIP_DEFLATED) as z:
    site=seg/"out"/"dist"/"site"
    if site.is_dir():
        for f in site.rglob("*"):
            if not f.is_file(): continue
            rel="dist/site/"+f.relative_to(site).as_posix()
            if is_bad(rel): continue
            z.write(f, rel); added+=1
    for name in (
        "out/STATUS_COMIC_SCENE_STYLE.md",
        "out/EXIT_COMIC_SCENE_STYLE.json",
        "out/FRONTEND_COMIC_SCENE_STYLE.patch",
    ):
        p=seg/name
        if p.is_file():
            z.write(p, Path(name).name); added+=1
    for sub in ("out/shots", "out/skill_evidence"):
        d=seg/sub
        if d.is_dir():
            for f in d.rglob("*"):
                if not f.is_file() or is_bad(str(f)): continue
                z.write(f, f.relative_to(seg/"out").as_posix()); added+=1
print("CLEAN_ZIP %s files=%s size=%s sha=%s" % (clean, added, clean.stat().st_size if clean.exists() else 0, hashlib.sha256(clean.read_bytes()).hexdigest() if clean.exists() else "missing"))

# evidence pack: logs/flags/status/exit/shots/patch/skill_evidence, no in/, no webp (images live in clean pack)
skip_pref=("in/","base/","prev_","tmp_","box_sync_","materials_purchased/","work/chrome")
with zipfile.ZipFile(ev,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if rel.startswith(skip_pref) or is_bad(rel): continue
        if rel.lower().endswith((".pdf",".webp")): continue
        if rel.startswith("out/dist/"): continue
        z.write(f, rel)
print("EVIDENCE_ZIP %s size=%s sha=%s" % (ev, ev.stat().st_size, hashlib.sha256(ev.read_bytes()).hexdigest()))
PYZ
  echo "zip_sha256=$(shasum -a 256 "$ZIP" 2>/dev/null|cut -c1-64)（zip 内 flag 不含本行）" >> "$FLAG"
  evz="$SEG_DIR/box_sync_${TAG}_evidence.zip"
  echo "evidence_zip=$evz sha256=$(shasum -a 256 "$evz" 2>/dev/null|cut -c1-64)" >> "$FLAG"
  cleanup
  exit 0
}

trap 'on_exit' EXIT
: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"; echo "- 开始：$STARTED（Asia/Shanghai）｜模型 $MODEL｜推理 $EFFORT｜service_tier=default（未开 priority/fast）｜新会话不 resume｜--disable memories --disable hooks｜hop=1"; echo "- runner：$0（PID $$，Windows PID $(winpid $$)）｜段目录 $SEG_DIR｜机=家里PC Haoyang｜硬超时自 HEADER_OK 起 ${TIMEOUT_MIN}min（无 HEADER 最多 ${HEADER_WAIT_MIN}min）｜BRIEF sha256=1479d58a…"; } > "$ST"
L "START $STARTED pid=$$ winpid=$(winpid $$) tag=$TAG model=$MODEL effort=$EFFORT tier=default seg=$SEG_DIR host=haoyang-home-pc"

case "$MODEL $EFFORT" in *priority*|*fast*) L "REJECT priority/fast in args"; Fin FAIL reject_priority "$RLOG";; esac
[ -n "$CODEX" ] || Fin FAIL codex_missing "codex_not_in_PATH"
for f in "$FLAG" "$SEG_DIR/$CODEX_EXIT"; do [ -f "$f" ] && mv "$f" "${f}.prev_$(date +%Y%m%d_%H%M%S)" && L "PREV renamed $f"; done

if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK" | tr -d '\r' | head -1)
  he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | tr -d '\r' | head -1)
  age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then
    L "LOCKED live pid=$op age=${age}s -> 不开第二份"
    echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"
    FIN_DONE=1; trap - EXIT; exit 9
  fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"
  S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"
  mv "$LOCK" "$LD/RUNNING_COMIC_SCENE_STYLE.lock.stale_$(date +%H%M%S)"
fi

PHASE=preflight; write_lock
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && echo "HEARTBEAT $(now)" >> "$RLOG" && touch "$LD/.hb_request"; done ) &
HBPID=$!

Z="$SEG_DIR/in/box_sync_topic_comic_nav_clean.zip"
[ -f "$Z" ] || Fin FAIL missing_base_zip "$Z"
zsh=$(file_sha "$Z")
[ "$zsh" = "$BASE_SHA" ] || Fin FAIL base_zip_sha "$zsh"
BSHA=$(file_sha "$SEG_DIR/in/BRIEF_COMIC_SCENE_STYLE.md")
[ "$BSHA" = "$BRIEF_SHA" ] || Fin FAIL brief_sha "$BSHA"
STILL=""
for cand in "$SEG_DIR/in/raw/${STILL_SHA}.png" "$SEG_DIR/in/raw/xhs_ielts_vocab_scene_still.png"; do
  if [ -f "$cand" ]; then STILL="$cand"; break; fi
done
[ -n "$STILL" ] || Fin FAIL missing_official_still "$SEG_DIR/in/raw"
ssh=$(file_sha "$STILL")
[ "$ssh" = "$STILL_SHA" ] || Fin FAIL still_sha "$ssh"
for sk in ui-ux-pro-max redesign-existing-projects canvas-design; do
  [ -f "$SEG_DIR/in/skills/$sk/SKILL.md" ] || Fin FAIL "missing_skill_$sk" "$SEG_DIR/in/skills/$sk/SKILL.md"
done
[ -f "$SEG_DIR/$PROMPT" ] || Fin FAIL missing_prompt "$PROMPT"
[ -f "$GATEPY" ] || Fin FAIL missing_gate "$GATEPY"
"$PY" "$GATEPY" selftest >> "$RLOG" 2>&1 || Fin FAIL gate_selftest_fail "$RLOG"
L "PREFLIGHT zip+brief+still+skills SHA OK; still=$STILL; codex=$($CODEX --version 2>&1); py=$PY"
S "- preflight：底座 zip 69956cac…、BRIEF 1479d58a…、静帧 6ad7d5c0…、三 skill SHA/路径 OK；gate selftest OK；codex=$($CODEX --version 2>&1 | tr '\r' ' ')"

round=0
code=1
while :; do
  round=$((round+1))
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $(now)"
  st=$(date +%s); hdr_ts=0; PHASE=codex; STATE=running
  : > "$LAST"
  : > "$CLOG"
  : > "$ERR"
  ( cd "$SEG_DIR" && exec "$CODEX" exec --disable memories --disable hooks -m "$MODEL" -c model_reasoning_effort="$EFFORT" -c service_tier=default -C "$SEG_DIR" -s workspace-write --skip-git-repo-check -o "$LAST" - < "$SEG_DIR/$PROMPT" >> "$CLOG" 2>> "$ERR" ) &
  CPID=$!; echo "$CPID" > "$LD/codex_$TAG.pid"
  L "CHILD codex_pid=$CPID winpid=$(winpid $CPID) args=exec --disable memories --disable hooks -m $MODEL -c model_reasoning_effort=$EFFORT -c service_tier=default"
  write_lock
  bad=""; hdr=0
  while kill -0 "$CPID" 2>/dev/null; do
    sleep 5
    [ -f "$LD/.hb_request" ] && rm -f "$LD/.hb_request" && write_lock
    if [ "$hdr" != 1 ]; then
      new=$( { [ -s "$CLOG" ] && tr -d '\r' < "$CLOG"; echo; [ -s "$ERR" ] && tr -d '\r' < "$ERR"; } 2>/dev/null | tail -n 160 )
      mm=$(echo "$new" | sed -n 's/^[Mm]odel: *//p' | head -1)
      me=$(echo "$new" | sed -n 's/^[Rr]easoning effort: *//p' | head -1)
      sid=$(echo "$new" | sed -n 's/^[Ss]ession id: *//p' | head -1)
      # also accept compact HEADER model=... reasoning_effort=... session=...
      if [ -z "$mm" ]; then mm=$(echo "$new" | sed -n 's/.*model=\([^[:space:]]*\).*/\1/p' | head -1); fi
      if [ -z "$me" ]; then me=$(echo "$new" | sed -n 's/.*reasoning_effort=\([^[:space:]]*\).*/\1/p' | head -1); fi
      if [ -z "$sid" ]; then sid=$(echo "$new" | sed -n 's/.*session=\([^[:space:]]*\).*/\1/p' | head -1); fi
      if [ -n "$mm" ] && [ -n "$me" ]; then
        hdr=1
        hdr_ts=$(date +%s)
        L "HEADER_OK r$round model=$mm reasoning_effort=$me session=$sid tier=default $(now) clock=${TIMEOUT_MIN}min_from_here"
        [ -n "$sid" ] && echo "$sid" > "$SESF" && write_lock
        S "- HEADER_OK r$round：model=$mm reasoning_effort=$me session=$sid $(now)；硬超时自此时起 ${TIMEOUT_MIN}min"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then bad="model=$mm effort=$me"; L "HEADER_MISMATCH -> kill"; killtree $CPID; fi
      fi
    fi
    nows=$(date +%s)
    if [ "$hdr" = 1 ]; then
      if [ $(( nows - hdr_ts )) -gt $((TIMEOUT_MIN*60)) ]; then L "TIMEOUT ${TIMEOUT_MIN}min after HEADER_OK -> kill"; killtree $CPID; fi
    else
      if [ $(( nows - st )) -gt $((HEADER_WAIT_MIN*60)) ]; then L "NO_HEADER ${HEADER_WAIT_MIN}min -> kill"; killtree $CPID; fi
    fi
  done
  wait "$CPID"; code=$?
  CPID=""
  case "$bad" in
    "") ;;
    *) Fin FAIL "MODEL_HEADER_MISMATCH_$bad" "$RLOG";;
  esac
  if [ "$code" -eq 0 ]; then break; fi
  tailtxt=$( { tr -d '\r' < "$ERR"; echo; tr -d '\r' < "$CLOG"; } 2>/dev/null | tail -n 120 )
  kind=""
  if echo "$tailtxt" | grep -Eiq 'model_not_found|does not exist|unknown model|unsupported model|model.*not available'; then kind=nomodel
  elif echo "$tailtxt" | grep -Eiq 'capacity|overloaded|usage.?limit|rate.?limit|429|server busy|too many requests'; then kind=capacity
  elif echo "$tailtxt" | grep -Eiq 'network|connection reset|timeout|temporar'; then kind=network
  fi
  [ "$kind" = nomodel ] && Fin FAIL "MODEL_UNAVAILABLE_$MODEL(不降级)" "$ERR"
  if [ "$kind" = capacity ]; then
    NCAP=$((NCAP+1)); PHASE=capacity_retry; cap_first_mark; write_lock
    L "RETRYABLE capacity #$NCAP/$MAXCAP"; S "- 满载 #$NCAP/$MAXCAP（$(now)），同档 ${WAIT}s 后重试"
    [ $NCAP -ge $MAXCAP ] && Fin FAIL "BLOCKED_capacity_${MAXCAP}_rounds" "$RLOG"
  elif [ -n "$kind" ]; then
    nOther=$((nOther+1)); L "RETRYABLE $kind #$nOther/$MAXOTHER"
    [ "$nOther" -gt $MAXOTHER ] && Fin FAIL "BLOCKED_${kind}_retries" "$ERR"
  else
    break
  fi
  L "WAIT ${WAIT}s same-tier"
  ws=0; while [ $ws -lt $WAIT ]; do sleep 15; ws=$((ws+15)); [ -f "$LD/.hb_request" ] && rm -f "$LD/.hb_request" && write_lock; done
done

PHASE=gating; write_lock
L "CODEX_DONE exit=$code rounds=$round cap=$NCAP $(now)"
if grep -q '```ask' "$LAST" 2>/dev/null || grep -q '```ask' "$CLOG" 2>/dev/null || grep -q '```ask' "$ERR" 2>/dev/null; then
  L "ASK block detected"
  S "- Codex 输出含 ask 块（box 锁应改 state=waiting_ask）"
  STATE=waiting_ask; write_lock
fi
if [ -f "$FLAG" ]; then
  L "runner flag written by codex -> FAIL"
  mv "$FLAG" "${FLAG}.tampered_$(date +%H%M%S)"
  Fin FAIL runner_exit_written_by_codex "$RLOG"
fi
gr=1
"$PY" "$GATEPY" "$SEG_DIR" > "$LD/gate_full_$TAG.log" 2>&1 && gr=0
L "GATE rc=$gr codex_exit=$code log=$LD/gate_full_$TAG.log"
S "- gate rc=$gr（$(now)）codex_exit=$code"
# require standard GATE_FULL form in the log
if ! grep -q '^GATE_FULL=' "$LD/gate_full_$TAG.log" 2>/dev/null; then
  L "GATE_LOG_FORM missing GATE_FULL="
  S "- gate 日志缺 GATE_FULL= 行（$(now)）"
  Fin FAIL "gate_log_form_missing GATE_FULL gate_rc=$gr codex_exit=$code" "$LD/gate_full_$TAG.log $RLOG"
fi
if [ $gr -eq 0 ] && [ "$code" -eq 0 ]; then
  Fin PASS "codex_exit=$code gate_ok" "$SEG_DIR/out/EXIT_COMIC_SCENE_STYLE.json $SEG_DIR/out/STATUS_COMIC_SCENE_STYLE.md $LD/gate_full_$TAG.log"
else
  Fin FAIL "gate_rc=$gr codex_exit=$code" "$LD/gate_full_$TAG.log $RLOG"
fi

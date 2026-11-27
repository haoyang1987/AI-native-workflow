#!/bin/bash
# 家里 PC AI_BOARD S3 runner（2026-11-05 Web；S2 口径 + S4c main()/副本/trap + 满载重开跳过早杀）
# 用法：run_seg_home_s3.sh <SEG_DIR> <TAG> <MODEL> <EFFORT> <PROMPT相对> <EXPECTED相对> <CODEX_EXIT相对>
main(){
set -u
SEG_DIR="$1"; TAG="$2"; MODEL="$3"; EFFORT="$4"; PROMPT="$5"; EXPECTED="$6"; CODEX_EXIT="$7"
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
CODEX=$(command -v codex || true)
EXD=$(cd "$(dirname "$0")" && pwd)
export AI_BOARD_SEG="$SEG_DIR"
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/$TAG.runner.log"; CLOG="$LD/codex_$TAG.out.log"; ERR="$LD/codex_$TAG.err.log"
FLAG="$RD/EXIT_runner_$TAG.flag"; ST="$RD/STATUS_runner_$TAG.md"; LOCK="$SEG_DIR/RUNNING_AI_BOARD_S3.lock"
ZIP="$SEG_DIR/box_sync_$TAG.zip"; SESF="$LD/session_$TAG.txt"; LAST="$LD/last_msg_$TAG.txt"
GATEPY="$EXD/gate_s3.py"
MAXCAP=36; MAXOTHER=3; WAIT=600; TIMEOUT_MIN=170
HBPID=""; STATE=running; PHASE=starting; CPID=""; NCAP=0; FIN_DONE=0; STARTED=""
trap 'on_exit' EXIT
: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"; echo "- 开始：$STARTED（Asia/Shanghai）｜模型 $MODEL｜推理 $EFFORT｜service_tier=default（未开 priority/fast）｜新会话不 resume｜--disable memories --disable hooks｜hop=1"; echo "- runner：$0（执行副本，PID $$，Windows PID $(winpid $$)）｜段目录 $SEG_DIR｜锁 RUNNING_AI_BOARD_S3.lock｜机=家里PC Haoyang"; } > "$ST"
L "START $STARTED pid=$$ winpid=$(winpid $$) tag=$TAG model=$MODEL effort=$EFFORT tier=default seg=$SEG_DIR exec=$EXD host=haoyang-home-pc"
case "$MODEL $EFFORT" in *priority*|*fast*) L "REJECT priority/fast in args"; Fin FAIL reject_priority "$RLOG";; esac
if grep -Eiq '^[[:space:]]*service_tier[[:space:]]*=[[:space:]]*"?(priority|fast)' "$HOME/.codex/config.toml" 2>/dev/null; then L "REJECT config.toml service_tier=priority/fast"; Fin FAIL reject_priority_config "$HOME/.codex/config.toml"; fi
[ -n "$CODEX" ] || Fin FAIL codex_missing "codex_not_in_PATH"
for f in "$FLAG" "$SEG_DIR/$CODEX_EXIT" "$SEG_DIR/out_S3/$CODEX_EXIT"; do [ -f "$f" ] && mv "$f" "${f%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag" && L "PREV renamed $f"; done
[ -f "$ZIP" ] && mv "$ZIP" "${ZIP%.zip}_prev_$(date +%Y%m%d_%H%M%S).zip.bak" && L "PREV zip renamed"
if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK" | tr -d '\r'); he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | tr -d '\r'); age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then L "LOCKED live pid=$op age=${age}s -> 不开第二份"; echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"; FIN_DONE=1; trap - EXIT; exit 9; fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"; S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"; mv "$LOCK" "$LD/RUNNING_AI_BOARD_S3.lock.stale_$(date +%H%M%S)"
fi
PHASE=preflight; write_lock; START_EPOCH=$(date +%s)
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && echo "HEARTBEAT $(now)" >> "$RLOG" && touch "$LD/.hb_request"; done ) &
HBPID=$!
( cd "$SEG_DIR" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_$TAG.log" 2>&1 || Fin FAIL preflight_sha_mismatch "$LD/preflight_$TAG.log"
L "PREFLIGHT sha OK ($(grep -c ': OK' "$LD/preflight_$TAG.log") files) expected=$EXPECTED"
cmp -s "$EXD/gate_s3.py" "$RD/gate_s3.py" || Fin FAIL exec_copy_differs_gate "$EXD"
# 拒碰 ECHO 锁（只读探测）
for alien in /c/Users/Admin/Documents/Codex/echo_merge/RUNNING_S4c.lock /c/Users/Admin/Documents/Codex/echo_s5a_design/RUNNING_S5a_r2.lock; do
  [ -f "$alien" ] && L "NOTE alien_lock_present_readonly $alien"
done
python "$GATEPY" selftest > "$LD/gate_selftest_$TAG.log" 2>&1 || Fin FAIL gate_selftest_fail "$LD/gate_selftest_$TAG.log"
L "GATE_SELFTEST PASS ($(grep -c '^SELFTEST OK' "$LD/gate_selftest_$TAG.log") cases) log=$LD/gate_selftest_$TAG.log"
grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" || Fin FAIL "MODEL_UNAVAILABLE_$MODEL" models_cache
L "PREFLIGHT model $MODEL in models_cache; codex=$($CODEX --version 2>&1)"
S "- preflight：EXPECTED SHA 一致；门禁自检 PASS；模型 $MODEL；锁 RUNNING_AI_BOARD_S3.lock；未碰 ECHO 锁"
touch "$CLOG" "$ERR"
nOther=0; round=0; code=-1
while :; do
  round=$((round+1)); off=$(wc -c < "$ERR" | tr -d " ")
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $(now)"
  st=$(date +%s); PHASE=codex; STATE=running
  ( cd "$SEG_DIR" && exec "$CODEX" exec --disable memories --disable hooks -m "$MODEL" -c model_reasoning_effort="$EFFORT" -c service_tier=default -C "$SEG_DIR" -s workspace-write --skip-git-repo-check -o "$LAST" - < "$SEG_DIR/$PROMPT" >> "$CLOG" 2>> "$ERR" ) &
  CPID=$!; echo "$CPID" > "$LD/codex_$TAG.pid"; L "CHILD codex_pid=$CPID winpid=$(winpid $CPID)"; write_lock
  hdr=0; bad=""; hdrT=0
  while kill -0 $CPID 2>/dev/null; do
    sleep 15
    [ -f "$LD/.hb_request" ] && rm -f "$LD/.hb_request" && write_lock
    if [ $hdr -eq 0 ]; then
      new=$(tail -c +$((off+1)) "$ERR" 2>/dev/null | tr -d '\r')
      mm=$(echo "$new" | sed -n 's/^model: *//p' | head -1); me=$(echo "$new" | sed -n 's/^reasoning effort: *//p' | head -1)
      sid=$(echo "$new" | sed -n 's/^session id: *//p' | head -1)
      if [ -n "$mm" ] && [ -n "$me" ]; then hdr=1; hdrT=$(date +%s); L "HEADER r$round model=$mm reasoning_effort=$me session=$sid tier=default $(now)"
        [ -n "$sid" ] && echo "$sid" > "$SESF" && write_lock
        S "- HEADER r$round：model=$mm reasoning_effort=$me session=$sid"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then bad="model=$mm effort=$me"; L "HEADER_MISMATCH -> kill"; killtree $CPID; fi
      fi
    else
      # 满载重开且 out 已有产物 → 跳过「早写杀」；首开若过早写出完整 EXIT 仍由收尾门禁处理
      if [ "${NCAP:-0}" -gt 0 ]; then
        if [ -f "$SEG_DIR/out_S3/index.html" ] || [ -f "$SEG_DIR/out_S3/data.json" ]; then
          : # skip early kill
        fi
      fi
    fi
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then L "TIMEOUT ${TIMEOUT_MIN}min -> kill"; killtree $CPID; fi
  done
  wait $CPID; code=$?; runSec=$(( $(date +%s) - st ))
  [ -n "$bad" ] && Fin FAIL "MODEL_HEADER_MISMATCH_$bad" "$RLOG"
  tailtxt=$(tail -c +$((off+1)) "$ERR" | tail -n 80)
  kind=final
  if [ $code -ne 0 ]; then
    if echo "$tailtxt" | grep -Eiq 'model_not_found|does not exist|unknown model|unsupported model|model.*not available'; then kind=nomodel
    elif echo "$tailtxt" | grep -Eiq 'at capacity|rate limit|too many requests|(status|HTTP|code)[ :=]*429|overloaded'; then kind=capacity
    elif [ $runSec -lt 180 ]; then kind=short_exit; fi
  fi
  L "ATTEMPT_END r$round exit=$code runSec=$runSec kind=$kind $(now)"
  [ $kind = nomodel ] && Fin FAIL "MODEL_UNAVAILABLE_$MODEL(不降级)" "$ERR"
  [ $kind = final ] && break
  if [ $kind = capacity ]; then NCAP=$((NCAP+1)); PHASE=capacity_retry; write_lock; L "RETRYABLE capacity #$NCAP/$MAXCAP"; S "- 满载 #$NCAP/$MAXCAP（$(now)），同档 ${WAIT}s 后重试"; [ $NCAP -ge $MAXCAP ] && Fin FAIL "BLOCKED_capacity_${MAXCAP}_rounds" "$RLOG"
  else nOther=$((nOther+1)); L "RETRYABLE $kind #$nOther/$MAXOTHER"; [ $nOther -gt $MAXOTHER ] && Fin FAIL "BLOCKED_${kind}_retries" "$ERR"; fi
  L "WAIT ${WAIT}s same-tier"; CPID=""; ws=0; while [ $ws -lt $WAIT ]; do sleep 15; ws=$((ws+15)); [ -f "$LD/.hb_request" ] && rm -f "$LD/.hb_request" && write_lock; done
done
PHASE=gating; STATE=gating; CPID=""; write_lock
L "CODEX_DONE exit=$code rounds=$round cap=$NCAP other=$nOther $(now)"
if grep -q '```ask' "$LAST" 2>/dev/null; then
  python - "$LAST" "$SEG_DIR/ASK_S3.json" <<'PYA'
import sys,re
t=open(sys.argv[1],encoding='utf-8-sig',errors='replace').read()
m=re.findall(r'```ask\s*(.*?)```',t,re.S)
if m: open(sys.argv[2],'w',encoding='utf-8').write(m[-1].strip()+'\n')
PYA
  L "ASK block saved -> $SEG_DIR/ASK_S3.json"; S "- Codex 输出含 ask 块，已存 ASK_S3.json"
fi
gr=0
# Codex EXIT 约定写在 out_S3/
CE="$SEG_DIR/out_S3/EXIT_AI_BOARD_S3.flag"
[ -f "$CE" ] || CE="$SEG_DIR/$CODEX_EXIT"
python "$GATEPY" full "$SEG_DIR" "$START_EPOCH" > "$LD/gate_full_$TAG.log" 2>&1 || gr=1
cat "$LD/gate_full_$TAG.log" >> "$RLOG"
why=$(sed -n 's/^GATE_WHY=//p' "$LD/gate_full_$TAG.log")
( cd "$SEG_DIR/in" && shasum -a 256 -c SHA256SUMS ) > "$LD/post_inputs_$TAG.log" 2>&1 || { gr=1; why="$why inputs_changed"; }
[ -f "$SEG_DIR/ASK_S3.json" ] && { gr=1; why="$why ask_pending"; }
L "GATE rc=$gr why=[$why] codex_exit=$code"
S "- 门禁（utf-8-sig+strip，runner 重算 SHA）：$(tail -1 "$LD/gate_full_$TAG.log")｜why=$why"
ev="$CE $SEG_DIR/out_S3/STATUS_AI_BOARD_S3.md $LD/gate_full_$TAG.log"
if [ $gr -eq 0 ] && [ "$code" -eq 0 ]; then Fin PASS "codex_exit=$code gate_ok" "$ev"; else Fin FAIL "gate:${why:-none} codex_exit=$code" "$ev $RLOG"; fi
}
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
winpid(){ cat "/proc/$1/winpid" 2>/dev/null; }
killtree(){ local p="$1"; [ -z "$p" ] && return; local w; w=$(winpid "$p"); [ -n "$w" ] && taskkill //F //T //PID "$w" >> "$RLOG" 2>&1; kill "$p" 2>/dev/null; }
write_lock(){ local sess="pending"; [ -s "$SESF" ] && sess=$(cat "$SESF")
  printf 'task=AI_BOARD_S3\nstate=%s\nphase=%s\nsession=%s\npid=%s\nwrapper_pid=%s\nwrapper_winpid=%s\ncodex_pid=%s\ncodex_winpid=%s\nstage=%s\nhop=1\nmodel=%s\neffort=%s\ntier=default\ncapacity_retries=%s\nhost=haoyang-home-pc\nmachineId=bf0da956-5960-4ecc-9262-e5ad29506691\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\n' \
   "$STATE" "$PHASE" "$sess" "$$" "$$" "$(winpid $$)" "${CPID:-none}" "$( [ -n "$CPID" ] && winpid "$CPID" || echo none)" "$TAG" "$MODEL" "$EFFORT" "$NCAP" "$STARTED" "$(now)" "$(date +%s)" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"; }
cleanup(){ [ -n "$HBPID" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
on_exit(){ if [ "$FIN_DONE" != 1 ]; then echo "FAIL $TAG wrapper_aborted phase=$PHASE $(now)" > "$FLAG"; echo "EXIT FAIL $TAG wrapper_aborted phase=$PHASE $(now)" >> "$RLOG"; fi; cleanup; }
mkzip(){
  python - "$SEG_DIR" "$TAG" <<'PYZ'
import zipfile, hashlib, sys
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]
zp=seg/f"box_sync_{tag}.zip"
if zp.exists(): zp.unlink()
n=0
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if rel.startswith(("in/","tmp_","box_sync_","gate_regen_")) or "node_modules" in rel or "chrome_profile" in rel or "__pycache__" in rel or rel.endswith(".lock"):
            continue
        z.write(f, rel); n+=1
print(f"ZIP {zp} files={n} size={zp.stat().st_size} sha={hashlib.sha256(zp.read_bytes()).hexdigest()}")
PYZ
}
Fin(){
  local line="$1 $TAG $2 $(now)"; L "EXIT $line"
  { echo "$line"; echo "evidence=$3"; echo "runner_log=$RLOG"; echo "codex_err_log=$ERR"; echo "codex_exit_flag=$SEG_DIR/out_S3/EXIT_AI_BOARD_S3.flag"; echo "zip=$ZIP"; echo "model=$MODEL effort=$EFFORT tier=default"; echo "session=$(cat "$SESF" 2>/dev/null || echo 待补)"; } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  FIN_DONE=1; mv "$FLAG.tmp" "$FLAG"; cleanup; mkzip >> "$RLOG" 2>&1
  echo "zip_sha256=$(shasum -a 256 "$ZIP" 2>/dev/null|cut -c1-64)（zip 内 flag 不含本行）" >> "$FLAG"; exit 0; }
main "$@"

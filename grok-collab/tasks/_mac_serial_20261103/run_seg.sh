#!/bin/bash
# 通用段 runner（bash 3.2 兼容）。用法：
#   run_seg.sh <SEG_DIR> <TAG> <MODEL> <EFFORT> <PROMPT相对路径> <EXPECTED相对路径> <CODEX_EXIT相对路径> <GATE:layout|s1a>
# 档位只从参数读；拒绝 priority/fast；满载同档 600s 重试最多 36 次，不降级；新会话不 resume。
SEG_DIR="$1"; TAG="$2"; MODEL="$3"; EFFORT="$4"; PROMPT="$5"; EXPECTED="$6"; CODEX_EXIT="$7"; GATE="$8"
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
CODEX="$HOME/.local/bin/codex"
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/$TAG.runner.log"; CLOG="$LD/codex_$TAG.out.log"; ERR="$LD/codex_$TAG.err.log"
FLAG="$RD/EXIT_runner_$TAG.flag"; ST="$RD/STATUS_runner_$TAG.md"; LOCK="$SEG_DIR/RUNNING.lock"
ZIP="$SEG_DIR/box_sync_$TAG.zip"; SESF="$LD/session_$TAG.txt"; LAST="$LD/last_msg_$TAG.txt"
MAXCAP=36; MAXOTHER=3; WAIT=600; TIMEOUT_MIN=480
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
HBPID=""
write_lock(){ local sess="待补"; [ -s "$SESF" ] && sess=$(cat "$SESF")
  printf 'session=%s\npid=%s\nstage=%s\nmodel=%s\neffort=%s\nmachine=haoyang-mac\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\n' \
   "$sess" "$$" "$TAG" "$MODEL" "$EFFORT" "$STARTED" "$(now)" "$(date +%s)" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"; }
cleanup(){ [ -n "$HBPID" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
mkzip(){ ( cd "$SEG_DIR" && rm -f "$ZIP" && zip -r -q "$ZIP" . -x 'inputs/*' 'in/*' 'node_modules/*' '*/node_modules/*' 'box_sync_*.zip' 'RUNNING.lock' '.DS_Store' ) ; L "ZIP $ZIP size=$(stat -f%z "$ZIP" 2>/dev/null) sha=$(shasum -a 256 "$ZIP" 2>/dev/null|cut -c1-64)"; }
Fin(){ # $1 PASS|FAIL  $2 原因  $3 证据
  local line="$1 $TAG $2 $(now)"; L "EXIT $line"
  { echo "$line"; echo "evidence=$3"; echo "runner_log=$RLOG"; echo "codex_err_log=$ERR"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "model=$MODEL effort=$EFFORT tier=default"; } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  cleanup; mkzip; echo "zip=$ZIP sha256=$(shasum -a 256 "$ZIP"|cut -c1-64)" >> "$FLAG.tmp"; mv "$FLAG.tmp" "$FLAG"; exit 0; }
trap 'cleanup' EXIT

: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"; echo "- 开始：$STARTED（Asia/Shanghai）｜模型 $MODEL｜推理 $EFFORT｜tier=default（未开 priority/fast）｜新会话不 resume"; echo "- runner：$0（PID $$）｜段目录 $SEG_DIR"; } > "$ST"
L "START $STARTED pid=$$ tag=$TAG model=$MODEL effort=$EFFORT tier=default seg=$SEG_DIR"
case "$MODEL $EFFORT" in *priority*|*fast*) L "REJECT priority/fast in args"; echo "FAIL $TAG reject_priority $(now)" > "$FLAG"; exit 2;; esac
[ -x "$CODEX" ] || Fin FAIL codex_missing "$CODEX"
# 旧 EXIT 改名
for f in "$FLAG" "$SEG_DIR/$CODEX_EXIT"; do [ -f "$f" ] && mv "$f" "${f%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag" && L "PREV renamed $f"; done
# 锁
if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK"); he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK"); age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then L "LOCKED live pid=$op age=${age}s -> 不开第二份"; echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"; trap - EXIT; exit 9; fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"; S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"; mv "$LOCK" "$LD/RUNNING.lock.stale_$(date +%H%M%S)"
fi
write_lock
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && write_lock && echo "HEARTBEAT $(now)" >> "$RLOG"; done ) &
HBPID=$!
# preflight SHA
( cd "$SEG_DIR" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_$TAG.log" 2>&1
if [ $? -ne 0 ]; then L "PREFLIGHT_SHA FAIL see $LD/preflight_$TAG.log"; Fin FAIL preflight_sha_mismatch "$LD/preflight_$TAG.log"; fi
L "PREFLIGHT sha OK ($(grep -c ': OK' "$LD/preflight_$TAG.log") files) expected=$EXPECTED sha=$(shasum -a 256 "$SEG_DIR/$EXPECTED"|cut -c1-64)"
grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" || Fin FAIL "MODEL_UNAVAILABLE_$MODEL" models_cache
L "PREFLIGHT model $MODEL in models_cache; codex=$($CODEX --version 2>&1)"
S "- preflight：SHA 全部一致（$LD/preflight_$TAG.log）；模型 $MODEL 在 models_cache"
touch "$CLOG" "$ERR"
nCap=0; nOther=0; round=0; code=-1
while :; do
  round=$((round+1)); off=$(stat -f%z "$ERR")
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $(now)"
  st=$(date +%s)
  ( cd "$SEG_DIR" && exec "$CODEX" exec -m "$MODEL" -c model_reasoning_effort="$EFFORT" -C "$SEG_DIR" -s workspace-write --skip-git-repo-check -o "$LAST" - < "$SEG_DIR/$PROMPT" >> "$CLOG" 2>> "$ERR" ) &
  cp=$!; echo "$cp" > "$LD/codex_$TAG.pid"; L "CHILD codex_pid=$cp"
  hdr=0; bad=""
  while kill -0 $cp 2>/dev/null; do
    sleep 15
    if [ $hdr -eq 0 ]; then
      new=$(tail -c +$((off+1)) "$ERR" 2>/dev/null)
      mm=$(echo "$new" | sed -n 's/^model: *//p' | head -1); me=$(echo "$new" | sed -n 's/^reasoning effort: *//p' | head -1)
      sid=$(echo "$new" | sed -n 's/^session id: *//p' | head -1)
      if [ -n "$mm" ] && [ -n "$me" ]; then hdr=1; L "HEADER r$round model=$mm reasoning_effort=$me session=$sid tier=default $(now)"
        [ -n "$sid" ] && echo "$sid" > "$SESF" && write_lock
        S "- HEADER r$round：model=$mm reasoning_effort=$me session=$sid"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then bad="model=$mm effort=$me"; L "HEADER_MISMATCH -> kill"; pkill -P $cp 2>/dev/null; kill $cp 2>/dev/null; fi
      fi
    fi
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then L "TIMEOUT ${TIMEOUT_MIN}min -> kill"; pkill -P $cp; kill $cp; fi
  done
  wait $cp; code=$?; runSec=$(( $(date +%s) - st ))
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
  if [ $kind = capacity ]; then nCap=$((nCap+1)); L "RETRYABLE capacity #$nCap/$MAXCAP"; S "- 满载 #$nCap/$MAXCAP（$(now)），同档 ${WAIT}s 后重试"; [ $nCap -ge $MAXCAP ] && Fin FAIL "BLOCKED_capacity_${MAXCAP}_rounds" "$RLOG"
  else nOther=$((nOther+1)); L "RETRYABLE $kind #$nOther/$MAXOTHER"; [ $nOther -gt $MAXOTHER ] && Fin FAIL "BLOCKED_${kind}_retries" "$ERR"; fi
  L "WAIT ${WAIT}s same-tier"; sleep $WAIT
done
L "CODEX_DONE exit=$code rounds=$round cap=$nCap other=$nOther $(now)"
# gate
ce="$SEG_DIR/$CODEX_EXIT"; first=$(head -1 "$ce" 2>/dev/null)
L "CODEX_EXIT_FLAG $ce first_line=[$first]"
ok=1; why=""
if [ "$GATE" = layout ]; then
  case "$first" in PASS*) ;; *) ok=0; why="$why codex_exit=[$first]";; esac
  for n in A_0-3s B_3-10s C_10s; do p="$SEG_DIR/out/INC_B_P01_v0.2.5_layout_$n.png"
    if [ -f "$p" ]; then w=$(sips -g pixelWidth "$p" | awk '/pixelWidth/{print $2}'); h=$(sips -g pixelHeight "$p" | awk '/pixelHeight/{print $2}'); L "PNG $n ${w}x${h} sha=$(shasum -a 256 "$p"|cut -c1-64)"; [ "$w" = 720 ] && [ "$h" = 1280 ] || { ok=0; why="$why png_${n}_${w}x${h}"; }
    else ok=0; why="$why png_${n}_missing"; fi; done
  python3 -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" "$SEG_DIR/out/incb025_layout_coords.json" 2>>"$RLOG" || { ok=0; why="$why coords_json"; }
  [ -f "$SEG_DIR/out/STATUS_incb025_layout.md" ] || { ok=0; why="$why status_missing"; }
  ( cd "$SEG_DIR/in" && shasum -a 256 -c SHA256SUMS ) > "$LD/post_inputs_$TAG.log" 2>&1 || { ok=0; why="$why inputs_changed"; }
  ev="$SEG_DIR/out/"
else
  case "$first" in "S1a PASS"*) ;; *) ok=0; why="$why codex_exit=[$first]";; esac
  ( cd "$SEG_DIR" && node --test 'tests/**/*.test.mjs' ) > "$LD/node_test_after_$TAG.txt" 2>&1; nrc=$?
  [ $nrc -eq 0 ] || { ok=0; why="$why node_test_fail"; }
  L "NODE_TEST rc=$nrc log=$LD/node_test_after_$TAG.txt $(grep -E '^# (pass|fail)' "$LD/node_test_after_$TAG.txt"|tr '\n' ' ')"
  ( cd "$SEG_DIR" && shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt ) > "$LD/post_inputs_$TAG.log" 2>&1 || { ok=0; why="$why inputs_changed"; }
  [ -f "$SEG_DIR/STATUS_ECHO_MERGE_S1.md" ] || { ok=0; why="$why status_missing"; }
  ev="$SEG_DIR/STATUS_ECHO_MERGE_S1.md $LD/node_test_after_$TAG.txt"
fi
L "GATE ok=$ok why=[$why] codex_exit=$code"
[ $ok -eq 1 ] && Fin PASS "codex_exit=$code gate_ok" "$ce $ev" || Fin FAIL "gate:$why codex_exit=$code" "$ce $ev $RLOG"

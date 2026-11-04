#!/bin/bash
# AI_APP_LANDSCAPE research_ultra runner（家里 PC）。档位参数固定；拒绝 priority/fast；满载同档 600s 重试最多 36。
set -u
SEG_DIR="${1:-/c/Users/Admin/Documents/Codex/ai_app_landscape}"
TAG="${2:-landscape_ultra}"
MODEL="${3:-gpt-6-astra}"
EFFORT="${4:-ultra}"
PROMPT="${5:-runner/prompt_research_ultra.md}"
EXPECTED="${6:-runner/EXPECTED_SHA.txt}"
CODEX_EXIT="${7:-EXIT_AI_APP_LANDSCAPE.flag}"
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
CODEX=$(command -v codex || true)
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
  printf 'session=%s\npid=%s\nstage=%s\nmodel=%s\neffort=%s\nmachine=haoyang-home-pc\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\n' \
   "$sess" "$$" "$TAG" "$MODEL" "$EFFORT" "$STARTED" "$(now)" "$(date +%s)" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"; }
cleanup(){ [ -n "$HBPID" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
mkzip(){
  python - "$SEG_DIR" "$TAG" <<'PYZ'
import zipfile, hashlib, sys
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]
zp=seg/f"box_sync_{tag}.zip"
if zp.exists(): zp.unlink()
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if rel.startswith("inputs/") or "node_modules" in rel or rel.startswith("box_sync_") or rel=="RUNNING.lock":
            continue
        z.write(f, rel)
print(f"ZIP {zp} size={zp.stat().st_size}")
PYZ
}
Fin(){
  local line="$1 $TAG $2 $(now)"; L "EXIT $line"
  { echo "$line"; echo "evidence=$3"; echo "runner_log=$RLOG"; echo "codex_err_log=$ERR"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "model=$MODEL effort=$EFFORT tier=default"; } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**；$2；证据 $3"
  cleanup; mkzip; echo "zip=$ZIP" >> "$FLAG.tmp"; mv "$FLAG.tmp" "$FLAG"; exit 0; }
trap 'cleanup' EXIT
: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"; echo "- 开始：$STARTED｜模型 $MODEL｜推理 $EFFORT｜tier=default｜新会话"; echo "- runner PID $$｜段目录 $SEG_DIR"; } > "$ST"
L "START $STARTED pid=$$ tag=$TAG model=$MODEL effort=$EFFORT"
case "$MODEL $EFFORT" in *priority*|*fast*) echo "FAIL $TAG reject_priority $(now)" > "$FLAG"; exit 2;; esac
[ -n "$CODEX" ] || Fin FAIL codex_missing "codex_not_in_PATH"
for f in "$FLAG" "$SEG_DIR/$CODEX_EXIT"; do [ -f "$f" ] && mv "$f" "${f%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag" && L "PREV renamed $f"; done
if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK"); he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK"); age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then
    L "LOCKED live pid=$op age=${age}s"; echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"; trap - EXIT; exit 9
  fi
  L "STALE_LOCK pid=$op age=${age}s -> takeover"; mv "$LOCK" "$LD/RUNNING.lock.stale_$(date +%H%M%S)"
fi
write_lock
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && write_lock && echo "HEARTBEAT $(now)" >> "$RLOG"; done ) &
HBPID=$!
( cd "$SEG_DIR" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_$TAG.log" 2>&1 || Fin FAIL preflight_sha_mismatch "$LD/preflight_$TAG.log"
L "PREFLIGHT sha OK"
grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" || Fin FAIL "MODEL_UNAVAILABLE_$MODEL" models_cache
touch "$CLOG" "$ERR"
nCap=0; nOther=0; round=0; code=-1
while :; do
  round=$((round+1)); off=$(wc -c < "$ERR" | tr -d " ")
  L "ATTEMPT r$round $(now)"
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
      if [ -n "$mm" ] && [ -n "$me" ]; then
        hdr=1; L "HEADER r$round model=$mm reasoning_effort=$me session=$sid"
        [ -n "$sid" ] && echo "$sid" > "$SESF" && write_lock
        S "- HEADER r$round：model=$mm reasoning_effort=$me session=$sid"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then bad="model=$mm effort=$me"; kill $cp 2>/dev/null; fi
      fi
    fi
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then L "TIMEOUT"; kill $cp 2>/dev/null; fi
  done
  wait $cp; code=$?; runSec=$(( $(date +%s) - st ))
  [ -n "$bad" ] && Fin FAIL "MODEL_HEADER_MISMATCH_$bad" "$RLOG"
  tailtxt=$(tail -c +$((off+1)) "$ERR" | tail -n 80)
  kind=final
  if [ $code -ne 0 ]; then
    if echo "$tailtxt" | grep -Eiq 'model_not_found|unknown model|unsupported model'; then kind=nomodel
    elif echo "$tailtxt" | grep -Eiq 'at capacity|rate limit|too many requests|429|overloaded'; then kind=capacity
    elif [ $runSec -lt 180 ]; then kind=short_exit; fi
  fi
  L "ATTEMPT_END r$round exit=$code runSec=$runSec kind=$kind"
  [ $kind = nomodel ] && Fin FAIL "MODEL_UNAVAILABLE_$MODEL" "$ERR"
  [ $kind = final ] && break
  if [ $kind = capacity ]; then
    nCap=$((nCap+1)); [ $nCap -ge $MAXCAP ] && Fin FAIL "BLOCKED_capacity_${MAXCAP}" "$RLOG"
    L "WAIT ${WAIT}s capacity #$nCap"; sleep $WAIT
  else
    nOther=$((nOther+1)); [ $nOther -gt $MAXOTHER ] && Fin FAIL "BLOCKED_${kind}" "$ERR"
    sleep $WAIT
  fi
done
ce="$SEG_DIR/$CODEX_EXIT"; first=$(head -1 "$ce" 2>/dev/null)
ok=1; why=""
case "$first" in PASS*|PART*) ;; *) ok=0; why="$why codex_exit=[$first]";; esac
[ -f "$SEG_DIR/research_notes.md" ] || { ok=0; why="$why notes_missing"; }
html="$SEG_DIR/ai_app_practice_landscape_20261103.html"
if [ -f "$html" ]; then
  sz=$(wc -c < "$html" | tr -d ' ')
  [ "$sz" -ge 3000 ] || { ok=0; why="$why html_too_small_$sz"; }
else ok=0; why="$why html_missing"; fi
[ -f "$SEG_DIR/STATUS.md" ] || { ok=0; why="$why status_missing"; }
( cd "$SEG_DIR" && shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt ) > "$LD/post_inputs_$TAG.log" 2>&1 || { ok=0; why="$why inputs_changed"; }
# PART 也算 runner PASS（产物在，交下一会话），FAIL 才 gate FAIL
if echo "$first" | grep -q '^FAIL'; then ok=0; why="$why codex_fail"; fi
L "GATE ok=$ok why=[$why] first=[$first]"
[ $ok -eq 1 ] && Fin PASS "codex_exit=$code gate_ok first=$first" "$ce $html" || Fin FAIL "gate:$why" "$ce $RLOG"

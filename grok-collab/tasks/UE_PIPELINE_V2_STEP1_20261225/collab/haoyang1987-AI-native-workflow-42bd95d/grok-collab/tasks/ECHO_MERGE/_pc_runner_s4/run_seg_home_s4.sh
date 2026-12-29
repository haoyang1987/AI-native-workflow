#!/bin/bash
# 家里 PC ECHO_MERGE S4 runner（改编自 echo_merge/runner/run_seg_home.sh S3 版 + ai_board_s1r2 BOM 修版，2026-11-04 Web 岗）。
# 用法：run_seg_home_s4.sh <SEG_DIR> <TAG> <MODEL> <EFFORT> <PROMPT相对> <EXPECTED相对> <CODEX_EXIT相对>
# 档位只从参数读；拒绝 priority/fast；满载同档 600s 重试最多 36 次，不降级不换档；新会话不 resume。
# 门禁读 flag/json 一律 utf-8-sig + strip BOM（runner/gate_s4.py）；preflight 先跑含 BOM 反例的自检，不过不启动 Codex。
set -u
SEG_DIR="$1"; TAG="$2"; MODEL="$3"; EFFORT="$4"; PROMPT="$5"; EXPECTED="$6"; CODEX_EXIT="$7"
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
CODEX=$(command -v codex || true)
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/$TAG.runner.log"; CLOG="$LD/codex_$TAG.out.log"; ERR="$LD/codex_$TAG.err.log"
FLAG="$RD/EXIT_runner_$TAG.flag"; ST="$RD/STATUS_runner_$TAG.md"; LOCK="$SEG_DIR/RUNNING.lock"
ZIP="$SEG_DIR/box_sync_$TAG.zip"; SESF="$LD/session_$TAG.txt"; LAST="$LD/last_msg_$TAG.txt"
GATEPY="$RD/gate_s4.py"
MAXCAP=36; MAXOTHER=3; WAIT=600; TIMEOUT_MIN=480
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
HBPID=""; STATE=RUNNING; CPID=""
write_lock(){ local sess="待补"; [ -s "$SESF" ] && sess=$(cat "$SESF")
  printf 'task=ECHO_MERGE_S4\nstatus=%s\nsession=%s\npid=%s\ncodex_pid=%s\nstage=%s\nmodel=%s\neffort=%s\ntier=default\nhost=haoyang-home-pc\nmachineId=bf0da956-5960-4ecc-9262-e5ad29506691\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\n' \
   "$STATE" "$sess" "$$" "${CPID:-待补}" "$TAG" "$MODEL" "$EFFORT" "$STARTED" "$(now)" "$(date +%s)" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"; }
cleanup(){ [ -n "$HBPID" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
mkzip(){
  python - "$SEG_DIR" "$TAG" <<'PYZ'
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
        if rel.startswith(("inputs/","tmp_","box_sync_")) or "/tmp_" in rel or "node_modules" in rel or "chrome_profile" in rel or rel=="RUNNING.lock" or "materials_purchased" in rel or f.suffix.lower() in skip_ext:
            continue
        z.write(f, rel); n+=1
print(f"ZIP {zp} files={n} size={zp.stat().st_size} sha={hashlib.sha256(zp.read_bytes()).hexdigest()}")
PYZ
}
Fin(){
  local line="$1 $TAG $2 $(now)"; L "EXIT $line"
  { echo "$line"; echo "evidence=$3"; echo "runner_log=$RLOG"; echo "codex_err_log=$ERR"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "model=$MODEL effort=$EFFORT tier=default"; echo "session=$(cat "$SESF" 2>/dev/null || echo 待补)"; } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  cleanup; mkzip >> "$RLOG" 2>&1; echo "zip_sha256=$(shasum -a 256 "$ZIP" 2>/dev/null|cut -c1-64)" >> "$FLAG.tmp"; mv "$FLAG.tmp" "$FLAG"; exit 0; }
trap 'cleanup' EXIT

: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"; echo "- 开始：$STARTED（Asia/Shanghai）｜模型 $MODEL｜推理 $EFFORT｜tier=default（未开 priority/fast）｜新会话不 resume"; echo "- runner：$0（PID $$）｜段目录 $SEG_DIR｜机=家里PC Haoyang"; } > "$ST"
L "START $STARTED pid=$$ tag=$TAG model=$MODEL effort=$EFFORT tier=default seg=$SEG_DIR host=haoyang-home-pc"
case "$MODEL $EFFORT" in *priority*|*fast*) L "REJECT priority/fast in args"; echo "FAIL $TAG reject_priority $(now)" > "$FLAG"; exit 2;; esac
if grep -Eiq '^[[:space:]]*service_tier[[:space:]]*=[[:space:]]*"?(priority|fast)' "$HOME/.codex/config.toml" 2>/dev/null; then L "REJECT config.toml service_tier=priority/fast"; echo "FAIL $TAG reject_priority_config $(now)" > "$FLAG"; exit 2; fi
[ -n "$CODEX" ] || Fin FAIL codex_missing "codex_not_in_PATH"
for f in "$FLAG" "$SEG_DIR/$CODEX_EXIT"; do [ -f "$f" ] && mv "$f" "${f%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag" && L "PREV renamed $f"; done
if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK" | tr -d '\r'); he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | tr -d '\r'); age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then L "LOCKED live pid=$op age=${age}s -> 不开第二份"; echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"; trap - EXIT; exit 9; fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"; S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"; mv "$LOCK" "$LD/RUNNING.lock.stale_$(date +%H%M%S)"
fi
write_lock
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && STATE=$(sed -n 's/^status=//p' "$LOCK"|tr -d '\r') && CPID=$(cat "$LD/codex_$TAG.pid" 2>/dev/null) && write_lock && echo "HEARTBEAT $(now)" >> "$RLOG"; done ) &
HBPID=$!
( cd "$SEG_DIR" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_$TAG.log" 2>&1
if [ $? -ne 0 ]; then L "PREFLIGHT_SHA FAIL see $LD/preflight_$TAG.log"; Fin FAIL preflight_sha_mismatch "$LD/preflight_$TAG.log"; fi
L "PREFLIGHT sha OK ($(grep -c ': OK' "$LD/preflight_$TAG.log") files) expected=$EXPECTED sha=$(shasum -a 256 "$SEG_DIR/$EXPECTED"|cut -c1-64)"
python "$GATEPY" matsums check "$SEG_DIR" > "$LD/preflight_materials_$TAG.log" 2>&1 || { L "PREFLIGHT_MATERIALS FAIL"; Fin FAIL preflight_materials_mismatch "$LD/preflight_materials_$TAG.log"; }
L "PREFLIGHT materials OK $(grep MATSUMS_CHECK "$LD/preflight_materials_$TAG.log")"
python "$GATEPY" selftest > "$LD/gate_selftest_$TAG.log" 2>&1
if [ $? -ne 0 ]; then L "GATE_SELFTEST FAIL see $LD/gate_selftest_$TAG.log"; Fin FAIL gate_selftest_fail "$LD/gate_selftest_$TAG.log"; fi
L "GATE_SELFTEST PASS ($(grep -c '^SELFTEST OK' "$LD/gate_selftest_$TAG.log") cases, 含 BOM 反例) log=$LD/gate_selftest_$TAG.log"
grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" || Fin FAIL "MODEL_UNAVAILABLE_$MODEL" models_cache
L "PREFLIGHT model $MODEL in models_cache; codex=$($CODEX --version 2>&1)"
S "- preflight：SHA 一致（$LD/preflight_$TAG.log）；资料 56 文件未变（$LD/preflight_materials_$TAG.log）；BOM 门禁自检 PASS（$LD/gate_selftest_$TAG.log）；模型 $MODEL 在 models_cache"
touch "$CLOG" "$ERR"
nCap=0; nOther=0; round=0; code=-1
while :; do
  round=$((round+1)); off=$(wc -c < "$ERR" | tr -d " ")
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $(now)"
  st=$(date +%s)
  ( cd "$SEG_DIR" && exec "$CODEX" exec -m "$MODEL" -c model_reasoning_effort="$EFFORT" -C "$SEG_DIR" -s workspace-write --skip-git-repo-check -o "$LAST" - < "$SEG_DIR/$PROMPT" >> "$CLOG" 2>> "$ERR" ) &
  cp=$!; CPID=$cp; echo "$cp" > "$LD/codex_$TAG.pid"; L "CHILD codex_pid=$cp"; write_lock
  hdr=0; bad=""
  while kill -0 $cp 2>/dev/null; do
    sleep 15
    if [ $hdr -eq 0 ]; then
      new=$(tail -c +$((off+1)) "$ERR" 2>/dev/null | tr -d '\r')
      mm=$(echo "$new" | sed -n 's/^model: *//p' | head -1); me=$(echo "$new" | sed -n 's/^reasoning effort: *//p' | head -1)
      sid=$(echo "$new" | sed -n 's/^session id: *//p' | head -1)
      if [ -n "$mm" ] && [ -n "$me" ]; then hdr=1; L "HEADER r$round model=$mm reasoning_effort=$me session=$sid tier=default $(now)"
        [ -n "$sid" ] && echo "$sid" > "$SESF" && write_lock
        S "- HEADER r$round：model=$mm reasoning_effort=$me session=$sid"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then bad="model=$mm effort=$me"; L "HEADER_MISMATCH -> kill"; kill $cp 2>/dev/null; fi
      fi
    fi
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then L "TIMEOUT ${TIMEOUT_MIN}min -> kill"; kill $cp 2>/dev/null; fi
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
  if [ $kind = capacity ]; then nCap=$((nCap+1)); STATE=CAPACITY_RETRY; write_lock; L "RETRYABLE capacity #$nCap/$MAXCAP"; S "- 满载 #$nCap/$MAXCAP（$(now)），同档 ${WAIT}s 后重试"; [ $nCap -ge $MAXCAP ] && Fin FAIL "BLOCKED_capacity_${MAXCAP}_rounds" "$RLOG"
  else nOther=$((nOther+1)); L "RETRYABLE $kind #$nOther/$MAXOTHER"; [ $nOther -gt $MAXOTHER ] && Fin FAIL "BLOCKED_${kind}_retries" "$ERR"; fi
  L "WAIT ${WAIT}s same-tier"; sleep $WAIT; STATE=RUNNING; write_lock
done
STATE=GATING; write_lock
L "CODEX_DONE exit=$code rounds=$round cap=$nCap other=$nOther $(now)"
gr=0
python "$GATEPY" full "$SEG_DIR" > "$LD/gate_full_$TAG.log" 2>&1 || gr=1
cat "$LD/gate_full_$TAG.log" >> "$RLOG"
why=$(sed -n 's/^GATE_WHY=//p' "$LD/gate_full_$TAG.log")
( cd "$SEG_DIR" && node --test 'tests/**/*.test.mjs' ) > "$LD/node_test_after_$TAG.txt" 2>&1; nrc=$?
L "NODE_TEST rc=$nrc log=$LD/node_test_after_$TAG.txt $(grep -E '^# (pass|fail)' "$LD/node_test_after_$TAG.txt"|tr '\n' ' ')"
[ $nrc -eq 0 ] || { gr=1; why="$why node_test_fail"; }
( cd "$SEG_DIR" && shasum -a 256 -c runner/INPUTS_SHA256SUMS.txt ) > "$LD/post_inputs_$TAG.log" 2>&1 || { gr=1; why="$why inputs_changed"; }
python "$GATEPY" matsums check "$SEG_DIR" > "$LD/post_materials_$TAG.log" 2>&1 || { gr=1; why="$why materials_changed"; }
L "GATE rc=$gr why=[$why] codex_exit=$code"
S "- 门禁（utf-8-sig+strip BOM）：$(tail -1 "$LD/gate_full_$TAG.log")｜node_test rc=$nrc｜why=$why"
ev="$SEG_DIR/$CODEX_EXIT $SEG_DIR/STATUS_ECHO_MERGE_S4.md $LD/gate_full_$TAG.log $LD/node_test_after_$TAG.txt"
[ $gr -eq 0 ] && Fin PASS "codex_exit=$code gate_ok" "$ev" || Fin FAIL "gate:$why codex_exit=$code" "$ev $RLOG"

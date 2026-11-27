#!/bin/bash
# VERIFY_MAC runner. 档位固定 gpt-6.2-astra / ultra / default；拒绝 priority/fast；新会话不 resume。
# HEADER 实核 model/effort/tier/sandbox/新会话；EXIT 校验路径+SHA。
# 满载同档间隔 600s，最多 6 轮，不降级、不换公司 PC。
# 不改全局 config.toml，不 danger-full-access，不 bypass，不用 windows.sandbox。
set -u
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
trap '' HUP
CODEX="$HOME/.local/bin/codex"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
RD="$HERE/runner"
LD="$RD/logs"
mkdir -p "$LD" "$HERE/evidence_verify_mac"
TAG="VERIFY_MAC"
MODEL="gpt-6.2-astra"
EFFORT="ultra"
TIER="default"
RLOG="$LD/${TAG}.runner.log"
CLOG="$LD/codex_${TAG}.out.log"
ERR="$LD/codex_${TAG}.err.log"
FLAG="$RD/EXIT_runner_${TAG}.flag"
ST="$RD/STATUS_runner_${TAG}.md"
LOCK="$HERE/RUNNING.lock"
SESF="$LD/session_${TAG}.txt"
LAST="$LD/last_msg_${TAG}.txt"
HDRJ="$HERE/HEADER_VERIFY_MAC.json"
HDRFLAG="$LD/HEADER_OK.flag"
EXPECTED="$HERE/EXPECTED.sha256"
APP="/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app"
MACHINE_ID="1c4e281f-300d-4b31-ae1e-6f044a08cd59"
MAXCAP=6
WAIT=600
TIMEOUT_MIN=95
FORBIDDEN_SESSIONS="01a2132e-7901-7de0-81b1-5f3796ac5fef 01a21690-6238-7802-8833-26732f344957 01a21183-1952-73e0-a5c8-a4a4b260f731"
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
HBPID=""
write_lock(){
  local sess="pending"
  [ -s "$SESF" ] && sess=$(cat "$SESF")
  local hok="" ddl=""
  [ -s "$LD/header_ok_${TAG}.txt" ] && hok=$(cat "$LD/header_ok_${TAG}.txt")
  [ -s "$LD/deadline_${TAG}.txt" ] && ddl=$(cat "$LD/deadline_${TAG}.txt")
  local cpid=""
  [ -s "$LD/codex_${TAG}.pid" ] && cpid=$(cat "$LD/codex_${TAG}.pid")
  printf 'state=running\nstage=%s\nsession=%s\npid=%s\ncodex_pid=%s\nmodel=%s\neffort=%s\ntier=%s\nmachine=haoyang-mac\nmachineId=%s\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\nhop=1\nheader_ok=%s\ndeadline=%s\nworkdir=%s\n' \
    "$TAG" "$sess" "$$" "${cpid:-}" "$MODEL" "$EFFORT" "$TIER" "$MACHINE_ID" "$STARTED" "$(now)" "$(date +%s)" "${hok:-}" "${ddl:-}" "$HERE" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"
}
cleanup(){
  [ -n "${HBPID:-}" ] && kill "$HBPID" 2>/dev/null
  if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then
    rm -f "$LOCK"
  fi
}
Fin(){
  local line="$1 $TAG $2 $(now)"
  local sess="none"
  [ -s "$SESF" ] && sess=$(cat "$SESF")
  L "EXIT $line"
  {
    echo "$line"
    echo "evidence=$3"
    echo "runner_log=$RLOG"
    echo "codex_err_log=$ERR"
    echo "codex_exit_json=$HERE/EXIT_VERIFY_MAC.json"
    echo "model=$MODEL effort=$EFFORT tier=$TIER"
    echo "session=$sess"
  } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  cleanup
  mv "$FLAG.tmp" "$FLAG"
  exit 0
}
trap 'cleanup' EXIT

: > "$RLOG"
STARTED=$(now)
{
  echo "# STATUS（runner）$TAG"
  echo "- 开始：${STARTED}（Asia/Shanghai）｜模型 ${MODEL}｜推理 ${EFFORT}｜tier=${TIER}｜新会话不 resume｜hop=1"
  echo "- runner：$0（PID $$）｜工作目录 $HERE"
  echo "- Codex：$CODEX"
} > "$ST"
L "START $STARTED pid=$$ tag=$TAG model=$MODEL effort=$EFFORT tier=$TIER cwd=$HERE codex=$CODEX"

case " $* $MODEL $EFFORT $TIER " in
  *priority*|*fast*)
    L "REJECT priority/fast"
    echo "FAIL $TAG reject_priority $(now)" > "$FLAG"
    trap - EXIT
    exit 2
    ;;
esac
[ -x "$CODEX" ] || Fin FAIL codex_missing "$CODEX"

# 只检查全局配置是否把 service_tier 写成 priority/fast；不改 config.toml
if grep -Eiq '^\s*service_tier\s*=\s*"?(fast|priority)"?' "$HOME/.codex/config.toml" 2>/dev/null; then
  Fin FAIL "GLOBAL_CONFIG_PRIORITY_TIER" "$HOME/.codex/config.toml"
fi

for f in "$FLAG" "$HDRFLAG"; do
  if [ -f "$f" ]; then
    mv "$f" "${f}.prev_$(date +%Y%m%d_%H%M%S)"
    L "PREV renamed $f"
  fi
done
if [ -f "$HERE/EXIT_VERIFY_MAC.json" ]; then
  mv "$HERE/EXIT_VERIFY_MAC.json" "$HERE/EXIT_VERIFY_MAC.prev_$(date +%Y%m%d_%H%M%S).json"
  L "PREV renamed EXIT json"
fi

if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK" | head -1)
  he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | head -1)
  age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && [ -n "${op:-}" ] && kill -0 "${op}" 2>/dev/null; then
    L "LOCKED live pid=$op age=${age}s -> 不开第二份"
    echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"
    S "- 已有在跑锁 pid=${op}，本轮未启动"
    trap - EXIT
    exit 9
  fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"
  S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"
  mv "$LOCK" "$LD/RUNNING.lock.stale_$(date +%Y%m%d_%H%M%S)"
fi
write_lock
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && write_lock && echo "HEARTBEAT $(now)" >> "$RLOG"; done ) &
HBPID=$!

( cd "$HERE" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_${TAG}.log" 2>&1
if [ $? -ne 0 ]; then
  L "PREFLIGHT_SHA FAIL see $LD/preflight_${TAG}.log"
  Fin FAIL preflight_sha_mismatch "$LD/preflight_${TAG}.log"
fi
python3 "$RD/preflight_app.py" "$APP" "$LD/preflight_app_${TAG}.log"
if [ $? -ne 0 ]; then
  L "PREFLIGHT_APP_SHA FAIL see $LD/preflight_app_${TAG}.log"
  Fin FAIL preflight_app_sha_mismatch "$LD/preflight_app_${TAG}.log"
fi
if ! grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" 2>/dev/null; then
  Fin FAIL "MODEL_UNAVAILABLE_$MODEL" "$HOME/.codex/models_cache.json"
fi
CVER=$($CODEX --version 2>&1)
L "PREFLIGHT sha OK; app sha OK; model $MODEL in models_cache; codex=$CVER"
S "- preflight：输入 SHA 与 app SHA 一致；模型 $MODEL 在 models_cache；codex=$CVER"

touch "$CLOG" "$ERR"
nCap=0
nOther=0
round=0
code=-1
HEADER_OK=""
TIMED_OUT=0

while :; do
  round=$((round+1))
  off=$(stat -f%z "$ERR" 2>/dev/null || echo 0)
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=$TIER $(now)"
  st=$(date +%s)
  (
    cd "$HERE" && exec "$CODEX" exec \
      -m "$MODEL" \
      -c "model_reasoning_effort=\"$EFFORT\"" \
      -c "service_tier=\"$TIER\"" \
      -C "$HERE" \
      -s workspace-write \
      --skip-git-repo-check \
      -o "$LAST" \
      - < "$HERE/PROMPT.md" >> "$CLOG" 2>> "$ERR"
  ) &
  cp=$!
  echo "$cp" > "$LD/codex_${TAG}.pid"
  L "CHILD codex_pid=$cp cmd=exec -m $MODEL -c model_reasoning_effort=$EFFORT -c service_tier=$TIER -s workspace-write --skip-git-repo-check"
  hdr=0
  bad=""
  while kill -0 $cp 2>/dev/null; do
    sleep 3
    if [ $hdr -eq 0 ]; then
      new=$(tail -c +$((off+1)) "$ERR" 2>/dev/null || true)
      mm=$(printf '%s\n' "$new" | sed -n 's/^model: *//p' | head -1)
      me=$(printf '%s\n' "$new" | sed -n 's/^reasoning effort: *//p' | head -1)
      sid=$(printf '%s\n' "$new" | sed -n 's/^session id: *//p' | head -1)
      sbx=$(printf '%s\n' "$new" | sed -n 's/^sandbox: *//p' | head -1)
      hwd=$(printf '%s\n' "$new" | sed -n 's/^workdir: *//p' | head -1)
      appr=$(printf '%s\n' "$new" | sed -n 's/^approval: *//p' | head -1)
      cli_ver=$(printf '%s\n' "$new" | sed -n 's/^OpenAI Codex v//p' | head -1)
      htier=$(printf '%s\n' "$new" | sed -n -E 's/^(service tier|service_tier): *//p' | head -1)
      if [ -n "$mm" ] && [ -n "$me" ] && [ -n "$sid" ]; then
        hdr=1
        HEADER_OK="$(now)"
        deadline=$(python3 -c "import datetime; t=datetime.datetime.strptime('$HEADER_OK','%Y-%m-%dT%H:%M:%S+08:00')+datetime.timedelta(minutes=90); print(t.strftime('%Y-%m-%dT%H:%M:%S+08:00'))")
        echo "$sid" > "$SESF"
        echo "$HEADER_OK" > "$LD/header_ok_${TAG}.txt"
        echo "$deadline" > "$LD/deadline_${TAG}.txt"
        printf '%s\n' "$new" > "$LD/header_raw_${TAG}.txt"
        write_lock
        L "HEADER r$round model=$mm reasoning_effort=$me session=$sid header_tier=${htier:-unset} sandbox=$sbx $HEADER_OK"

        python3 "$RD/header_verify.py" \
          "$HDRJ" "$HDRFLAG" "$mm" "$me" "$TIER" "${htier:-}" "$sid" "$cp" "$$" \
          "$HEADER_OK" "$deadline" "$HERE" "$MACHINE_ID" "$sbx" "$hwd" "$appr" \
          "$cli_ver" "$CVER" "$CODEX" "$FORBIDDEN_SESSIONS" "$LD/header_raw_${TAG}.txt"
        hv=$?
        if [ $hv -ne 0 ]; then
          bad="header_verify_fail"
          L "HEADER_VERIFY_FAIL see $HDRJ"
          S "- HEADER 实核失败，见 $HDRJ，已停"
          pkill -P $cp 2>/dev/null || true
          kill $cp 2>/dev/null || true
        else
          S "- HEADER r${round}：model=$mm reasoning_effort=$me tier=$TIER session=$sid HEADER_OK=$HEADER_OK 截止(HEADER+90min)=$deadline Asia/Shanghai sandbox=$sbx"
          if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then
            bad="model=$mm effort=$me"
            L "HEADER_MISMATCH expected $MODEL/$EFFORT -> kill"
            pkill -P $cp 2>/dev/null || true
            kill $cp 2>/dev/null || true
          fi
          case " $FORBIDDEN_SESSIONS " in
            *" $sid "*)
              bad="forbidden_resume_$sid"
              L "HEADER_FORBIDDEN_RESUME $sid -> kill"
              pkill -P $cp 2>/dev/null || true
              kill $cp 2>/dev/null || true
              ;;
          esac
          case "$sbx" in
            *danger-full-access*|*read-only*|*read_only*)
              bad="sandbox_$sbx"
              L "HEADER_SANDBOX_REJECT $sbx -> kill"
              pkill -P $cp 2>/dev/null || true
              kill $cp 2>/dev/null || true
              ;;
          esac
        fi
      fi
    fi
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then
      TIMED_OUT=1
      L "TIMEOUT ${TIMEOUT_MIN}min -> kill"
      pkill -P $cp 2>/dev/null || true
      kill $cp 2>/dev/null || true
      break
    fi
  done

  wait $cp
  code=$?
  runSec=$(( $(date +%s) - st ))
  L "CHILD_EXIT code=$code sec=$runSec r$round"
  [ -n "$bad" ] && Fin FAIL "HEADER_OR_MODEL_FAIL_$bad" "$HDRJ"

  if [ $TIMED_OUT -eq 1 ]; then
    if [ ! -f "$HERE/EXIT_VERIFY_MAC.json" ]; then
      Fin FAIL "TIMEOUT_NO_EXIT" "$RLOG"
    fi
    break
  fi

  tailtxt=$(tail -c +$((off+1)) "$ERR" | tail -n 120)
  if printf '%s\n' "$tailtxt" | grep -Ei 'capacity|overloaded|429|rate limit|usage limit|busy' >/dev/null; then
    nCap=$((nCap+1))
    L "CAPACITY-like r$round nCap=$nCap/$MAXCAP"
    if [ $nCap -ge $MAXCAP ]; then
      Fin FAIL "CAPACITY_EXHAUSTED_${nCap}" "$ERR"
    fi
    L "SLEEP ${WAIT}s then same model/effort retry"
    S "- 满载同类，第 ${nCap} 次，${WAIT}s 后同档重试（不降级、不换机）"
    sleep "$WAIT"
    continue
  fi
  if [ $code -ne 0 ]; then
    nOther=$((nOther+1))
    L "NONZERO code=$code nOther=$nOther"
    if [ $nOther -ge 3 ]; then
      Fin FAIL "CODEX_EXIT_${code}" "$ERR"
    fi
    sleep 30
    continue
  fi
  break
done

EJ="$HERE/EXIT_VERIFY_MAC.json"
if [ ! -f "$EJ" ]; then
  Fin FAIL "MISSING_EXIT_JSON" "$HERE"
fi
python3 "$RD/exit_validate.py" "$EJ" "$SESF" "$HERE" > "$LD/exit_validate.log" 2>&1
if [ $? -ne 0 ]; then
  Fin FAIL "EXIT_VALIDATE_FAIL" "$LD/exit_validate.log"
fi
S "- EXIT 机器门通过，见 $LD/exit_validate.log"
Fin PASS "EXIT_OK" "$EJ"

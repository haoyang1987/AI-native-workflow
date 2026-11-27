#!/bin/bash
# LIBAPP_S1 runner. 档位固定 gpt-6.2-astra / ultra / default；拒绝 priority/fast；新会话不 resume。
# 满载同档间隔 600s，最多 6 轮，不降级、不换公司 PC。
set -u
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
CODEX="$HOME/.local/bin/codex"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
RD="$HERE/runner"
LD="$RD/logs"
mkdir -p "$LD" "$HERE/out"
TAG="LIBAPP_S1"
MODEL="gpt-6.2-astra"
EFFORT="ultra"
RLOG="$LD/${TAG}.runner.log"
CLOG="$LD/codex_${TAG}.out.log"
ERR="$LD/codex_${TAG}.err.log"
FLAG="$RD/EXIT_runner_${TAG}.flag"
ST="$RD/STATUS_runner_${TAG}.md"
LOCK="$HERE/RUNNING.lock"
SESF="$LD/session_${TAG}.txt"
LAST="$LD/last_msg_${TAG}.txt"
EXPECTED="$HERE/EXPECTED.sha256"
MAXCAP=6
WAIT=600
TIMEOUT_MIN=95
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
HBPID=""
write_lock(){
  local sess="待补"
  [ -s "$SESF" ] && sess=$(cat "$SESF")
  printf 'state=running\nsession=%s\npid=%s\nstage=%s\nmodel=%s\neffort=%s\nmachine=haoyang-mac\nmachineId=1c4e281f-300d-4b31-ae1e-6f044a08cd59\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\nhop=1\n' \
    "$sess" "$$" "$TAG" "$MODEL" "$EFFORT" "$STARTED" "$(now)" "$(date +%s)" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"
}
cleanup(){ [ -n "${HBPID:-}" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
Fin(){
  local line="$1 $TAG $2 $(now)"
  L "EXIT $line"
  { echo "$line"
    echo "evidence=$3"
    echo "runner_log=$RLOG"
    echo "codex_err_log=$ERR"
    echo "codex_exit_json=$HERE/EXIT_LIBAPP_S1.json"
    echo "model=$MODEL effort=$EFFORT tier=default"
    echo "session=$( [ -s "$SESF" ] && cat "$SESF" || echo none )"
  } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  cleanup
  mv "$FLAG.tmp" "$FLAG"
  exit 0
}
trap 'cleanup' EXIT

: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"
  echo "- 开始：${STARTED}（Asia/Shanghai）｜模型 ${MODEL}｜推理 ${EFFORT}｜tier=default｜新会话不 resume｜hop=1"
  echo "- runner：$0（PID $$）｜段目录 $HERE"
} > "$ST"
L "START $STARTED pid=$$ tag=$TAG model=$MODEL effort=$EFFORT tier=default cwd=$HERE"

case " $* $MODEL $EFFORT " in *priority*|*fast*) L "REJECT priority/fast"; echo "FAIL $TAG reject_priority $(now)" > "$FLAG"; trap - EXIT; exit 2;; esac
[ -x "$CODEX" ] || Fin FAIL codex_missing "$CODEX"

for f in "$FLAG"; do
  [ -f "$f" ] && mv "$f" "${f}.prev_$(date +%Y%m%d_%H%M%S)" && L "PREV renamed $f"
done
if [ -f "$HERE/EXIT_LIBAPP_S1.json" ]; then
  mv "$HERE/EXIT_LIBAPP_S1.json" "$HERE/EXIT_LIBAPP_S1.prev_$(date +%Y%m%d_%H%M%S).json"
  L "PREV renamed EXIT json"
fi

if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK" | head -1)
  he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | head -1)
  age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then
    L "LOCKED live pid=$op age=${age}s -> 不开第二份"
    echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"
    S "- 已有在跑锁 pid=${op}，本轮未启动"
    trap - EXIT
    exit 9
  fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"
  S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"
  mv "$LOCK" "$LD/RUNNING.lock.stale_$(date +%H%M%S)"
fi
write_lock
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && write_lock && echo "HEARTBEAT $(now)" >> "$RLOG"; done ) &
HBPID=$!

( cd "$HERE" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_${TAG}.log" 2>&1
if [ $? -ne 0 ]; then
  L "PREFLIGHT_SHA FAIL see $LD/preflight_${TAG}.log"
  Fin FAIL preflight_sha_mismatch "$LD/preflight_${TAG}.log"
fi
L "PREFLIGHT sha OK ($(grep -c ': OK' "$LD/preflight_${TAG}.log") files)"
if ! grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" 2>/dev/null; then
  Fin FAIL "MODEL_UNAVAILABLE_$MODEL" "$HOME/.codex/models_cache.json"
fi
L "PREFLIGHT model $MODEL in models_cache; codex=$($CODEX --version 2>&1)"
S "- preflight：SHA 一致；模型 $MODEL 在 models_cache"

touch "$CLOG" "$ERR"
nCap=0
nOther=0
round=0
code=-1
HEADER_OK=""
while :; do
  round=$((round+1))
  off=$(stat -f%z "$ERR" 2>/dev/null || echo 0)
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $(now)"
  st=$(date +%s)
  ( cd "$HERE" && exec "$CODEX" exec -m "$MODEL" -c model_reasoning_effort="$EFFORT" -C "$HERE" -s workspace-write --skip-git-repo-check -o "$LAST" - < "$HERE/PROMPT.md" >> "$CLOG" 2>> "$ERR" ) &
  cp=$!
  echo "$cp" > "$LD/codex_${TAG}.pid"
  L "CHILD codex_pid=$cp"
  hdr=0
  bad=""
  while kill -0 $cp 2>/dev/null; do
    sleep 10
    if [ $hdr -eq 0 ]; then
      new=$(tail -c +$((off+1)) "$ERR" 2>/dev/null || true)
      mm=$(printf '%s\n' "$new" | sed -n 's/^model: *//p' | head -1)
      me=$(printf '%s\n' "$new" | sed -n 's/^reasoning effort: *//p' | head -1)
      sid=$(printf '%s\n' "$new" | sed -n 's/^session id: *//p' | head -1)
      if [ -n "$mm" ] && [ -n "$me" ]; then
        hdr=1
        HEADER_OK="$(now)"
        L "HEADER r$round model=$mm reasoning_effort=$me session=$sid tier=default $HEADER_OK"
        [ -n "$sid" ] && echo "$sid" > "$SESF" && write_lock
        deadline=$(python3 -c "import datetime; t=datetime.datetime.strptime('$HEADER_OK','%Y-%m-%dT%H:%M:%S+08:00')+datetime.timedelta(minutes=90); print(t.strftime('%Y-%m-%dT%H:%M:%S+08:00'))" 2>/dev/null || echo "")
        S "- HEADER r${round}：model=$mm reasoning_effort=$me session=$sid HEADER_OK=$HEADER_OK 截止(HEADER+90min)=$deadline Asia/Shanghai"
        echo "$HEADER_OK" > "$LD/header_ok_${TAG}.txt"
        echo "$deadline" > "$LD/deadline_${TAG}.txt"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then
          bad="model=$mm effort=$me"
          L "HEADER_MISMATCH expected $MODEL/$EFFORT -> kill"
          pkill -P $cp 2>/dev/null; kill $cp 2>/dev/null
        fi
      fi
    fi
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then
      L "TIMEOUT ${TIMEOUT_MIN}min -> kill"
      pkill -P $cp 2>/dev/null; kill $cp 2>/dev/null
    fi
  done
  wait $cp
  code=$?
  runSec=$(( $(date +%s) - st ))
  L "CHILD_EXIT code=$code sec=$runSec r$round"
  [ -n "$bad" ] && Fin FAIL "MODEL_HEADER_MISMATCH_$bad" "$RLOG"

  tailtxt=$(tail -c +$((off+1)) "$ERR" | tail -n 120)
  # capacity / busy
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

# validate EXIT
EJ="$HERE/EXIT_LIBAPP_S1.json"
if [ ! -f "$EJ" ]; then
  Fin FAIL "MISSING_EXIT_JSON" "$HERE"
fi
python3 - "$EJ" "$SESF" "$HERE" << 'PY' > "$LD/exit_validate.log" 2>&1
import json,sys,hashlib,pathlib
ej,sesf,root=sys.argv[1],pathlib.Path(sys.argv[2]),pathlib.Path(sys.argv[3])
d=json.load(open(ej,encoding='utf-8'))
errs=[]
for k in ('result','session','stage'):
    if k not in d: errs.append('missing_'+k)
if d.get('stage')!='LIBAPP_S1': errs.append('stage='+str(d.get('stage')))
want=sesf.read_text().strip() if sesf.exists() else ''
if want and d.get('session') and d.get('session')!=want:
    errs.append('session_mismatch')
ev=d.get('evidence') or []
if not ev: errs.append('no_evidence')
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''):
            h.update(c)
    return h.hexdigest()
for item in ev:
    if not isinstance(item,dict):
        errs.append('evidence_not_obj'); continue
    p=item.get('path') or item.get('file')
    s=item.get('sha256') or item.get('sha')
    if not p or not s:
        errs.append('evidence_missing_path_or_sha'); continue
    fp=pathlib.Path(p)
    if not fp.is_absolute():
        fp=root/p
    if not fp.exists():
        errs.append('missing_file:'+str(p)); continue
    got=sha(fp)
    if got.lower()!=s.lower():
        errs.append('sha_mismatch:'+str(p))
st=root/'STATUS.md'
if st.exists():
    raw=st.read_bytes()
    try:
        t=raw.decode('utf-8')
        if t.startswith('\ufeff'):
            errs.append('status_bom')
    except Exception:
        errs.append('status_not_utf8')
else:
    errs.append('missing_STATUS.md')
if errs:
    print('FAIL '+','.join(errs))
    sys.exit(1)
print('OK result='+str(d.get('result')))
PY
if [ $? -ne 0 ]; then
  Fin FAIL "EXIT_VALIDATE_FAIL" "$LD/exit_validate.log"
fi
S "- EXIT 机器门通过，见 $LD/exit_validate.log"
Fin PASS "EXIT_OK" "$EJ"

#!/bin/bash
# WEB_GAME_AI_RESKIN / 006 v0.2 K2_SKIN runner.
# Model: gpt-6.2-astra / ultra / default (forbid priority/fast). New independent session, no resume.
# Capacity backoff: 600s, max 6 rounds, no downgrade, no PC switch.
# Hardened flag & final STATUS output so EXIT_runner_K2_SKIN.flag is always written.
set -u
trap '' HUP
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
CODEX="$HOME/.local/bin/codex"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
RD="$HERE/runner"
LD="$RD/logs"
mkdir -p "$LD" "$HERE/out" "$HERE/evidence"

TAG="K2_SKIN"
MODEL="gpt-6.2-astra"
EFFORT="ultra"
TIER="default"
MACHINE_ID="1c4e281f-300d-4b31-ae1e-6f044a08cd59"
V1_INDEX="/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/out/index.html"
V1_INDEX_SHA="e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822"

RLOG="$LD/${TAG}.runner.log"
CLOG="$LD/codex_${TAG}.out.log"
ERR="$LD/codex_${TAG}.err.log"
FLAG="$RD/EXIT_runner_${TAG}.flag"
ST="$RD/STATUS_runner_${TAG}.md"
LOCK="$HERE/RUNNING.lock"
SESF="$LD/session_${TAG}.txt"
LAST="$LD/last_msg_${TAG}.txt"
HDRJ="$HERE/HEADER.json"
EXPECTED="$HERE/EXPECTED.sha256"
EJ="$HERE/EXIT_${TAG}.json"
ASKJ="$HERE/ASK_${TAG}.json"

MAXCAP=6
WAIT=600
TIMEOUT_MIN=95

now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ printf '%s\n' "$1" >> "$RLOG"; }
S(){ printf '%s\n' "$1" >> "$ST"; }
HBPID=""
KEEP_LOCK=0
FIN_DONE=0

write_lock(){
  local state="${1:-running}"
  local sess="待补"
  [ -s "$SESF" ] && sess=$(cat "$SESF")
  printf 'state=%s\nsession=%s\npid=%s\nstage=%s\nmodel=%s\neffort=%s\ntier=%s\nmachine=haoyang-mac\nmachineId=%s\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\nhop=1\nworkdir=%s\n' \
    "$state" "$sess" "$$" "$TAG" "$MODEL" "$EFFORT" "$TIER" "$MACHINE_ID" "$STARTED" "$(now)" "$(date +%s)" "$HERE" > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"
}

cleanup_only(){
  if [ -n "${HBPID:-}" ]; then
    kill "$HBPID" 2>/dev/null || true
  fi
  if [ "$KEEP_LOCK" -eq 0 ] && [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then
    rm -f "$LOCK" || true
  fi
}

on_exit(){
  if [ "$FIN_DONE" -eq 0 ] && [ ! -f "$FLAG" ]; then
    local ts
    ts=$(now)
    L "ABNORMAL_EXIT writing fallback flag at $ts"
    {
      echo "FAIL $TAG abnormal_exit $ts"
      echo "evidence=$RLOG"
      echo "runner_log=$RLOG"
      echo "codex_err_log=$ERR"
      echo "codex_exit_json=$EJ"
      echo "header_json=$HDRJ"
      echo "model=$MODEL effort=$EFFORT tier=$TIER"
      echo "session=$( [ -s "$SESF" ] && cat "$SESF" || echo none )"
    } > "$FLAG.tmp" && mv "$FLAG.tmp" "$FLAG"
    S "- 结束：$ts 结论 **FAIL**（abnormal_exit）；证据 $RLOG"
  fi
  cleanup_only
}

Fin(){
  local res="$1"
  local reason="$2"
  local ev="$3"
  local ts
  ts=$(now)
  local line="$res $TAG $reason $ts"
  L "EXIT $line"
  S "- 结束：$ts 结论 **$res**（$reason）；证据 $ev"
  {
    echo "$line"
    echo "evidence=$ev"
    echo "runner_log=$RLOG"
    echo "codex_err_log=$ERR"
    echo "codex_exit_json=$EJ"
    echo "header_json=$HDRJ"
    echo "model=$MODEL effort=$EFFORT tier=$TIER"
    echo "session=$( [ -s "$SESF" ] && cat "$SESF" || echo none )"
  } > "$FLAG.tmp" && mv "$FLAG.tmp" "$FLAG"
  FIN_DONE=1
  cleanup_only
  exit 0
}

trap 'on_exit' EXIT

: > "$RLOG"
STARTED=$(now)
START_EPOCH=$(date +%s)
{
  echo "# STATUS（runner）$TAG"
  echo "- 开始：${STARTED}（Asia/Shanghai）｜模型 ${MODEL}｜推理 ${EFFORT}｜tier=${TIER}｜新会话不 resume｜hop=1"
  echo "- runner：$0（PID $$）｜工作目录 $HERE"
} > "$ST"
L "START $STARTED pid=$$ tag=$TAG model=$MODEL effort=$EFFORT tier=$TIER cwd=$HERE"

case " $* $MODEL $EFFORT $TIER " in
  *priority*|*fast*)
    L "REJECT priority/fast"
    echo "FAIL $TAG reject_priority $(now)" > "$FLAG"
    S "- 结束：$(now) 结论 **FAIL**（reject_priority）"
    FIN_DONE=1
    exit 2
    ;;
esac

if grep -Eiq '^\s*service_tier\s*=\s*"?(fast|priority)"?' "$HOME/.codex/config.toml" 2>/dev/null; then
  Fin FAIL "GLOBAL_CONFIG_PRIORITY_TIER" "$HOME/.codex/config.toml"
fi

[ -x "$CODEX" ] || Fin FAIL codex_missing "$CODEX"

for f in "$FLAG" "$HDRJ" "$ASKJ"; do
  [ -f "$f" ] && mv "$f" "${f}.prev_$(date +%Y%m%d_%H%M%S)" && L "PREV renamed $f"
done
if [ -f "$EJ" ]; then
  mv "$EJ" "$HERE/EXIT_${TAG}.prev_$(date +%Y%m%d_%H%M%S).json"
  L "PREV renamed EXIT json"
fi

if [ -f "$LOCK" ]; then
  ost=$(sed -n 's/^state=//p' "$LOCK" | head -1)
  op=$(sed -n 's/^pid=//p' "$LOCK" | head -1)
  he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | head -1)
  age=$(( $(date +%s) - ${he:-0} ))
  if [ "$ost" = "waiting_ask" ]; then
    L "LOCKED waiting_ask -> 不开第二份"
    echo "FAIL $TAG locked_waiting_ask $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"
    S "- 已有 waiting_ask 锁，本轮未启动"
    FIN_DONE=1
    exit 9
  fi
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then
    L "LOCKED live pid=$op age=${age}s -> 不开第二份"
    echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"
    S "- 已有在跑锁 pid=${op}，本轮未启动"
    FIN_DONE=1
    exit 9
  fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"
  S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"
  mv "$LOCK" "$LD/RUNNING.lock.stale_$(date +%H%M%S)"
fi

write_lock "running"
(
  while kill -0 $$ 2>/dev/null; do
    sleep 600
    if kill -0 $$ 2>/dev/null && [ -f "$LOCK" ]; then
      write_lock "running"
      echo "HEARTBEAT $(now)" >> "$RLOG"
    fi
  done
) &
HBPID=$!

( cd "$HERE" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_${TAG}.log" 2>&1
if [ $? -ne 0 ]; then
  L "PREFLIGHT_SHA FAIL see $LD/preflight_${TAG}.log"
  Fin FAIL preflight_sha_mismatch "$LD/preflight_${TAG}.log"
fi

if [ ! -f "$V1_INDEX" ]; then
  Fin FAIL v1_index_missing "$V1_INDEX"
fi
GOT_V1_SHA=$(shasum -a 256 "$V1_INDEX" | awk '{print $1}')
if [ "$GOT_V1_SHA" != "$V1_INDEX_SHA" ]; then
  L "V1_SHA_MISMATCH got=$GOT_V1_SHA want=$V1_INDEX_SHA"
  Fin FAIL v1_index_sha_mismatch "$V1_INDEX"
fi
L "PREFLIGHT sha OK ($(grep -c ': OK' "$LD/preflight_${TAG}.log") files) + v0.1 index SHA OK"

if ! python3 - "$HOME/.codex/models_cache.json" "$MODEL" "$EFFORT" << 'PY'
import json, sys
p, want_m, want_e = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(p, encoding='utf-8'))
models = d.get('models') if isinstance(d, dict) else d
ok = False
for m in (models or []):
    slug = m.get('slug') or m.get('id') or m.get('model')
    if slug == want_m:
        effs = [x.get('effort') if isinstance(x, dict) else x for x in (m.get('supported_reasoning_levels') or [])]
        if want_e in effs:
            ok = True
sys.exit(0 if ok else 1)
PY
then
  Fin FAIL "MODEL_UNAVAILABLE_${MODEL}_${EFFORT}" "$HOME/.codex/models_cache.json"
fi
L "PREFLIGHT model $MODEL/$EFFORT in models_cache; codex=$($CODEX --version 2>&1)"
S "- preflight：输入 SHA 与 v0.1 底座 SHA 一致；模型 $MODEL/$EFFORT 在 models_cache；tier=$TIER"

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
      -c 'sandbox_workspace_write.network_access=true' \
      -C "$HERE" \
      -s workspace-write \
      --skip-git-repo-check \
      --thread-source vscode \
      -o "$LAST" \
      - < "$HERE/PROMPT.md" >> "$CLOG" 2>> "$ERR"
  ) &
  cp=$!
  echo "$cp" > "$LD/codex_${TAG}.pid"
  L "CHILD codex_pid=$cp"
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
      if [ -n "$mm" ] && [ -n "$me" ] && [ -n "$sid" ]; then
        hdr=1
        HEADER_OK="$(now)"
        deadline=$(python3 -c "import datetime; t=datetime.datetime.strptime('$HEADER_OK','%Y-%m-%dT%H:%M:%S+08:00')+datetime.timedelta(minutes=90); print(t.strftime('%Y-%m-%dT%H:%M:%S+08:00'))" 2>/dev/null || echo "")
        L "HEADER r$round model=$mm reasoning_effort=$me session=$sid tier=$TIER sandbox=$sbx $HEADER_OK"
        echo "$sid" > "$SESF"
        echo "$HEADER_OK" > "$LD/header_ok_${TAG}.txt"
        echo "$deadline" > "$LD/deadline_${TAG}.txt"
        write_lock "running"
        python3 - "$HDRJ" "$mm" "$me" "$TIER" "$sid" "$cp" "$$" "$HEADER_OK" "$deadline" "$HERE" "$MACHINE_ID" "$sbx" << 'PY'
import json, sys
out, mm, me, tier, sid, cpid, rpid, hok, ddl, wd, mid, sbx = sys.argv[1:]
json.dump({
    "stage": "K2_SKIN",
    "header_ok_time": hok,
    "deadline_time": ddl,
    "timezone": "Asia/Shanghai",
    "model": mm,
    "reasoning_effort": me,
    "service_tier": tier,
    "session_id": sid,
    "codex_pid": int(cpid),
    "runner_pid": int(rpid),
    "workdir": wd,
    "machineId": mid,
    "sandbox": sbx,
    "thread_source_requested": "vscode"
}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
        S "- HEADER r${round}：model=$mm reasoning_effort=$me tier=$TIER session=$sid HEADER_OK=$HEADER_OK 截止(HEADER+90min)=$deadline Asia/Shanghai"
        if [ "$mm" != "$MODEL" ] || [ "$me" != "$EFFORT" ]; then
          bad="model=$mm effort=$me"
          L "HEADER_MISMATCH expected $MODEL/$EFFORT -> kill"
          pkill -P $cp 2>/dev/null || true
          kill $cp 2>/dev/null || true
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
  [ -n "$bad" ] && Fin FAIL "MODEL_HEADER_MISMATCH_$bad" "$RLOG"

  if [ $TIMED_OUT -eq 1 ]; then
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
      break
    fi
    sleep 30
    continue
  fi
  break
done

# Check ASK block if EXIT_K2_SKIN.json was not written
if [ ! -f "$EJ" ] && [ -s "$LAST" ] && grep -Eiq '"ask"|<ask>|ASK_' "$LAST"; then
  python3 - "$ASKJ" "$LAST" "$SESF" "$TAG" << 'PY'
import json, sys, pathlib
out, last_p, ses_p, stage = sys.argv[1:]
json.dump({
    "stage": stage,
    "session": pathlib.Path(ses_p).read_text().strip() if pathlib.Path(ses_p).exists() else "",
    "last_message": pathlib.Path(last_p).read_text(encoding="utf-8", errors="replace")
}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
  write_lock "waiting_ask"
  KEEP_LOCK=1
  Fin ASK "WAITING_ASK" "$ASKJ"
fi

# Ensure EXIT_K2_SKIN.json exists even on timeout or failure
if [ ! -f "$EJ" ]; then
  python3 - "$EJ" "$SESF" "$TIMED_OUT" "$code" "$TAG" << 'PY'
import json, sys, pathlib
out, ses_p, to, code, stage = sys.argv[1:]
json.dump({
    "result": "FAIL",
    "stage": stage,
    "session": pathlib.Path(ses_p).read_text().strip() if pathlib.Path(ses_p).exists() else "",
    "error": "runner_timeout" if int(to) else f"missing_exit_json_code_{code}",
    "evidence": []
}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
  Fin FAIL "$([ $TIMED_OUT -eq 1 ] && echo RUNNER_TIMEOUT || echo MISSING_EXIT_JSON)" "$EJ"
fi

# Validate EXIT_K2_SKIN.json evidence & STATUS.md
RES_FILE="$LD/exit_result_${TAG}.txt"
python3 - "$EJ" "$SESF" "$HERE" "$START_EPOCH" "$TAG" "$RES_FILE" << 'PY' > "$LD/exit_validate.log" 2>&1
import json, sys, hashlib, pathlib
ej_path = pathlib.Path(sys.argv[1])
sesf = pathlib.Path(sys.argv[2])
root = pathlib.Path(sys.argv[3])
start_epoch = int(sys.argv[4])
stage = sys.argv[5]
res_out = pathlib.Path(sys.argv[6])

d = json.load(ej_path.open(encoding='utf-8'))
errs = []
res = d.get('result')
if res not in ('PASS', 'PARTIAL', 'FAIL'):
    errs.append('invalid_result:' + str(res))
if d.get('stage') != stage:
    errs.append('stage=' + str(d.get('stage')))
want = sesf.read_text().strip() if sesf.exists() else ''
if want and d.get('session') and d.get('session') != want:
    errs.append('session_mismatch')
ev = d.get('evidence') or []
if not ev and res in ('PASS', 'PARTIAL'):
    errs.append('no_evidence')

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()

for item in ev:
    if not isinstance(item, dict):
        errs.append('evidence_not_obj')
        continue
    p = item.get('path') or item.get('file')
    s = item.get('sha256') or item.get('sha')
    if not p or not s:
        errs.append('evidence_missing_path_or_sha')
        continue
    fp = pathlib.Path(p)
    if not fp.is_absolute():
        fp = root / p
    if not fp.exists():
        errs.append('missing_file:' + str(p))
        continue
    if fp.stat().st_mtime < (start_epoch - 5):
        errs.append('stale_mtime:' + str(p))
    got = sha(fp)
    if got.lower() != s.lower():
        errs.append('sha_mismatch:' + str(p))

st = root / 'STATUS.md'
if st.exists():
    raw = st.read_bytes()
    try:
        t = raw.decode('utf-8')
        if t.startswith('\ufeff'):
            errs.append('status_bom')
    except Exception:
        errs.append('status_not_utf8')
else:
    errs.append('missing_STATUS.md')

if errs:
    print('FAIL ' + ','.join(errs))
    d['original_result'] = d.get('result')
    d['result'] = 'FAIL'
    d['runner_validation_errors'] = errs
    json.dump(d, ej_path.open('w', encoding='utf-8'), ensure_ascii=False, indent=2)
    res_out.write_text('FAIL', encoding='utf-8')
    sys.exit(1)

res_out.write_text(str(res), encoding='utf-8')
print('OK result=' + str(res))
PY
VAL_RC=$?
if [ $VAL_RC -ne 0 ]; then
  Fin FAIL "EXIT_VALIDATE_FAIL" "$LD/exit_validate.log"
fi

FINAL_RES=$(cat "$RES_FILE" 2>/dev/null || echo "PASS")
L "VALIDATE OK FINAL_RES=$FINAL_RES"
S "- EXIT 机器门通过（$FINAL_RES），见 $LD/exit_validate.log"
Fin "$FINAL_RES" "EXIT_OK" "$EJ"

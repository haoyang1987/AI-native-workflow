#!/bin/bash
# 家里 PC ECHO_MERGE S5b-2b「token 接入+断点/侧栏+出包」runner（2026-11-05 Web前端开发，由 run_seg_home_s5b.sh.tmpl_cap 040f2565… 派生）：硬超时 60min（按当前会话起算，满载新轮重计）、锁 RUNNING_S5b2b.lock、双底座 zip SHA 前置、EXIT evidence 带 runner 重算 SHA、打包后 zipcheck（无 pdf/webp/外链）；保留满载 reopen 且 out 已有产物跳过早门。用法：
#   run_seg_home_s5b2b.sh <SEG_DIR> <TAG> <MODEL> <EFFORT> <PROMPT相对> <EXPECTED相对> <CODEX_EXIT相对>
# 档位只从参数读；拒绝 priority/fast；-c service_tier=default；--disable memories --disable hooks；
# 满载同档 600s 重试最多 36 次，不降级；新会话不 resume；门禁 utf-8-sig+strip，preflight 跑 BOM 反例自检；
# 早期 Skill 门：HEADER 后 25 分钟内会话 jsonl 必须出现三个设计 Skill 的 SKILL.md 读取；Skill 齐之前 out_S5b_2b 出现 dist html/实测表/STATUS 或 styles.css 改动 → 杀会话 FAIL（满载 reopen 例外）。
# S4b 教训：①整段包在 main() 里先整体解析；②由 _start 拷到 SEG 外 _runner_exec/ 执行；③wrapper 异常退出 trap 写 FAIL wrapper_aborted；④先 flag 后包；⑤Codex 写 runner EXIT → 门禁 FAIL。
main(){
set -u
SEG_DIR="$1"; TAG="$2"; MODEL="$3"; EFFORT="$4"; PROMPT="$5"; EXPECTED="$6"; CODEX_EXIT="$7"
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/c/Users/Admin/AppData/Roaming/Python/Python312/Scripts:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
CODEX=$(command -v codex || true)
EXD=$(cd "$(dirname "$0")" && pwd)
RD="$SEG_DIR/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/$TAG.runner.log"; CLOG="$LD/codex_$TAG.out.log"; ERR="$LD/codex_$TAG.err.log"
FLAG="$RD/EXIT_runner_$TAG.flag"; ST="$RD/STATUS_runner_$TAG.md"; LOCK="$SEG_DIR/RUNNING_S5b2b.lock"
ZIP="$SEG_DIR/box_sync_$TAG.zip"; SESF="$LD/session_$TAG.txt"; LAST="$LD/last_msg_$TAG.txt"
GATEPY="$EXD/gate_s5b_2b.py"
MAXCAP=36; MAXOTHER=3; WAIT=600; TIMEOUT_MIN=60; SKILL_DEADLINE_MIN=25
HBPID=""; CAPFIRST=""; CAPFIRST_EPOCH=""; STATE=running; PHASE=starting; CPID=""; NCAP=0; FIN_DONE=0; STARTED=""
trap 'on_exit' EXIT

: > "$RLOG"
STARTED=$(now)
{ echo "# STATUS（runner）$TAG"; echo "- 开始：$STARTED（Asia/Shanghai）｜模型 $MODEL｜推理 $EFFORT｜service_tier=default（未开 priority/fast）｜新会话不 resume｜--disable memories --disable hooks｜hop=1"; echo "- runner：$0（PID $$，Windows PID $(winpid $$)）｜段目录 $SEG_DIR｜机=家里PC Haoyang"; } > "$ST"
L "START $STARTED pid=$$ winpid=$(winpid $$) tag=$TAG model=$MODEL effort=$EFFORT tier=default seg=$SEG_DIR host=haoyang-home-pc"
case "$MODEL $EFFORT" in *priority*|*fast*) L "REJECT priority/fast in args"; Fin FAIL reject_priority "$RLOG";; esac
if grep -Eiq '^[[:space:]]*service_tier[[:space:]]*=[[:space:]]*"?(priority|fast)' "$HOME/.codex/config.toml" 2>/dev/null; then L "NOTE config.toml service_tier=priority/fast present; overridden by -c service_tier=default"; fi
[ -n "$CODEX" ] || Fin FAIL codex_missing "codex_not_in_PATH"
for f in "$FLAG" "$SEG_DIR/$CODEX_EXIT"; do [ -f "$f" ] && mv "$f" "${f%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag" && L "PREV renamed $f"; done
[ -f "$ZIP" ] && mv "$ZIP" "${ZIP%.zip}_prev_$(date +%Y%m%d_%H%M%S).zip.bak" && L "PREV zip renamed"
if [ -f "$LOCK" ]; then
  op=$(sed -n 's/^pid=//p' "$LOCK" | tr -d '\r'); he=$(sed -n 's/^heartbeat_epoch=//p' "$LOCK" | tr -d '\r'); age=$(( $(date +%s) - ${he:-0} ))
  if [ "$age" -lt 5400 ] && kill -0 "${op:-0}" 2>/dev/null; then L "LOCKED live pid=$op age=${age}s -> 不开第二份"; echo "FAIL $TAG locked_by_pid_$op $(now)" > "$RD/EXIT_runner_${TAG}_locked.flag"; FIN_DONE=1; trap - EXIT; exit 9; fi
  L "STALE_LOCK pid=$op age=${age}s -> 接管"; S "- 残留锁接管：pid=$op 心跳 ${age}s 前（$(now)）"; mv "$LOCK" "$LD/RUNNING_S5b2b.lock.stale_$(date +%H%M%S)"
fi
PHASE=preflight; write_lock; START_EPOCH=$(date +%s)
( while kill -0 $$ 2>/dev/null; do sleep 600; kill -0 $$ 2>/dev/null && [ -f "$LOCK" ] && echo "HEARTBEAT $(now)" >> "$RLOG" && touch "$LD/.hb_request"; done ) &
HBPID=$!
( cd "$SEG_DIR" && shasum -a 256 -c "$EXPECTED" ) > "$LD/preflight_$TAG.log" 2>&1
if [ $? -ne 0 ]; then L "PREFLIGHT_SHA FAIL see $LD/preflight_$TAG.log"; Fin FAIL preflight_sha_mismatch "$LD/preflight_$TAG.log"; fi
L "PREFLIGHT sha OK ($(grep -c ': OK' "$LD/preflight_$TAG.log") files) expected=$EXPECTED sha=$(shasum -a 256 "$SEG_DIR/$EXPECTED"|cut -c1-64)"
grep -Eq "^$(sed -n 's/^BRIEF_SHA=//p' "$RD/BRIEF_SHA.txt" | tr -d '\r') [ *]in/BRIEF_ECHO_MERGE_S5b2b.md" "$SEG_DIR/$EXPECTED" || Fin FAIL brief_sha_not_in_expected "$SEG_DIR/$EXPECTED"
cmp -s "$EXD/gate_s5b_2b.py" "$RD/gate_s5b_2b.py" || Fin FAIL exec_copy_differs_gate "$EXD"
inputs_ok(){ ( cd "$SEG_DIR" && shasum -a 256 -c runner/BASE_ZIP_SHA.txt ) && ( cd "$SEG_DIR/base" && shasum -a 256 -c ../runner/BASE_SHA256SUMS.txt ) && ( cd "$SEG_DIR/in" && shasum -a 256 -c SHA256SUMS ); }
inputs_ok > "$LD/preflight_inputs_$TAG.log" 2>&1 || Fin FAIL preflight_inputs_mismatch "$LD/preflight_inputs_$TAG.log"
for s in ui-ux-pro-max redesign-existing-projects canvas-design; do [ -s "$HOME/.codex/skills/$s/SKILL.md" ] || Fin FAIL "SKILL_NOT_INSTALLED_$s" "$HOME/.codex/skills"; done
L "PREFLIGHT skills installed: ui-ux-pro-max redesign-existing-projects canvas-design"
python "$GATEPY" selftest > "$LD/gate_selftest_$TAG.log" 2>&1
if [ $? -ne 0 ]; then L "GATE_SELFTEST FAIL see $LD/gate_selftest_$TAG.log"; Fin FAIL gate_selftest_fail "$LD/gate_selftest_$TAG.log"; fi
L "GATE_SELFTEST PASS ($(grep -c '^SELFTEST OK' "$LD/gate_selftest_$TAG.log") cases) log=$LD/gate_selftest_$TAG.log"
grep -q "\"slug\": *\"$MODEL\"" "$HOME/.codex/models_cache.json" || Fin FAIL "MODEL_UNAVAILABLE_$MODEL" models_cache
L "PREFLIGHT model $MODEL in models_cache; codex=$($CODEX --version 2>&1)"
S "- preflight：SHA 全部一致（BRIEF $(sed -n 's/^BRIEF_SHA=//p' "$RD/BRIEF_SHA.txt"|cut -c1-8)…，底座 S5b-2a zip 7664379e… + S5b-1 zip 4eba323f… + S4d zip 7b981b44… + base/ + in/ SHA OK）；三个设计 Skill 已装；BOM/门禁反例自检 PASS（$LD/gate_selftest_$TAG.log）；模型 $MODEL 在 models_cache"
touch "$CLOG" "$ERR"
nOther=0; round=0; code=-1
while :; do
  round=$((round+1)); off=$(wc -c < "$ERR" | tr -d " ")
  L "ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $(now)"
  st=$(date +%s); PHASE=codex; STATE=running
  ( cd "$SEG_DIR" && exec "$CODEX" exec --disable memories --disable hooks -m "$MODEL" -c model_reasoning_effort="$EFFORT" -c service_tier=default -C "$SEG_DIR" -s workspace-write --skip-git-repo-check -o "$LAST" - < "$SEG_DIR/$PROMPT" >> "$CLOG" 2>> "$ERR" ) &
  CPID=$!; echo "$CPID" > "$LD/codex_$TAG.pid"; L "CHILD codex_pid=$CPID winpid=$(winpid $CPID) args=exec --disable memories --disable hooks -m $MODEL -c model_reasoning_effort=$EFFORT -c service_tier=default"; write_lock
  hdr=0; bad=""; hdrT=0; skills_ok=0; lastSk=0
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
    elif [ $skills_ok -eq 0 ] && [ $(( $(date +%s) - lastSk )) -ge 60 ]; then
      lastSk=$(date +%s)
      if python "$GATEPY" skills "$SEG_DIR" > "$LD/skills_watch_$TAG.log" 2>&1; then skills_ok=1; L "SKILLS_LOADED $(grep '^SKILL ' "$LD/skills_watch_$TAG.log" | tail -1) $(now)"; S "- 早期 Skill 门：三个设计 Skill 已加载（$(now)）"
      else
        el=$(( $(date +%s) - hdrT ))
        eo=no; python "$GATEPY" early_out "$SEG_DIR" && eo=yes
        # Jarvis 2026-11-05：满载 reopen（NCAP>0）且 out 已有上一轮产物时，跳过「写出 png/html 即杀」；首开仍生效。Skill 超时仍杀。
        kill_early=no
        if [ $el -gt $((SKILL_DEADLINE_MIN*60)) ]; then kill_early=yes; fi
        if [ $eo = yes ]; then
          if [ "${NCAP:-0}" -gt 0 ]; then
            L "EARLY_OUT skipped (capacity reopen NCAP=$NCAP, prior out present) $(now)"
          else
            kill_early=yes
          fi
        fi
        if [ $kill_early = yes ]; then
          bad="SKILL_NOT_LOADED_EARLY(el=${el}s out_png_html=$eo) $(grep -E '^SKILL' "$LD/skills_watch_$TAG.log" | tail -1)"
          L "SKILL_GATE_EARLY FAIL -> kill $bad"; killtree $CPID
        fi
      fi
    fi
    # hard timeout：TIMEOUT_MIN 必须与 BRIEF/锁 hard_timeout_min 一致（S5b-2=60）；不得抄上游段默认 170/180
    if [ $(( $(date +%s) - st )) -gt $((TIMEOUT_MIN*60)) ]; then L "TIMEOUT ${TIMEOUT_MIN}min -> kill"; killtree $CPID; fi
  done
  wait $CPID; code=$?; runSec=$(( $(date +%s) - st ))
  case "$bad" in SKILL_NOT_LOADED_EARLY*) Fin FAIL "$bad" "$LD/skills_watch_$TAG.log";; "") ;; *) Fin FAIL "MODEL_HEADER_MISMATCH_$bad" "$RLOG";; esac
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
  if [ $kind = capacity ]; then NCAP=$((NCAP+1)); PHASE=capacity_retry; cap_first_mark; write_lock; L "RETRYABLE capacity #$NCAP/$MAXCAP"; S "- 满载 #$NCAP/$MAXCAP（$(now)），同档 ${WAIT}s 后重试"; [ $NCAP -ge $MAXCAP ] && Fin FAIL "BLOCKED_capacity_${MAXCAP}_rounds" "$RLOG"
  else nOther=$((nOther+1)); L "RETRYABLE $kind #$nOther/$MAXOTHER"; [ $nOther -gt $MAXOTHER ] && Fin FAIL "BLOCKED_${kind}_retries" "$ERR"; fi
  L "WAIT ${WAIT}s same-tier"; CPID=""; ws=0; while [ $ws -lt $WAIT ]; do sleep 15; ws=$((ws+15)); [ -f "$LD/.hb_request" ] && rm -f "$LD/.hb_request" && write_lock; done
done
PHASE=gating; CPID=""; write_lock
L "CODEX_DONE exit=$code rounds=$round cap=$NCAP other=$nOther $(now)"
if grep -q '```ask' "$LAST" 2>/dev/null; then
  python - "$LAST" "$SEG_DIR/ASK_S5b2b.json" <<'PYA'
import sys,re
t=open(sys.argv[1],encoding='utf-8-sig',errors='replace').read()
m=re.findall(r'```ask\s*(.*?)```',t,re.S)
if m: open(sys.argv[2],'w',encoding='utf-8').write(m[-1].strip()+'\n')
PYA
  L "ASK block saved -> $SEG_DIR/ASK_S5b2b.json"; S "- Codex 输出含 ask 块，已存 ASK_S5b2b.json（box 锁应改 state=waiting_ask）"
fi
python "$GATEPY" full "$SEG_DIR" "$START_EPOCH" > "$LD/gate_full_$TAG.log" 2>&1; gr=$?
cat "$LD/gate_full_$TAG.log" >> "$RLOG"
why=$(sed -n 's/^GATE_WHY=//p' "$LD/gate_full_$TAG.log")
inputs_ok > "$LD/post_inputs_$TAG.log" 2>&1 || { gr=1; why="$why inputs_changed"; L "INPUTS_CHANGED see $LD/post_inputs_$TAG.log"; }
( cd "$SEG_DIR" && shasum -a 256 -c runner/RUNNER_SHA256SUMS.txt ) > "$LD/post_runner_$TAG.log" 2>&1 || { gr=1; why="$why runner_files_changed"; }
[ -f "$FLAG" ] && { gr=1; why="$why runner_exit_written_by_codex"; mv "$FLAG" "${FLAG%.flag}_tampered_$(date +%H%M%S).flag"; }
[ -f "$SEG_DIR/ASK_S5b2b.json" ] && { gr=1; why="$why ask_pending"; }
L "GATE rc=$gr why=[$why] codex_exit=$code"
S "- 门禁（utf-8-sig+strip）：$(tail -1 "$LD/gate_full_$TAG.log")｜why=$why"
if [ $gr -eq 0 ] && [ "$code" -eq 0 ]; then O="$SEG_DIR/out_S5b_2b"; Fin PASS "codex_exit=$code gate_ok" "$O/EXIT_ECHO_MERGE_S5b2b.flag $O/SPACING_MEASURE_S5b2b.md $O/shots/s5b2b_shots.json $O/shots/s5b2b_1440_desktop.png $O/shots/s5b2b_ipad_portrait.png $O/shots/s5b2b_ipad_landscape.png $O/STATUS_ECHO_MERGE_S5b2b.md $LD/gate_full_$TAG.log $LD/node_after_S5b2b.tap"; else Fin FAIL "gate:${why:-none} codex_exit=$code" "$LD/gate_full_$TAG.log $RLOG"; fi
}
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }
winpid(){ cat "/proc/$1/winpid" 2>/dev/null; }
killtree(){ local p="$1"; [ -z "$p" ] && return; local w; w=$(winpid "$p"); [ -n "$w" ] && taskkill //F //T //PID "$w" >> "$RLOG" 2>&1; kill "$p" 2>/dev/null; }
cap_first_mark(){ if [ -z "$CAPFIRST" ] && [ -f "$LOCK" ]; then CAPFIRST=$(sed -n 's/^capacity_first_at=//p' "$LOCK" | head -1); CAPFIRST_EPOCH=$(sed -n 's/^capacity_first_epoch=//p' "$LOCK" | head -1); fi; if [ -z "$CAPFIRST" ]; then CAPFIRST=$(now); CAPFIRST_EPOCH=$(date +%s); L "CAPACITY_FIRST_AT $CAPFIRST epoch=$CAPFIRST_EPOCH"; fi; }
write_lock(){ local sess="pending"; [ -s "$SESF" ] && sess=$(cat "$SESF")
  # tmpl_cap 2026-11-05：capacity_first_at 只写一次；变量为空时从现锁继承（心跳子进程同样保留）
  if [ -z "$CAPFIRST" ] && [ -f "$LOCK" ]; then CAPFIRST=$(sed -n 's/^capacity_first_at=//p' "$LOCK" | head -1); CAPFIRST_EPOCH=$(sed -n 's/^capacity_first_epoch=//p' "$LOCK" | head -1); fi
  {
  printf 'task=ECHO_MERGE_S5b2b\nstate=%s\nphase=%s\nsession=%s\npid=%s\nwrapper_pid=%s\nwrapper_winpid=%s\ncodex_pid=%s\ncodex_winpid=%s\nstage=%s\nhop=1\nmodel=%s\neffort=%s\ntier=default\ncapacity_retries=%s\nhost=haoyang-home-pc\nmachineId=bf0da956-5960-4ecc-9262-e5ad29506691\nstarted=%s\nheartbeat=%s\nheartbeat_epoch=%s\n' \
   "$STATE" "$PHASE" "$sess" "$$" "$$" "$(winpid $$)" "${CPID:-none}" "$( [ -n "$CPID" ] && winpid "$CPID" || echo none)" "$TAG" "$MODEL" "$EFFORT" "$NCAP" "$STARTED" "$(now)" "$(date +%s)" ; if [ -n "$CAPFIRST" ]; then printf 'capacity_first_at=%s\ncapacity_first_epoch=%s\n' "$CAPFIRST" "$CAPFIRST_EPOCH"; fi; } > "$LOCK.tmp" && mv "$LOCK.tmp" "$LOCK"; }
on_exit(){ if [ "$FIN_DONE" != 1 ]; then echo "FAIL $TAG wrapper_aborted phase=$PHASE $(now)" > "$FLAG"; echo "EXIT FAIL $TAG wrapper_aborted phase=$PHASE $(now)" >> "$RLOG"; fi; cleanup; }
cleanup(){ [ -n "$HBPID" ] && kill "$HBPID" 2>/dev/null; if [ -f "$LOCK" ] && grep -q "^pid=$$\$" "$LOCK"; then rm -f "$LOCK"; fi; }
mkzip(){
  python - "$SEG_DIR" "$TAG" <<'PYZ'
import zipfile, hashlib, sys, re
from pathlib import Path
seg=Path(sys.argv[1]); tag=sys.argv[2]
zp=seg/f"box_sync_{tag}.zip"
if zp.exists(): zp.unlink()
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob("*"):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        # Jarvis 2026-11-05 17:31：S5b-2 起 runner 打包一律排除旧阶段 dist/s4*/comics 下的 webp（与 *.webp 总排除并存，显式写出）
        if re.search(r"(^|/)dist/s4[^/]*/comics/[^/]*\.webp$", rel, re.I):
            continue
        if rel.startswith(("in/","base/","prev_","tmp_","box_sync_","gate_regen_","materials_purchased/")) or rel.lower().endswith((".pdf",".webp")) or "node_modules" in rel or "chrome_profile" in rel or "__pycache__" in rel or rel.endswith(".lock") or rel.endswith(".bak"):
            continue
        z.write(f, rel)
print(f"ZIP {zp} size={zp.stat().st_size} sha={hashlib.sha256(zp.read_bytes()).hexdigest()}")
PYZ
}
Fin(){
  local line="$1 $TAG $2 $(now)"; L "EXIT $line"
  { echo "$line"; for e in $3; do case "$e" in /tmp/*) echo "evidence_rejected_tmp=$e";; *) echo "evidence=$e sha256=$(shasum -a 256 "$e" 2>/dev/null|cut -c1-64)";; esac; done; echo "runner_log=$RLOG"; echo "codex_err_log=$ERR"; echo "codex_exit_flag=$SEG_DIR/$CODEX_EXIT"; echo "zip=$ZIP"; echo "model=$MODEL effort=$EFFORT tier=default"; echo "session=$(cat "$SESF" 2>/dev/null || echo 待补)"; } > "$FLAG.tmp"
  S "- 结束：$(now) 结论 **$1**（$2）；证据 $3"
  FIN_DONE=1; mv "$FLAG.tmp" "$FLAG"; cleanup; mkzip >> "$RLOG" 2>&1
  if [ "$1" = PASS ]; then
    if python "$GATEPY" zipcheck "$ZIP" > "$LD/zipcheck_$TAG.log" 2>&1; then L "ZIPCHECK PASS $(tail -1 "$LD/zipcheck_$TAG.log")"
    else zw=$(sed -n 's/^ZIPCHECK_WHY=//p' "$LD/zipcheck_$TAG.log" | cut -c1-300); L "ZIPCHECK FAIL $zw -> EXIT 改 FAIL"; S "- 打包复核 FAIL：$zw"
      python - "$FLAG" "FAIL $TAG gate:zipcheck[$zw] codex_exit=0 $(now)" <<'PYF'
import sys
p=sys.argv[1]; ls=open(p,encoding='utf-8').read().split('\n'); ls[0]=sys.argv[2]; open(p,'w',encoding='utf-8').write('\n'.join(ls))
PYF
      echo "evidence=$LD/zipcheck_$TAG.log sha256=$(shasum -a 256 "$LD/zipcheck_$TAG.log"|cut -c1-64)" >> "$FLAG"; fi
  fi
  echo "zip_sha256=$(shasum -a 256 "$ZIP" 2>/dev/null|cut -c1-64)（zip 内 flag 不含本行）" >> "$FLAG"; exit 0; }
main "$@"

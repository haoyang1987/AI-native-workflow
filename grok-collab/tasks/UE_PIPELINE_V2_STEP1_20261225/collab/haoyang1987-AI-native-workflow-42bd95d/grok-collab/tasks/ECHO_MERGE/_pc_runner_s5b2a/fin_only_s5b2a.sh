#!/bin/bash
# S5b-2a Fin-only（岗位执行；不放宽、不重开）：会话超时被杀但产物齐、无 ASK、未满载
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:$PATH"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5b2a; cd "$D" || exit 1; RD=runner; LD=runner/logs; TAG=echo_S5b2a; G=runner/gate_s5b_2a.py
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5b2a|codex.js exec.*echo_s5b2a' && { echo PROCS_ALIVE; exit 9; }
[ -f ASK_S5b2a.json ] && { echo ASK_PENDING; exit 8; }
grep -q 'RETRYABLE capacity' $LD/$TAG.runner.log && { echo CAPACITY_SEEN; exit 7; }
ST=$(date -d 2026-11-05T18:51:45+08:00 +%s)
mv $RD/EXIT_runner_$TAG.flag $RD/EXIT_runner_${TAG}_prev_timeout_$(date +%H%M%S).flag
mv box_sync_$TAG.zip box_sync_${TAG}_prev_timeout_$(date +%H%M%S).zip.bak
python $G full "$D" "$ST" > $LD/gate_fin_$TAG.log 2>&1; gr=$?
( cd base && sha256sum -c ../runner/BASE_SHA256SUMS.txt >/dev/null ) && ( sha256sum -c runner/BASE_ZIP_SHA.txt >/dev/null ) && ( sha256sum -c runner/RUNNER_SHA256SUMS.txt >/dev/null ) || { gr=1; echo inputs_changed >> $LD/gate_fin_$TAG.log; }
tail -3 $LD/gate_fin_$TAG.log
O=out_S5b_2a; F=$RD/EXIT_runner_$TAG.flag
if [ $gr -eq 0 ]; then line="PASS $TAG codex_exit=timeout_killed gate_ok fin_only $(now)"; else line="FAIL $TAG gate:$(sed -n 's/^GATE_WHY=//p' $LD/gate_fin_$TAG.log) fin_only $(now)"; fi
{ echo "$line"; for e in $O/EXIT_ECHO_MERGE_S5b2a.flag $O/src/app/styles.css $O/dist/ECHO_MERGE_S5b2a_v0.1.html $O/scripts/build_s5b2a.mjs $O/STATUS_ECHO_MERGE_S5b2a.md $LD/gate_fin_$TAG.log $LD/node_after_S5b2a.tap; do echo "evidence=$D/$e sha256=$(sha256sum $e|cut -c1-64)"; done; echo "note=会话超时未自行退出（60min 被 runner 杀，codex_exit=1）；Codex flag 19:46 已出；Fin-only 不放宽、不重开"; echo "session=$(cat $LD/session_$TAG.txt)"; echo "model=gpt-6.1-sol effort=max tier=default"; } > $F
echo "- Fin-only $(now)：会话超时未出 flag 的收残流程（实际 Codex flag 已出、进程超时被杀 codex_exit=1）；gate 重跑 rc=$gr；结论 ${line%% *}" >> $RD/STATUS_runner_$TAG.md
python - <<'PY'
import zipfile,re,hashlib
from pathlib import Path
seg=Path('.'); zp=seg/'box_sync_echo_S5b2a.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob('*'):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if re.search(r"(^|/)dist/s4[^/]*/comics/[^/]*\.webp$",rel,re.I): continue
        if rel.startswith(("in/","base/","prev_","tmp_","box_sync_","materials_purchased/")) or rel.lower().endswith((".pdf",".webp")) or "node_modules" in rel or "__pycache__" in rel or rel.endswith((".lock",".bak")): continue
        z.write(f,rel)
print('ZIP',hashlib.sha256(zp.read_bytes()).hexdigest())
PY
python $G zipcheck box_sync_$TAG.zip > $LD/zipcheck_fin_$TAG.log 2>&1 || { sed -i "1s/^PASS .*/FAIL $TAG gate:zipcheck fin_only $(now)/" $F; }
cat $LD/zipcheck_fin_$TAG.log
echo "zip_sha256=$(sha256sum box_sync_$TAG.zip|cut -c1-64)（zip 内 flag 不含本行）" >> $F
cat $F

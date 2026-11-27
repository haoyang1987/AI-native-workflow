#!/bin/bash
# S5b-2b Fin-only（Jarvis 定②：flag 格式自修后重跑 gate；不放宽、不重开）
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:$PATH"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
D=/c/Users/Admin/Documents/Codex/echo_s5b2b; cd "$D" || exit 1; RD=runner; LD=runner/logs; TAG=echo_S5b2b; G=runner/gate_s5b_2b.py
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
ps -ef | grep -v grep | grep -qE 'run_seg_home_s5b2b|codex.js exec.*echo_s5b2b' && { echo PROCS_ALIVE; exit 9; }
[ -f ASK_S5b2b.json ] && { echo ASK_PENDING; exit 8; }
grep -q 'RETRYABLE capacity' $LD/$TAG.runner.log && { echo CAPACITY_SEEN; exit 7; }
FL=out_S5b_2b/EXIT_ECHO_MERGE_S5b2b.flag
[ -f $FL.orig ] || cp -p $FL $FL.orig
echo "ORIG_SHA $(sha256sum $FL.orig|cut -c1-64)"
python - <<'PYX'
p='out_S5b_2b/EXIT_ECHO_MERGE_S5b2b.flag'
b=open(p+'.orig','rb').read(); n=b.replace(b'\\n',b'\n')
open(p,'wb').write(n)
assert n.replace(b'\n',b'')==b.replace(b'\\n',b'').replace(b'\n',b''), 'non-newline change'
print('FIXED literal_bs_n=%d'%b.count(b'\\n'))
PYX
echo "NEW_SHA $(sha256sum $FL|cut -c1-64)"
diff <(sed 's/\\n/\n/g' $FL.orig) $FL > $LD/flag_fix_diff_$TAG.txt && echo DIFF_ONLY_NEWLINES_OK || { echo DIFF_UNEXPECTED; cat $LD/flag_fix_diff_$TAG.txt; exit 6; }
ST=$(date -d 2026-11-05T20:01:22+08:00 +%s)
mv $RD/EXIT_runner_$TAG.flag $RD/EXIT_runner_${TAG}_prev_fail_$(date +%H%M%S).flag
mv box_sync_$TAG.zip box_sync_${TAG}_prev_fail_$(date +%H%M%S).zip.bak
python $G full "$D" "$ST" > $LD/gate_fin_$TAG.log 2>&1; gr=$?
( cd base && sha256sum -c ../runner/BASE_SHA256SUMS.txt >/dev/null ) && ( sha256sum -c runner/BASE_ZIP_SHA.txt >/dev/null ) && ( sha256sum -c runner/RUNNER_SHA256SUMS.txt >/dev/null ) || { gr=1; echo inputs_changed >> $LD/gate_fin_$TAG.log; }
tail -3 $LD/gate_fin_$TAG.log
O=out_S5b_2b; F=$RD/EXIT_runner_$TAG.flag
if [ $gr -eq 0 ]; then line="PASS $TAG codex_exit=0 gate_ok fin_only_flag_format_fix $(now)"; else line="FAIL $TAG gate:$(sed -n 's/^GATE_WHY=//p' $LD/gate_fin_$TAG.log) fin_only $(now)"; fi
{ echo "$line"; for e in $O/EXIT_ECHO_MERGE_S5b2b.flag $O/SPACING_MEASURE_S5b2b.md $O/shots/s5b2b_shots.json $O/shots/s5b2b_1440_desktop.png $O/shots/s5b2b_ipad_portrait.png $O/shots/s5b2b_ipad_landscape.png $O/STATUS_ECHO_MERGE_S5b2b.md $LD/flag_fix_diff_$TAG.txt $LD/gate_fin_$TAG.log $LD/node_after_S5b2b.tap; do echo "evidence=$D/$e sha256=$(sha256sum $e|cut -c1-64)"; done; echo "note=格式自修（Jarvis 定②）：Codex flag 字面\\n→真实换行，其余未改；orig=$(sha256sum $FL.orig|cut -c1-64) new=$(sha256sum $FL|cut -c1-64)；gate fb9f0ef9 不放宽"; echo "session=$(cat $LD/session_$TAG.txt)"; echo "model=gpt-6.1-sol effort=max tier=default"; } > $F
echo "- Fin-only $(now)：格式自修（Jarvis 定②）：flag 字面\\n→真实换行 orig=$(sha256sum $FL.orig|cut -c1-64) new=$(sha256sum $FL|cut -c1-64)，diff 仅换行；gate 重跑 rc=$gr；结论 ${line%% *}" >> $RD/STATUS_runner_$TAG.md
python - <<'PY'
import zipfile,re,hashlib
from pathlib import Path
seg=Path('.'); zp=seg/'box_sync_echo_S5b2b_fix.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for f in seg.rglob('*'):
        if not f.is_file(): continue
        rel=f.relative_to(seg).as_posix()
        if re.search(r"(^|/)dist/s4[^/]*/comics/[^/]*\.webp$",rel,re.I): continue
        if rel.startswith(("in/","base/","prev_","tmp_","box_sync_","materials_purchased/")) or rel.lower().endswith((".pdf",".webp")) or "node_modules" in rel or "__pycache__" in rel or rel.endswith((".lock",".bak")): continue
        z.write(f,rel)
print('ZIP',hashlib.sha256(zp.read_bytes()).hexdigest())
PY
python $G zipcheck box_sync_${TAG}_fix.zip > $LD/zipcheck_fin_$TAG.log 2>&1 || { sed -i "1s/^PASS .*/FAIL $TAG gate:zipcheck fin_only $(now)/" $F; }
cat $LD/zipcheck_fin_$TAG.log
echo "zip_sha256=$(sha256sum box_sync_${TAG}_fix.zip|cut -c1-64)（zip 内 flag 不含本行）" >> $F
cat $F

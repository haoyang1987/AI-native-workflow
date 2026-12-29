#!/usr/bin/env python3
# K1_CLIP_WINRATE P2 r3 runner（Mac ~/k1_cw/p2r3run）。不整轮重切。
# 用法：nohup python3 runner.py > runner.out 2>&1 &
import os,sys,json,socket,threading,time,subprocess,shutil
from common import *
MODEL='gpt-6.1-sol'; EFFORT='max'
LOCK=P('RUNNING.lock'); STOP=False; STAGE={'v':'start'}
START=time.strftime('%Y-%m-%d %H:%M:%S %z')
def write_lock(state='running'):
    jdump(dict(task='K1_CLIP_WINRATE',stage='P2_r3_method_fix',state=state,hop=1,host=socket.gethostname(),machine='Mac 1c4e281f',
        pid=os.getpid(),model=MODEL,effort=EFFORT,tier='default',started=START,heartbeat=time.strftime('%Y-%m-%d %H:%M:%S %z'),
        current=STAGE['v'],materials_sha256=sha(P('materials_p2.csv')) if os.path.exists(P('materials_p2.csv')) else '',
        brief_sha256=sha(P('BRIEF.md')) if os.path.exists(P('BRIEF.md')) else '',
        note='P2 r3：不整轮重切；R6全量；偏移校准+看片修正+assemble'),LOCK)
def hb():
    while not STOP:
        write_lock(); time.sleep(60)
def py(s,*a):
    STAGE['v']=s; r=subprocess.run([sys.executable,P(s)]+list(a),cwd=R)
    if r.returncode: log(f'{s} 失败 rc={r.returncode}'); return False
    return True
def finish(state,res):
    global STOP; STOP=True; time.sleep(1)
    write_lock(state); jdump(dict(result=res,at=time.strftime('%Y-%m-%d %H:%M:%S %z')),P('RUNNER_DONE.json')); log('RUNNER '+res)
if __name__=='__main__':
    if os.path.exists(LOCK):
        l=jload(LOCK,{})
        if l.get('state')=='running':
            try: os.kill(int(l['pid']),0); print('已有 runner 在跑，退出'); sys.exit(1)
            except Exception: pass
    if os.path.exists(P('RUNNER_DONE.json')):
        os.rename(P('RUNNER_DONE.json'),P('prev_RUNNER_DONE.json'))
    os.makedirs(P('p2r3out'),exist_ok=True)
    if os.path.exists(P('ref','dual_source_caption.csv')) and not os.path.exists(P('p2r3out','dual_source_caption.csv')):
        shutil.copy2(P('ref','dual_source_caption.csv'),P('p2r3out','dual_source_caption.csv'))
    write_lock(); threading.Thread(target=hb,daemon=True).start(); log('runner start pid=%d'%os.getpid())
    if not os.path.exists(P('fh','match.json')) and not py('fhmatch.py'):
        finish('failed','FAIL fhmatch'); sys.exit(2)
    if not py('basegroups.py'): finish('failed','FAIL basegroups'); sys.exit(2)
    if not py('framehash_r6.py'): finish('failed','FAIL framehash_r6'); sys.exit(2)
    if not py('fhmatch_r6.py'): finish('failed','FAIL fhmatch_r6'); sys.exit(2)
    if not py('apply_fixes.py'): finish('failed','FAIL apply_fixes'); sys.exit(2)
    if not py('assemble.py'): finish('failed','FAIL assemble'); sys.exit(2)
    if os.path.exists(P('p2r3out','EXIT_p2_r3.json')):
        os.rename(P('p2r3out','EXIT_p2_r3.json'),P('p2r3out','prev_EXIT_p2_r3.json'))
    STAGE['v']='write_status'; T0=time.time()
    if not py('write_status.py'): finish('failed','FAIL write_status'); sys.exit(7)
    e=jload(P('p2r3out','EXIT_p2_r3.json')) or {}
    bad=[]
    need={'segment_table.csv','family_lineage_p2_r2.csv','cross_number_candidates.csv','hook_same_number.csv',
          'r6_compare.json','same_base_groups.csv','coverage.csv','diff_vs_r2_by_material.csv','14304_Dx_review.csv',
          'p3_candidates.csv','r3_fix_log.csv','dual_source_caption.csv','summary.json','STATUS.md'}
    for ev in e.get('evidence') or []:
        p=P('p2r3out',ev['path'])
        if not os.path.exists(p) or sha(p)!=ev.get('sha256'): bad.append(ev['path']+':sha')
        elif ev['path'] not in ('dual_source_caption.csv',) and os.path.getmtime(p)<T0-6*3600: bad.append(ev['path']+':旧文件')
    miss=need-set(ev['path'] for ev in e.get('evidence') or [])
    if miss: bad+=['缺证据:'+x for x in sorted(miss)]
    Sg=jload(P('p2r3out','summary.json'),{})
    if not all((Sg.get('hard_gates') or {}).values()): bad.append('hard_gates 未全过')
    e['runner_check']=dict(problems=bad,checked_at=time.strftime('%Y-%m-%d %H:%M:%S %z'))
    if bad: e['result']='FAIL'
    jdump(e,P('p2r3out','EXIT_p2_r3.json'))
    finish('done' if e.get('result')=='PASS' else 'failed','EXIT '+str(e.get('result'))+(' problems='+','.join(bad) if bad else ''))

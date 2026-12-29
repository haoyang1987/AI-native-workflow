#!/usr/bin/env python3
# K1_CLIP_WINRATE P2 r2 runner（Mac ~/k1_cw/p2r2run）。codex: gpt-6.1-sol / effort=max / 默认 tier（priority 不开）。
# 用法：nohup python3 runner.py > runner.out 2>&1 &   可重跑：已完成的步骤/批次跳过。
import os,sys,json,glob,subprocess,threading,time,re,socket
from concurrent.futures import ThreadPoolExecutor
from common import *
MODEL='gpt-6.1-sol'; EFFORT='max'; CONC=4; CAP_WAIT=600; CAP_ROUNDS=6
LOCK=P('RUNNING.lock'); STOP=False; STAGE={'v':'start'}
START=time.strftime('%Y-%m-%d %H:%M:%S %z')
def write_lock(state='running'):
    jdump(dict(task='K1_CLIP_WINRATE',stage='P2_r2_method_fix',state=state,hop=1,host=socket.gethostname(),machine='Mac 1c4e281f',
        pid=os.getpid(),model=MODEL,effort=EFFORT,tier='default',started=START,heartbeat=time.strftime('%Y-%m-%d %H:%M:%S %z'),current=STAGE['v'],
        materials_sha256=sha(P('materials_p2.csv')),brief_sha256=sha(P('BRIEF.md'))),LOCK)
def hb():
    while not STOP: write_lock(); time.sleep(60)
CAP=re.compile(r'(at capacity|overloaded|try again later|rate.?limit|429|503|usage limit)',re.I)
def codex(prompt,tag,ok_fn):
    os.makedirs(P('logs'),exist_ok=True)
    for att in range(1,4):
        for rnd in range(CAP_ROUNDS+1):
            lg=P('logs',f'{tag}_a{att}_r{rnd}.log'); last=P('logs',f'{tag}_a{att}_r{rnd}.last.txt')
            with open(lg,'w') as L:
                pr=subprocess.Popen(['codex','exec','-m',MODEL,'-c',f'model_reasoning_effort={EFFORT}','-C',R,'-s','workspace-write','--skip-git-repo-check','-o',last,'-'],
                    stdin=subprocess.PIPE,stdout=L,stderr=subprocess.STDOUT,text=True)
                pr.stdin.write(prompt); pr.stdin.close(); checked=False
                while pr.poll() is None:
                    time.sleep(10)
                    if not checked:
                        h=open(lg,errors='ignore').read(4000)
                        if 'reasoning effort:' in h:
                            checked=True
                            if f'model: {MODEL}' not in h or f'reasoning effort: {EFFORT}' not in h:
                                pr.kill(); log(f'{tag} 表头不符，已杀'); finish('failed','FAIL header'); os._exit(3)
            txt=open(lg,errors='ignore').read()
            if ok_fn(): log(f'{tag} 完成 a{att} r{rnd}'); return True
            tail=txt[-3000:]
            if CAP.search(tail) and 'BATCH_DONE' not in tail and 'FAM_DONE' not in tail:
                log(f'{tag} 疑似满载，第{rnd+1}轮，{CAP_WAIT}s 后重试'); STAGE['v']=f'{tag} 满载等待{rnd+1}'
                if rnd==CAP_ROUNDS: log(f'{tag} 满载超1小时，需换机'); return 'CAPACITY'
                time.sleep(CAP_WAIT); continue
            break
        log(f'{tag} 第{att}次未通过校验，重试')
    return False
def vseg(b,o):
    import validate_seg; return lambda: os.path.exists(o) and validate_seg.check(b,o)==[]
def vfam(b,o):
    import validate_fam; return lambda: os.path.exists(o) and validate_fam.check(b,o)==[]
def py(s,*a):
    STAGE['v']=s; r=subprocess.run([sys.executable,P(s)]+list(a),cwd=R)
    if r.returncode: log(f'{s} 失败 rc={r.returncode}'); return False
    return True
def finish(state,res):
    global STOP; STOP=True; time.sleep(1)
    write_lock(state); jdump(dict(result=res,at=time.strftime('%Y-%m-%d %H:%M:%S %z')),P('RUNNER_DONE.json')); log('RUNNER '+res)
def seg_pass(d,pre,tplf):
    tpl=open(P(tplf)).read()
    def job(b):
        n=os.path.basename(b)[:-5]; o=f'out/seg_{n}.json'; bb=f'{d}/{n}.json'
        if vseg(P(bb),P(o))(): return True
        STAGE['v']='seg '+n
        return codex(tpl.replace('{BATCH}',bb).replace('{OUT}',o),'seg_'+n,vseg(P(bb),P(o)))
    with ThreadPoolExecutor(CONC) as ex: return list(ex.map(job,sorted(glob.glob(P(d,pre+'*.json')))))
if __name__=='__main__':
    if os.path.exists(LOCK):
        l=jload(LOCK,{})
        if l.get('state')=='running':
            try: os.kill(int(l['pid']),0); print('已有 runner 在跑，退出'); sys.exit(1)
            except Exception: pass
    if os.path.exists(P('RUNNER_DONE.json')): os.rename(P('RUNNER_DONE.json'),P('prev_RUNNER_DONE.json'))
    write_lock(); threading.Thread(target=hb,daemon=True).start(); log('runner start pid=%d'%os.getpid())
    os.makedirs(P('out'),exist_ok=True)
    if not os.path.exists(P('fh','urls.json')) and not py('urls.py'): finish('failed','FAIL urls'); sys.exit(2)
    for s in ['framehash.py','fhmatch.py','basegroups.py','make_batches.py']:
        if not py(s): finish('failed','FAIL '+s); sys.exit(2)
    res=seg_pass('batches','b','prompt_seg.md')
    if 'CAPACITY' in res: finish('failed','FAIL capacity segA'); sys.exit(4)
    if not all(r is True for r in res): finish('failed','FAIL segA validate'); sys.exit(5)
    if not py('make_batches.py','--b'): finish('failed','FAIL make_batches B'); sys.exit(2)
    res=seg_pass('bbatches','c','prompt_segB.md')
    if 'CAPACITY' in res: finish('failed','FAIL capacity segB'); sys.exit(4)
    if not all(r is True for r in res): finish('failed','FAIL segB validate'); sys.exit(5)
    if not py('fam_input.py'): finish('failed','FAIL fam_input'); sys.exit(2)
    tpl=open(P('prompt_fam.md')).read()
    def job_fam(b):
        n=os.path.basename(b)[:-5]; o=f'out/fam_{n}.json'; bb=f'fbatches/{n}.json'
        if vfam(P(bb),P(o))(): return True
        STAGE['v']='fam '+n
        return codex(tpl.replace('{FBATCH}',bb).replace('{OUT}',o),'fam_'+n,vfam(P(bb),P(o)))
    with ThreadPoolExecutor(CONC) as ex: res=list(ex.map(job_fam,sorted(glob.glob(P('fbatches','f*.json')))))
    if 'CAPACITY' in res: finish('failed','FAIL capacity fam'); sys.exit(4)
    if not all(r is True for r in res): finish('failed','FAIL fam'); sys.exit(6)
    if not py('assemble.py'): finish('failed','FAIL assemble'); sys.exit(2)
    if os.path.exists(P('p2r2out','EXIT_p2_r2.json')): os.rename(P('p2r2out','EXIT_p2_r2.json'),P('p2r2out','prev_EXIT_p2_r2.json'))
    STAGE['v']='final'; T0=time.time()
    def vexit():
        e=jload(P('p2r2out','EXIT_p2_r2.json')); return bool(e and e.get('result') in('PASS','FAIL') and e.get('evidence'))
    r=codex(open(P('prompt_final.md')).read(),'final',vexit)
    if r is not True: finish('failed','FAIL final'); sys.exit(7)
    e=jload(P('p2r2out','EXIT_p2_r2.json')); bad=[]
    need={'segment_table.csv','family_lineage_p2_r2.csv','cross_number_candidates.csv','same_base_groups.csv','coverage.csv','diff_vs_p2_by_material.csv','dual_source_caption.csv','summary.json','STATUS.md'}
    for ev in e['evidence']:
        p=P('p2r2out',ev['path'])
        if not os.path.exists(p) or sha(p)!=ev.get('sha256'): bad.append(ev['path']+':sha')
        elif ev['path']!='dual_source_caption.csv' and os.path.getmtime(p)<T0-6*3600: bad.append(ev['path']+':旧文件')
    miss=need-set(ev['path'] for ev in e['evidence'])
    if miss: bad+=['缺证据:'+x for x in sorted(miss)]
    S=jload(P('p2r2out','summary.json'),{})
    if not all(S.get('hard_gates',{}).values()): bad.append('hard_gates 未全过')
    e['runner_check']=dict(problems=bad,checked_at=time.strftime('%Y-%m-%d %H:%M:%S %z'))
    if bad: e['result']='FAIL'
    jdump(e,P('p2r2out','EXIT_p2_r2.json'))
    finish('done','EXIT '+e['result']+(' problems='+','.join(bad) if bad else ''))

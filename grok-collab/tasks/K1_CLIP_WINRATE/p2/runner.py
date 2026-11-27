#!/usr/bin/env python3
# K1_CLIP_WINRATE P2 runner（Mac）。codex: gpt-6.1-sol / effort=max / 默认 tier（priority 不开）。
# 用法：nohup python3 runner.py > runner.out 2>&1 &   可重跑：已完成的批次跳过。
import os,sys,json,glob,subprocess,threading,time,re,socket
from concurrent.futures import ThreadPoolExecutor
from common import *
MODEL='gpt-6.1-sol'; EFFORT='max'; CONC=4; CAP_WAIT=600; CAP_ROUNDS=6
LOCK=P('RUNNING.lock'); STOP=False; STAGE={'v':'start'}
def write_lock(state='running'):
    jdump(dict(task='K1_CLIP_WINRATE',stage='P2_segment_family',state=state,hop=1,host=socket.gethostname(),machine='Mac 1c4e281f',
        pid=os.getpid(),model=MODEL,effort=EFFORT,tier='default',started=START,heartbeat=time.strftime('%Y-%m-%d %H:%M:%S %z'),current=STAGE['v'],
        materials_sha256=sha(P('materials_p2.csv')),brief_sha256=sha(P('BRIEF.md'))),LOCK)
def hb():
    while not STOP:
        write_lock(); time.sleep(60)
CAP=re.compile(r'(at capacity|capacity|overloaded|try again later|rate.?limit|429|503|usage limit)',re.I)
def codex(prompt,tag,ok_fn):
    os.makedirs(P('logs'),exist_ok=True)
    for att in range(1,4):
        for rnd in range(CAP_ROUNDS+1):
            lg=P('logs',f'{tag}_a{att}_r{rnd}.log'); last=P('logs',f'{tag}_a{att}_r{rnd}.last.txt')
            with open(lg,'w') as L:
                pr=subprocess.Popen(['codex','exec','-m',MODEL,'-c',f'model_reasoning_effort={EFFORT}','-C',R,'-s','workspace-write','--skip-git-repo-check','-o',last,'-'],
                    stdin=subprocess.PIPE,stdout=L,stderr=subprocess.STDOUT,text=True)
                pr.stdin.write(prompt); pr.stdin.close()
                checked=False
                while pr.poll() is None:
                    time.sleep(10)
                    if not checked:
                        h=open(lg,errors='ignore').read(4000)
                        if 'reasoning effort:' in h:
                            checked=True
                            if f'model: {MODEL}' not in h or f'reasoning effort: {EFFORT}' not in h:
                                pr.kill(); log(f'{tag} 表头不符，已杀'); raise SystemExit(3)
            txt=open(lg,errors='ignore').read()
            if ok_fn(): log(f'{tag} 完成 a{att} r{rnd}'); return True
            tail=txt[-3000:]
            if CAP.search(tail) and 'BATCH_DONE' not in tail:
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
def py(s):
    STAGE['v']=s; r=subprocess.run([sys.executable,P(s)],cwd=R); 
    if r.returncode: log(f'{s} 失败 rc={r.returncode}'); return False
    return True
def finish(state,res):
    global STOP; STOP=True; time.sleep(1)
    write_lock(state); jdump(dict(result=res,at=time.strftime('%Y-%m-%d %H:%M:%S %z')),P('RUNNER_DONE.json')); log('RUNNER '+res)
START=time.strftime('%Y-%m-%d %H:%M:%S %z')
if __name__=='__main__':
    if os.path.exists(LOCK):
        l=jload(LOCK,{})
        if l.get('state')=='running':
            try: os.kill(int(l['pid']),0); print('已有 runner 在跑，退出'); sys.exit(1)
            except Exception: pass
    write_lock(); threading.Thread(target=hb,daemon=True).start()
    for s in ['fetch.py','dl_cross.py','make_batches.py']:
        if not py(s) and s!='dl_cross.py': finish('failed','FAIL '+s); sys.exit(2)
    os.makedirs(P('out'),exist_ok=True)
    tpl=open(P('prompt_seg.md')).read()
    def job_seg(b):
        n=os.path.basename(b)[:-5]; o=f'out/seg_{n}.json'; bb=f'batches/{n}.json'
        if vseg(P(bb),P(o))(): return True
        STAGE['v']='seg '+n
        return codex(open(P('prompt_seg.md')).read().replace('{BATCH}',bb).replace('{OUT}',o),'seg_'+n,vseg(P(bb),P(o)))
    with ThreadPoolExecutor(CONC) as ex: res=list(ex.map(job_seg,sorted(glob.glob(P('batches','b*.json')))))
    if 'CAPACITY' in res: finish('failed','FAIL capacity seg'); sys.exit(4)
    if not all(r is True for r in res): finish('failed','FAIL seg validate'); sys.exit(5)
    if not py('fam_input.py'): finish('failed','FAIL fam_input'); sys.exit(2)
    tpl=open(P('prompt_fam.md')).read()
    def job_fam(b):
        n=os.path.basename(b)[:-5]; o=f'out/fam_{n}.json'; bb=f'fbatches/{n}.json'
        if vfam(P(bb),P(o))(): return True
        STAGE['v']='fam '+n
        return codex(open(P('prompt_fam.md')).read().replace('{FBATCH}',bb).replace('{OUT}',o),'fam_'+n,vfam(P(bb),P(o)))
    with ThreadPoolExecutor(CONC) as ex: res=list(ex.map(job_fam,sorted(glob.glob(P('fbatches','f*.json')))))
    if not all(r is True for r in res): finish('failed','FAIL fam'); sys.exit(6)
    if not py('assemble.py'): finish('failed','FAIL assemble'); sys.exit(2)
    for f in ['EXIT_p2.json']:
        if os.path.exists(P('p2out',f)): os.remove(P('p2out',f))
    STAGE['v']='final'
    def vexit():
        e=jload(P('p2out','EXIT_p2.json'))
        return bool(e and e.get('result') in('PASS','FAIL') and e.get('evidence'))
    r=codex(open(P('prompt_final.md')).read(),'final',vexit)
    if r is not True: finish('failed','FAIL final'); sys.exit(7)
    e=jload(P('p2out','EXIT_p2.json')); bad=[]
    for ev in e['evidence']:
        p=P('p2out',ev['path'])
        if not os.path.exists(p) or sha(p)!=ev.get('sha256'): bad.append(ev['path'])
    e['runner_check']=dict(sha_mismatch=bad,checked_at=time.strftime('%Y-%m-%d %H:%M:%S %z'))
    if bad: e['result']='FAIL'
    jdump(e,P('p2out','EXIT_p2.json'))
    finish('done','EXIT '+e['result']+(' sha_bad='+','.join(bad) if bad else ''))

#!/usr/bin/env python3
# P2 r2：只重跑 assemble + 留给父进程写 EXIT。不重切、不重判家族。
import os,sys,json,time,socket,threading,subprocess
from common import *
MODEL='gpt-6.1-sol'; EFFORT='max'
LOCK=P('RUNNING.lock'); STOP=False; STAGE={'v':'assemble.py'}
START=time.strftime('%Y-%m-%d %H:%M:%S %z')
def write_lock(state='running'):
    jdump(dict(task='K1_CLIP_WINRATE',stage='P2_r2_assemble_rerun',state=state,hop=1,host=socket.gethostname(),machine='Mac 1c4e281f',
        pid=os.getpid(),model=MODEL,effort=EFFORT,tier='default',started=START,heartbeat=time.strftime('%Y-%m-%d %H:%M:%S %z'),current=STAGE['v'],
        materials_sha256=sha(P('materials_p2.csv')),brief_sha256=sha(P('BRIEF.md')),
        note='只重跑 assemble；上游 out/seg_* 与 out/fam_* 不动'),LOCK)
def hb():
    while not STOP:
        write_lock(); time.sleep(60)
if __name__=='__main__':
    if os.path.exists(LOCK):
        l=jload(LOCK,{})
        if l.get('state')=='running':
            try:
                os.kill(int(l['pid']),0)
                print('已有 runner 在跑，退出'); sys.exit(1)
            except Exception:
                pass
    if os.path.exists(P('RUNNER_DONE.json')):
        os.rename(P('RUNNER_DONE.json'),P('prev_RUNNER_DONE_assemble_fail.json'))
    write_lock(); threading.Thread(target=hb,daemon=True).start()
    log('resume_assemble start pid=%d (assemble only, no re-seg/re-fam)'%os.getpid())
    STAGE['v']='assemble.py'
    r=subprocess.run([sys.executable,P('assemble.py')],cwd=R)
    if r.returncode:
        STOP=True; time.sleep(1)
        write_lock('failed')
        jdump(dict(result='FAIL assemble rerun',at=time.strftime('%Y-%m-%d %H:%M:%S %z')),P('RUNNER_DONE.json'))
        log('resume_assemble FAIL rc=%s'%r.returncode); sys.exit(2)
    STOP=True; time.sleep(1)
    write_lock('assemble_done')
    jdump(dict(result='ASSEMBLE_OK',at=time.strftime('%Y-%m-%d %H:%M:%S %z')),P('RUNNER_DONE.json'))
    log('resume_assemble ASSEMBLE_OK')

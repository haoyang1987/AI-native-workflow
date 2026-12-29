import os, sys, json, time, subprocess, hashlib, threading, datetime, re
from pathlib import Path

RD = Path(__file__).resolve().parent
TZ = datetime.timezone(datetime.timedelta(hours=8))
EXE = r'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
LOCK = RD/'RUNNING.lock'
ROOTLOCK = RD.parent/'RUNNING.lock'
def now(): return datetime.datetime.now(TZ)
def iso(): return now().isoformat(timespec='seconds')
def log(s):
    with (RD/'runner.log').open('a', encoding='utf-8') as f:
        f.write(iso()+' '+s+'\n')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def save(p,d):
    p=Path(p); tmp=p.with_name(p.name+'.tmp')
    tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    os.replace(tmp,p)

state=dict(task='SLG_INTEL',stage='fetch',session='slg20261229_fetch',machine='BJQJPC-0853',pid=os.getpid(),started=iso(),heartbeat=iso(),state='running',hop=1,owner='slg20261229-dispatch')
mutex=threading.Lock()
def update(**kw):
    with mutex:
        state.update(kw); state['heartbeat']=iso()
        for p in [LOCK,ROOTLOCK]:
            if p.exists() and load(p).get('owner')==state['owner']:
                save(p,state)

acquired=[]
try:
    for p in [ROOTLOCK,LOCK]:
        with p.open('x',encoding='utf-8') as f: json.dump(state,f,ensure_ascii=False,indent=2)
        acquired.append(p)
except Exception as e:
    log('LOCK_FAIL '+repr(e))
    for p in acquired:
        if p.exists() and load(p).get('owner')==state['owner']: p.unlink()
    sys.exit(2)

stop=threading.Event()
def beat():
    while not stop.wait(60):
        try: update()
        except Exception as e: log('HEARTBEAT_ERROR '+repr(e))
threading.Thread(target=beat,daemon=True).start()

frozen=load(RD/'frozen_inputs.json')
def unchanged():
    return [n for n,h in frozen.items() if not (RD/n).is_file() or sha(RD/n)!=h]

def kill(p):
    if p.poll() is None:
        subprocess.run(['taskkill','/PID',str(p.pid),'/T','/F'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

required={
 'fetch':['work/fetch_summary.md','work/raw/video_prototype/20261229.jsonl','work/raw/store_public/20261229.jsonl','work/fetch_validation.json','work/raw/video_prototype/20261229.scan.json','work/raw/store_public/20261229.coverage.json','work/input_hashes.json','work/fetch_candidates.md'],
 'write':['reports/slg_intel_20261229.md','reports/slg_intel_20261229_appendix.md','reports/selfcheck_20261229.txt','work/weekly_candidates_20261229.md']
}
def verify(stage,started):
    ep=RD/f'EXIT_{stage}.json'
    if not ep.exists(): return 'no_exit_file'
    try: d=load(ep)
    except Exception as e: return 'exit_parse_error '+repr(e)
    if d.get('result')!='PASS': return 'result='+str(d.get('result'))
    if d.get('stage')!=stage or d.get('session')!=f'slg20261229_{stage}': return 'identity_mismatch'
    seen=set()
    for e in d.get('evidence',[]):
        p=Path(e.get('path',''))
        if not p.is_absolute(): p=RD/p
        p=p.resolve()
        if not p.is_relative_to(RD): return 'outside_path '+str(p)
        if not p.is_file(): return 'missing '+str(p)
        if sha(p)!=e.get('sha256'): return 'sha_mismatch '+str(p)
        if p.stat().st_mtime < started-2: return 'stale '+str(p)
        seen.add(p)
    for n in required[stage]:
        if (RD/n).resolve() not in seen: return 'required_missing '+n
    if list(RD.glob('ASK*.json')): return 'pending_ask'
    ch=unchanged()
    if ch: return 'inputs_changed '+','.join(ch)
    return ''

def run(stage,model,minutes,hard):
    update(stage=stage,session=f'slg20261229_{stage}')
    started=time.time()
    deadline=min(started+minutes*60,datetime.datetime.fromisoformat(hard).timestamp())
    cmd=[EXE,'exec','-m',model,'-c','model_reasoning_effort="max"','-c','service_tier="default"','-c','sandbox_workspace_write.network_access=true','-c','notify=[]','-C',str(RD),'-s','workspace-write','--skip-git-repo-check','-o',str(RD/f'last_msg_{stage}.txt'),'-']
    env=os.environ.copy(); env.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8')
    log(f'ATTEMPT {stage} model={model} effort=max tier=default')
    err=RD/f'codex_{stage}.err'
    bad=''
    with (RD/f'prompt_{stage}.txt').open('rb') as inp, (RD/f'codex_{stage}.log').open('wb') as out, err.open('wb') as ef:
        p=subprocess.Popen(cmd,cwd=RD,stdin=inp,stdout=out,stderr=ef,env=env,creationflags=subprocess.CREATE_NO_WINDOW)
        update(codex_pid=p.pid)
        header=False
        while p.poll() is None:
            t=err.read_text(encoding='utf-8',errors='replace')
            if not header:
                mm=re.search(r'(?m)^model:\s*(\S+)',t); me=re.search(r'(?m)^reasoning effort:\s*(\S+)',t); ms=re.search(r'(?m)^session id:\s*(\S+)',t)
                if mm and me and ms:
                    header=True
                    log(f'HEADER {stage} model={mm.group(1)} effort={me.group(1)} session={ms.group(1)}')
                    update(codex_session=ms.group(1))
                    if mm.group(1)!=model or me.group(1)!='max':
                        bad='header_mismatch'; kill(p); break
            if time.time()>deadline:
                bad='timeout'; kill(p); break
            time.sleep(3)
        code=p.wait()
    log(f'ATTEMPT_END {stage} exit={code} bad={bad}')
    v=verify(stage,started)
    result='PASS' if not v and not bad and code==0 else 'FAIL'
    log(f'STAGE {stage} => {result} verify={v}')
    return result

final='FAIL'
try:
    ch=unchanged()
    if ch: raise RuntimeError('precheck inputs changed '+','.join(ch))
    cache=load(Path(os.environ['USERPROFILE'])/'.codex/models_cache.json')
    slugs={m.get('slug') for m in cache.get('models',[])}
    if not {'gpt-6.2-sol','gpt-6.2-astra'}<=slugs: raise RuntimeError('MODEL_UNAVAILABLE')
    r1=run('fetch','gpt-6.2-sol',45,'2026-12-29T07:55:00+08:00')
    if r1=='PASS':
        final=run('write','gpt-6.2-astra',45,'2026-12-29T08:38:00+08:00')
except Exception as e:
    log('ERROR '+repr(e))
finally:
    asks=list(RD.glob('ASK*.json'))
    stop.set()
    save(RD/'runner_final.json',dict(result=final,finished=iso(),waiting_ask=bool(asks)))
    log('FINAL '+final)
    if asks:
        update(state='waiting_ask')
    else:
        with mutex:
            for p in acquired:
                if p.exists() and load(p).get('owner')==state['owner']:
                    p.unlink()

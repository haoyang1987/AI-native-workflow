"""Independent text-only review runner; no GUI, no other-task writes, no resume."""
import argparse,datetime,hashlib,json,os,pathlib,re,subprocess,threading,time,traceback
P=pathlib.Path
TZ=datetime.timezone(datetime.timedelta(hours=8))
def now():return datetime.datetime.now(TZ).isoformat(timespec='seconds')
def sha(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
def put(p,d):
    p=P(p); tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(tmp,p)
a=argparse.ArgumentParser();a.add_argument('--model',required=True);a.add_argument('--effort',required=True);a.add_argument('--tier',required=True);a.add_argument('--codex',required=True);v=a.parse_args()
r=P(__file__).resolve().parent;os.chdir(r)
log=r/'runner.log';lock=r/'RUNNING.lock';started=time.time();session='';child=None;header=None;owned=False
MID='d812de87-cbd5-4df2-999c-d02ba6616ca1'
def L(t):
    with log.open('a',encoding='utf-8') as f:f.write(now()+' '+t+'\n')
def lockwrite(state):put(lock,dict(state=state,session=session,pid=os.getpid(),codex_pid=child.pid if child else None,started=started,heartbeat=now(),hop=1,stage='STRATEGY_REVIEW',machineId=MID,workdir=str(r)))
def finish(result,reason):
    ev=[]
    for n in ('CODEX_REVIEW.md','HEADER.json','CODEX_PROMPT.md','COMMON_INPUT.md'):
        p=r/n
        if p.exists():ev.append(dict(check=n,path=str(p),sha256=sha(p)))
    d=dict(result=result,reason=reason,stage='STRATEGY_REVIEW',session=session,evidence=ev,finished=now())
    errors=[]
    for e in ev:
        if sha(e['path'])!=e['sha256']:errors.append('sha:'+e['path'])
    if result=='PASS':
        if not header:errors.append('missing_header')
        if not (r/'CODEX_REVIEW.md').exists():errors.append('missing_review')
        elif (r/'CODEX_REVIEW.md').stat().st_mtime<started:errors.append('stale_review')
    if errors:d.update(result='FAIL',validation_errors=errors)
    put(r/'EXIT_REVIEW.json',d)
    (r/'EXIT_runner_REVIEW.flag').write_text(d['result']+' '+reason+' '+now(),encoding='utf-8')
    (r/'STATUS.md').write_text('# 评估runner状态\n结果：'+d['result']+'\n原因：'+reason+'\n会话：'+session+'\nEXIT：'+str(r/'EXIT_REVIEW.json')+'\n通知：待父端唯一截止收口；无已验通webhook，未发送通知。\n',encoding='utf-8')
    put(r/'NOTIFICATION_PENDING.json',dict(state='pending_parent_deadline',exit=str(r/'EXIT_REVIEW.json'),result=d['result'],created=now(),webhook='not_verified_no_send'))
    if owned:lockwrite('completed' if d['result']=='PASS' else 'failed')
    L('EXIT '+d['result']+' '+reason)
try:
    if (v.model,v.effort,v.tier)!=('gpt-6.2-astra','ultra','default'):raise RuntimeError('requested_settings_mismatch')
    fd=os.open(str(lock),os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.close(fd);owned=True;lockwrite('running')
    expected=json.loads((r/'EXPECTED.json').read_text(encoding='utf-8'))
    for n,h in expected.items():
        if sha(r/n)!=h:raise RuntimeError('input_sha_mismatch:'+n)
    models=json.loads((P.home()/'.codex/models_cache.json').read_text(encoding='utf-8'))
    selected=[m for m in models.get('models',[]) if m.get('slug')==v.model and v.effort in [x.get('effort') if isinstance(x,dict) else x for x in m.get('supported_reasoning_levels',[])]]
    if not selected:raise RuntimeError('model_effort_unavailable')
    put(r/'MODEL_AVAILABILITY.json',dict(checked=now(),model=v.model,supported_reasoning_levels=selected[0].get('supported_reasoning_levels')))
    for attempt in range(1,7):
        err=r/f'codex_{attempt}.err.log';out=r/f'codex_{attempt}.out.log';last=r/f'last_{attempt}.md'
        # Ignore user config only for this process, retain execpolicy and read-only sandbox.
        # Suppress auto-loaded project/global AGENTS: the only model input is the sanitized text.
        cmd=[v.codex,'exec','--ignore-user-config','--skip-git-repo-check','-s','read-only','-m',v.model,'-c',f'model_reasoning_effort="{v.effort}"','-c',f'service_tier="{v.tier}"','-c','project_doc_max_bytes=0','-C',str(r),'--color','never','-o',str(last),'-']
        put(r/'LAUNCH.json',dict(command=cmd,attempt=attempt,runner_pid=os.getpid(),time=now(),common_sha256=sha(r/'COMMON_INPUT.md'),prompt_sha256=sha(r/'CODEX_PROMPT.md')))
        fields={};event=threading.Event();buffer=[]
        def drain(pipe):
            with err.open('w',encoding='utf-8') as f:
                for line in iter(pipe.readline,''):
                    f.write(line);f.flush();buffer.append(line)
                    m=re.match(r'^(model|reasoning effort|session id|sandbox|service tier):\s*(.+?)\s*$',line)
                    if m:fields[m[1]]=m[2]
                    if all(k in fields for k in ('model','reasoning effort','session id')):event.set()
        with out.open('w',encoding='utf-8') as outf:
            child=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=outf,stderr=subprocess.PIPE,cwd=str(r),text=True,encoding='utf-8',errors='replace')
            (r/'codex.pid').write_text(str(child.pid),encoding='utf-8');lockwrite('running');L(f'CHILD pid={child.pid} attempt={attempt}')
            t=threading.Thread(target=drain,args=(child.stderr,),daemon=True);t.start()
            child.stdin.write((r/'CODEX_PROMPT.md').read_text(encoding='utf-8'));child.stdin.close()
            # Bounded HEADER wait, then runner owns lifecycle; no coordinator polling.
            header_limit=time.time()+60
            while not event.wait(.2) and child.poll() is None and time.time()<header_limit:pass
            if event.is_set():
                session=fields['session id']
                if fields['model']!=v.model or fields['reasoning effort']!=v.effort or fields.get('service tier',v.tier)!=v.tier:
                    child.terminate();child.wait(timeout=15);raise RuntimeError('header_settings_mismatch:'+str(fields))
                htime=datetime.datetime.now(TZ);deadline=htime+datetime.timedelta(minutes=90)
                header=dict(model=fields['model'],reasoning_effort=fields['reasoning effort'],service_tier=v.tier,service_tier_evidence='explicit CLI override; --ignore-user-config; no inherited priority',service_tier_header=fields.get('service tier'),session_id=session,header_ok_time=htime.isoformat(timespec='seconds'),deadline_time=deadline.isoformat(timespec='seconds'),timezone='Asia/Shanghai',runner_pid=os.getpid(),codex_pid=child.pid,workdir=str(r),machineId=MID,sandbox=fields.get('sandbox'),launch_path=str(r/'LAUNCH.json'))
                put(r/'HEADER.json',header);lockwrite('running');L('HEADER_OK '+json.dumps(header,ensure_ascii=False))
                next_hb=time.monotonic()+600
                while True:
                    try:child.wait(timeout=min(600,max(.1,deadline.timestamp()-time.time())));break
                    except subprocess.TimeoutExpired:
                        if time.time()>=deadline.timestamp():
                            child.terminate();child.wait(timeout=15);raise RuntimeError('90min_timeout')
                        lockwrite('running')
            elif child.poll() is None:
                child.terminate();child.wait(timeout=15);raise RuntimeError('header_timeout_60s')
            t.join(timeout=3)
        text=''.join(buffer)
        if child.returncode==0 and header and last.exists() and last.stat().st_size:
            raw=last.read_text(encoding='utf-8')
            meta='# Codex 独立评估原稿\n\n实档：'+v.model+' / '+v.effort+' / '+v.tier+'\n会话：'+session+'\n完成：'+now()+'（Asia/Shanghai）\n材料：仅中性共同输入与七问；无文件/图片/视频，未看另一路稿。\n共同输入SHA256：'+sha(r/'COMMON_INPUT.md')+'\n原始回复：'+str(last)+'\n原始回复SHA256：'+sha(last)+'\n\n---\n\n'
            (r/'CODEX_REVIEW.md').write_text(meta+raw,encoding='utf-8');finish('PASS','review_saved_sha_validated');break
        if re.search(r'capacity|overloaded|429|rate.?limit|usage.?limit|busy',text,re.I) and attempt<6:
            L('CAPACITY same_settings retry_in_600s');lockwrite('running');threading.Event().wait(600);continue
        raise RuntimeError('capacity_exhausted' if attempt==6 else 'nonzero_or_missing_output_rc_'+str(child.returncode))
except FileExistsError:
    L('BLOCKED existing_lock_no_takeover')
except Exception as e:
    L(traceback.format_exc());finish('FAIL',str(e))

import pathlib,sys,os,subprocess,json,hashlib,datetime,time,re,signal,traceback,argparse
W=pathlib.Path(__file__).resolve().parent.parent
R=W/'runner'; E=W/'evidence'; E.mkdir(exist_ok=True)
TZ=datetime.timezone(datetime.timedelta(hours=8)); start=time.time(); hdr=None; child=None; done=False
MODEL=EFFORT=TIER=None
MID='d812de87-cbd5-4df2-999c-d02ba6616ca1'
def now():return datetime.datetime.now(TZ).isoformat(timespec='seconds')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):
 p=pathlib.Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix(p.suffix+'.tmp');q.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(q,p)
def log(t):
 with (R/'runner.log').open('a',encoding='utf-8') as f:f.write(now()+' '+t+'\n')
def lock(state='running'):
 write(W/'RUNNING.lock',{'state':state,'pid':os.getpid(),'codex_pid':child.pid if child else None,'session':hdr['session_id'] if hdr else None,'started':start,'heartbeat':now(),'hop':1,'stage':'COMPARE_006','machineId':MID,'workdir':str(W)})
def terminate_own():
 if child and child.poll() is None:
  subprocess.run(['taskkill','/PID',str(child.pid),'/T','/F'],capture_output=True)
def fail_exit(reason):
 if (W/'EXIT_COMPARE_006.json').exists():
  (W/'EXIT_COMPARE_006.codex_before_runner_fail.json').write_bytes((W/'EXIT_COMPARE_006.json').read_bytes())
 d={'result':'FAIL','stage':'COMPARE_006','session':hdr['session_id'] if hdr else None,'reason':reason,'evidence':[]}
 write(W/'EXIT_COMPARE_006.json',d)
 return d

def check_expected():
 for name,want in json.loads((W/'INPUTS_SHA.json').read_text(encoding='utf-8')).items():
  fp=W/name
  if not fp.is_file() or sha(fp)!=want:raise RuntimeError('input_sha_mismatch:'+name)
 for name,want in json.loads((W/'EXPECTED_SKILL.json').read_text(encoding='utf-8')).items():
  fp=pathlib.Path.home()/'.codex/skills/gameplay-prototype-workflow'/name
  if not fp.is_file() or sha(fp)!=want:raise RuntimeError('skill_sha_mismatch:'+name)
 for name,want in json.loads((W/'REFERENCE_SHA.json').read_text(encoding='utf-8')).items():
  fp=W/name
  if not fp.is_file() or sha(fp)!=want:raise RuntimeError('reference_sha_mismatch:'+name)

def extract_header():
 sid=None
 for ln in (R/'codex.out.jsonl').read_text(encoding='utf-8',errors='replace').splitlines():
  try:d=json.loads(ln)
  except:continue
  if d.get('type')=='thread.started':sid=d.get('thread_id');break
 if not sid:return None
 dates={datetime.datetime.now(TZ).strftime('%Y/%m/%d'),datetime.datetime.now(datetime.timezone.utc).strftime('%Y/%m/%d')}
 for date in dates:
  folder=pathlib.Path.home()/'.codex/sessions'/date
  for rp in folder.glob('*'+sid+'*.jsonl'):
   meta=tc=None
   for ln in rp.read_text(encoding='utf-8',errors='replace').splitlines():
    try:d=json.loads(ln)
    except:continue
    if d.get('type')=='session_meta' and not meta:meta=d
    if d.get('type')=='turn_context' and not tc:tc=d
   if not tc:continue
   payload=tc['payload'];m=payload.get('model');e=payload.get('effort') or payload.get('collaboration_mode',{}).get('settings',{}).get('reasoning_effort')
   if m!=MODEL or e!=EFFORT:raise RuntimeError('HEADER_MODEL_EFFORT_MISMATCH:'+str((m,e)))
   actual_tier=payload.get('service_tier')
   if actual_tier and actual_tier!=TIER:raise RuntimeError('HEADER_TIER_MISMATCH:'+actual_tier)
   t=datetime.datetime.now(TZ);deadline=t+datetime.timedelta(minutes=90)
   source_ts=(meta or tc).get('timestamp')
   source_sh=datetime.datetime.fromisoformat(source_ts.replace('Z','+00:00')).astimezone(TZ).isoformat() if source_ts else None
   h={'stage':'COMPARE_006','header_ok_time':t.isoformat(timespec='seconds'),'deadline_time':deadline.isoformat(timespec='seconds'),'timezone':'Asia/Shanghai','model':m,'reasoning_effort':e,'service_tier':TIER,'service_tier_rollout':actual_tier,'service_tier_evidence':'explicit CLI override service_tier=default; --ignore-user-config; no inherited user tier','session_id':sid,'runner_pid':os.getpid(),'codex_pid':child.pid,'workdir':str(W),'machineId':MID,'sandbox':payload.get('sandbox_policy'),'rollout_path':str(rp),'session_started_at_shanghai':source_sh,'new_session_not_resume':True}
   write(E/'HEADER_ROLLOUT_SOURCE.json',{'session_meta':meta,'turn_context':tc});return h
 return None

def validate_exit(code):
 errors=[];d=None
 if code!=0:errors.append('codex_exit_code='+str(code))
 if not hdr:errors.append('HEADER_missing')
 try:check_expected()
 except Exception as e:errors.append(str(e))
 for rel,want in json.loads((W/'FROZEN_CORE.json').read_text(encoding='utf-8')).items():
  fp=W/'app'/rel
  if not fp.is_file() or sha(fp)!=want:errors.append('frozen_app_core_changed_or_missing:'+rel)
 try:
  le=json.loads((W/'LOAD_EVIDENCE.json').read_text(encoding='utf-8'))
  if le.get('result')!='PASS' or not all(le.get(k) for k in ['auto_discovered','explicit_skill_read','explicit_sop_read']):errors.append('skill_gate_not_pass')
 except:errors.append('skill_gate_evidence_missing')
 try:d=json.loads((W/'EXIT_COMPARE_006.json').read_text(encoding='utf-8'))
 except:errors.append('missing_invalid_EXIT')
 if d:
  if d.get('stage')!='COMPARE_006':errors.append('wrong_stage')
  if d.get('session') and d['session']!=hdr['session_id']:errors.append('wrong_session')
  d['session']=hdr['session_id'] if hdr else None
  if d.get('result') not in ['PASS','FAIL','PARTIAL']:errors.append('wrong_result')
  ev=d.get('evidence') or []
  if not ev:errors.append('no_evidence')
  for x in ev:
   try:
    fp=pathlib.Path(x['path']);fp=fp if fp.is_absolute() else W/fp
    fp=fp.resolve();fp.relative_to(W)
    if not fp.is_file():raise ValueError('missing')
    if fp.stat().st_mtime<start-2:raise ValueError('stale')
    if sha(fp)!=x.get('sha256'):raise ValueError('sha_mismatch')
   except Exception as e:errors.append('evidence_invalid:'+str(x.get('path'))+':'+str(e))
  if d.get('result')=='PASS':
   for req in ['STATUS.md','COMPARE_REPORT.md','evidence/SAME_SCENE_TESTS.json','evidence/IMPLEMENTATION_DIFF.md']:
    if not (W/req).is_file():errors.append('missing_required:'+req)
   new_index=W/'app/out/index.html'
   if not new_index.is_file():errors.append('missing_new_playable_index')
   elif sha(new_index)=='e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822':errors.append('no_new_playable_change')
   videos=list((W/'evidence/new').glob('*.webm'))+list((W/'evidence/new').glob('*.mp4'))
   if not any(v.suffix=='.webm' and v.stat().st_size>0 for v in videos) or not any(v.suffix=='.mp4' and v.stat().st_size>0 for v in videos):errors.append('missing_new_full_video_formats')
   for v in videos:
    ff=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,width,height,nb_frames','-of','json',str(v)],capture_output=True,text=True,encoding='utf-8',errors='replace')
    if ff.returncode:errors.append('video_decode_probe_fail:'+str(v))
   if list(W.glob('ASK_*.json')):errors.append('unresolved_ASK')
 if not d:d=fail_exit(';'.join(errors))
 if errors:
  d['original_result']=d.get('result');d['result']='FAIL';d['runner_validation_errors']=errors
 d.setdefault('evidence',[])
 for rel in ['HEADER.json','LOAD_EVIDENCE.json']:
  if (W/rel).is_file() and not any(x.get('path')==rel for x in d['evidence']):d['evidence'].append({'check':rel,'path':rel,'sha256':sha(W/rel)})
 write(W/'EXIT_COMPARE_006.json',d)
 write(R/'RUNNER_VALIDATION.json',{'result':'FAIL' if errors else 'PASS','codex_result':d['result'],'time':now(),'errors':errors,'exit_sha256':sha(W/'EXIT_COMPARE_006.json'),'session':hdr['session_id'] if hdr else None})
 return d

parser=argparse.ArgumentParser();parser.add_argument('--model',required=True);parser.add_argument('--effort',required=True);parser.add_argument('--tier',required=True);a=parser.parse_args();MODEL,EFFORT,TIER=a.model,a.effort,a.tier
try:
 if (MODEL,EFFORT,TIER)!=('gpt-6.2-astra','ultra','default'):raise RuntimeError('requested_tier_not_authorized')
 if (W/'RUNNING.lock').exists():raise RuntimeError('existing_same_task_lock_do_not_take_over')
 # Global app config is never read for launch, mutated, or inherited.
 check_expected()
 models=json.loads((pathlib.Path.home()/'.codex/models_cache.json').read_text(encoding='utf-8'));models=models.get('models',[]) if isinstance(models,dict) else models
 mm=next(m for m in models if (m.get('slug') or m.get('id'))==MODEL)
 if EFFORT not in [(x.get('effort') if isinstance(x,dict) else x) for x in mm.get('supported_reasoning_levels',[])]:raise RuntimeError('effort_not_available')
 write(W/'MODEL_AVAILABILITY.json',{k:mm.get(k) for k in ['slug','display_name','supported_reasoning_levels','service_tiers']})
 lock();write(W/'STATUS.md',{})
 (W/'STATUS.md').write_text('# 006技能实现对照\n状态：执行中，正在新会话启动核验；并非已完成。\n',encoding='utf-8')
 exe=pathlib.Path('C:/Users/Administrator/AppData/Local/OpenAI/Codex/bin/31fb36cfc4b38f05/codex.exe')
 if not exe.is_file():raise RuntimeError('codex_exact_binary_missing')
 cmd=[str(exe),'exec','--ignore-user-config','--skip-git-repo-check','-s','workspace-write','-m',MODEL,'-c',f'model_reasoning_effort="{EFFORT}"','-c',f'service_tier="{TIER}"','-c','sandbox_workspace_write.network_access=true','-c','project_doc_max_bytes=0','-C',str(W),'--json','--color','never','-o',str(R/'last_message.md'),'-']
 for attempt in range(1,7):
  write(W/'LAUNCH.json',{'command':cmd,'time':now(),'attempt':attempt,'runner_pid':os.getpid(),'prompt_sha256':sha(W/'PROMPT.md'),'brief_sha256':sha(W/'BRIEF_COMPARE_006.md')})
  log('START attempt='+str(attempt))
  with (W/'PROMPT.md').open('rb') as inp,(R/'codex.out.jsonl').open('wb') as out,(R/'codex.err.log').open('wb') as err:
   child=subprocess.Popen(cmd,stdin=inp,stdout=out,stderr=err,cwd=W)
   lock();(R/'codex.pid').write_text(str(child.pid));hstart=time.monotonic();hb=time.monotonic()
   while child.poll() is None:
    if not hdr:
     hdr=extract_header()
     if hdr:
      write(W/'HEADER.json',hdr);lock();log('HEADER_OK '+hdr['header_ok_time']+' '+hdr['session_id'])
     elif time.monotonic()-hstart>180:
      fail_exit('header_timeout_before_implementation');terminate_own();raise RuntimeError('header_timeout')
    if hdr and datetime.datetime.now(TZ)>=datetime.datetime.fromisoformat(hdr['deadline_time']):
     fail_exit('runner_90min_timeout_before_termination');terminate_own();raise RuntimeError('runner_90min_timeout')
    if time.monotonic()-hb>=600:lock();hb=time.monotonic()
    time.sleep(1)
  code=child.returncode
  if not hdr:hdr=extract_header()
  if hdr and not (W/'HEADER.json').exists():write(W/'HEADER.json',hdr)
  text=(R/'codex.err.log').read_text(encoding='utf-8',errors='replace')+(R/'codex.out.jsonl').read_text(encoding='utf-8',errors='replace')
  capacity=code!=0 and bool(re.search(r'capacity|overloaded|429|rate limit|usage limit',text,re.I))
  if capacity and not (W/'SKILL_GATE_OK.flag').exists():
   if attempt==6:raise RuntimeError('capacity_6_attempts_report_parent_switch_same_tier')
   write(W/'CAPACITY_WAIT.json',{'attempt':attempt,'next_retry_seconds':600,'tier':TIER,'model':MODEL,'effort':EFFORT,'time':now()});time.sleep(600);hdr=None;continue
  break
 # Preserve ASK and waiting state; don't count a request for approval as technical PASS.
 last=(R/'last_message.md').read_text(encoding='utf-8',errors='replace') if (R/'last_message.md').exists() else ''
 ask=re.search(r'```ask\s*(.*?)```',last,re.S)
 if ask:
  write(W/'ASK_COMPARE_006.json',json.loads(ask.group(1)));lock('waiting_ask');d=fail_exit('waiting_ask_not_approved')
 else:d=validate_exit(code)
 done=True
except BaseException as e:
 log('ERROR '+repr(e));write(R/'RUNNER_ERROR.json',{'time':now(),'exception':repr(e),'traceback':traceback.format_exc()})
 d=fail_exit(str(e));terminate_own()
finally:
 if not done and 'd' not in globals():d=fail_exit('abnormal_runner_exit')
 result=d.get('result','FAIL');write(R/'EXIT_runner_COMPARE_006.flag',{'result':result,'stage':'COMPARE_006','session':hdr['session_id'] if hdr else None,'time':now(),'exit_path':str(W/'EXIT_COMPARE_006.json'),'exit_sha256':sha(W/'EXIT_COMPARE_006.json') if (W/'EXIT_COMPARE_006.json').exists() else None})
 write(W/'NOTIFICATION_PENDING.json',{'result':result,'time':now(),'exit':str(W/'EXIT_COMPARE_006.json'),'reason':'未验通webhook，待父端唯一截止收口；未发送外部通知'})
 (R/'STATUS_runner_COMPARE_006.md').write_text('# runner收尾\n结果：'+result+'\n会话：'+str(hdr['session_id'] if hdr else None)+'\nEXIT：'+str(W/'EXIT_COMPARE_006.json')+'\n',encoding='utf-8')
 if not (W/'ASK_COMPARE_006.json').exists() and (W/'RUNNING.lock').exists():
  try:
   lk=json.loads((W/'RUNNING.lock').read_text(encoding='utf-8'))
   if lk.get('pid')==os.getpid():(W/'RUNNING.lock').unlink()
  except:pass
 log('EXIT '+result)

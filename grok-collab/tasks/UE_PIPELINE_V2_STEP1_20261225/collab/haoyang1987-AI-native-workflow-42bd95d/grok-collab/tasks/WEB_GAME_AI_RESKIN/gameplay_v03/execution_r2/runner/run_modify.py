import pathlib,sys,os,subprocess,json,hashlib,datetime,time,re,traceback,argparse
W=pathlib.Path(__file__).resolve().parent.parent
R=W/'runner'; E=W/'evidence'; E.mkdir(exist_ok=True)
TZ=datetime.timezone(datetime.timedelta(hours=8)); start=time.time(); hdr=None; child=None; done=False
MODEL=EFFORT=TIER=None
MID='d812de87-cbd5-4df2-999c-d02ba6616ca1'
OFFICIAL=r'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.5083.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
SANDBOX_SERVICE='codex-windows-sandbox-service.exe'
def now():return datetime.datetime.now(TZ).isoformat(timespec='seconds')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):
 p=pathlib.Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix(p.suffix+'.tmp');q.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(q,p)
def log(t):
 with (R/'runner.log').open('a',encoding='utf-8') as f:f.write(now()+' '+t+'\n')
def lock(state='running'):
 write(W/'RUNNING.lock',{'state':state,'pid':os.getpid(),'codex_pid':child.pid if child else None,'session':hdr['session_id'] if hdr else None,'started':start,'heartbeat':now(),'hop':1,'stage':'MODIFY','retry':'r2','machineId':MID,'workdir':str(W)})
def terminate_own():
 if child and child.poll() is None:
  subprocess.run(['taskkill','/PID',str(child.pid),'/T','/F'],capture_output=True)
def fail_exit(reason):
 if (W/'EXIT_MODIFY.json').exists():
  (W/'EXIT_MODIFY.codex_before_runner_fail.json').write_bytes((W/'EXIT_MODIFY.json').read_bytes())
 d={'result':'FAIL','stage':'MODIFY','session':hdr['session_id'] if hdr else None,'reason':reason,'evidence':[]}
 write(W/'EXIT_MODIFY.json',d)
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

def workspace_has_write(profile, workdir):
 if not isinstance(profile,dict):return False
 fs=profile.get('file_system') or {}
 entries=fs.get('entries') or []
 work=str(workdir).replace('/','\\').lower()
 for ent in entries:
  if ent.get('access')!='write':continue
  path=ent.get('path') or {}
  if path.get('type')=='path':
   p=str(path.get('path') or '').replace('/','\\').lower()
   if p==work or work.startswith(p.rstrip('\\')+'\\') or p==work.rstrip('\\'):
    return True
 return False

def header_block_reason(h):
 sb=h.get('sandbox') or {}
 st=sb.get('type') if isinstance(sb,dict) else sb
 perm=h.get('permission_profile') or {}
 if st=='read-only':
  return 'HEADER_SANDBOX_STILL_READ_ONLY'
 if st not in ('workspace-write','danger-full-access'):
  return 'HEADER_SANDBOX_UNEXPECTED:'+str(st)
 if st=='danger-full-access':
  return 'HEADER_SANDBOX_DANGER_FULL_ACCESS_FORBIDDEN'
 if perm.get('type')=='managed' and not workspace_has_write(perm, W):
  return 'HEADER_MANAGED_PROFILE_NO_WORKSPACE_WRITE'
 return None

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
  if not folder.is_dir():continue
  for rp in folder.glob('*'+sid+'*.jsonl'):
   meta=tc=ts=None
   for ln in rp.read_text(encoding='utf-8',errors='replace').splitlines():
    try:d=json.loads(ln)
    except:continue
    if d.get('type')=='session_meta' and not meta:meta=d
    if d.get('type')=='turn_context' and not tc:tc=d
    pl=d.get('payload') if isinstance(d.get('payload'),dict) else {}
    if d.get('type')=='event_msg' and pl.get('type')=='thread_settings_applied' and not ts:ts=d
   if not tc:continue
   payload=tc['payload']; settings=((ts or {}).get('payload') or {}).get('thread_settings') or {}
   m=payload.get('model');e=payload.get('effort') or payload.get('collaboration_mode',{}).get('settings',{}).get('reasoning_effort')
   if m!=MODEL or e!=EFFORT:raise RuntimeError('HEADER_MODEL_EFFORT_MISMATCH:'+str((m,e)))
   actual_tier=settings.get('service_tier') or payload.get('service_tier')
   if not actual_tier:raise RuntimeError('HEADER_TIER_MISSING')
   if actual_tier!=TIER:raise RuntimeError('HEADER_TIER_MISMATCH:'+actual_tier)
   t=datetime.datetime.now(TZ);deadline=t+datetime.timedelta(minutes=90)
   source_ts=(meta or tc).get('timestamp')
   source_sh=datetime.datetime.fromisoformat(source_ts.replace('Z','+00:00')).astimezone(TZ).isoformat() if source_ts else None
   h={'stage':'MODIFY','retry':'r2','header_ok_time':t.isoformat(timespec='seconds'),'deadline_time':deadline.isoformat(timespec='seconds'),'timezone':'Asia/Shanghai','model':m,'reasoning_effort':e,'service_tier':TIER,'service_tier_rollout':actual_tier,'service_tier_evidence':'explicit CLI override service_tier=default; --ignore-user-config plus -c windows.sandbox="elevated"; rollout thread_settings_applied.service_tier verified','session_id':sid,'runner_pid':os.getpid(),'codex_pid':child.pid,'workdir':str(W),'machineId':MID,'sandbox':payload.get('sandbox_policy'),'permission_profile':payload.get('permission_profile') or settings.get('permission_profile'),'approval_policy':payload.get('approval_policy') or settings.get('approval_policy'),'cli_version':((meta or {}).get('payload') or {}).get('cli_version'),'codex_exe':str(exe),'rollout_path':str(rp),'session_started_at_shanghai':source_sh,'new_session_not_resume':True}
   write(E/'HEADER_ROLLOUT_SOURCE.json',{'session_meta':meta,'turn_context':tc,'thread_settings_applied':ts});return h
 return None

def validate_exit(code):
 errors=[];d=None
 if code!=0:errors.append('codex_exit_code='+str(code))
 if not hdr:errors.append('HEADER_missing')
 try:check_expected()
 except Exception as e:errors.append(str(e))
 if hdr:
  sk=subprocess.run([sys.executable,str(R/'verify_skill_gate.py')],capture_output=True,text=True,encoding='utf-8',errors='replace')
  (R/'skill_gate_result.txt').write_text(sk.stdout+'\n'+sk.stderr,encoding='utf-8')
  if sk.returncode:errors.append('skill_discovery_or_actual_read_failed')
 try:d=json.loads((W/'EXIT_MODIFY.json').read_text(encoding='utf-8'))
 except:errors.append('missing_invalid_EXIT')
 if d:
  if d.get('stage')!='MODIFY':errors.append('wrong_stage')
  if hdr and d.get('session')!=hdr['session_id']:errors.append('wrong_session')
  if d.get('result') not in ['PASS','FAIL']:errors.append('wrong_result')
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
   required=['STATUS.md','CONFIG_FINAL.json','evidence/LOGIC_PHYSICS.json','evidence/IMPLEMENTATION_DIFF.md','evidence/SKILL_LOAD.json']
   evpaths={str(x.get('path','')).replace('\\','/') for x in ev}
   for req in required:
    if not (W/req).is_file():errors.append('missing_required:'+req)
    if req not in evpaths:errors.append('required_not_in_exit_evidence:'+req)
   if not (W/'app').is_dir() or not any((W/'app').rglob('*.js')):errors.append('missing_actual_app_source')
   if list(W.glob('ASK_*.json')):errors.append('unresolved_ASK')
 if not d:d=fail_exit(';'.join(errors))
 if errors:
  d['original_result']=d.get('result');d['result']='FAIL';d['runner_validation_errors']=errors
 d.setdefault('evidence',[])
 for rel in ['HEADER.json','LOAD_EVIDENCE.json']:
  if (W/rel).is_file() and not any(x.get('path')==rel for x in d['evidence']):d['evidence'].append({'check':rel,'path':rel,'sha256':sha(W/rel)})
 write(W/'EXIT_MODIFY.json',d)
 write(R/'RUNNER_VALIDATION.json',{'result':'FAIL' if errors else 'PASS','codex_result':d['result'],'time':now(),'errors':errors,'exit_sha256':sha(W/'EXIT_MODIFY.json'),'session':hdr['session_id'] if hdr else None})
 return d

def err_has_policy_block():
 p=R/'codex.err.log'
 if not p.exists():return None
 text=p.read_text(encoding='utf-8',errors='replace')
 if 'blocked by policy' in text or 'rejected: blocked by policy' in text:
  return text
 return None

parser=argparse.ArgumentParser();parser.add_argument('--model',required=True);parser.add_argument('--effort',required=True);parser.add_argument('--tier',required=True);parser.add_argument('--codex-exe',required=True);a=parser.parse_args();MODEL,EFFORT,TIER=a.model,a.effort,a.tier
try:
 if (MODEL,EFFORT,TIER)!=('gpt-6.2-astra','ultra','default'):raise RuntimeError('requested_tier_not_authorized')
 if (W/'RUNNING.lock').exists():raise RuntimeError('existing_same_task_lock_do_not_take_over')
 exe=pathlib.Path(a.codex_exe)
 if exe.resolve()!=pathlib.Path(OFFICIAL).resolve():raise RuntimeError('codex_exe_not_official_windowsapps_package:'+str(exe))
 if not exe.is_file():raise RuntimeError('codex_exact_binary_missing')
 if not (exe.parent/SANDBOX_SERVICE).is_file():raise RuntimeError('official_package_missing_sandbox_service')
 check_expected()
 models=json.loads((pathlib.Path.home()/'.codex/models_cache.json').read_text(encoding='utf-8'));models=models.get('models',[]) if isinstance(models,dict) else models
 mm=next(m for m in models if (m.get('slug') or m.get('id'))==MODEL)
 if EFFORT not in [(x.get('effort') if isinstance(x,dict) else x) for x in mm.get('supported_reasoning_levels',[])]:raise RuntimeError('effort_not_available')
 write(W/'MODEL_AVAILABILITY.json',{k:mm.get(k) for k in ['slug','display_name','supported_reasoning_levels','service_tiers']})

 for name,want in json.loads((W/'START_SHA.json').read_text(encoding='utf-8')).items():
  if sha(W/name)!=want:raise RuntimeError('start_document_sha_mismatch:'+name)
 lock();(W/'STATUS.md').write_text('# T-3 006 v0.3 MODIFY r2\n状态：执行中，正在新会话启动核验；并非已完成。\n独立目录：'+str(W)+'\n',encoding='utf-8')
 cmd=[str(exe),'exec','--ignore-user-config','--skip-git-repo-check','-s','workspace-write','-m',MODEL,'-c',f'model_reasoning_effort="{EFFORT}"','-c',f'service_tier="{TIER}"','-c','windows.sandbox="elevated"','-c','project_doc_max_bytes=0','-C',str(W),'--json','--color','never','-o',str(R/'last_message.md'),'-']
 for attempt in range(1,7):
  write(W/'LAUNCH.json',{'command':cmd,'time':now(),'attempt':attempt,'runner_pid':os.getpid(),'codex_exe':str(exe),'official_windowsapps':True,'ignore_user_config':True,'windows_sandbox_override':'elevated','sandbox_cli':'workspace-write','prompt_sha256':sha(W/'PROMPT.md'),'brief_sha256':sha(W/'BRIEF.md')})
  log('START attempt='+str(attempt))
  with (W/'PROMPT.md').open('rb') as inp,(R/'codex.out.jsonl').open('wb') as out,(R/'codex.err.log').open('wb') as err:
   child=subprocess.Popen(cmd,stdin=inp,stdout=out,stderr=err,cwd=str(W))
   lock();(R/'codex.pid').write_text(str(child.pid));hstart=time.monotonic();hb=time.monotonic()
   while child.poll() is None:
    if not hdr:
     hdr=extract_header()
     if hdr:
      write(W/'HEADER.json',hdr);lock();log('HEADER_OK '+hdr['header_ok_time']+' '+hdr['session_id'])
      blocked=header_block_reason(hdr)
      if blocked:
       write(W/'HEADER_BLOCK.json',{'reason':blocked,'header':hdr,'time':now()})
       fail_exit(blocked);terminate_own();raise RuntimeError(blocked)
      (W/'BRIEF.md').open('a',encoding='utf-8').write('\n运行截止：'+hdr['deadline_time']+'（北京时间，HEADER_OK+90分钟）。\n')
     elif time.monotonic()-hstart>180:
      fail_exit('header_timeout_before_implementation');terminate_own();raise RuntimeError('header_timeout')
    else:
     pol=err_has_policy_block()
     if pol:
      snippet=pol
      (W/'POLICY_BLOCK_RAW.txt').write_text(snippet,encoding='utf-8')
      fail_exit('EXEC_BLOCKED_BY_POLICY');terminate_own();raise RuntimeError('EXEC_BLOCKED_BY_POLICY')
     if datetime.datetime.now(TZ)>=datetime.datetime.fromisoformat(hdr['deadline_time']):
      fail_exit('runner_90min_timeout_before_termination');terminate_own();raise RuntimeError('runner_90min_timeout')
    if time.monotonic()-hb>=600:lock();hb=time.monotonic()
    time.sleep(1)
  code=child.returncode
  if not hdr:hdr=extract_header()
  if hdr and not (W/'HEADER.json').exists():write(W/'HEADER.json',hdr)
  if hdr:
   blocked=header_block_reason(hdr)
   if blocked:
    write(W/'HEADER_BLOCK.json',{'reason':blocked,'header':hdr,'time':now()})
    d=fail_exit(blocked);break
  text=(R/'codex.err.log').read_text(encoding='utf-8',errors='replace')+(R/'codex.out.jsonl').read_text(encoding='utf-8',errors='replace')
  if 'blocked by policy' in text:
   (W/'POLICY_BLOCK_RAW.txt').write_text((R/'codex.err.log').read_text(encoding='utf-8',errors='replace'),encoding='utf-8')
   d=fail_exit('EXEC_BLOCKED_BY_POLICY');break
  capacity=code!=0 and bool(re.search(r'capacity|overloaded|429|rate limit|usage limit',text,re.I))
  if capacity and not (W/'SKILL_GATE_OK.flag').exists():
   if attempt==6:raise RuntimeError('capacity_6_attempts_report_parent_switch_same_tier')
   write(W/'CAPACITY_WAIT.json',{'attempt':attempt,'next_retry_seconds':600,'tier':TIER,'model':MODEL,'effort':EFFORT,'time':now()});time.sleep(600);hdr=None;continue
  break
 else:
  d=fail_exit('no_attempt_completed')
 last=(R/'last_message.md').read_text(encoding='utf-8',errors='replace') if (R/'last_message.md').exists() else ''
 ask=re.search(r'```ask\s*(.*?)```',last,re.S)
 if 'd' not in locals() or d is None:
  if ask:
   write(W/'ASK_MODIFY.json',json.loads(ask.group(1)));lock('waiting_ask');d=fail_exit('waiting_ask_not_approved')
  else:d=validate_exit(code)
 done=True
except BaseException as e:
 log('ERROR '+repr(e));write(R/'RUNNER_ERROR.json',{'time':now(),'exception':repr(e),'traceback':traceback.format_exc()})
 d=fail_exit(str(e));terminate_own()
finally:
 if not done and 'd' not in locals():d=fail_exit('abnormal_runner_exit')
 result=d.get('result','FAIL');write(R/'EXIT_runner_MODIFY.flag',{'result':result,'stage':'MODIFY','retry':'r2','session':hdr['session_id'] if hdr else None,'time':now(),'exit_path':str(W/'EXIT_MODIFY.json'),'exit_sha256':sha(W/'EXIT_MODIFY.json') if (W/'EXIT_MODIFY.json').exists() else None})
 write(W/'NOTIFICATION_PENDING.json',{'result':result,'time':now(),'exit':str(W/'EXIT_MODIFY.json'),'reason':'未验通webhook，待父端唯一截止收口；未发送外部通知'})
 (R/'STATUS_runner_MODIFY.md').write_text('# runner收尾\n结果：'+result+'\n会话：'+str(hdr['session_id'] if hdr else None)+'\nEXIT：'+str(W/'EXIT_MODIFY.json')+'\n',encoding='utf-8')
 if not (W/'ASK_MODIFY.json').exists() and (W/'RUNNING.lock').exists():
  try:
   lk=json.loads((W/'RUNNING.lock').read_text(encoding='utf-8'))
   if lk.get('pid')==os.getpid():(W/'RUNNING.lock').unlink()
  except:pass
 log('EXIT '+result)

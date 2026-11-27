import json, pathlib, hashlib, re, sys, datetime
W=pathlib.Path(__file__).resolve().parent.parent
S=pathlib.Path.home()/'.codex/skills/gameplay-prototype-workflow'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,d): (W/n).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
errors=[]
hpath=W/'HEADER.json'
if not hpath.exists():
 save('LOAD_GATE_FAIL.json',{'result':'FAIL','error':'HEADER尚未实核，禁止开始实现'});sys.exit(2)
h=json.loads(hpath.read_text(encoding='utf-8')); sid=h['session_id']; rp=pathlib.Path(h['rollout_path'])
records=[]; found=[]; skillmsg=[]
for line in rp.read_text(encoding='utf-8',errors='replace').splitlines():
 try:d=json.loads(line)
 except:continue
 pl=d.get('payload') or {}
 if d.get('type')=='response_item' and pl.get('type')=='message' and pl.get('role')=='developer':
  text=''.join(c.get('text','') for c in pl.get('content',[]) if isinstance(c,dict))
  if '<skills_instructions>' in text:
   for ln in text.splitlines():
    if ln.strip().startswith('- gameplay-prototype-workflow:'):found.append(ln);skillmsg.append(d)
reads=[]
for line in (W/'runner/codex.out.jsonl').read_text(encoding='utf-8',errors='replace').splitlines():
 try:d=json.loads(line)
 except:continue
 it=d.get('item') or {}
 if d.get('type')=='item.completed' and it.get('type')=='command_execution' and it.get('exit_code')==0:
  cmd=it.get('command',''); out=it.get('aggregated_output','')
  if 'gameplay-prototype-workflow' in cmd and (('SKILL.md' in cmd and '玩法原型与关卡编辑器工作流' in out) or ('workflow-sop.md' in cmd and '从设计到关卡原型的 SOP' in out)):
   reads.append({'event':d,'command':cmd,'skill_read':'SKILL.md' in cmd and '玩法原型与关卡编辑器工作流' in out,'sop_read':'workflow-sop.md' in cmd and '从设计到关卡原型的 SOP' in out})
if not found:errors.append('启动developer技能列表没有真实条目')
if not any(x['skill_read'] for x in reads):errors.append('无SKILL.md成功工具读取原文输出')
if not any(x['sop_read'] for x in reads):errors.append('无SOP成功工具读取原文输出')
checks=[]
for name,want in json.loads((W/'EXPECTED_SKILL.json').read_text()).items():
 fp=S/name; got=sha(fp) if fp.exists() else None; checks.append({'path':str(fp),'sha256':got,'expected':want,'match':got==want})
if not all(x['match'] for x in checks): errors.append('技能原版SHA不一致')
if h['model']!='gpt-6.2-astra' or h['reasoning_effort']!='ultra' or h['service_tier']!='default':errors.append('实档不符')
save('evidence/STARTUP_SKILL_CONTEXT.json',{'session':sid,'matched_entries':found,'source_records':skillmsg})
save('evidence/SKILL_READ_TOOL_RECORDS.json',{'session':sid,'completed_command_records':reads})
save('LOAD_EVIDENCE.json',{'result':'FAIL' if errors else 'PASS','session':sid,'header':h,'auto_discovered':bool(found),'explicit_skill_read':any(x['skill_read'] for x in reads),'explicit_sop_read':any(x['sop_read'] for x in reads),'original_8_files':checks,'errors':errors,'scope':'启动门验证；尚不表示游戏制作或实玩完成'})
if errors: print(json.dumps({'result':'FAIL','errors':errors},ensure_ascii=False)); sys.exit(2)
(W/'SKILL_GATE_OK.flag').write_text('PASS '+sid,encoding='utf-8');print('PASS: 已核真实启动发现、工具读取、原版8文件SHA与astra/ultra/default，可以在本授权范围实现。')

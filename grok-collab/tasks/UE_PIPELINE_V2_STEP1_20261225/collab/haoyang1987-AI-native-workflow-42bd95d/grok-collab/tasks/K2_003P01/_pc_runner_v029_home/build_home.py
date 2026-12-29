import os, shutil, hashlib, re, pathlib
H=pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v029_home')
SRC=H/'proj/k2b_v0_2_7'; OUT=H/'home_stage'; CD=OUT/'playable_k2/k2b_v0_2_9'; RD=OUT/'k2b_v0_2_9'
C=H/'company/k2b_v0_2_9'
sha=lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest().upper()
def sub(t):
  for a,b in [('tools_k2b_v027','tools_k2b_v029'),('shots_v0_2_7','shots_v0_2_9'),('v0.2.7','v0.2.9'),('K2B027','K2B029'),('k2b027','k2b029'),('v027','v029'),('k2b_v0_2_7','k2b_v0_2_9'),('gpt-6-astra','gpt-6.1-sol'),('refs_v0_2_9','refs_v0_2_5')]: t=t.replace(a,b)
  return t
if OUT.exists(): shutil.rmtree(OUT)
def ign(d,names):
  x=set()
  if pathlib.Path(d)==SRC: x|={'dist','shots_v0_2_7','PROGRESS_v027.md','STATUS_K2_003P01_K2B_v0.2.7.md','RUNNING.lock','node_modules'}
  return x
shutil.copytree(SRC,CD,ignore=ign)
T5=CD/'tools_k2b_v027'; T6=CD/'tools_k2b_v029'; T6.mkdir()
for a,b in [('acc_v027.mjs','acc_v029.mjs'),('acc_v027_base.mjs','acc_v029_base.mjs'),('shots_v027.mjs','shots_v029.mjs')]:
  (T6/b).write_bytes(sub((T5/a).read_bytes().decode('utf8')).encode('utf8'))
for f in T5.glob('cfg_*'): shutil.copy2(f,T6/f.name)
bp=CD/'tools/build_v12.mjs'; bp.write_bytes(bp.read_bytes().decode('utf8').replace('v0.2.7','v0.2.9').encode('utf8'))
RD.mkdir(parents=True)
for f in ['bot_box1x_v029.mjs','gate_json_k2b029.cjs','cta_attrib_k2b029.cjs','RULES_AGENTS_s6.md','RULES_K2.md','TASK_CODEX_v0_2_9.md','BRIEF_v029.md','prompt_k2b029.txt','run_k2b_v0_2_9.ps1','tools_snapshot_k2b029.txt']: shutil.copy2(C/f,RD/f)
# verify reproduces company locked hashes BEFORE path rewrite
run=(RD/'run_k2b_v0_2_9.ps1').read_text()
chk={'build':(bp,'DD35CB68'),'acc_base':(T6/'acc_v029_base.mjs','C12A67BC'),'acc_new':(T6/'acc_v029.mjs','7A47ECBD'),'runtime':(CD/'tools/runtime_v12.mjs','39BFB386'),'test':(CD/'tools/test_v12.mjs','837C60FB'),'cfg':(CD/'src/config.ts','1C83BC65')}
for k,(p,pre) in chk.items(): print('REPRO',k,sha(p)[:16],'OK' if sha(p).startswith(pre) else 'MISMATCH')
for m in re.finditer(r'@\("\$cd\\(src\\[^"]+)", \'([0-9A-F]{64})\'',run):
  p=CD/m.group(1).replace('\\','/'); 
  if sha(p)!=m.group(2): print('SRC MISMATCH',m.group(1))
print('src locks checked')
# path rewrite Administrator->Admin in runtime/acc/shots/bot
old={}
for p in [CD/'tools/runtime_v12.mjs',T6/'acc_v029_base.mjs',T6/'acc_v029.mjs',T6/'shots_v029.mjs',RD/'bot_box1x_v029.mjs']:
  old[p.name]=sha(p); t=p.read_bytes(); n=t.replace(b'C:/Users/Administrator/',b'C:/Users/Admin/').replace(b'C:\\\\Users\\\\Administrator\\\\',b'C:\\\\Users\\\\Admin\\\\')
  p.write_bytes(n); print('REWRITE',p.name,old[p.name][:8],'->',sha(p)[:8], b'Administrator' in n)

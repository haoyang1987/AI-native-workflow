"""记录当时 CLI 版本及本轮 runner HEADER，避免保存无关进程参数。"""
from pathlib import Path
import datetime,hashlib,json,os,re,subprocess
base=Path(__file__).resolve().parent
root=base.parents[1]
header=json.loads((root/'HEADER.json').read_text())
session=os.environ['CODEX_THREAD_ID']
assert header['session_id']==session and header['model']=='gpt-6.2-astra' and header['reasoning_effort']=='ultra' and header['service_tier']=='default'
process=subprocess.check_output(['ps','-p',str(header['codex_pid']),'-o','args='],text=True).split('# Codex Prompt')[0]
for term in ('gpt-6.2-astra','model_reasoning_effort="ultra"','service_tier="default"'):
    assert term in process,term
assert not re.search(r'\bexec\s+resume\b',process)
bins='/Users/zhaohaoyang/.local/bin/'
cmds=[[bins+'adclaw-cli','--version'],[bins+'datalens','--help'],['hostname']]
info=[subprocess.check_output(cmd,text=True).splitlines()[0] for cmd in cmds]
info=[re.sub(r'\x1b\[[0-9;]*m','',x) for x in info]
assert info[0]=='0.3.17' and 'v1.0.10' in info[1]
record=dict(checked=datetime.datetime.now().astimezone().isoformat(timespec='seconds'),header=header,
            current_thread_matches_header=True,live_launch_parameters_verified=True,commands=cmds,values=info)
(base/'environment.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')

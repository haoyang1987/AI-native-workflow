"""At most four 4-second draft requests per authorized batch, with durable receipts.

The upgrade contract is read-only. Unknown submission outcomes never cause
a second submission. Reconnecting only observes the saved provider task.
"""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
from control import lock_file
import re
import subprocess
import tempfile
import time

IGNIS=Path.home()/'.local/bin/ignis'
MODEL='seedance-2-5-draft'
PROMPTS=[
    'A cobalt chibi scout dashes between a ruby energy arch and an icy blue arch. Fast low push-in, then pivot up into the isometric lane.',
    'Huge ivory chibi skeleton hand slams down. The bright blue toy squad slides out from under the palm; match cut to a straight overhead road.',
    'Single brass power capsule flips through a cyan arch and splits into toy recruits. Track the spinning capsule and settle behind the squad.',
    'A brass halo lights up above the last little captain. Teammates burst in around him in a fan of confetti. Pull back to a clear isometric road.'
]


def store(path,value):
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,delete=False) as f:
        json.dump(value,f,ensure_ascii=False,indent=2)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,path)


def command(*args,timeout):
    p=subprocess.run([str(IGNIS),*map(str,args)],capture_output=True,text=True,timeout=timeout)
    try:
        body=json.loads(p.stdout)
    except ValueError:
        body={}
    # Never record arbitrary CLI output, temporary URLs or tokens.
    reason='provider failed' if p.returncode or body.get('error') else ''
    return p.returncode,body,reason


def probe(directory):
    directory.mkdir(parents=True,exist_ok=True)
    try:
        rc,body,reason=command('models','show',MODEL,'--json',timeout=25)
        available={MODEL:{'exit':rc,'contract':body.get('model') if rc==0 else None,'error':reason}}
    except (OSError,subprocess.TimeoutExpired) as exc:
        available={MODEL:{'exit':None,'contract':None,'error':type(exc).__name__}}
    store(directory/'contracts.json',available)
    return available


def authorize(count):
    from identity import charge
    charge("ignis", MODEL, count)


def unresolved(directory):
    return any(json.loads(p.read_bytes())["status"] not in ("completed", "failed")
               for p in directory.glob("H[1-4]/receipt.json"))


def generate(directory, creative, authorization):
    if authorization!='4x4s-draft-once':
        raise ValueError('Explicit four-draft input contract required')
    authorize(0)  # read-only contract probe or observation of a saved task ID
    directory.mkdir(parents=True,exist_ok=True)
    models=probe(directory)
    spec=models[MODEL]['contract'] or {}
    durations=spec.get('duration',{})
    can_submit=(durations.get('min',999)<=4<=durations.get('max',0) and '9:16' in spec.get('aspect_ratios',[]))
    if not can_submit:
        store(directory/'fallback.json',{'new_submissions_allowed':False,'reason':'live draft contract unavailable or inconsistent'})
    prompts=PROMPTS
    if creative:
        prompts=[h['ignis_prompt'] for h in sorted(creative['hooks'],key=lambda h:h['id'])]
    if len(prompts)!=4:
        raise ValueError('Exactly four independent hooks required')
    def lane(i):
        h=f'H{i+1}'
        work=directory/h
        work.mkdir(exist_ok=True)
        ledger=work/'receipt.json'
        with (work/'lock').open('a') as guard:
            lock_file(guard)
            if ledger.exists():
                row=json.loads(ledger.read_bytes())
            elif not can_submit:
                return None
            else:
                row=dict(hook=h,authorization=authorization,model=MODEL,prompt=prompts[i]+
                    ' Single continuous four-second stylized mobile-game shot, no text or interface.',
                    seconds_requested=4,aspect='9:16',started=time.time(),status='submission_in_progress',
                    session='N/A',turn='N/A',canvas='N/A',qc='pending human review',task_id=None,
                    billed_amount=None,billing_unit=None,file_id=None,draft_task_id=None)
                authorize(1)
                store(ledger,row)
                try:
                    rc,body,error=command('imagine',row['prompt'],'--model',MODEL,'--ar','9:16',
                                          '--duration','4','--no-wait','--json',timeout=45)
                    task=body.get('task_id')
                    if task and not re.fullmatch(r'[A-Za-z0-9_-]{1,150}',task):
                        raise ValueError('Invalid task identifier')
                    row.update(submit_exit=rc,task_id=task,status='accepted' if task else 'submission_unconfirmed',error=error)
                except (OSError,ValueError,subprocess.TimeoutExpired) as exc:
                    row.update(status='submission_unconfirmed',error=type(exc).__name__)
                store(ledger,row)
            if row['status'] in ('accepted','observation_interrupted'):
                try:
                    rc,body,error=command('imagine','--wait',row['task_id'],'--out',work,'--json',timeout=1200)
                    results=body.get('result') or {}
                    successes=results.get('successful',[])
                    files=sorted(work.glob('*.mp4'))
                    row.update(wait_exit=rc,error=error,status='failed' if body.get('status')=='failed' else 'observation_interrupted')
                    if rc==0 and body.get('status')=='completed' and len(successes)==1 and len(files)==1:
                        item=successes[0]
                        row.update(status='completed',file_id=item.get('file_id'),draft_task_id=item.get('draft_task_id'),
                                   path=str(files[0].resolve()))
                        # The service may omit the invoice. Never infer monetary cost from runtime.
                        billing=item.get('billing') or {}
                        if isinstance(billing,dict):
                            row.update(billed_amount=billing.get('amount'),billing_unit=billing.get('currency') or billing.get('unit'))
                        row['error']=None
                except (OSError,ValueError,subprocess.TimeoutExpired) as exc:
                    row.update(status='observation_interrupted',error=type(exc).__name__)
                row.update(observed=time.time())
                row['wall_s']=round(row['observed']-row['started'],3)
                store(ledger,row)
            return {'id':h,'source':MODEL,'path':row['path'],'task_id':row['task_id']} if row['status']=='completed' else None
    with ThreadPoolExecutor(max_workers=4) as pool:
        hooks=list(pool.map(lane,range(4)))
    store(directory/'hooks.json',hooks)
    return directory/'hooks.json' if any(hooks) else None

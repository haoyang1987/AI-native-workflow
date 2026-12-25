#!/usr/bin/env python3
"""Local staging pipelines. Only explicitly authorized nodes can call a provider."""
import argparse
import hashlib
import html
import json
import subprocess
import sys
import time
from pathlib import Path

CTL = Path(__file__).resolve().parents[1]
TOOLS = CTL.parent / 'workflow-tools'
MEDIA = TOOLS / 'media'
sys.path.insert(0,str(CTL))
from control import stage
from validation import validate, validate_schema


def read(path):
    return json.loads(Path(path).read_bytes())


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)+'\n')


def run(args, *, receipt=None, allowed=(0,)):
    # The worker owns stdout/stderr and stores verbose subprocess logs on disk.
    if receipt is None:
        code=subprocess.run([str(a) for a in args]).returncode
    else:
        with receipt.open('w') as output:
            code=subprocess.run([str(a) for a in args],stdout=output).returncode
    if code not in allowed:
        raise RuntimeError(f'{Path(str(args[0])).name} returned {code}')


def gallery(out, title, description, links):
    e=html.escape
    entries=''.join(f'<li><a href="{e(path,quote=True)}">{e(label)}</a></li>' for path,label in links)
    (out/'staging_contact_sheet.html').write_text(
        '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<style>body{max-width:54rem;margin:4rem auto;padding:0 2rem;font:18px/1.6 system-ui;color:#182a37}'
        'a{color:#1a6382}img{width:15rem}</style><title>'+e(title)+'</title><h1>'+e(title)+'</h1><p>'+
        e(description)+'</p>'+('<img src="preview.png" alt="试玩实机画面">' if (out/'preview.png').is_file() else '')+
        '<ul>'+entries+'</ul></html>')


def playable(contract, job, out):
    variant=contract['inputs']['variant']
    stage('verifying','compile and replay')
    run([TOOLS/'workflow','variant',variant,out])
    run(['node',TOOLS/'browser-shadow.mjs',out],receipt=out/'browser.json')
    report=read(out/'verify.json')
    shadow=read(out/'browser.json')
    if not report['ok'] or not shadow['ok']:
        raise ValueError('browser replay verification failed')
    save(out/'result.json',dict(variant=variant,bytes=report['bundle']['bytes'],
        html_sha256=hashlib.sha256((out/'index.html').read_bytes()).hexdigest(),
        stateSha=shadow['stateSha'], verifier='verify.json', browser='browser.json'))
    gallery(out,'试玩变体 · '+variant,'独立浏览器已重放至结算。',[
        ('index.html','打开试玩'),('result.json','构建与重放结果'),('verify.json','逐项验证')])
    return 'result.json','awaiting_human'


def aggregate(contract, job, out):
    files=contract['inputs']['files']
    run([TOOLS/'workflow','aggregate','--out',out/'aggregate.json',*files])
    stage('verifying','compare independent aggregates')
    run([sys.executable,TOOLS/'verify-batch.py',out/'aggregate.json',*files],receipt=out/'shadow.json')
    verdict=read(out/'shadow.json')
    if not verdict['ok']:
        raise ValueError('aggregate shadow mismatch')
    gallery(out,'本地批处理核对',f"{verdict['files']} 份输入，{verdict['numeric_fields']} 个数值字段，{verdict['video_frames']} 帧。",
            [('aggregate.json','文件与指标汇总'),('shadow.json','独立核对结果')])
    return 'aggregate.json','awaiting_human'


def creative(contract, job):
    source=contract['inputs'].get('creative')
    dest=job/'creative.json'
    if source:
        receipt=read(source)
        if receipt.get('schema')!='creative_spec.schema.json' or receipt.get('model')!='gemini-4-neon-xhigh':
            raise ValueError('unexpected creative receipt')
        save(dest,receipt)
    elif 'creative' in contract.get('actions', []):
        run([sys.executable,CTL/'nodes/creative_architect.py','--goal',contract['goal'],
             '--out',dest],allowed=(0,1))
    else:
        return None
    receipt=read(dest)
    if receipt['status']=='PASS':
        validate_schema(read(CTL/'nodes/creative_spec.schema.json'),receipt['result'])
        return dest
    if receipt['status']!='CREATIVE_ARCHITECT_UNAVAILABLE':
        raise ValueError('invalid creative status')
    return None


def matrix(contract, job, out):
    direction=creative(contract,job)
    args=[sys.executable,MEDIA/'matrix.py','--out',out]
    hooks=contract['inputs'].get('hooks')
    if contract['inputs'].get('ignis'):
        from ignis_hooks import generate, unresolved
        hooks=generate(job/'ignis',read(direction)['result'] if direction else None,contract['inputs']['ignis'])
        if unresolved(job/'ignis'):
            raise ValueError('Ignis submission unresolved; reconcile receipts before continuing')
    if hooks:
        args+=['--hooks',hooks]
    if direction:
        args+=['--creative',direction]
    stage('verifying','render matrix and six AV checks')
    run(args,allowed=(0,1))
    matrix=read(out/'matrix.json')
    if not matrix['ok']:
        run([sys.executable,MEDIA/'matrix.py','--out',out,'--repair-failed'])
        matrix=read(out/'matrix.json')
    items=matrix['items']
    masters={i['master'] for i in items}
    if len(items)!=48 or len(masters)!=12 or len({(i['master'],i['rig'],i['lang']) for i in items})!=48:
        raise ValueError('matrix cardinality mismatch')
    if any(not read(i['qa'])['ok'] for i in items):
        raise ValueError('six hard QA checks required on every distribution')
    if 'aesthetic' in contract.get('actions', []):
        stage('aesthetic_review','Gemini contact sheets')
        reviews=review_matrix(job,items,0)
    else:
        reviews={Path(item['path']).stem: {'status':'AESTHETIC_GATE_SKIPPED',
                 'reason':'local_only','needs_human_review':True} for item in items}
    for attempt in (1,2):
        low=[r for r in reviews.values() if r['status']=='REVISE']
        if not low:
            break
        edits=job/f'remediation-{attempt}.json'
        save(edits,{'status':'REVISE','result':{'reviews':low}})
        before={i['id']:i['sha256'] for i in items}
        run([sys.executable,MEDIA/'matrix.py','--out',out,'--grade-edits',edits],allowed=(0,1))
        latest=read(out/'matrix.json')
        if not latest['ok']:
            raise ValueError('remediation failed hard QA')
        items=latest['items']
        changed={(i['story'],i['rig']) for i in items if before[i['id']]!=i['sha256']}
        if not changed:
            break
        reviews.update(review_matrix(job,[i for i in items if (i['story'],i['rig']) in changed],attempt))
    save(out/'reviews.json',{'items':reviews})
    run([sys.executable,MEDIA/'gallery.py','--out',out,'--reviews',out/'reviews.json'])
    manual=any(r['status']!='PASS' for r in reviews.values()) or direction is None
    return 'matrix.json',('human_required' if manual else 'awaiting_human')


def review_matrix(job,items,attempt):
    reviews={}
    # All deliverables were screened locally. Each Gemini request contains only
    # the sheets of one story, with the matching independent playable verifier.
    groups={}
    for item in items:
        groups.setdefault((item['story'],item['rig']),[]).append(item)
    unavailable=None
    for (story,rig),members in sorted(groups.items()):
        if unavailable:
            for item in members:
                reviews[Path(item['path']).stem]={'status':'AESTHETIC_GATE_SKIPPED','reason':unavailable}
            continue
        directory=job/'aesthetic'/(story+'-'+rig.replace(':','x'))
        directory.mkdir(parents=True,exist_ok=True)
        receipt_path=directory/f'review-{attempt}.json'
        args=[sys.executable,CTL/'nodes/aesthetic_gate.py','--staging',directory,
              '--out',receipt_path,'--attempt',str(attempt),'--verify',members[0]['verify']]
        for item in members:
            args+=['--qa',item['qa'],'--sheet',item['contact_sheet']]
        run(args)
        result=read(receipt_path)
        status=result['status']
        if status=='HARD_QA_FAILED':
            raise ValueError('aesthetic gate rejected QA identity')
        by_id={r['id']:r for r in result.get('result',{}).get('reviews',[])}
        for item in members:
            key=Path(item['path']).stem
            row=by_id.get(key,{})
            state=('REVISE' if min(row['scores'].values())<7 else 'PASS') if row else status
            reviews[key]=dict(row,status=state,receipt=str(receipt_path))
        if status=='AESTHETIC_GATE_SKIPPED' and result.get('error') in (
                'location_not_eligible','quota','unauthenticated','permission denied','not logged in','provider timeout'):
            unavailable=result['error']
    return reviews


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--contract',required=True,type=Path)
    p.add_argument('--job-dir',required=True,type=Path)
    a=p.parse_args()
    contract=read(a.contract)
    validate(contract)
    out=a.job_dir/'staging'
    out.mkdir(exist_ok=True)
    start=time.monotonic()
    detail,review={'playable':playable,'aggregate':aggregate,'matrix':matrix}[contract['kind']](contract,a.job_dir,out)
    save(a.job_dir/'pipeline-timing.json',dict(seconds=time.monotonic()-start))
    run([TOOLS/'workflow','staging-pack',out,a.job_dir.name,out/detail,'--review',review])


if __name__=='__main__':
    main()

"""Package this-session evidence. Does not write the official validation result."""
import hashlib
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

W = Path(__file__).resolve().parents[1]
TZ = timezone(timedelta(hours=8))
NOW = datetime.now(TZ).isoformat()
SESSION = os.environ['CODEX_THREAD_ID']
start = datetime.fromisoformat((W/'logs/SESSION_CACHE_CAUSE_r1_START.txt').read_text().strip())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(relative, value):
    p=W/relative
    if p.exists():
        backup=W/'logs/backups'/(datetime.now(TZ).strftime('%Y%m%dT%H%M%S%f')+'_'+p.name)
        backup.parent.mkdir(parents=True, exist_ok=True)
        with backup.open('xb') as file:
            file.write(p.read_bytes())
    p.write_bytes((json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))

required=['STATUS.md','input_manifest.json','source_manifest.json','CACHE_CAUSE.md']
derived=required+['logs/static_evidence_review.md','logs/source_cross_review.md','logs/integrity_checks.json']
checks=[]
for relative in derived:
    p=W/relative
    data=p.read_bytes()
    data.decode('utf-8')
    assert not data.startswith(b'\xef\xbb\xbf') and b'\r' not in data, relative
    assert p.stat().st_mtime > start.timestamp(), relative
    if p.suffix=='.json': json.loads(data)
    checks.append(dict(path=relative,sha256=digest(p),utf8_no_bom_no_cr=True,fresh=True))
manifest=json.loads((W/'source_manifest.json').read_bytes())
assert manifest['source_mapping']=='VERIFIED_OFFICIAL_TAG_COMMIT_BUILD_PREFIX'
assert manifest['full_commit']=='cd5dc428cce1993a4b35986f227c6a24e42a365c'
inputs=json.loads((W/'input_manifest.json').read_bytes())
assert inputs['production_r10_result']=='ASK' and inputs['r10_verified_text_count']==25
assert all(row['sha256']==row['expected_sha256'] for row in inputs['entries'] if row['expected_sha256'])
assert not (W/'ASK_CACHE_CAUSE_r1.json').exists()
raw_paths=[]
for row in manifest['sources']:
    for pk,sk in [('path','sha256'),('request_record_path','request_record_sha256'),('api_response_path','api_response_sha256')]:
        if row.get(pk) and row.get(sk):
            p=(W/row[pk]).resolve()
            assert p.is_relative_to(W) and digest(p)==row[sk], row[pk]
    if row.get('path'): raw_paths.append(row['path'])
write('logs/delivery_integrity.json',dict(created_at=NOW,session=SESSION,
      check_type='local_static_artifact_integrity_not_official_validator',
      result='PASS',derived_files=checks,raw_source_records_checked=len(manifest['sources']),
      input_expectations_preserved=True,all_evidence_under_W=True,
      production_r10_result='ASK',official_validation_written_by_this_script=False))

files=derived+['logs/delivery_integrity.json']+raw_paths
labels={'STATUS.md':'STATUS','input_manifest.json':'input_manifest',
        'source_manifest.json':'source_manifest','CACHE_CAUSE.md':'CACHE_CAUSE'}
evidence=[]
for i,relative in enumerate(files):
    p=(W/relative).resolve()
    assert p.is_relative_to(W) and p.is_file()
    evidence.append(dict(check=labels.get(relative,'static_evidence_'+str(i)),path=relative,sha256=digest(p)))
result=dict(result='PASS',session=SESSION,stage='G1_FLAIL_CACHE_CAUSE_r1',
      scope='read_only_investigation',production_r10_result='ASK',hop=1,try_number=1,
      state='completed_static_investigation',completed_at=NOW,
      official_source_mapping='v5.2.4 -> cd5dc428cce1993a4b35986f227c6a24e42a365c',
      root_cause='unknown_as_exclusively_observed_runtime_cause',
      limitations=['源码机制与历史观察相容，不等于实际分支已实测。',
                   '矩阵和磁盘结论来自已冻结文本；相同宿主不外推新进程。',
                   '不修改原验收门，不宣称缓存问题解决或生产r10通过。'],
      official_validation=dict(producer='_runner/validate_exit.ps1',
         path='EXIT_CACHE_CAUSE_r1.validation.json',status='separate_official_validator_required'),
      evidence=evidence)
write('EXIT_CACHE_CAUSE_r1.json',result)
data=(W/'EXIT_CACHE_CAUSE_r1.json').read_bytes()
assert b'\r' not in data and not data.startswith(b'\xef\xbb\xbf')
assert json.loads(data)['result']=='PASS'
print(json.dumps(dict(result=result['result'],evidence_count=len(evidence),
     exit_sha256=hashlib.sha256(data).hexdigest(),official_validation_written=False)))

import json, hashlib, os, socket, subprocess
from datetime import datetime
from pathlib import Path

W = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15")
OUT = Path(r"C:\Users\Administrator\k2_replica\_r15_collect_20261123")
OUT.mkdir(parents=True, exist_ok=True)

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def q(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return r.returncode, (r.stdout or '').strip(), (r.stderr or '').strip()
    except Exception as e:
        return -1, '', str(e)

exit_obj = json.loads((W/'EXIT_G1_FLAIL_r15.json').read_text(encoding='utf-8'))
val_obj = json.loads((W/'EXIT_G1_FLAIL_r15.validation.json').read_text(encoding='utf-8'))

ev = []
ok = fail = missing = 0
for e in exit_obj.get('evidence', []):
    p = e['path']
    exists = os.path.isfile(p)
    actual = sha256(p) if exists else None
    match = bool(exists and actual == e.get('sha256'))
    if not exists:
        missing += 1
    elif match:
        ok += 1
    else:
        fail += 1
    st = os.stat(p) if exists else None
    ev.append({
        'check': e.get('check'),
        'path': p,
        'claimed': e.get('sha256'),
        'exists': exists,
        'actual': actual,
        'match': match,
        'mtime': datetime.fromtimestamp(st.st_mtime).isoformat(timespec='seconds') if st else None,
        'length': st.st_size if st else None,
    })

# processes
proc = {}
for pid in (3800, 53740, 54104):
    rc, out, err = q(f'tasklist /FI "PID eq {pid}" /FO CSV /NH')
    alive = (rc == 0 and out and 'No tasks' not in out and '没有' not in out and str(pid) in out)
    proc[str(pid)] = {'alive': alive, 'tasklist': out}

rc, out, err = q('tasklist /FI "IMAGENAME eq blender.exe" /FO CSV /NH')
blender = out
rc2, out2, err2 = q('tasklist /FI "IMAGENAME eq Codex.exe" /FO CSV /NH')
codex = out2
# also common names
for name in ('blender.exe', 'Blender.exe', 'codex.exe', 'Codex.exe', 'node.exe'):
    pass

# port 9876
rc, out, err = q('netstat -ano | findstr :9876')
port = out

# mp4
mp4s = []
for p in (W/'out').rglob('*.mp4') if (W/'out').exists() else []:
    mp4s.append({'path': str(p), 'sha': sha256(p), 'len': p.stat().st_size})

report = {
    'collected_at': datetime.now().astimezone().isoformat(timespec='seconds'),
    'hostname': socket.gethostname(),
    'exit_result': exit_obj.get('result'),
    'session': exit_obj.get('session'),
    'rendered': exit_obj.get('rendered'),
    'g5_performed': exit_obj.get('g5_performed'),
    'failed_prerequisite_sections': exit_obj.get('failed_prerequisite_sections'),
    'failures': exit_obj.get('failures'),
    'work_blend_sha256': exit_obj.get('work_blend_sha256'),
    'source_blend_sha256': exit_obj.get('source_blend_sha256'),
    'validation_verdict': val_obj.get('verdict') or val_obj.get('result'),
    'validation_keys': list(val_obj.keys())[:30],
    'evidence_count': len(exit_obj.get('evidence', [])),
    'evidence_ok': ok,
    'evidence_mismatch': fail,
    'evidence_missing': missing,
    'mismatches': [x for x in ev if not x['match']],
    'proc': proc,
    'blender_tasklist': blender,
    'codex_tasklist': codex,
    'netstat_9876': port,
    'mp4s': mp4s,
}
(OUT/'COLLECT_REPORT.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({
    'ok': ok, 'total': len(ev), 'mismatch': fail, 'missing': missing,
    'verdict_exit': exit_obj.get('result'),
    'val_verdict': report['validation_verdict'],
    'proc': proc,
    'netstat_9876': port,
    'mp4s': len(mp4s),
    'hostname': socket.gethostname(),
}, ensure_ascii=False, indent=2))

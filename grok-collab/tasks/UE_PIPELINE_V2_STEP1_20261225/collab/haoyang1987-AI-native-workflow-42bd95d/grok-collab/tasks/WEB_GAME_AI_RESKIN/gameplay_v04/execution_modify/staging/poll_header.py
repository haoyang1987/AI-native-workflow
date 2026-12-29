import json, time
from pathlib import Path

W = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale')
R = W / 'runner'
HEADER = W / 'HEADER_MODIFY_V04.json'
BLOCK = W / 'HEADER_MODIFY_V04_BLOCK.json'
CAP = W / 'CAPACITY_WAIT_MODIFY_V04.json'
ERR = R / 'codex_modify_v04.err.log'
OUT = R / 'codex_modify_v04.out.jsonl'
RLOG = R / 'runner_modify_v04.log'
SERR = R / 'start_modify_v04.err.log'
SOUT = R / 'start_modify_v04.out.log'
PIDF = R / 'codex_modify_v04.pid'
RERR = R / 'RUNNER_ERROR_MODIFY_V04.json'
LOCK = W / 'RUNNING.lock'
LOCKV = W / 'RUNNING_V04.lock'
LAUNCH = W / 'LAUNCH_MODIFY_V04.json'

# If called with --once, just print status. If --wait N, wait up to N seconds for HEADER or failure.

import sys
mode = 'once'
limit = 0
if len(sys.argv) >= 2 and sys.argv[1] == '--wait':
    mode = 'wait'
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 180

deadline = time.time() + limit

def exists(p):
    return p.exists()

def size(p):
    return p.stat().st_size if p.exists() else None

def read_text(p, n=4000):
    if not p.exists():
        return None
    t = p.read_text(encoding='utf-8', errors='replace')
    return t[:n]

def status():
    d = {
        'header_exists': exists(HEADER),
        'block_exists': exists(BLOCK),
        'capacity_exists': exists(CAP),
        'runner_error_exists': exists(RERR),
        'lock_exists': exists(LOCK),
        'lock_v04_exists': exists(LOCKV),
        'launch_exists': exists(LAUNCH),
        'err_size': size(ERR),
        'out_size': size(OUT),
        'start_err_size': size(SERR),
        'start_out_size': size(SOUT),
        'runner_log': read_text(RLOG, 2000),
        'start_err': read_text(SERR, 2000),
        'codex_pid_file': read_text(PIDF, 100),
        'err_tail': read_text(ERR, 2000),
    }
    if exists(LOCK):
        try:
            d['lock'] = json.loads(LOCK.read_text(encoding='utf-8'))
        except Exception as e:
            d['lock_error'] = str(e)
            d['lock_raw'] = read_text(LOCK, 2000)
    if exists(LAUNCH):
        try:
            d['launch'] = json.loads(LAUNCH.read_text(encoding='utf-8'))
        except Exception as e:
            d['launch_error'] = str(e)
    if exists(HEADER):
        d['header'] = json.loads(HEADER.read_text(encoding='utf-8'))
    if exists(BLOCK):
        d['block'] = json.loads(BLOCK.read_text(encoding='utf-8'))
    if exists(CAP):
        d['capacity'] = json.loads(CAP.read_text(encoding='utf-8'))
    if exists(RERR):
        d['runner_error'] = json.loads(RERR.read_text(encoding='utf-8'))
    if exists(W / 'BRIEF_DEADLINE_APPEND.json'):
        d['brief_append'] = json.loads((W / 'BRIEF_DEADLINE_APPEND.json').read_text(encoding='utf-8'))
    # out first lines if any
    if exists(OUT) and OUT.stat().st_size:
        lines = OUT.read_text(encoding='utf-8', errors='replace').splitlines()
        d['out_first'] = lines[:8]
        d['out_nlines'] = len(lines)
    return d

if mode == 'wait':
    while time.time() < deadline:
        st = status()
        if st['header_exists'] or st['block_exists'] or st['runner_error_exists'] or st['capacity_exists']:
            print(json.dumps(st, ensure_ascii=False, indent=2))
            sys.exit(0 if st['header_exists'] and not st['block_exists'] else 2)
        time.sleep(3)
    st = status()
    st['wait_timeout'] = True
    print(json.dumps(st, ensure_ascii=False, indent=2))
    sys.exit(3)
else:
    print(json.dumps(status(), ensure_ascii=False, indent=2))

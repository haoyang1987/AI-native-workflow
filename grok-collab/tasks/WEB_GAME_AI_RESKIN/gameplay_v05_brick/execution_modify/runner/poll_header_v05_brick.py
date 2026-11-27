import json, time, sys
from pathlib import Path

W = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick')
R = W / 'runner'
HEADER = W / 'HEADER_MODIFY_V05_BRICK.json'
BLOCK = W / 'HEADER_MODIFY_V05_BRICK_BLOCK.json'
CAP = W / 'CAPACITY_WAIT_MODIFY_V05_BRICK.json'
ERR = R / 'codex_modify_v05_brick.err.log'
OUT = R / 'codex_modify_v05_brick.out.jsonl'
RLOG = R / 'runner_modify_v05_brick.log'
SERR = R / 'start_modify_v05_brick.err.log'
SOUT = R / 'start_modify_v05_brick.out.log'
PIDF = R / 'codex_modify_v05_brick.pid'
RERR = R / 'RUNNER_ERROR_MODIFY_V05_BRICK.json'
LOCK = W / 'RUNNING.lock'
LOCKV = W / 'RUNNING_V05_BRICK.lock'
LAUNCH = W / 'LAUNCH_MODIFY_V05_BRICK.json'
STARTP = R / 'START_MODIFY_V05_BRICK_PROCESS.json'

mode = 'once'
limit = 0
if len(sys.argv) >= 2 and sys.argv[1] == '--wait':
    mode = 'wait'
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 180


def exists(p):
    return p.exists()


def size(p):
    return p.stat().st_size if p.exists() else None


def read_text(p, n=4000):
    if not p.exists():
        return None
    return p.read_text(encoding='utf-8', errors='replace')[:n]


def status():
    d = {
        'header_exists': exists(HEADER),
        'block_exists': exists(BLOCK),
        'capacity_exists': exists(CAP),
        'runner_error_exists': exists(RERR),
        'lock_exists': exists(LOCK),
        'lock_v05_brick_exists': exists(LOCKV),
        'launch_exists': exists(LAUNCH),
        'err_size': size(ERR),
        'out_size': size(OUT),
        'start_err_size': size(SERR),
        'start_out_size': size(SOUT),
        'runner_log': read_text(RLOG, 2000),
        'start_err': read_text(SERR, 2000),
        'start_out': read_text(SOUT, 2000),
        'codex_pid_file': read_text(PIDF, 100),
        'err_tail': read_text(ERR, 2000),
    }
    for key, path in {
        'lock': LOCK, 'lock_v05_brick': LOCKV, 'launch': LAUNCH, 'header': HEADER,
        'block': BLOCK, 'capacity': CAP, 'runner_error': RERR, 'start_process': STARTP,
        'brief_append': W / 'BRIEF_DEADLINE_APPEND.json',
        'optional_policy': W / 'OPTIONAL_CAPTURE_POLICY_NOTE_MODIFY_V05_BRICK.json',
    }.items():
        if exists(path):
            try:
                d[key] = json.loads(path.read_text(encoding='utf-8'))
            except Exception as e:
                d[key + '_error'] = str(e)
                d[key + '_raw'] = read_text(path, 2000)
    if exists(OUT) and OUT.stat().st_size:
        lines = OUT.read_text(encoding='utf-8', errors='replace').splitlines()
        d['out_first'] = lines[:8]
        d['out_nlines'] = len(lines)
    return d


if mode == 'wait':
    deadline = time.time() + limit
    while time.time() < deadline:
        st = status()
        if st['header_exists'] or st['block_exists'] or st['runner_error_exists']:
            print(json.dumps(st, ensure_ascii=False, indent=2))
            sys.exit(0 if st['header_exists'] and not st['block_exists'] and not st['runner_error_exists'] else 2)
        time.sleep(3)
    st = status()
    st['wait_timeout'] = True
    print(json.dumps(st, ensure_ascii=False, indent=2))
    sys.exit(3)
else:
    print(json.dumps(status(), ensure_ascii=False, indent=2))

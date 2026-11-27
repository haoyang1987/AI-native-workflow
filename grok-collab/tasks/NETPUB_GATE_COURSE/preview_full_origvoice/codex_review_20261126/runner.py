#!/usr/bin/env python3
"""NETPUB full-course candidate review runner. macOS. No resume. No priority."""
import datetime, hashlib, json, os, pathlib, re, subprocess, sys, threading, time

P = pathlib.Path
TZ = datetime.timezone(datetime.timedelta(hours=8))
STAGE = 'CODEX_REVIEW'
TASK = 'NETPUB_FULL_REVIEW'
MACHINE = 'HaoyangMacBook Pro'
MID = '1c4e281f-300d-4b31-ae1e-6f044a08cd59'
DEADLINE_FIXED = datetime.datetime(2026, 11, 26, 11, 20, tzinfo=TZ)
HOP = 1
MODEL = 'gpt-6.2-astra'
EFFORT = 'ultra'
TIER = 'default'

def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def put(p, d):
    p = P(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + '.tmp')
    if isinstance(d, (dict, list)):
        tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    else:
        tmp.write_text(str(d), encoding='utf-8')
    os.replace(tmp, p)

def main():
    a = __import__('argparse').ArgumentParser()
    a.add_argument('--codex', required=True)
    a.add_argument('--workdir', required=True)
    v = a.parse_args()
    r = P(v.workdir).resolve()
    os.chdir(r)
    logs = r / 'logs'
    logs.mkdir(exist_ok=True)
    logp = logs / 'runner.log'
    lock = r / 'RUNNING.lock'
    started = now()
    session = 'pending'
    child = None
    header = None
    owned = False
    stop_hb = threading.Event()

    def L(t):
        with logp.open('a', encoding='utf-8') as f:
            f.write(now() + ' ' + t + '\n')

    def lockwrite(state, extra=None):
        d = dict(
            task=TASK, session=session, started=started, stage=STAGE,
            machine=MACHINE, machineId=MID, hop=HOP, state=state,
            pid=os.getpid(),
            codex_pid=(child.pid if child and child.poll() is None else None),
            heartbeat=now(), model=MODEL, effort=EFFORT, tier=TIER,
            workdir=str(r), note='新会话，不 resume，不开 priority',
        )
        if extra:
            d.update(extra)
        put(lock, d)
        put(logs / 'PROGRESS.json', dict(
            state=state, session=session, pid=os.getpid(),
            heartbeat=now(), header_ok=bool(header), workdir=str(r)
        ))

    def write_exit(result, reason=None, evidence=None):
        ev = evidence or []
        body = dict(result=result, session=session, stage=STAGE, time=now(), evidence=ev)
        if reason:
            body['reason'] = reason
        put(r / 'EXIT_REVIEW.json', body)
        L('EXIT ' + result + (' ' + reason if reason else ''))

    expected = '361a9a9fc35d14fd8ba4fdd572bb419af95cc10fb68d6ea83ed29e4f646f245d'
    mp4 = r / 'candidate.mp4'
    if not mp4.exists():
        write_exit('FAIL', 'missing_candidate_mp4')
        return 2
    got = sha(mp4)
    if got != expected:
        write_exit('FAIL', 'sha_mismatch:' + got)
        return 2
    L('PREFLIGHT sha ok')

    cache = P.home() / '.codex' / 'models_cache.json'
    if not cache.exists():
        write_exit('FAIL', 'models_cache_missing')
        return 2
    models = json.loads(cache.read_text(encoding='utf-8'))
    ok_effort = False
    for m in models.get('models', []):
        if m.get('slug') == MODEL:
            names = [(x.get('effort') if isinstance(x, dict) else x) for x in (m.get('supported_reasoning_levels') or [])]
            ok_effort = EFFORT in names
            break
    if not ok_effort:
        write_exit('FAIL', 'model_effort_unavailable:' + MODEL + '/' + EFFORT)
        return 2

    env = os.environ.copy()
    env['PYTHONUTF8'] = '1'
    extra_bin = '/Users/zhaohaoyang/Library/Application Support/bilibili/ffmpeg'
    env['PATH'] = extra_bin + ':' + str(P.home() / '.local/bin') + ':' + env.get('PATH', '')
    env['LANG'] = env.get('LANG') or 'en_US.UTF-8'
    owned = True
    lockwrite('running')

    def hb_loop():
        while not stop_hb.wait(600):
            if owned:
                lockwrite('running' if child and child.poll() is None else 'running')
    threading.Thread(target=hb_loop, daemon=True).start()

    last_rc = None
    for attempt in range(1, 7):
        err = logs / f'codex_{attempt}.err.log'
        out = logs / f'codex_{attempt}.out.log'
        last = logs / f'last_{attempt}.md'
        cmd = [
            v.codex, 'exec',
            '--ignore-user-config',
            '--skip-git-repo-check',
            '-s', 'danger-full-access',
            '-m', MODEL,
            '-c', f'model_reasoning_effort="{EFFORT}"',
            '-c', f'service_tier="{TIER}"',
            '-c', 'approval_policy="never"',
            '-c', 'project_doc_max_bytes=0',
            '-c', 'shell_environment_policy.inherit="all"',
            '-C', str(r),
            '--color', 'never',
            '-o', str(last),
            '-',
        ]
        put(logs / 'LAUNCH.json', dict(command=cmd, attempt=attempt, runner_pid=os.getpid(), time=now(),
                                      prompt_sha256=sha(r / 'PROMPT.md'), brief_sha256=sha(r / 'BRIEF.md'),
                                      runner_sha256=sha(P(__file__))))
        fields = {}
        event = threading.Event()

        def drain(pipe):
            with err.open('w', encoding='utf-8', errors='replace') as f:
                for line in iter(pipe.readline, ''):
                    f.write(line)
                    f.flush()
                    m = re.match(r'^(model|reasoning effort|session id|sandbox|service tier):\s*(.+?)\s*$', line)
                    if m:
                        fields[m.group(1)] = m.group(2)
                    if all(k in fields for k in ('model', 'reasoning effort', 'session id')):
                        event.set()

        L(f'LAUNCH attempt={attempt}')
        with out.open('w', encoding='utf-8', errors='replace') as outf:
            child = subprocess.Popen(
                cmd, stdin=subprocess.PIPE, stdout=outf, stderr=subprocess.PIPE,
                cwd=str(r), text=True, encoding='utf-8', errors='replace', env=env
            )
            (logs / 'codex.pid').write_text(str(child.pid), encoding='utf-8')
            lockwrite('running')
            t = threading.Thread(target=drain, args=(child.stderr,), daemon=True)
            t.start()
            child.stdin.write((r / 'PROMPT.md').read_text(encoding='utf-8'))
            child.stdin.close()
            header_limit = time.time() + 180
            while not event.wait(0.2) and child.poll() is None and time.time() < header_limit:
                pass
            if event.is_set():
                session = fields['session id']
                if fields['model'] != MODEL or fields['reasoning effort'] != EFFORT:
                    child.terminate()
                    try:
                        child.wait(timeout=15)
                    except Exception:
                        child.kill()
                    write_exit('FAIL', 'header_settings_mismatch:' + json.dumps(fields, ensure_ascii=False))
                    stop_hb.set()
                    if lock.exists():
                        lock.unlink()
                    return 2
                if 'service tier' in fields and fields['service tier'] != TIER:
                    child.terminate()
                    try:
                        child.wait(timeout=15)
                    except Exception:
                        child.kill()
                    write_exit('FAIL', 'header_tier_mismatch:' + json.dumps(fields, ensure_ascii=False))
                    stop_hb.set()
                    if lock.exists():
                        lock.unlink()
                    return 2
                htime = datetime.datetime.now(TZ)
                deadline = max(DEADLINE_FIXED, htime + datetime.timedelta(minutes=90))
                header = dict(
                    model=fields['model'], reasoning_effort=fields['reasoning effort'],
                    service_tier=TIER, service_tier_header=fields.get('service tier'),
                    session_id=session, header_ok_time=htime.isoformat(timespec='seconds'),
                    deadline_time=deadline.isoformat(timespec='seconds'),
                    brief_deadline='2026-11-26T11:20:00+08:00',
                )
                put(logs / 'HEADER_OK.json', header)
                L('HEADER_OK ' + json.dumps(header, ensure_ascii=False))
                lockwrite('running', extra={'header_ok': True, 'deadline': header['deadline_time']})
                last_rc = child.wait()
                L(f'CHILD exit={last_rc} attempt={attempt}')
                break
            # no header: possible 满载
            last_rc = child.wait() if child.poll() is not None else None
            if last_rc is None:
                last_rc = child.wait()
            err_txt = err.read_text(encoding='utf-8', errors='replace')[-4000:] if err.exists() else ''
            L(f'NO_HEADER rc={last_rc} attempt={attempt}')
            (logs / f'no_header_{attempt}.txt').write_text(err_txt, encoding='utf-8')
            if attempt < 6:
                time.sleep(600)
                continue
            write_exit('FAIL', 'no_header_after_6_attempts')
            stop_hb.set()
            if lock.exists():
                lock.unlink()
            return 2

    # validate EXIT written by Codex; if missing, write FAIL
    exitp = r / 'EXIT_REVIEW.json'
    reviewp = r / 'REVIEW.md'
    if not exitp.exists():
        ev = []
        if reviewp.exists():
            ev.append(dict(check='REVIEW.md', path=str(reviewp), sha256=sha(reviewp)))
        write_exit('FAIL', 'missing_exit_after_codex', ev)
    else:
        try:
            ex = json.loads(exitp.read_text(encoding='utf-8'))
            bad = []
            for item in ex.get('evidence') or []:
                path = P(item.get('path') or '')
                if not path.is_absolute():
                    path = r / path
                if not path.exists():
                    bad.append('missing:' + str(path))
                    continue
                gotsha = sha(path)
                if item.get('sha256') and item['sha256'] != gotsha:
                    bad.append('sha:' + str(path))
            if ex.get('result') == 'PASS' and not reviewp.exists():
                bad.append('missing_REVIEW.md')
            if bad:
                ex['result'] = 'FAIL'
                ex['reason'] = 'runner_evidence_fail:' + ';'.join(bad)
                put(exitp, ex)
                L('EXIT downgraded to FAIL')
        except Exception as e:
            write_exit('FAIL', 'exit_parse_error:' + type(e).__name__)

    stop_hb.set()
    if lock.exists():
        lock.unlink()
    L('UNLOCK')
    return 0

if __name__ == '__main__':
    sys.exit(main())

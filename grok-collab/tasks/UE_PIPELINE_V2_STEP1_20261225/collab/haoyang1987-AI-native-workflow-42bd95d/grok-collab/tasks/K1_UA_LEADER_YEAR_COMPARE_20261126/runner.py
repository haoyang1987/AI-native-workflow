#!/usr/bin/env python3
"""K1_UA_LEADER_YEAR_COMPARE_20261126 s1 runner. 档位/速度只从启动参数读，新会话不 resume。"""
import argparse, datetime, hashlib, json, os, pathlib, re, subprocess, sys, threading, time, traceback

P = pathlib.Path
TZ = datetime.timezone(datetime.timedelta(hours=8))
STAGE = 's1_readonly_pull'
TASK = 'K1_UA_LEADER_YEAR_COMPARE_20261126'
MACHINE = 'HaoyangMacBook Pro'
MID = '1c4e281f-300d-4b31-ae1e-6f044a08cd59'
DEADLINE_FIXED = datetime.datetime(2026, 11, 26, 11, 30, tzinfo=TZ)
HOP = 1

def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')

def sha(p):
    return hashlib.sha256(P(p).read_bytes()).hexdigest()

def put(p, d):
    p = P(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + '.tmp')
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(tmp, p)

def main():
    a = argparse.ArgumentParser()
    a.add_argument('--model', required=True)
    a.add_argument('--effort', required=True)
    a.add_argument('--tier', required=True)
    a.add_argument('--codex', required=True)
    a.add_argument('--workdir', required=True)
    v = a.parse_args()

    r = P(v.workdir).resolve()
    os.chdir(r)
    logs = r / 'logs'
    logs.mkdir(exist_ok=True)
    logp = logs / 'runner.log'
    lock = r / 'RUNNING.lock'
    started_ts = time.time()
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
            task=TASK,
            session=session,
            started=started,
            stage=STAGE,
            machine=MACHINE,
            machineId=MID,
            hop=HOP,
            state=state,
            pid=os.getpid(),
            codex_pid=(child.pid if child and child.poll() is None else None),
            heartbeat=now(),
            model=v.model,
            effort=v.effort,
            tier=v.tier,
            workdir=str(r),
            note='新会话，不 resume',
        )
        if extra:
            d.update(extra)
        put(lock, d)
        put(logs / 'PROGRESS.json', dict(
            state=state, session=session, pid=os.getpid(),
            heartbeat=now(), header_ok=bool(header), workdir=str(r)
        ))

    def finish(result, reason, extra=None):
        ev = []
        exit_path = r / 'EXIT_s1.json'
        # Prefer Codex-written EXIT if present; runner validates and may rewrite FAIL.
        payload = {}
        if exit_path.exists():
            try:
                payload = json.loads(exit_path.read_text(encoding='utf-8'))
            except Exception as e:
                payload = dict(parse_error=str(e))
        errors = []
        evidence = payload.get('evidence') if isinstance(payload, dict) else None
        if result == 'PASS' or (isinstance(payload, dict) and payload.get('result') == 'PASS'):
            if not header:
                errors.append('missing_header')
            if not evidence:
                errors.append('missing_evidence')
            else:
                for e in evidence:
                    path = e.get('path')
                    if not path:
                        errors.append('evidence_missing_path')
                        continue
                    pp = P(path)
                    if not pp.is_absolute():
                        pp = r / path
                    if not pp.exists():
                        errors.append('missing:' + str(path))
                        continue
                    actual = sha(pp)
                    if actual != e.get('sha256'):
                        errors.append('sha:' + str(path))
                    if pp.stat().st_mtime < started_ts - 5:
                        errors.append('stale:' + str(path))
            if isinstance(payload, dict):
                if payload.get('stage') not in (None, STAGE) and payload.get('stage') != STAGE:
                    errors.append('stage_mismatch')
        d = dict(
            result=('FAIL' if errors else result),
            session=session,
            stage=STAGE,
            reason=reason,
            runner_pid=os.getpid(),
            finished=now(),
            validation_errors=errors,
            evidence=evidence or ev,
        )
        if isinstance(payload, dict):
            if payload.get('result') and not errors:
                d['result'] = payload.get('result')
            d['codex_exit'] = {k: payload[k] for k in payload if k in ('result', 'session', 'stage', 'evidence')}
        if extra:
            d.update(extra)
        if d['result'] == 'PASS' and errors:
            d['result'] = 'FAIL'
        put(exit_path, d)
        (logs / 'EXIT_runner_s1.flag').write_text(d['result'] + ' ' + reason + ' ' + now() + '\n', encoding='utf-8')
        if owned:
            lockwrite('completed' if d['result'] == 'PASS' else 'failed')
        L('EXIT ' + d['result'] + ' ' + reason + (' errors=' + ','.join(errors) if errors else ''))
        stop_hb.set()

    try:
        if v.tier.lower() == 'priority' or 'priority' in ' '.join(sys.argv).lower():
            raise RuntimeError('reject_priority')
        # 排他上锁（本工作目录）
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
        owned = True
        lockwrite('running')

        expected_path = r / 'EXPECTED.sha256'
        if not expected_path.exists():
            raise RuntimeError('missing_EXPECTED.sha256')
        bad = []
        for line in expected_path.read_text(encoding='utf-8').splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            digest, rel = parts[0], parts[-1]
            rel = rel.lstrip('*')
            fp = r / rel
            if not fp.exists():
                bad.append('missing:' + rel)
            elif sha(fp) != digest:
                bad.append('sha:' + rel)
        if bad:
            raise RuntimeError('preflight_sha_mismatch:' + ','.join(bad))

        exit_s1 = r / 'EXIT_s1.json'
        if exit_s1.exists():
            prev = r / 'prev_EXIT_s1.json'
            os.rename(exit_s1, prev)
            L('renamed existing EXIT_s1.json -> prev_EXIT_s1.json')

        models_cache = P.home() / '.codex/models_cache.json'
        if not models_cache.exists():
            raise RuntimeError('models_cache_missing')
        models = json.loads(models_cache.read_text(encoding='utf-8'))
        selected = []
        for m in models.get('models', []):
            if m.get('slug') != v.model:
                continue
            levels = m.get('supported_reasoning_levels') or []
            names = [(x.get('effort') if isinstance(x, dict) else x) for x in levels]
            if v.effort in names:
                selected.append(m)
        if not selected:
            raise RuntimeError('model_effort_unavailable:' + v.model + '/' + v.effort)
        put(logs / 'MODEL_AVAILABILITY.json', dict(
            checked=now(), model=v.model, effort=v.effort, tier=v.tier,
            supported_reasoning_levels=selected[0].get('supported_reasoning_levels')
        ))
        L('PREFLIGHT ok model=' + v.model + ' effort=' + v.effort + ' tier=' + v.tier)

        def hb_loop():
            while not stop_hb.wait(600):
                if owned:
                    lockwrite('running' if child and child.poll() is None else 'running')

        threading.Thread(target=hb_loop, daemon=True).start()

        env = os.environ.copy()
        home = str(P.home())
        env['PATH'] = home + '/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:' + env.get('PATH', '')
        env['LANG'] = env.get('LANG') or 'en_US.UTF-8'

        for attempt in range(1, 7):
            err = logs / f'codex_{attempt}.err.log'
            out = logs / f'codex_{attempt}.out.log'
            last = logs / f'last_{attempt}.md'
            cmd = [
                v.codex, 'exec',
                '--ignore-user-config',
                '--skip-git-repo-check',
                '-s', 'danger-full-access',
                '-m', v.model,
                '-c', f'model_reasoning_effort="{v.effort}"',
                '-c', f'service_tier="{v.tier}"',
                '-c', 'approval_policy="never"',
                '-c', 'project_doc_max_bytes=0',
                '-c', 'shell_environment_policy.inherit="all"',
                '-C', str(r),
                '--color', 'never',
                '-o', str(last),
                '-',
            ]
            put(logs / 'LAUNCH.json', dict(
                command=cmd, attempt=attempt, runner_pid=os.getpid(), time=now(),
                prompt_sha256=sha(r / 'PROMPT.md'), brief_sha256=sha(r / 'BRIEF.md'),
                scope_sha256=sha(r / 'SCOPE.md'), runner_sha256=sha(P(__file__)),
                sandbox='danger-full-access', reason='AdClaw/DataLens 只读 CLI 需要出网；不改投放。'
            ))
            fields = {}
            event = threading.Event()
            buffer = []

            def drain(pipe):
                with err.open('w', encoding='utf-8') as f:
                    for line in iter(pipe.readline, ''):
                        f.write(line)
                        f.flush()
                        buffer.append(line)
                        m = re.match(r'^(model|reasoning effort|session id|sandbox|service tier):\s*(.+?)\s*$', line)
                        if m:
                            fields[m.group(1)] = m.group(2)
                        if all(k in fields for k in ('model', 'reasoning effort', 'session id')):
                            event.set()

            with out.open('w', encoding='utf-8') as outf:
                child = subprocess.Popen(
                    cmd, stdin=subprocess.PIPE, stdout=outf, stderr=subprocess.PIPE,
                    cwd=str(r), text=True, encoding='utf-8', errors='replace', env=env
                )
                (logs / 'codex.pid').write_text(str(child.pid), encoding='utf-8')
                lockwrite('running')
                L(f'CHILD pid={child.pid} attempt={attempt}')
                t = threading.Thread(target=drain, args=(child.stderr,), daemon=True)
                t.start()
                child.stdin.write((r / 'PROMPT.md').read_text(encoding='utf-8'))
                child.stdin.close()
                header_limit = time.time() + 120
                while not event.wait(0.2) and child.poll() is None and time.time() < header_limit:
                    pass
                if event.is_set():
                    session = fields['session id']
                    if fields['model'] != v.model or fields['reasoning effort'] != v.effort:
                        child.terminate()
                        child.wait(timeout=15)
                        raise RuntimeError('header_settings_mismatch:' + json.dumps(fields, ensure_ascii=False))
                    if 'service tier' in fields and fields['service tier'] != v.tier:
                        child.terminate()
                        child.wait(timeout=15)
                        raise RuntimeError('header_tier_mismatch:' + json.dumps(fields, ensure_ascii=False))
                    htime = datetime.datetime.now(TZ)
                    # BRIEF 截止 11:30；若 HEADER_OK 过晚导致不足约 1.5 小时，延至 HEADER_OK+150 分钟
                    deadline = max(DEADLINE_FIXED, htime + datetime.timedelta(minutes=150))
                    header = dict(
                        model=fields['model'],
                        reasoning_effort=fields['reasoning effort'],
                        service_tier=v.tier,
                        service_tier_header=fields.get('service tier'),
                        service_tier_evidence='explicit CLI override; --ignore-user-config; no inherited priority',
                        session_id=session,
                        header_ok_time=htime.isoformat(timespec='seconds'),
                        deadline_time=deadline.isoformat(timespec='seconds'),
                        brief_deadline='2026-11-26T11:30:00+08:00',
                        timezone='Asia/Shanghai',
                        runner_pid=os.getpid(),
                        codex_pid=child.pid,
                        workdir=str(r),
                        machine=MACHINE,
                        machineId=MID,
                        sandbox=fields.get('sandbox') or 'danger-full-access',
                        attempt=attempt,
                    )
                    put(r / 'HEADER.json', header)
                    put(logs / 'HEADER.json', header)
                    (logs / 'HEADER_OK.flag').write_text('HEADER_OK ' + session + ' ' + htime.isoformat(timespec='seconds') + '\n', encoding='utf-8')
                    lockwrite('running', extra={'header_ok_time': header['header_ok_time'], 'deadline': header['deadline_time']})
                    L('HEADER_OK ' + json.dumps(header, ensure_ascii=False))
                    while True:
                        remain = deadline.timestamp() - time.time()
                        if remain <= 0:
                            child.terminate()
                            try:
                                child.wait(timeout=15)
                            except Exception:
                                child.kill()
                            raise RuntimeError('deadline_timeout')
                        try:
                            child.wait(timeout=min(600, max(0.1, remain)))
                            break
                        except subprocess.TimeoutExpired:
                            lockwrite('running')
                elif child.poll() is None:
                    child.terminate()
                    child.wait(timeout=15)
                    raise RuntimeError('header_timeout_120s:' + ''.join(buffer)[-2000:])
                t.join(timeout=3)

            text = ''.join(buffer)
            if child.returncode == 0 and header:
                finish('PASS' if (r / 'EXIT_s1.json').exists() else 'FAIL',
                       'codex_exit_0' if (r / 'EXIT_s1.json').exists() else 'codex_exit_0_missing_EXIT_s1')
                return
            if re.search(r'capacity|overloaded|429|rate.?limit|usage.?limit|busy| saturated', text, re.I) and attempt < 6:
                L('CAPACITY same_settings retry_in_600s attempt=' + str(attempt))
                lockwrite('running', extra={'capacity_retry': attempt + 1})
                put(logs / 'CAPACITY_RETRY.json', dict(attempt=attempt, next=attempt + 1, wait_s=600, at=now()))
                stop_hb.wait(600)
                continue
            raise RuntimeError('nonzero_or_missing_output_rc_' + str(child.returncode) + ' attempt=' + str(attempt))
        raise RuntimeError('capacity_exhausted_6')
    except FileExistsError:
        L('BLOCKED existing_lock_no_takeover')
        sys.exit(9)
    except Exception as e:
        L(traceback.format_exc())
        try:
            finish('FAIL', str(e))
        except Exception:
            L('finish_failed ' + traceback.format_exc())
        sys.exit(2)
    finally:
        stop_hb.set()

if __name__ == '__main__':
    main()

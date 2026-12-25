#!/usr/bin/env python3
"""JAR-53 REPO_AGENT_TEXT_AUDIT runner on company PC.
CLI sets model/effort/tier; stdin prompt is image-original only.
"""
import argparse, datetime, hashlib, json, os, pathlib, re, subprocess, sys, threading, time, traceback

P = pathlib.Path
TZ = datetime.timezone(datetime.timedelta(hours=8))
STAGE = 'agent_text_audit'
TASK = 'JAR-53'
MACHINE = 'BJQJPC-0853'
MID = 'd812de87-cbd5-4df2-999c-d02ba6616ca1'
DISPATCHER = 'AI应用专家'
HOP = 1
REPO_EXPECT = 'b5015be44d693f981dae133d677fcdf3520fcba0'
NOTIFY = P(os.path.expanduser(r'~\.config\codex-dispatch\notify_exit.py'))
FORBIDDEN_EXE_PREFIXES = (
    r'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
    r'C:\Users\Administrator\.local\bin',
)

def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def put(p, d):
    p = P(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + '.tmp')
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(tmp, p)

def call_notify(result, path, logfn):
    if not NOTIFY.exists():
        logfn('NOTIFY_SKIP missing_notify_exit.py')
        return False, 'missing_notify_exit.py'
    cmd = [sys.executable, str(NOTIFY), '--task', TASK, '--result', result, '--path', str(path), '--dispatcher', DISPATCHER]
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60)
        out = ((cp.stdout or '') + (cp.stderr or '')).strip().replace('\n', ' ')
        out = re.sub(r'https?://\S+', '[url]', out)
        logfn(f'NOTIFY rc={cp.returncode} out={out[:300]}')
        return cp.returncode == 0, f'rc={cp.returncode}'
    except Exception as e:
        logfn('NOTIFY_FAIL ' + type(e).__name__ + ':' + str(e)[:200])
        return False, str(e)[:200]

def main():
    a = argparse.ArgumentParser()
    a.add_argument('--model', required=True)
    a.add_argument('--effort', required=True)
    a.add_argument('--tier', required=True)
    a.add_argument('--codex', required=True)
    a.add_argument('--workdir', required=True)
    a.add_argument('--repo', required=True)
    v = a.parse_args()

    r = P(v.workdir).resolve()
    repo = P(v.repo).resolve()
    os.chdir(r)
    logs = r / 'logs'
    logs.mkdir(exist_ok=True)
    (r / 'out').mkdir(exist_ok=True)
    (r / 'audit-out').mkdir(exist_ok=True)
    logp = logs / 'runner.log'
    lock = r / 'RUNNING.lock'
    started_ts = time.time()
    started = now()
    session = 'pending'
    child = None
    header = None
    owned = False
    stop_hb = threading.Event()
    notify_done = False

    def L(t):
        with logp.open('a', encoding='utf-8') as f:
            f.write(now() + ' ' + t + '\n')

    def lock_payload(state, extra=None):
        d = dict(
            task=TASK, session=session, started=started, stage=STAGE,
            machine=MACHINE, machineId=MID, hop=HOP, state=state,
            pid=os.getpid(),
            codex_pid=(child.pid if child and child.poll() is None else None),
            heartbeat=now(), model=v.model, effort=v.effort, tier=v.tier,
            workdir=str(r), repo=str(repo),
            note='prompt=image-original-only; no push from dispatcher',
        )
        if extra:
            d.update(extra)
        return d

    def lockwrite(state, extra=None):
        put(lock, lock_payload(state, extra))
        put(logs / 'PROGRESS.json', dict(state=state, session=session, pid=os.getpid(), heartbeat=now(), header_ok=bool(header), workdir=str(r)))

    def write_status_note(line):
        sp = r / 'STATUS.md'
        prev = sp.read_text(encoding='utf-8') if sp.exists() else ''
        sp.write_text(prev + f'\n\n## runner {now()}\n{line}\n', encoding='utf-8')

    def ask_is_real(ask_path):
        try:
            data = json.loads(P(ask_path).read_text(encoding='utf-8'))
        except Exception:
            return False
        if not isinstance(data, dict):
            return False
        if data.get('note') == 'detected_from_output' and not (data.get('question') or data.get('options') or data.get('prompt')):
            return False
        return bool(data.get('question') or data.get('options') or data.get('asks') or (data.get('type') == 'ask'))

    def detect_ask(text):
        ask = r / 'out' / f'ASK_{STAGE}.json'
        if ask.exists() and ask_is_real(ask):
            return ask
        for m in re.finditer(r'```ask\s*\n(\{[\s\S]*?\})\s*\n```', text or '', re.I):
            try:
                data = json.loads(m.group(1))
            except Exception:
                continue
            if isinstance(data, dict) and (data.get('question') or data.get('options') or data.get('asks')):
                put(ask, data)
                return ask
        return None

    def collect_evidence():
        evidence = []
        candidates = []
        for base in [r / 'audit-out', r / 'out', repo / 'audit-out']:
            if not base.exists():
                continue
            for pat in ['**/REPORT*.md', '**/SCORECARD*.md', '**/scorecard*.md', '**/INVENTORY*.*', '**/AUDIT*.md']:
                candidates.extend(base.glob(pat))
        for rel in ['REPORT.md', 'SCORECARD.md', 'STATUS.md']:
            for base in (r, repo):
                fp = base / rel
                if fp.exists():
                    candidates.append(fp)
        seen = set()
        for fp in candidates:
            try:
                fp = fp.resolve()
            except Exception:
                continue
            if fp in seen or not fp.is_file():
                continue
            sfp = str(fp)
            if 'prev_run_' in sfp:
                continue
            # skip historical repo run artifacts
            parts = set(P(sfp).parts)
            if 'runs' in parts and 'issue-memory' in parts:
                continue
            if fp.stat().st_mtime < started_ts - 5:
                continue
            seen.add(fp)
            evidence.append({'check': fp.name, 'path': str(fp), 'sha256': sha(fp)})
        for hp in [r / 'HEADER.json', logs / 'HEADER.json']:
            if hp.exists():
                evidence.append({'check': 'HEADER', 'path': str(hp), 'sha256': sha(hp)})
                break
        return evidence

    def finish(result, reason, extra=None):
        nonlocal notify_done
        exit_path = r / 'out' / f'EXIT_{STAGE}.json'
        exit_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {}
        if exit_path.exists():
            try:
                payload = json.loads(exit_path.read_text(encoding='utf-8'))
            except Exception as e:
                payload = dict(parse_error=str(e))
        errors = []
        evidence = payload.get('evidence') if isinstance(payload, dict) else None
        ask_path = r / 'out' / f'ASK_{STAGE}.json'
        if ask_path.exists() and ask_is_real(ask_path) and result == 'PASS':
            errors.append('unresolved_ask')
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
                    if sha(pp) != e.get('sha256'):
                        errors.append('sha:' + str(path))
                    if pp.stat().st_mtime < started_ts - 5:
                        errors.append('stale:' + str(path))
        d = dict(
            result=('FAIL' if errors else result), session=session, stage=STAGE, reason=reason,
            runner_pid=os.getpid(), finished=now(), validation_errors=errors,
            evidence=evidence or [], repo=str(repo), repo_sha=REPO_EXPECT,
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
        (logs / f'EXIT_runner_{STAGE}.flag').write_text(d['result'] + ' ' + reason + ' ' + now() + '\n', encoding='utf-8')
        if owned:
            lockwrite('completed' if d['result'] == 'PASS' else 'failed')
        L('EXIT ' + d['result'] + ' ' + reason + (' errors=' + ','.join(errors) if errors else ''))
        if not notify_done:
            ok, info = call_notify(d['result'], exit_path, L)
            notify_done = True
            if not ok:
                write_status_note('通知失败、改走截止兜底；notify_info=' + info)
        stop_hb.set()

    def finish_ask(ask_path):
        nonlocal notify_done
        L('ASK ' + str(ask_path))
        if owned:
            lockwrite('waiting_ask', extra={'ask_path': str(ask_path)})
        write_status_note('runner 检出 ASK，锁改 waiting_ask：' + str(ask_path))
        if not notify_done:
            ok, info = call_notify('ASK', ask_path, L)
            notify_done = True
            if not ok:
                write_status_note('通知失败、改走截止兜底；notify_info=' + info)
        stop_hb.set()

    try:
        if v.tier.lower() == 'priority' or 'priority' in ' '.join(sys.argv).lower():
            raise RuntimeError('reject_priority')
        if v.model != 'gpt-6.2-astra' or v.effort != 'ultra' or v.tier != 'default':
            raise RuntimeError('reject_wrong_tier_settings:' + v.model + '/' + v.effort + '/' + v.tier)

        exe = P(v.codex)
        exe_s = str(exe)
        for pref in FORBIDDEN_EXE_PREFIXES:
            if exe_s.lower().startswith(pref.lower()):
                raise RuntimeError('codex_exe_is_forbidden_app_binary:' + exe_s)
        if not exe.exists():
            raise RuntimeError('codex_exact_binary_missing:' + exe_s)
        if lock.exists():
            raise FileExistsError('existing_RUNNING.lock')
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
        owned = True
        lockwrite('running')

        for rel in ['BRIEF.md', 'PROMPT.md', 'TASK.md']:
            if not (r / rel).exists():
                # BRIEF/TASK optional for Codex stdin; PROMPT required
                if rel == 'PROMPT.md':
                    raise RuntimeError('missing:PROMPT.md')
        if not repo.exists():
            raise RuntimeError('repo_missing:' + str(repo))
        head = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
        if head != REPO_EXPECT:
            raise RuntimeError('repo_head_mismatch:' + head)
        if str(repo).lower().startswith(r'd:\orca'.lower()):
            raise RuntimeError('refuse_orca_path_as_audit_repo')

        L('NOTIFY_PATH_OK ' + str(NOTIFY) if NOTIFY.exists() else 'WARN notify_exit_missing')
        exit_path = r / 'out' / f'EXIT_{STAGE}.json'
        if exit_path.exists():
            os.rename(exit_path, r / 'out' / f'prev_EXIT_{STAGE}.json')
            L('renamed existing EXIT -> prev_EXIT')

        models_cache = P.home() / '.codex' / 'models_cache.json'
        if not models_cache.exists():
            raise RuntimeError('models_cache_missing')
        models = json.loads(models_cache.read_text(encoding='utf-8'))
        selected = []
        for m in models.get('models', []):
            if m.get('slug') != v.model:
                continue
            levels = m.get('supported_reasoning_levels') or []
            names_levels = [(x.get('effort') if isinstance(x, dict) else x) for x in levels]
            if v.effort in names_levels:
                selected.append(m)
        if not selected:
            raise RuntimeError('model_effort_unavailable:' + v.model + '/' + v.effort)
        put(logs / 'MODEL_AVAILABILITY.json', dict(checked=now(), model=v.model, effort=v.effort, tier=v.tier, supported_reasoning_levels=selected[0].get('supported_reasoning_levels'), codex_exe=str(exe)))
        L('PREFLIGHT ok model=' + v.model + ' effort=' + v.effort + ' tier=' + v.tier + ' head=' + head)

        def hb_loop():
            while not stop_hb.wait(60):
                if owned:
                    lockwrite('running')
        threading.Thread(target=hb_loop, daemon=True).start()

        env = os.environ.copy()
        env['PYTHONUTF8'] = '1'
        env['PYTHONIOENCODING'] = 'utf-8'

        for attempt in range(1, 7):
            err = logs / f'codex_{attempt}.err.log'
            out = logs / f'codex_{attempt}.out.log'
            last = logs / f'last_{attempt}.md'
            cmd = [
                str(exe), 'exec',
                '--skip-git-repo-check',
                '-s', 'danger-full-access',
                '-m', v.model,
                '-c', f'model_reasoning_effort="{v.effort}"',
                '-c', f'service_tier="{v.tier}"',
                '-c', 'approval_policy="never"',
                '-C', str(repo),
                '--add-dir', str(r),
                '--color', 'never',
                '-o', str(last),
                '-',
            ]
            put(logs / 'LAUNCH.json', dict(command=cmd, attempt=attempt, runner_pid=os.getpid(), time=now(), prompt_sha256=sha(r / 'PROMPT.md'), sandbox='danger-full-access', hop=HOP, stage=STAGE, repo=str(repo)))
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
                child = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=outf, stderr=subprocess.PIPE, cwd=str(repo), text=True, encoding='utf-8', errors='replace', env=env)
                (logs / 'codex.pid').write_text(str(child.pid), encoding='utf-8')
                lockwrite('running')
                L(f'CHILD pid={child.pid} attempt={attempt}')
                t = threading.Thread(target=drain, args=(child.stderr,), daemon=True)
                t.start()
                child.stdin.write((r / 'PROMPT.md').read_text(encoding='utf-8'))
                child.stdin.close()
                header_limit = time.time() + 180
                while not event.wait(0.2) and child.poll() is None and time.time() < header_limit:
                    pass
                if event.is_set():
                    session = fields['session id']
                    if fields['model'] != v.model or fields['reasoning effort'] != v.effort:
                        child.terminate()
                        try:
                            child.wait(timeout=15)
                        except Exception:
                            child.kill()
                        raise RuntimeError('header_settings_mismatch:' + json.dumps(fields, ensure_ascii=False))
                    if 'service tier' in fields and fields['service tier'] != v.tier:
                        child.terminate()
                        try:
                            child.wait(timeout=15)
                        except Exception:
                            child.kill()
                        raise RuntimeError('header_tier_mismatch:' + json.dumps(fields, ensure_ascii=False))
                    htime = datetime.datetime.now(TZ)
                    deadline = htime + datetime.timedelta(minutes=90)
                    header = dict(
                        model=fields['model'], reasoning_effort=fields['reasoning effort'],
                        service_tier=v.tier, service_tier_header=fields.get('service tier'),
                        session_id=session, header_ok_time=htime.isoformat(timespec='seconds'),
                        deadline_time=deadline.isoformat(timespec='seconds'), timezone='Asia/Shanghai',
                        runner_pid=os.getpid(), codex_pid=child.pid, workdir=str(r), repo=str(repo),
                        repo_sha=head, machine=MACHINE, machineId=MID,
                        sandbox=fields.get('sandbox') or 'danger-full-access', attempt=attempt,
                        hop=HOP, stage=STAGE, result='HEADER_OK',
                        prompt_sha256=sha(r / 'PROMPT.md'),
                        codex_exe=str(exe),
                    )
                    put(logs / 'HEADER.json', header)
                    put(r / 'HEADER.json', header)
                    (logs / 'HEADER_OK.flag').write_text('HEADER_OK ' + now() + '\n', encoding='utf-8')
                    lockwrite('running', extra={'session': session, 'deadline': deadline.isoformat(timespec='seconds')})
                    write_status_note(f'HEADER_OK model={fields["model"]} effort={fields["reasoning effort"]} session={session} deadline={deadline.isoformat(timespec="seconds")} Asia/Shanghai')
                    L('HEADER_OK ' + json.dumps(header, ensure_ascii=False))
                else:
                    if child.poll() is None:
                        child.terminate()
                        try:
                            child.wait(timeout=15)
                        except Exception:
                            child.kill()
                        raise RuntimeError('header_timeout_no_fields:' + json.dumps(fields, ensure_ascii=False))
                rc = child.wait()
                t.join(timeout=5)
            text = ''.join(buffer) + '\n'
            try:
                text += out.read_text(encoding='utf-8', errors='replace')
            except Exception:
                pass
            try:
                if last.exists():
                    text += '\n' + last.read_text(encoding='utf-8', errors='replace')
            except Exception:
                pass
            L(f'CODEX_EXIT rc={rc} attempt={attempt}')
            exit_exists = (r / 'out' / f'EXIT_{STAGE}.json').exists()
            ask = detect_ask(text)
            if ask is not None and not exit_exists and (rc == 0 or ask.exists()):
                finish_ask(ask)
                return
            if rc == 0 and header:
                if ask is not None and not exit_exists:
                    finish_ask(ask)
                    return
                if not exit_exists:
                    evidence = collect_evidence()
                    if last.exists():
                        evidence.append({'check': 'codex_last_output', 'path': str(last), 'sha256': sha(last)})
                    put(exit_path, dict(result=('PASS' if evidence else 'FAIL'), session=session, stage=STAGE, evidence=evidence, note='synthesized_by_runner_after_pure_prompt_session'))
                    finish('PASS' if evidence else 'FAIL', 'codex_exit_0_synthesized_EXIT')
                else:
                    finish('PASS', 'codex_exit_0')
                return
            if re.search(r'capacity|overloaded|429|rate.?limit|usage.?limit|busy|saturated', text, re.I) and attempt < 6:
                L('CAPACITY same_settings retry_in_600s attempt=' + str(attempt))
                lockwrite('running', extra={'capacity_retry': attempt + 1})
                put(logs / 'CAPACITY_RETRY.json', dict(attempt=attempt, next=attempt + 1, wait_s=600, at=now()))
                stop_hb.wait(600)
                continue
            raise RuntimeError('nonzero_or_missing_output_rc_' + str(rc) + ' attempt=' + str(attempt))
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

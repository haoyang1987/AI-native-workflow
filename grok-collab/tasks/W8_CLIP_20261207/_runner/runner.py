#!/usr/bin/env python3
"""W8_CLIP_20261207 desc_rest21 runner on company PC.
档位/速度只从启动参数读；开新会话，不 resume；EXIT/ASK 后调用本机 notify_exit.py。
"""
import argparse, datetime, hashlib, json, os, pathlib, re, subprocess, sys, threading, time, traceback

P = pathlib.Path
TZ = datetime.timezone(datetime.timedelta(hours=8))
STAGE = 'desc_rest21'
TASK = 'W8_CLIP_20261207'
MACHINE = 'BJQJPC-0853'
MID = 'd812de87-cbd5-4df2-999c-d02ba6616ca1'
DISPATCHER = 'AI应用专家'
HOP = 1
BRIEF_DEADLINE = datetime.datetime(2026, 12, 7, 16, 30, tzinfo=TZ)
# 预估起点约 15:00；晚于起点+15分钟则改 HEADER_OK+90
HEADER_LATE_CUTOFF = datetime.datetime(2026, 12, 7, 15, 15, tzinfo=TZ)
NOTIFY = P(os.path.expanduser(r'~\.config\codex-dispatch\notify_exit.py'))
PREFERRED_CODEX = [
    r'C:\Program Files\WindowsApps\OpenAI.Codex_26.1201.5006.0_x64__2p2nqsd0c76g0\app\resources\codex.exe',
    r'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe',
]
FORBIDDEN_EXE_PREFIXES = (
    r'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
    r'C:\Users\Administrator\.local\bin',
)
REST21_IDS = [
    '106_1', '106_2', '106_3',
    '108_1', '108_2', '108_3',
    '109_1', '109_2', '109_3',
    '110_1', '110_2', '110_3',
    '111_1', '111_2', '111_3',
    '112_1', '112_2', '112_3',
    '113_1', '113_2', '113_3',
]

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
    """Invoke local notify_exit.py once. Never log secrets/URL."""
    if not NOTIFY.exists():
        logfn('NOTIFY_SKIP missing_notify_exit.py')
        return False, 'missing_notify_exit.py'
    cmd = [
        sys.executable, str(NOTIFY),
        '--task', TASK,
        '--result', result,
        '--path', str(path),
        '--dispatcher', DISPATCHER,
    ]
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
    a.add_argument('--box-lock', default='', help='optional path on box mirrored via network; unused on PC')
    v = a.parse_args()

    r = P(v.workdir).resolve()
    os.chdir(r)
    logs = r / 'logs'
    logs.mkdir(exist_ok=True)
    logp = logs / 'runner.log'
    lock = r / 'RUNNING.lock'
    box_lock = P(v.box_lock) if v.box_lock else None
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
            note='新会话，不 resume；EXIT/ASK 后 notify_exit',
        )
        if extra:
            d.update(extra)
        return d

    def lockwrite(state, extra=None):
        d = lock_payload(state, extra)
        put(lock, d)
        put(logs / 'PROGRESS.json', dict(
            state=state, session=session, pid=os.getpid(),
            heartbeat=now(), header_ok=bool(header), workdir=str(r)
        ))
        if box_lock:
            try:
                put(box_lock, d)
            except Exception as e:
                L('box_lock_write_fail ' + str(e)[:200])

    def write_status_note(line):
        sp = r / 'STATUS.md'
        try:
            prev = sp.read_text(encoding='utf-8') if sp.exists() else ''
        except Exception:
            prev = ''
        stamp = now()
        block = f'\n\n## runner {stamp}\n{line}\n'
        sp.write_text(prev + block, encoding='utf-8')

    def ask_is_real(ask_path):
        try:
            data = json.loads(P(ask_path).read_text(encoding='utf-8'))
        except Exception:
            return False
        if not isinstance(data, dict):
            return False
        if data.get('note') == 'detected_from_output' and not (data.get('question') or data.get('options') or data.get('prompt')):
            return False
        if data.get('type') == 'ask' and (data.get('question') or data.get('options') or data.get('prompt') or data.get('asks')):
            return True
        # Codex may write ASK without type if it has question body
        if data.get('question') or data.get('options') or data.get('asks'):
            return True
        return False

    def detect_ask(text):
        """Only accept a real ASK file with question/options.
        Do NOT materialize ASK from loose filename mentions or prompt text
        (previous stage false-positive: ASK_desc_priority9 / ```ask in prompt).
        """
        ask = r / 'out' / f'ASK_{STAGE}.json'
        if ask.exists() and ask_is_real(ask):
            return ask
        if ask.exists() and not ask_is_real(ask):
            L('ASK_IGNORE non_real_or_empty_shell ' + str(ask))
            return None
        # Only accept a fenced ask JSON that actually contains a question
        for m in re.finditer(r'```ask\s*\n(\{[\s\S]*?\})\s*\n```', text or '', re.I):
            try:
                data = json.loads(m.group(1))
            except Exception:
                continue
            if isinstance(data, dict) and data.get('type') == 'ask' and (
                data.get('question') or data.get('options') or data.get('prompt') or data.get('asks')
            ):
                put(ask, data)
                return ask
        return None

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
                    actual = sha(pp)
                    if actual != e.get('sha256'):
                        errors.append('sha:' + str(path))
                    if pp.stat().st_mtime < started_ts - 5:
                        errors.append('stale:' + str(path))
            if isinstance(payload, dict):
                st = payload.get('stage')
                if st not in (None, STAGE) and st != STAGE:
                    errors.append('stage_mismatch')
        d = dict(
            result=('FAIL' if errors else result),
            session=session,
            stage=STAGE,
            reason=reason,
            runner_pid=os.getpid(),
            finished=now(),
            validation_errors=errors,
            evidence=evidence or [],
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

        exe = P(v.codex)
        exe_s = str(exe)
        for pref in FORBIDDEN_EXE_PREFIXES:
            if exe_s.lower().startswith(pref.lower()):
                raise RuntimeError('codex_exe_is_forbidden_app_binary:' + exe_s)
        if not exe.exists():
            raise RuntimeError('codex_exact_binary_missing:' + exe_s)

        # Exclusive lock in workdir
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
        owned = True
        lockwrite('running')

        # Preflight expected inputs
        expected = {
            'BRIEF.md': None,
            'PROMPT.md': None,
            'raw/download_20261207.md': '0cfd0a2ccb05ce445fba078dd326bfb889e169f94e7194447b6a09097b77b2fe',
            'raw/vids_540_priority9.zip': 'b6f6f07580b75f6985f19126da17deccb523e0c688ecda5641b56da6a2e76d68',
            'raw/vids_540_rest21.zip': '6edcef6ae035982d252270e6ea78fa8a694e865d9f85e45eec51704a676981e8',
            'rules/AGENTS_SECTION6.md': None,
            'rules/CODEX_DISPATCH_SKILL.md': None,
        }
        bad = []
        for rel, digest in expected.items():
            fp = r / rel
            if not fp.exists():
                bad.append('missing:' + rel)
            elif digest and sha(fp) != digest:
                bad.append('sha:' + rel)
        if bad:
            raise RuntimeError('preflight_sha_mismatch:' + ','.join(bad))

        # Ensure rest21 extracted with expected ids present
        rest = r / 'raw' / 'vids_540_rest21'
        if not rest.exists():
            raise RuntimeError('rest21_not_extracted')
        mp4s = list(rest.glob('*.mp4'))
        if len(mp4s) < 21:
            raise RuntimeError('rest21_mp4_count_' + str(len(mp4s)))
        names = {p.name for p in mp4s}
        missing_ids = []
        for vid in REST21_IDS:
            if not any(n.startswith(vid + '_') or n == vid + '.mp4' for n in names):
                missing_ids.append(vid)
        if missing_ids:
            raise RuntimeError('rest21_missing_ids:' + ','.join(missing_ids))

        # Do not require re-touching priority9, but warn if wiped
        pri = r / 'raw' / 'vids_540_priority9'
        if not pri.exists() or not any(pri.glob('*.mp4')):
            L('WARN priority9_dir_empty_but_continuing_rest21')

        if not NOTIFY.exists():
            raise RuntimeError('notify_exit_missing:' + str(NOTIFY))
        L('NOTIFY_PATH_OK ' + str(NOTIFY))

        exit_path = r / 'out' / f'EXIT_{STAGE}.json'
        if exit_path.exists():
            prev = r / 'out' / f'prev_EXIT_{STAGE}.json'
            os.rename(exit_path, prev)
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
        put(logs / 'MODEL_AVAILABILITY.json', dict(
            checked=now(), model=v.model, effort=v.effort, tier=v.tier,
            supported_reasoning_levels=selected[0].get('supported_reasoning_levels'),
            codex_exe=str(exe),
        ))
        L('PREFLIGHT ok model=' + v.model + ' effort=' + v.effort + ' tier=' + v.tier)

        def hb_loop():
            while not stop_hb.wait(600):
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
                runner_sha256=sha(P(__file__)),
                sandbox='danger-full-access',
                reason='本地视频观看/逐段核对需要 ffmpeg 等；C14 禁止上传发布；不开 priority',
                notify_exit_present=True,
                hop=HOP,
                stage=STAGE,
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
                    if htime > HEADER_LATE_CUTOFF:
                        deadline = htime + datetime.timedelta(minutes=90)
                    else:
                        deadline = BRIEF_DEADLINE
                    header = dict(
                        model=fields['model'],
                        reasoning_effort=fields['reasoning effort'],
                        service_tier=v.tier,
                        service_tier_header=fields.get('service tier'),
                        service_tier_evidence='explicit CLI override; --ignore-user-config; no priority',
                        session_id=session,
                        header_ok_time=htime.isoformat(timespec='seconds'),
                        deadline_time=deadline.isoformat(timespec='seconds'),
                        brief_deadline=BRIEF_DEADLINE.isoformat(timespec='seconds'),
                        timezone='Asia/Shanghai',
                        runner_pid=os.getpid(),
                        codex_pid=child.pid,
                        workdir=str(r),
                        machine=MACHINE,
                        machineId=MID,
                        sandbox=fields.get('sandbox') or 'danger-full-access',
                        attempt=attempt,
                        hop=HOP,
                        stage=STAGE,
                    )
                    put(r / 'HEADER.json', header)
                    put(logs / 'HEADER.json', header)
                    (logs / 'HEADER_OK.flag').write_text(
                        'HEADER_OK ' + session + ' ' + htime.isoformat(timespec='seconds') + '\n',
                        encoding='utf-8'
                    )
                    write_status_note(
                        f'HEADER_OK session={session} model={fields["model"]} effort={fields["reasoning effort"]} '
                        f'tier={v.tier}；实际截止 {deadline.strftime("%Y-%m-%d %H:%M:%S")} Asia/Shanghai'
                    )
                    lockwrite('running', extra={
                        'header_ok_time': header['header_ok_time'],
                        'deadline': header['deadline_time'],
                    })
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
                    try:
                        child.wait(timeout=15)
                    except Exception:
                        child.kill()
                    raise RuntimeError('header_timeout_180s:' + ''.join(buffer)[-2000:])
                t.join(timeout=3)

            text = ''.join(buffer)
            # Prefer real EXIT validation over false ASK detection
            exit_exists = (r / 'out' / f'EXIT_{STAGE}.json').exists()
            ask = detect_ask(text)
            if ask is not None and not exit_exists and (child.returncode == 0 or ask.exists()):
                finish_ask(ask)
                return
            if child.returncode == 0 and header:
                if exit_exists:
                    finish('PASS', 'codex_exit_0')
                else:
                    # If a real ASK exists without EXIT, treat as ask
                    if ask is not None:
                        finish_ask(ask)
                    else:
                        finish('FAIL', 'codex_exit_0_missing_EXIT')
                return
            if re.search(r'capacity|overloaded|429|rate.?limit|usage.?limit|busy|saturated', text, re.I) and attempt < 6:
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

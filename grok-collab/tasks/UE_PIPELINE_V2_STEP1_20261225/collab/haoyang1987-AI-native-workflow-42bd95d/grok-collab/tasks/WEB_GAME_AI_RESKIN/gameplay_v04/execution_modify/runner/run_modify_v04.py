import pathlib, sys, os, subprocess, json, hashlib, datetime, time, re, traceback, argparse, zipfile

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'runner'
EV = W / 'evidence_v04'
EV.mkdir(exist_ok=True)
TZ = datetime.timezone(datetime.timedelta(hours=8))
start_mono = time.time()
started_iso = datetime.datetime.now(TZ).isoformat(timespec='seconds')
hdr = None
child = None
done = False
MODEL = EFFORT = TIER = None
MID = 'd812de87-cbd5-4df2-999c-d02ba6616ca1'
MACHINE = 'BJQJPC-0853'
OFFICIAL = r'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
SANDBOX_SERVICE = 'codex-windows-sandbox-service.exe'
STAGE = 'MODIFY_V04'
FORBIDDEN_SESSION_PREFIXES = (
    '01a21712',
    '01a2132e',
    '01a21690',
    '01a21183',
)
FROZEN_STATIC = {
    'APPROVAL.json': 'c02eaa5e30f12f7e01aafccda3fa068e0e7a0320831e17441bbbdf273045c191',
    'PROMPT.md': '4b1d7a7b65a85a203b5b102314027ac105c5871145504a5d8c4fc3a808527089',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/PROPORTION_REPORT.md': '8e1661b7934c1ee307b9502d5071e4a371c1c43b2f7ba920450faa24e6b82877',
    'inputs/MEASUREMENTS.json': '28dcc98fb125f1b4fab8737e58dfeaa5beeeffb3010162f1a9537e5a6587048d',
    'WEB_GAME_AI_RESKIN_006_v0.3_app.zip': 'd848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899',
}
BRIEF_PRE_DEADLINE_SHA = 'b0df5b30e3776ecf2f580dff503bccf0a0fd61350afeba9ca60f4fff406cdb24'
CONFIG_PRE_MODIFY_SHA = '82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed'
FORBIDDEN_WRITE_DIRS = [
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
]
OUT_LOG = R / 'codex_modify_v04.out.jsonl'
ERR_LOG = R / 'codex_modify_v04.err.log'
PID_FILE = R / 'codex_modify_v04.pid'
LAST_MSG = R / 'last_message_modify_v04.md'
RUN_LOG = R / 'runner_modify_v04.log'
PROMPT = W / 'PROMPT.md'
brief_deadline_appended = False


def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def write(p, d):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_suffix(p.suffix + '.tmp')
    q.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(q, p)


def log(t):
    with RUN_LOG.open('a', encoding='utf-8') as f:
        f.write(now() + ' ' + t + '\n')


def lock_payload(state='running'):
    return {
        'state': state,
        'pid': os.getpid(),
        'codex_pid': child.pid if child else None,
        'session': hdr['session_id'] if hdr else None,
        'started': started_iso,
        'heartbeat': now(),
        'hop': 1,
        'stage': STAGE,
        'machine': MACHINE,
        'machineId': MID,
        'workdir': str(W),
        'model': MODEL,
        'effort': EFFORT,
        'tier': TIER,
        'header_ok': hdr['header_ok_time'] if hdr else None,
        'deadline': hdr['deadline_time'] if hdr else None,
        'note': 'MODIFY_V04 workdir lock only. Must not touch box RUNNING.lock (VERIFY_MAC) or Mac verify dirs.',
    }


def lock(state='running'):
    payload = lock_payload(state)
    write(W / 'RUNNING.lock', payload)
    write(W / 'RUNNING_V04.lock', payload)


def terminate_own():
    if child and child.poll() is None:
        subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True)


def fail_exit(reason):
    d = {'result': 'FAIL', 'stage': STAGE, 'session': hdr['session_id'] if hdr else None, 'reason': reason, 'evidence': []}
    write(W / 'EXIT_MODIFY_V04.json', d)
    return d


def frozen_static_ok():
    errors = []
    for name, want in FROZEN_STATIC.items():
        fp = W / name
        if not fp.is_file():
            errors.append('frozen_missing:' + name)
            continue
        got = sha(fp)
        if got != want:
            errors.append('frozen_sha_changed:' + name + ':' + got)
    return errors


def workspace_has_write(profile, workdir):
    if not isinstance(profile, dict):
        return False
    entries = ((profile.get('file_system') or {}).get('entries') or [])
    work = str(workdir).replace('/', '\\').lower()
    for ent in entries:
        if ent.get('access') != 'write':
            continue
        path = ent.get('path') or {}
        if path.get('type') == 'path':
            p = str(path.get('path') or '').replace('/', '\\').lower()
            if p == work or work.startswith(p.rstrip('\\') + '\\') or p == work.rstrip('\\'):
                return True
    return False


def header_block_reason(h):
    sb = h.get('sandbox') or {}
    st = sb.get('type') if isinstance(sb, dict) else sb
    perm = h.get('permission_profile') or {}
    if st == 'read-only':
        return 'HEADER_SANDBOX_STILL_READ_ONLY'
    if st == 'danger-full-access':
        return 'HEADER_SANDBOX_DANGER_FULL_ACCESS_FORBIDDEN'
    if st != 'workspace-write':
        return 'HEADER_SANDBOX_UNEXPECTED:' + str(st)
    if perm.get('type') == 'managed' and not workspace_has_write(perm, W):
        return 'HEADER_MANAGED_PROFILE_NO_WORKSPACE_WRITE'
    if h.get('service_tier') != 'default' or h.get('service_tier_rollout') != 'default':
        return 'HEADER_TIER_NOT_DEFAULT'
    sid = str(h.get('session_id') or '')
    for pref in FORBIDDEN_SESSION_PREFIXES:
        if sid.startswith(pref):
            return 'HEADER_FORBIDDEN_OLD_SESSION:' + sid
    if h.get('new_session_not_resume') is not True:
        return 'HEADER_NOT_CONFIRMED_NEW_SESSION'
    return None


def is_real_createprocess_rejection(text):
    if not text:
        return False
    if re.search(r'exec_command failed:\s*CreateProcess\s*\{', text) and re.search(r'rejected', text, re.I):
        return True
    if re.search(r'codex_core::tools::router:.*CreateProcess', text) and re.search(r'rejected', text, re.I):
        return True
    if re.search(r'CreateProcess\s*\{[^}]*Rejected\(', text) and re.search(r'rejected:', text, re.I):
        return True
    return False


def real_policy_block():
    hits = []
    if ERR_LOG.exists() and ERR_LOG.stat().st_size > 0:
        err = ERR_LOG.read_text(encoding='utf-8', errors='replace')
        for line in err.splitlines():
            if is_real_createprocess_rejection(line):
                hits.append({'source': str(ERR_LOG), 'line': line})
    if OUT_LOG.exists() and OUT_LOG.stat().st_size > 0:
        for ln in OUT_LOG.read_text(encoding='utf-8', errors='replace').splitlines():
            try:
                d = json.loads(ln)
            except Exception:
                continue
            item = d.get('item') if isinstance(d.get('item'), dict) else None
            if d.get('type') == 'item.completed' and item and item.get('type') == 'command_execution':
                code = item.get('exit_code')
                if code == 0:
                    continue
                blob = json.dumps(item, ensure_ascii=False)
                if is_real_createprocess_rejection(blob):
                    hits.append({'source': 'codex_modify_v04.out.jsonl', 'event': 'command_execution_failed', 'exit_code': code, 'excerpt': blob[:2000]})
    if hdr and hdr.get('rollout_path'):
        rp = pathlib.Path(hdr['rollout_path'])
        if rp.is_file():
            for ln in rp.read_text(encoding='utf-8', errors='replace').splitlines():
                try:
                    d = json.loads(ln)
                except Exception:
                    continue
                pl = d.get('payload') if isinstance(d.get('payload'), dict) else {}
                typ = pl.get('type') or d.get('type')
                if typ == 'custom_tool_call_output':
                    out = pl.get('output')
                    blob = json.dumps(out, ensure_ascii=False) if not isinstance(out, str) else out
                    if re.search(r'Script completed', blob) and not re.search(r'"status"\s*:\s*"rejected"', blob):
                        continue
                    if is_real_createprocess_rejection(blob) and re.search(r'"status"\s*:\s*"rejected"', blob):
                        hits.append({'source': str(rp), 'event': 'custom_tool_call_output_rejected', 'excerpt': blob[:2000]})
                if typ == 'item_completed':
                    item = pl.get('item') or {}
                    if item.get('type') in ('CommandExecution', 'command_execution'):
                        code = item.get('exit_code')
                        if code == 0:
                            continue
                        blob = json.dumps(item, ensure_ascii=False)
                        if is_real_createprocess_rejection(blob):
                            hits.append({'source': str(rp), 'event': 'CommandExecution_failed', 'exit_code': code, 'excerpt': blob[:2000]})
    return hits


def extract_header():
    sid = None
    if not OUT_LOG.exists():
        return None
    for ln in OUT_LOG.read_text(encoding='utf-8', errors='replace').splitlines():
        try:
            d = json.loads(ln)
        except Exception:
            continue
        if d.get('type') == 'thread.started':
            sid = d.get('thread_id')
            break
        if d.get('type') == 'thread.resumed' or d.get('type') == 'session.resumed':
            raise RuntimeError('HEADER_LOOKS_LIKE_RESUME:' + json.dumps(d, ensure_ascii=False)[:500])
    if not sid:
        return None
    for pref in FORBIDDEN_SESSION_PREFIXES:
        if str(sid).startswith(pref):
            raise RuntimeError('HEADER_FORBIDDEN_OLD_SESSION:' + str(sid))
    dates = {datetime.datetime.now(TZ).strftime('%Y/%m/%d'), datetime.datetime.now(datetime.timezone.utc).strftime('%Y/%m/%d')}
    for date in dates:
        folder = pathlib.Path.home() / '.codex/sessions' / date
        if not folder.is_dir():
            continue
        for rp in folder.glob('*' + sid + '*.jsonl'):
            meta = tc = ts = None
            for ln in rp.read_text(encoding='utf-8', errors='replace').splitlines():
                try:
                    d = json.loads(ln)
                except Exception:
                    continue
                if d.get('type') == 'session_meta' and not meta:
                    meta = d
                if d.get('type') == 'turn_context' and not tc:
                    tc = d
                pl = d.get('payload') if isinstance(d.get('payload'), dict) else {}
                if d.get('type') == 'event_msg' and pl.get('type') == 'thread_settings_applied' and not ts:
                    ts = d
            if not tc:
                continue
            payload = tc['payload']
            settings = ((ts or {}).get('payload') or {}).get('thread_settings') or {}
            m = payload.get('model')
            e = payload.get('effort') or payload.get('collaboration_mode', {}).get('settings', {}).get('reasoning_effort')
            if m != MODEL or e != EFFORT:
                raise RuntimeError('HEADER_MODEL_EFFORT_MISMATCH:' + str((m, e)))
            actual_tier = settings.get('service_tier') or payload.get('service_tier')
            if not actual_tier:
                raise RuntimeError('HEADER_TIER_MISSING')
            if actual_tier != TIER or actual_tier == 'priority' or str(actual_tier).lower().startswith('priority'):
                raise RuntimeError('HEADER_TIER_MISMATCH:' + str(actual_tier))
            t = datetime.datetime.now(TZ)
            deadline = t + datetime.timedelta(minutes=90)
            source_ts = (meta or tc).get('timestamp')
            source_sh = datetime.datetime.fromisoformat(source_ts.replace('Z', '+00:00')).astimezone(TZ).isoformat() if source_ts else None
            h = {
                'stage': STAGE,
                'header_ok_time': t.isoformat(timespec='seconds'),
                'deadline_time': deadline.isoformat(timespec='seconds'),
                'timezone': 'Asia/Shanghai',
                'model': m,
                'reasoning_effort': e,
                'service_tier': TIER,
                'service_tier_rollout': actual_tier,
                'service_tier_evidence': 'explicit CLI override service_tier=default; no priority flag; --ignore-user-config plus windows.sandbox=elevated; thread_settings_applied.service_tier verified',
                'session_id': sid,
                'runner_pid': os.getpid(),
                'codex_pid': child.pid,
                'workdir': str(W),
                'machineId': MID,
                'sandbox': payload.get('sandbox_policy'),
                'permission_profile': payload.get('permission_profile') or settings.get('permission_profile'),
                'approval_policy': payload.get('approval_policy') or settings.get('approval_policy'),
                'cli_version': ((meta or {}).get('payload') or {}).get('cli_version'),
                'codex_exe': str(exe),
                'rollout_path': str(rp),
                'session_started_at_shanghai': source_sh,
                'new_session_not_resume': True,
                'not_resume_of': list(FORBIDDEN_SESSION_PREFIXES),
            }
            write(EV / 'HEADER_ROLLOUT_SOURCE.json', {'session_meta': meta, 'turn_context': tc, 'thread_settings_applied': ts})
            return h
    return None


def append_brief_deadline(h):
    global brief_deadline_appended
    if brief_deadline_appended:
        return
    brief = W / 'BRIEF.md'
    text = brief.read_text(encoding='utf-8')
    # Only append a run-deadline line; do not edit any other body.
    if '运行截止：' + h['deadline_time'] in text:
        brief_deadline_appended = True
        return
    if sha(brief) != BRIEF_PRE_DEADLINE_SHA:
        raise RuntimeError('BRIEF_changed_before_deadline_append:' + sha(brief))
    with brief.open('a', encoding='utf-8') as f:
        f.write('\n运行截止：' + h['deadline_time'] + '（北京时间，HEADER_OK+90分钟）。\n')
    brief_deadline_appended = True
    write(W / 'BRIEF_DEADLINE_APPEND.json', {
        'pre_sha256': BRIEF_PRE_DEADLINE_SHA,
        'post_sha256': sha(brief),
        'header_ok_time': h['header_ok_time'],
        'deadline_time': h['deadline_time'],
        'appended_line': '运行截止：' + h['deadline_time'] + '（北京时间，HEADER_OK+90分钟）。',
    })


def validate_exit(code):
    errors = []
    d = None
    if code != 0:
        errors.append('codex_exit_code=' + str(code))
    if not hdr:
        errors.append('HEADER_missing')
    errors.extend(frozen_static_ok())
    try:
        d = json.loads((W / 'EXIT_MODIFY_V04.json').read_text(encoding='utf-8'))
    except Exception:
        errors.append('missing_invalid_EXIT_MODIFY_V04')
    if d:
        if d.get('stage') != STAGE:
            errors.append('wrong_stage')
        if hdr and d.get('session') != hdr['session_id']:
            errors.append('wrong_session')
        if d.get('result') not in ['PASS', 'FAIL']:
            errors.append('wrong_result')
        ev = d.get('evidence') or []
        if not ev:
            errors.append('no_evidence')
        for x in ev:
            try:
                fp = pathlib.Path(x['path'])
                fp = fp if fp.is_absolute() else W / fp
                fp = fp.resolve()
                fp.relative_to(W)
                if fp.name in ('EXIT_MODIFY.json', 'EXIT_VERIFY.json', 'EXIT_VERIFY_MAC.json') and d.get('result') == 'PASS':
                    raise ValueError('must_not_treat_old_exit_as_v04_pass')
                if not fp.is_file():
                    raise ValueError('missing')
                if fp.stat().st_mtime < start_mono - 2:
                    raise ValueError('stale')
                if sha(fp) != x.get('sha256'):
                    raise ValueError('sha_mismatch')
            except Exception as e:
                errors.append('evidence_invalid:' + str(x.get('path')) + ':' + str(e))
        if d.get('result') == 'PASS':
            if not (W / 'STATUS_MODIFY_V04.md').is_file():
                errors.append('missing_required:STATUS_MODIFY_V04.md')
            evpaths = {str(x.get('path', '')).replace('\\', '/') for x in ev}
            if 'STATUS_MODIFY_V04.md' not in evpaths and not any(p.endswith('STATUS_MODIFY_V04.md') for p in evpaths):
                errors.append('required_not_in_exit_evidence:STATUS_MODIFY_V04.md')
            if not any('evidence_v04' in pth for pth in evpaths):
                errors.append('missing_evidence_v04_dir_item')
            if list(W.glob('ASK_*.json')):
                errors.append('unresolved_ASK')
    if not d:
        d = fail_exit(';'.join(errors) if errors else 'missing_EXIT_MODIFY_V04')
    if errors:
        d['original_result'] = d.get('result')
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = errors
    d.setdefault('evidence', [])
    for rel in ['HEADER_MODIFY_V04.json', 'STATUS_MODIFY_V04.md']:
        if (W / rel).is_file() and not any(x.get('path') == rel for x in d['evidence']):
            d['evidence'].append({'check': rel, 'path': rel, 'sha256': sha(W / rel)})
    write(W / 'EXIT_MODIFY_V04.json', d)
    write(R / 'RUNNER_VALIDATION_MODIFY_V04.json', {
        'result': 'FAIL' if errors else 'PASS',
        'codex_result': d.get('result'),
        'time': now(),
        'errors': errors,
        'exit_sha256': sha(W / 'EXIT_MODIFY_V04.json'),
        'session': hdr['session_id'] if hdr else None,
        'frozen_ok': frozen_static_ok(),
    })
    return d


def preflight_app_tree():
    zpath = W / 'WEB_GAME_AI_RESKIN_006_v0.3_app.zip'
    if not zpath.is_file():
        raise RuntimeError('missing_baseline_zip')
    if sha(zpath) != FROZEN_STATIC['WEB_GAME_AI_RESKIN_006_v0.3_app.zip']:
        raise RuntimeError('baseline_zip_sha_mismatch:' + sha(zpath))
    cfg = W / 'app' / 'config.json'
    if not cfg.is_file():
        raise RuntimeError('app_config_missing_before_start_unzip_first')
    if sha(cfg) != CONFIG_PRE_MODIFY_SHA:
        raise RuntimeError('app_config_sha_mismatch_before_modify:' + sha(cfg))
    for bad in FORBIDDEN_WRITE_DIRS:
        if pathlib.Path(bad).resolve() == W.resolve():
            raise RuntimeError('workdir_must_not_be_v03:' + bad)


parser = argparse.ArgumentParser()
parser.add_argument('--model', required=True)
parser.add_argument('--effort', required=True)
parser.add_argument('--tier', required=True)
parser.add_argument('--codex-exe', required=True)
a = parser.parse_args()
MODEL, EFFORT, TIER = a.model, a.effort, a.tier
try:
    if (MODEL, EFFORT, TIER) != ('gpt-6.2-astra', 'ultra', 'default'):
        raise RuntimeError('requested_tier_not_authorized')
    if TIER == 'priority':
        raise RuntimeError('priority_forbidden')
    if (W / 'RUNNING.lock').exists() or (W / 'RUNNING_V04.lock').exists():
        raise RuntimeError('existing_same_task_lock_do_not_take_over')
    exe = pathlib.Path(a.codex_exe)
    if exe.resolve() != pathlib.Path(OFFICIAL).resolve():
        raise RuntimeError('codex_exe_not_official_windowsapps_package:' + str(exe))
    if not exe.is_file():
        raise RuntimeError('codex_exact_binary_missing')
    if not (exe.parent / SANDBOX_SERVICE).is_file():
        raise RuntimeError('official_package_missing_sandbox_service')
    frozen = frozen_static_ok()
    if frozen:
        raise RuntimeError('frozen_files_invalid:' + ';'.join(frozen))
    if not PROMPT.is_file():
        raise RuntimeError('missing_PROMPT')
    brief = W / 'BRIEF.md'
    if not brief.is_file() or sha(brief) != BRIEF_PRE_DEADLINE_SHA:
        raise RuntimeError('brief_pre_deadline_sha_mismatch:' + (sha(brief) if brief.is_file() else 'missing'))
    preflight_app_tree()
    models = json.loads((pathlib.Path.home() / '.codex/models_cache.json').read_text(encoding='utf-8'))
    models = models.get('models', []) if isinstance(models, dict) else models
    mm = next(m for m in models if (m.get('slug') or m.get('id')) == MODEL)
    if EFFORT not in [(x.get('effort') if isinstance(x, dict) else x) for x in mm.get('supported_reasoning_levels', [])]:
        raise RuntimeError('effort_not_available')
    write(W / 'MODEL_AVAILABILITY_MODIFY_V04.json', {k: mm.get(k) for k in ['slug', 'display_name', 'supported_reasoning_levels', 'service_tiers']})
    lock()
    (W / 'STATUS_MODIFY_V04.md').write_text(
        '# T-3 006 v0.4 MODIFY_V04\n状态：执行中，正在新会话按已批范围改比例并准备对照；并非已完成，不是能玩结论，不是出包或录屏完成。\n工作区：' + str(W) + '\n',
        encoding='utf-8',
    )
    cmd = [
        str(exe), 'exec',
        '--ignore-user-config',
        '--skip-git-repo-check',
        '-s', 'workspace-write',
        '-m', MODEL,
        '-c', f'model_reasoning_effort="{EFFORT}"',
        '-c', f'service_tier="{TIER}"',
        '-c', 'windows.sandbox="elevated"',
        '-c', 'project_doc_max_bytes=0',
        '-C', str(W),
        '--json',
        '--color', 'never',
        '-o', str(LAST_MSG),
        '-',
    ]
    joined = ' '.join(cmd)
    if re.search(r'(^|[\s=])priority($|[\s"])', joined, re.I) or '--priority' in cmd or 'service_tier="priority"' in cmd:
        raise RuntimeError('priority_flag_slipped_into_command')
    d = None
    for attempt in range(1, 7):
        write(W / 'LAUNCH_MODIFY_V04.json', {
            'command': cmd,
            'time': now(),
            'attempt': attempt,
            'runner_pid': os.getpid(),
            'codex_exe': str(exe),
            'official_windowsapps': True,
            'ignore_user_config': True,
            'windows_sandbox_override': 'elevated',
            'sandbox_cli': 'workspace-write',
            'service_tier': TIER,
            'priority_forbidden': True,
            'stage': STAGE,
            'prompt_sha256': sha(PROMPT),
            'brief_sha256': sha(brief),
            'zip_sha256': sha(W / 'WEB_GAME_AI_RESKIN_006_v0.3_app.zip'),
            'config_sha256_before_modify': sha(W / 'app' / 'config.json'),
            'not_resume_of': list(FORBIDDEN_SESSION_PREFIXES),
        })
        log('START attempt=' + str(attempt))
        with PROMPT.open('rb') as inp, OUT_LOG.open('wb') as out, ERR_LOG.open('wb') as err:
            child = subprocess.Popen(cmd, stdin=inp, stdout=out, stderr=err, cwd=str(W))
            lock()
            PID_FILE.write_text(str(child.pid), encoding='utf-8')
            hstart = time.monotonic()
            hb = time.monotonic()
            while child.poll() is None:
                if not hdr:
                    hdr = extract_header()
                    if hdr:
                        write(W / 'HEADER_MODIFY_V04.json', hdr)
                        append_brief_deadline(hdr)
                        lock()
                        log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                        blocked = header_block_reason(hdr)
                        if blocked:
                            write(W / 'HEADER_MODIFY_V04_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                            fail_exit(blocked)
                            terminate_own()
                            raise RuntimeError(blocked)
                    elif time.monotonic() - hstart > 180:
                        fail_exit('header_timeout_before_verification')
                        terminate_own()
                        raise RuntimeError('header_timeout')
                else:
                    hits = real_policy_block()
                    if hits:
                        write(W / 'POLICY_BLOCK_MODIFY_V04.json', {'time': now(), 'hits': hits})
                        fail_exit('EXEC_REAL_POLICY_REJECTION')
                        terminate_own()
                        raise RuntimeError('EXEC_REAL_POLICY_REJECTION')
                    if datetime.datetime.now(TZ) >= datetime.datetime.fromisoformat(hdr['deadline_time']):
                        fail_exit('runner_90min_timeout_before_termination')
                        terminate_own()
                        raise RuntimeError('runner_90min_timeout')
                if time.monotonic() - hb >= 600:
                    lock()
                    hb = time.monotonic()
                time.sleep(1)
        code = child.returncode
        if not hdr:
            hdr = extract_header()
        if hdr and not (W / 'HEADER_MODIFY_V04.json').exists():
            write(W / 'HEADER_MODIFY_V04.json', hdr)
            append_brief_deadline(hdr)
        if hdr:
            blocked = header_block_reason(hdr)
            if blocked:
                write(W / 'HEADER_MODIFY_V04_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                d = fail_exit(blocked)
                break
        hits = real_policy_block()
        if hits:
            write(W / 'POLICY_BLOCK_MODIFY_V04.json', {'time': now(), 'hits': hits})
            d = fail_exit('EXEC_REAL_POLICY_REJECTION')
            break
        cap_text = ''
        if ERR_LOG.exists():
            cap_text += ERR_LOG.read_text(encoding='utf-8', errors='replace')
        if OUT_LOG.exists():
            for ln in OUT_LOG.read_text(encoding='utf-8', errors='replace').splitlines():
                if re.search(r'capacity|overloaded|429|rate limit|usage limit', ln, re.I):
                    cap_text += ln + '\n'
        capacity = code != 0 and bool(re.search(r'capacity|overloaded|429|rate limit|usage limit', cap_text, re.I))
        if capacity:
            if attempt == 6:
                raise RuntimeError('capacity_6_attempts_report_parent_same_machine_same_tier')
            write(W / 'CAPACITY_WAIT_MODIFY_V04.json', {
                'attempt': attempt,
                'next_retry_seconds': 600,
                'tier': TIER,
                'model': MODEL,
                'effort': EFFORT,
                'time': now(),
            })
            time.sleep(600)
            hdr = None
            continue
        break
    else:
        d = fail_exit('no_attempt_completed')
    last = LAST_MSG.read_text(encoding='utf-8', errors='replace') if LAST_MSG.exists() else ''
    ask = re.search(r'```ask\s*(.*?)```', last, re.S)
    if d is None:
        if ask:
            write(W / 'ASK_MODIFY_V04.json', json.loads(ask.group(1)))
            lock('waiting_ask')
            d = fail_exit('waiting_ask_not_approved')
        else:
            d = validate_exit(code)
    done = True
except BaseException as e:
    log('ERROR ' + repr(e))
    write(R / 'RUNNER_ERROR_MODIFY_V04.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
    d = fail_exit(str(e))
    terminate_own()
finally:
    if not done and 'd' not in locals():
        d = fail_exit('abnormal_runner_exit')
    result = d.get('result', 'FAIL')
    write(R / 'EXIT_runner_MODIFY_V04.flag', {
        'result': result,
        'stage': STAGE,
        'session': hdr['session_id'] if hdr else None,
        'time': now(),
        'exit_path': str(W / 'EXIT_MODIFY_V04.json'),
        'exit_sha256': sha(W / 'EXIT_MODIFY_V04.json') if (W / 'EXIT_MODIFY_V04.json').exists() else None,
        'frozen_after': frozen_static_ok(),
    })
    write(W / 'NOTIFICATION_PENDING_MODIFY_V04.json', {
        'result': result,
        'time': now(),
        'exit': str(W / 'EXIT_MODIFY_V04.json'),
        'reason': '未验通webhook，待父端唯一截止收口；未发送外部通知；本岗未自建例程',
    })
    (R / 'STATUS_runner_MODIFY_V04.md').write_text(
        '# runner收尾 MODIFY_V04\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(W / 'EXIT_MODIFY_V04.json') + '\n',
        encoding='utf-8',
    )
    if not (W / 'ASK_MODIFY_V04.json').exists() and (W / 'RUNNING.lock').exists():
        try:
            lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
            if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                (W / 'RUNNING.lock').unlink()
                if (W / 'RUNNING_V04.lock').exists():
                    (W / 'RUNNING_V04.lock').unlink()
        except Exception:
            pass
    log('EXIT ' + result)

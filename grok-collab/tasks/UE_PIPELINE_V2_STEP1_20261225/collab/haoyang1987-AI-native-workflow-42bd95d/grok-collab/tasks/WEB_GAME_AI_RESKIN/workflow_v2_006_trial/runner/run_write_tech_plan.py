import pathlib, sys, os, subprocess, json, hashlib, datetime, time, re, traceback, argparse

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'runner'
R.mkdir(exist_ok=True)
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
STAGE = 'WRITE_TECH_PLAN'
FORBIDDEN_SESSION_PREFIXES = (
    '01a21bbb',
    '01a21aff',
    '01a21738',
    '01a21712',
    '01a21735',
    '01a21746',
    '01a21797',
    '01a2132e',
    '01a21690',
    '01a21183',
)
FROZEN_STATIC = {
    'PROMPT.md': '72f6bd90b67cdfc19eb7ca8b3ce647e80ea72151d283145748c2231dade321dd',
    'CREATIVE_PLAN.md': '931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f',
    'TRIAL_KICKOFF.md': 'b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a',
    'APPROVED_RUNTIME_KEYS.md': '619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71',
    'rules/AGENTS_SECTION6.md': 'ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54',
    'rules/PLAYABLE_DEMO_WORKFLOW.md': 'dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/MEASUREMENTS_V05_BRICK.md': '2326b6a1993baebc29da49469aaae4f493c58bd6a65ee9c1633a9cc16a9f9186',
}
BRIEF_PRE_DEADLINE_SHA = '58c3d7b6ad043c378e135a753275a9cd6b96d700b4264180645e8251fe8da155'
EXPECTED_WORKDIR = r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan'
FORBIDDEN_WRITE_DIRS = [
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
    r'C:\Users\Administrator\codex-runs\board_next',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
]
OUT_LOG = R / 'codex_write_tech_plan.out.jsonl'
ERR_LOG = R / 'codex_write_tech_plan.err.log'
PID_FILE = R / 'codex_write_tech_plan.pid'
LAST_MSG = R / 'last_message_write_tech_plan.md'
RUN_LOG = R / 'runner_write_tech_plan.log'
PROMPT = W / 'PROMPT.md'
BRIEF = W / 'BRIEF_TECH_PLAN.md'
CHAPTER9_MARKERS = (
    '檐顶造型余量',
    '梁下净空需留',
    '轻薄脊瓦',
    '拖尾厚重感',
    '落地微震',
    '0.25–0.35',
    '0.25-0.35',
)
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
        'note': 'WRITE_TECH_PLAN workdir lock only. Must not touch RUNNING_V05_BRICK.lock, RUNNING_BOARD_NEXT.lock, v0.5 brick/wall workdirs, or other task locks.',
    }


def lock(state='running'):
    write(W / 'RUNNING.lock', lock_payload(state))


def terminate_own():
    if child and child.poll() is None:
        subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True)


def fail_exit(reason):
    d = {'result': 'FAIL', 'stage': STAGE, 'session': hdr['session_id'] if hdr else None, 'reason': reason, 'evidence': []}
    write(W / 'EXIT_TECH_PLAN.json', d)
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
    if h.get('model') != MODEL or h.get('reasoning_effort') != EFFORT:
        return 'HEADER_MODEL_EFFORT_MISMATCH:' + str((h.get('model'), h.get('reasoning_effort')))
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
                    hits.append({'source': str(OUT_LOG), 'item': item})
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
                'machine': MACHINE,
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
            write(W / 'HEADER_ROLLOUT_SOURCE.json', {'session_meta': meta, 'turn_context': tc, 'thread_settings_applied': ts})
            return h
    return None


def append_brief_deadline(h):
    global brief_deadline_appended
    if brief_deadline_appended:
        return
    raw = BRIEF.read_bytes()
    line = '\n运行截止：' + h['deadline_time'] + '（北京时间，HEADER_OK+90分钟）。\n'
    if ('运行截止：' + h['deadline_time']).encode('utf-8') in raw:
        brief_deadline_appended = True
        return
    if sha(BRIEF) != BRIEF_PRE_DEADLINE_SHA:
        raise RuntimeError('BRIEF_changed_before_deadline_append:' + sha(BRIEF))
    backup = W / 'BRIEF_TECH_PLAN.md.pre_deadline_backup'
    backup.write_bytes(raw)
    with BRIEF.open('ab') as f:
        f.write(line.encode('utf-8'))
    brief_deadline_appended = True
    write(W / 'BRIEF_DEADLINE_APPEND.json', {
        'pre_sha256': BRIEF_PRE_DEADLINE_SHA,
        'backup_path': str(backup),
        'backup_sha256': sha(backup),
        'post_sha256': sha(BRIEF),
        'header_ok_time': h['header_ok_time'],
        'deadline_time': h['deadline_time'],
        'appended_line': '运行截止：' + h['deadline_time'] + '（北京时间，HEADER_OK+90分钟）。',
        'newline_policy': 'binary append LF only; body left unchanged; no Windows text-mode CRLF conversion',
    })


def chapter9_hits(text):
    return [m for m in CHAPTER9_MARKERS if m in text]


def validate_exit(code):
    errors = []
    if not hdr:
        errors.append('HEADER_missing')
    exit_path = W / 'EXIT_TECH_PLAN.json'
    if not exit_path.is_file():
        errors.append('EXIT_missing')
        return fail_exit('validate_exit:' + ';'.join(errors))
    try:
        d = json.loads(exit_path.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append('EXIT_unreadable:' + repr(e))
        return fail_exit('validate_exit:' + ';'.join(errors))
    if d.get('stage') != STAGE:
        errors.append('wrong_stage')
    if hdr and d.get('session') != hdr['session_id']:
        errors.append('wrong_session')
    if d.get('result') not in ('PASS', 'FAIL'):
        errors.append('bad_result')
    if (W / 'ASK_TECH_PLAN.json').exists() and d.get('result') == 'PASS':
        errors.append('open_ask_cannot_pass')
    ev = d.get('evidence')
    if not isinstance(ev, list):
        errors.append('evidence_not_list')
        ev = []
    started = datetime.datetime.fromisoformat(hdr['header_ok_time']) if hdr else None
    for item in ev:
        path = item.get('path')
        want = item.get('sha256')
        check = item.get('check')
        if not path or not want or not check:
            errors.append('evidence_incomplete:' + json.dumps(item, ensure_ascii=False)[:200])
            continue
        fp = W / path if not pathlib.Path(path).is_absolute() else pathlib.Path(path)
        if not fp.is_file():
            errors.append('evidence_missing:' + path)
            continue
        got = sha(fp)
        if got != want:
            errors.append('evidence_sha_mismatch:' + path + ':' + got)
        if started:
            mtime = datetime.datetime.fromtimestamp(fp.stat().st_mtime, TZ)
            if mtime < started:
                errors.append('evidence_mtime_before_header:' + path)
    for rel in ['HEADER_TECH_PLAN.json', 'STATUS_TECH_PLAN.md', 'TECH_PLAN.md']:
        if not (W / rel).is_file():
            errors.append('missing_required:' + rel)
    if (W / 'TECH_PLAN.md').is_file():
        tech = (W / 'TECH_PLAN.md').read_text(encoding='utf-8', errors='replace')
        hits = chapter9_hits(tech)
        if hits:
            errors.append('CHAPTER9_VALUES_WRITTEN_INTO_TECH_PLAN:' + ','.join(hits))
        if 'Codex' not in tech or 'Asia/Shanghai' not in tech:
            errors.append('TECH_PLAN_missing_source_or_timezone')
    if (W / 'STATUS_TECH_PLAN.md').is_file():
        raw = (W / 'STATUS_TECH_PLAN.md').read_bytes()
        if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'):
            errors.append('STATUS_not_utf8')
        try:
            st = raw.decode('utf-8')
        except UnicodeDecodeError:
            errors.append('STATUS_not_utf8')
            st = ''
        if st and not re.search(r'[\u4e00-\u9fff]', st):
            errors.append('STATUS_missing_chinese')
    frozen = frozen_static_ok()
    if frozen:
        errors.extend(frozen)
    if errors:
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = errors
        write(exit_path, d)
        return d
    if code not in (0, None) and d.get('result') == 'PASS':
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = ['codex_exec_nonzero:' + str(code)]
        write(exit_path, d)
    return d


def preflight_workdir():
    if str(W) != EXPECTED_WORKDIR:
        raise RuntimeError('unexpected_workdir:' + str(W))
    for d in FORBIDDEN_WRITE_DIRS:
        if str(W).lower().startswith(d.lower()):
            raise RuntimeError('workdir_inside_forbidden:' + d)


parser = argparse.ArgumentParser()
parser.add_argument('--model', required=True)
parser.add_argument('--effort', required=True)
parser.add_argument('--tier', required=True)
parser.add_argument('--codex-exe', required=True)
a = parser.parse_args()
MODEL, EFFORT, TIER = a.model, a.effort, a.tier
try:
    preflight_workdir()
    if (MODEL, EFFORT, TIER) != ('gpt-6.2-astra', 'ultra', 'default'):
        raise RuntimeError('requested_tier_not_authorized:' + str((MODEL, EFFORT, TIER)))
    if TIER == 'priority':
        raise RuntimeError('priority_forbidden')
    if (W / 'RUNNING.lock').exists():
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
    if not BRIEF.is_file() or sha(BRIEF) != BRIEF_PRE_DEADLINE_SHA:
        raise RuntimeError('brief_pre_deadline_sha_mismatch:' + (sha(BRIEF) if BRIEF.is_file() else 'missing'))
    models = json.loads((pathlib.Path.home() / '.codex/models_cache.json').read_text(encoding='utf-8'))
    models = models.get('models', []) if isinstance(models, dict) else models
    mm = next((m for m in models if (m.get('slug') or m.get('id')) == MODEL), None)
    if not mm:
        raise RuntimeError('model_not_in_available_list:' + MODEL)
    efforts = [(x.get('effort') if isinstance(x, dict) else x) for x in mm.get('supported_reasoning_levels', [])]
    if EFFORT not in efforts:
        raise RuntimeError('effort_not_available:' + EFFORT + ':have:' + ','.join(map(str, efforts)))
    write(W / 'MODEL_AVAILABILITY_TECH_PLAN.json', {k: mm.get(k) for k in ['slug', 'display_name', 'supported_reasoning_levels', 'service_tiers']})
    lock()
    (W / 'STATUS_TECH_PLAN.md').write_text(
        '# 006 工作流 v2 试跑 / WRITE_TECH_PLAN\n状态：执行中，正在新会话撰写技术说明并准备冻结；并非已冻结，不是实现完成，不是能玩结论，不是出包或录屏完成。\n工作区：' + str(W) + '\n',
        encoding='utf-8',
    )
    cmd = [
        str(exe), 'exec',
        '--ignore-user-config',
        '--skip-git-repo-check',
        '-s', 'workspace-write',
        '-m', MODEL,
        '-c', 'model_reasoning_effort="' + EFFORT + '"',
        '-c', 'service_tier="' + TIER + '"',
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
    if '--resume' in cmd or 'danger-full-access' in joined or 'bypass' in joined:
        raise RuntimeError('forbidden_flag_in_command')
    d = None
    for attempt in range(1, 7):
        write(W / 'LAUNCH_TECH_PLAN.json', {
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
            'model': MODEL,
            'effort': EFFORT,
            'priority_forbidden': True,
            'stage': STAGE,
            'hop': 1,
            'prompt_sha256': sha(PROMPT),
            'brief_sha256': sha(BRIEF),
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
                        write(W / 'HEADER_TECH_PLAN.json', hdr)
                        append_brief_deadline(hdr)
                        lock()
                        log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                        blocked = header_block_reason(hdr)
                        if blocked:
                            write(W / 'HEADER_TECH_PLAN_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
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
                        write(W / 'POLICY_BLOCK_TECH_PLAN.json', {'time': now(), 'hits': hits})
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
        if hdr and not (W / 'HEADER_TECH_PLAN.json').exists():
            write(W / 'HEADER_TECH_PLAN.json', hdr)
            append_brief_deadline(hdr)
        if hdr:
            blocked = header_block_reason(hdr)
            if blocked:
                write(W / 'HEADER_TECH_PLAN_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                d = fail_exit(blocked)
                break
        hits = real_policy_block()
        if hits:
            write(W / 'POLICY_BLOCK_TECH_PLAN.json', {'time': now(), 'hits': hits})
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
            write(W / 'CAPACITY_WAIT_TECH_PLAN.json', {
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
            write(W / 'ASK_TECH_PLAN.json', json.loads(ask.group(1)))
            lock('waiting_ask')
            d = fail_exit('waiting_ask_not_approved')
        else:
            d = validate_exit(code)
    done = True
except BaseException as e:
    log('ERROR ' + repr(e))
    write(R / 'RUNNER_ERROR_TECH_PLAN.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
    d = fail_exit(str(e))
    terminate_own()
finally:
    if not done and 'd' not in locals():
        d = fail_exit('abnormal_runner_exit')
    result = d.get('result', 'FAIL')
    write(R / 'EXIT_runner_TECH_PLAN.flag', {
        'result': result,
        'stage': STAGE,
        'session': hdr['session_id'] if hdr else None,
        'time': now(),
        'exit_path': str(W / 'EXIT_TECH_PLAN.json'),
        'exit_sha256': sha(W / 'EXIT_TECH_PLAN.json') if (W / 'EXIT_TECH_PLAN.json').exists() else None,
        'frozen_after': frozen_static_ok(),
    })
    write(W / 'NOTIFICATION_PENDING_TECH_PLAN.json', {
        'result': result,
        'time': now(),
        'exit': str(W / 'EXIT_TECH_PLAN.json'),
        'reason': '未验通webhook，待父端唯一截止收口；未发送外部通知；本岗未自建例程',
    })
    (R / 'STATUS_runner_TECH_PLAN.md').write_text(
        '# runner收尾 WRITE_TECH_PLAN\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(W / 'EXIT_TECH_PLAN.json') + '\n',
        encoding='utf-8',
    )
    if not (W / 'ASK_TECH_PLAN.json').exists() and (W / 'RUNNING.lock').exists():
        try:
            lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
            if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                (W / 'RUNNING.lock').unlink()
        except Exception:
            pass
    log('EXIT ' + result)

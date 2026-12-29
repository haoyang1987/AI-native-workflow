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
PREFERRED_OFFICIAL = r'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
SANDBOX_SERVICE = 'codex-windows-sandbox-service.exe'
STAGE = 'REVISE_TECH_PLAN'
FORBIDDEN_SESSION_PREFIXES = (
    '01a21d0f-b664-7963-98d9-84c35a422a37',
    '01a21db6-078a-7231-a7a1-d6140ac3fc99',
    '01a21bbb-5f7a-7351-abe4-6502ab9e5dd8',
    '01a21d0f',
    '01a21db6',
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
FROZEN_V1_TECH_PLAN_SHA = 'dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630'
FROZEN_STATIC = {
    'CREATIVE_PLAN.md': '931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f',
    'FREEZE_TECH_PLAN.md': '13864f8db0b81494c31fcd132518b12bb513571cfb89671d4498ce4734b87d1b',
    'EXIT_IMPLEMENT.json': '2a16d9fbdd2d59a2217edd1c989759457d643f27b68be777ed19b092fbc5c9cd',
    'STATUS_IMPLEMENT.md': '25317eb8fdde0bb10ae466f19a08aa82cd4d7324984db07822cb71df8b40d9eb',
    'TECH_PLAN.md.bak_freeze_v1': FROZEN_V1_TECH_PLAN_SHA,
    'rules/AGENTS_SECTION6.md': 'ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54',
    'rules/PLAYABLE_DEMO_WORKFLOW.md': 'dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
}
# Pre-placed dispatch inputs: SHA is still checked; mtime may be earlier than HEADER.
# TECH_PLAN.md starts as a copy of freeze v1 but is the session output after revision, so it is not in this set.
PREPLACED_INPUT_RELPATHS = set(FROZEN_STATIC.keys()) | {
    'BRIEF_REVISE_TECH_PLAN.md',
    'PROMPT.md',
    'SHA_MANIFEST.json',
    'runner/run_revise_tech_plan.py',
    'runner/start_revise_tech_plan.ps1',
    'runner/poll_header_revise_tech_plan.py',
}
BRIEF_PRE_DEADLINE_SHA = '79dcfc065182f11fd61da1c88f1e53dec6a858cb009d96b4159e8bfd559c70f1'
EXPECTED_WORKDIR = r'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan'
FORBIDDEN_WRITE_DIRS = [
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
    r'C:\Users\Administrator\codex-runs\board_next',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
    r'C:\Users\Administrator\codex-runs\006_gemini_codex_trial',
]
OUT_LOG = R / 'codex_revise_tech_plan.out.jsonl'
ERR_LOG = R / 'codex_revise_tech_plan.err.log'
PID_FILE = R / 'codex_revise_tech_plan.pid'
LAST_MSG = R / 'last_message_revise_tech_plan.md'
RUN_LOG = R / 'runner_revise_tech_plan.log'
PROMPT = W / 'PROMPT.md'
BRIEF = W / 'BRIEF_REVISE_TECH_PLAN.md'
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
OFFICIAL = None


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
        'note': 'REVISE_TECH_PLAN workdir lock only. Must not touch box RUNNING.lock, RUNNING_IMPLEMENT.lock, RUNNING_V05_BRICK.lock, RUNNING_BOARD_NEXT.lock, 007 locks, v0.5 brick/wall/techplan/impl workdirs, or other task locks.',
    }


def lock(state='running'):
    write(W / 'RUNNING.lock', lock_payload(state))


def terminate_own():
    if child and child.poll() is None:
        subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True)


def fail_exit(reason):
    d = {'result': 'FAIL', 'stage': STAGE, 'session': hdr['session_id'] if hdr else None, 'reason': reason, 'evidence': []}
    write(W / 'EXIT_REVISE_TECH_PLAN.json', d)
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


def evidence_relpath(path):
    fp = pathlib.Path(path)
    if not fp.is_absolute():
        fp = W / path
    try:
        rel = fp.resolve().relative_to(W.resolve())
        return str(rel).replace('\\', '/')
    except Exception:
        return str(path).replace('\\', '/')


def is_preplaced_input(path):
    rel = evidence_relpath(path)
    if rel in PREPLACED_INPUT_RELPATHS:
        return True
    for name in PREPLACED_INPUT_RELPATHS:
        if rel == name or rel.endswith('/' + name):
            return True
    return False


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
                'brief_sha256_at_header': sha(BRIEF),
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
    backup = W / 'BRIEF_REVISE_TECH_PLAN.md.pre_deadline_backup'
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


def implementation_slice_present():
    skip = {'.git', 'node_modules', '__pycache__', 'runner', 'rules', 'inputs'}
    markers = [
        W / 'package.json',
        W / 'index.html',
        W / 'src',
        W / 'app',
    ]
    if any(p.exists() for p in markers):
        return True
    for pat in ('*.ts', '*.tsx', '*.js', '*.jsx', '*.html'):
        for fp in W.rglob(pat):
            if any(part in skip for part in fp.parts):
                continue
            return True
    return False


def find_official_exe():
    preferred = pathlib.Path(PREFERRED_OFFICIAL)
    if preferred.is_file() and (preferred.parent / SANDBOX_SERVICE).is_file():
        return preferred
    apps = pathlib.Path(r'C:\Program Files\WindowsApps')
    cands = []
    if apps.is_dir():
        for pkg in apps.glob('OpenAI.Codex_*'):
            exe_p = pkg / 'app' / 'resources' / 'codex.exe'
            if exe_p.is_file() and (exe_p.parent / SANDBOX_SERVICE).is_file():
                cands.append(exe_p)
    if not cands:
        return None
    cands.sort(key=lambda p: p.parts[-4], reverse=True)
    return cands[0]


def validate_exit(code):
    errors = []
    if not hdr:
        errors.append('HEADER_missing')
    exit_path = W / 'EXIT_REVISE_TECH_PLAN.json'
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
    if (W / 'ASK_REVISE_TECH_PLAN.json').exists() and d.get('result') == 'PASS':
        errors.append('open_ask_cannot_pass')
    ev = d.get('evidence')
    if not isinstance(ev, list):
        errors.append('evidence_not_list')
        ev = []
    started = datetime.datetime.fromisoformat(hdr['header_ok_time']) if hdr else None
    ev_rels = []
    for item in ev:
        path = item.get('path')
        want = item.get('sha256')
        check = item.get('check')
        if not path or not want or not check:
            errors.append('evidence_incomplete:' + json.dumps(item, ensure_ascii=False)[:200])
            continue
        fp = W / path if not pathlib.Path(path).is_absolute() else pathlib.Path(path)
        ev_rels.append(evidence_relpath(path))
        if not fp.is_file():
            errors.append('evidence_missing:' + path)
            continue
        got = sha(fp)
        if got != want:
            errors.append('evidence_sha_mismatch:' + path + ':' + got)
        # Inputs placed before dispatch must still match SHA, but must not be failed for mtime.
        if started and not is_preplaced_input(path):
            mtime = datetime.datetime.fromtimestamp(fp.stat().st_mtime, TZ)
            if mtime < started:
                errors.append('evidence_mtime_before_header:' + path)
    for rel in ['HEADER_REVISE_TECH_PLAN.json', 'STATUS_REVISE_TECH_PLAN.md', 'TECH_PLAN.md', 'TECH_PLAN.md.bak_freeze_v1']:
        if not (W / rel).is_file():
            errors.append('missing_required:' + rel)
    bak = W / 'TECH_PLAN.md.bak_freeze_v1'
    newp = W / 'TECH_PLAN.md'
    if bak.is_file() and sha(bak) != FROZEN_V1_TECH_PLAN_SHA:
        errors.append('bak_freeze_v1_sha_changed:' + sha(bak))
    if newp.is_file():
        tech = newp.read_text(encoding='utf-8', errors='replace')
        hits = chapter9_hits(tech)
        if hits:
            errors.append('CHAPTER9_VALUES_WRITTEN_INTO_TECH_PLAN:' + ','.join(hits))
        if 'Codex' not in tech or 'Asia/Shanghai' not in tech:
            errors.append('TECH_PLAN_missing_source_or_timezone')
        if d.get('result') == 'PASS':
            if sha(newp) == FROZEN_V1_TECH_PLAN_SHA:
                errors.append('TECH_PLAN_unchanged_from_freeze_v1')
            if 'Y_door' not in tech:
                errors.append('TECH_PLAN_missing_Y_door_calculation')
            if '改相机俯角并调整房口' not in tech:
                errors.append('TECH_PLAN_missing_authorized_quote')
            if started:
                mtime = datetime.datetime.fromtimestamp(newp.stat().st_mtime, TZ)
                if mtime < started:
                    errors.append('TECH_PLAN_mtime_before_header')
    if (W / 'STATUS_REVISE_TECH_PLAN.md').is_file():
        raw = (W / 'STATUS_REVISE_TECH_PLAN.md').read_bytes()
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
    if d.get('result') == 'PASS':
        needed = {'TECH_PLAN.md', 'TECH_PLAN.md.bak_freeze_v1', 'STATUS_REVISE_TECH_PLAN.md'}
        have = set()
        for rel in ev_rels:
            base = rel.split('/')[-1]
            if rel in needed or base in needed:
                have.add(rel if rel in needed else base)
        missing = needed - have
        if missing:
            errors.append('PASS_missing_required_evidence:' + ','.join(sorted(missing)))
        if implementation_slice_present():
            errors.append('PASS_but_implementation_slice_present_this_stage_is_docs_only')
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
    tech = W / 'TECH_PLAN.md'
    bak = W / 'TECH_PLAN.md.bak_freeze_v1'
    if not bak.is_file():
        raise RuntimeError('missing_TECH_PLAN_bak_freeze_v1')
    if sha(bak) != FROZEN_V1_TECH_PLAN_SHA:
        raise RuntimeError('bak_freeze_v1_sha_mismatch:' + sha(bak))
    if not tech.is_file():
        raise RuntimeError('missing_initial_TECH_PLAN')
    if sha(tech) != FROZEN_V1_TECH_PLAN_SHA:
        raise RuntimeError('initial_TECH_PLAN_sha_mismatch_before_revise:' + sha(tech))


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
    discovered = find_official_exe()
    exe = pathlib.Path(a.codex_exe)
    if not discovered:
        raise RuntimeError('official_windowsapps_codex_not_found')
    if exe.resolve() != discovered.resolve():
        if 'WindowsApps\\OpenAI.Codex_' not in str(exe) and 'WindowsApps/OpenAI.Codex_' not in str(exe):
            raise RuntimeError('codex_exe_not_official_windowsapps_package:' + str(exe))
        if not exe.is_file() or not (exe.parent / SANDBOX_SERVICE).is_file():
            raise RuntimeError('codex_exe_missing_or_no_sandbox_service:' + str(exe))
    OFFICIAL = str(exe)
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
        raise RuntimeError('model_not_in_available_list_do_not_fallback:' + MODEL)
    efforts = [(x.get('effort') if isinstance(x, dict) else x) for x in mm.get('supported_reasoning_levels', [])]
    if EFFORT not in efforts:
        raise RuntimeError('effort_not_available_do_not_fallback:' + EFFORT + ':have:' + ','.join(map(str, efforts)))
    write(W / 'MODEL_AVAILABILITY_REVISE_TECH_PLAN.json', {k: mm.get(k) for k in ['slug', 'display_name', 'supported_reasoning_levels', 'service_tiers']})
    lock()
    (W / 'STATUS_REVISE_TECH_PLAN.md').write_text(
        '# 006 工作流 v2 试跑 / REVISE_TECH_PLAN\n状态：执行中，正在按浩洋原话修订技术说明；这不是实现，不是能玩，不是出包，也不是已重新冻结。不要自行登记冻结，不要授权实现。\n工作区：' + str(W) + '\n',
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
        write(W / 'LAUNCH_REVISE_TECH_PLAN.json', {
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
                        write(W / 'HEADER_REVISE_TECH_PLAN.json', hdr)
                        append_brief_deadline(hdr)
                        lock()
                        log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                        blocked = header_block_reason(hdr)
                        if blocked:
                            write(W / 'HEADER_REVISE_TECH_PLAN_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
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
                        write(W / 'POLICY_BLOCK_REVISE_TECH_PLAN.json', {'time': now(), 'hits': hits})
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
        if hdr and not (W / 'HEADER_REVISE_TECH_PLAN.json').exists():
            write(W / 'HEADER_REVISE_TECH_PLAN.json', hdr)
            append_brief_deadline(hdr)
        if hdr:
            blocked = header_block_reason(hdr)
            if blocked:
                write(W / 'HEADER_REVISE_TECH_PLAN_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                d = fail_exit(blocked)
                break
        hits = real_policy_block()
        if hits:
            write(W / 'POLICY_BLOCK_REVISE_TECH_PLAN.json', {'time': now(), 'hits': hits})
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
            write(W / 'CAPACITY_WAIT_REVISE_TECH_PLAN.json', {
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
            write(W / 'ASK_REVISE_TECH_PLAN.json', json.loads(ask.group(1)))
            lock('waiting_ask')
            d = fail_exit('waiting_ask_not_approved')
        else:
            d = validate_exit(code)
    done = True
except BaseException as e:
    log('ERROR ' + repr(e))
    write(R / 'RUNNER_ERROR_REVISE_TECH_PLAN.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
    d = fail_exit(str(e))
    terminate_own()
finally:
    if not done and 'd' not in locals():
        d = fail_exit('abnormal_runner_exit')
    result = d.get('result', 'FAIL')
    write(R / 'EXIT_runner_REVISE_TECH_PLAN.flag', {
        'result': result,
        'stage': STAGE,
        'session': hdr['session_id'] if hdr else None,
        'time': now(),
        'exit_path': str(W / 'EXIT_REVISE_TECH_PLAN.json'),
        'exit_sha256': sha(W / 'EXIT_REVISE_TECH_PLAN.json') if (W / 'EXIT_REVISE_TECH_PLAN.json').exists() else None,
        'frozen_after': frozen_static_ok(),
    })
    write(W / 'NOTIFICATION_PENDING_REVISE_TECH_PLAN.json', {
        'result': result,
        'time': now(),
        'exit': str(W / 'EXIT_REVISE_TECH_PLAN.json'),
        'reason': '未验通webhook，待父端唯一截止收口；未发送外部通知；本岗未自建例程',
    })
    (R / 'STATUS_runner_REVISE_TECH_PLAN.md').write_text(
        '# runner收尾 REVISE_TECH_PLAN\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(W / 'EXIT_REVISE_TECH_PLAN.json') + '\n',
        encoding='utf-8',
    )
    if not (W / 'ASK_REVISE_TECH_PLAN.json').exists() and (W / 'RUNNING.lock').exists():
        try:
            lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
            if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                (W / 'RUNNING.lock').unlink()
        except Exception:
            pass
    log('EXIT ' + result)

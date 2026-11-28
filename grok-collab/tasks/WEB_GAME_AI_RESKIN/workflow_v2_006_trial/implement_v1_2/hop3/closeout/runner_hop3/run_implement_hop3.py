#!/usr/bin/env python3
# IMPLEMENT v1.2 hop3 runner. NEVER delete any file or directory.
# No rm, rmdir, del, Remove-Item, os.remove, Path.unlink, shutil.rmtree,
# directory emptying, or truncating a file to fake a cleanup.
# Caches and temp dirs stay in the workdir. FAIL/ASK do not auto-reopen.
# Evidence must be a list of {check,path,sha256} objects; empty list cannot be PASS.
# Do not require evidence mtime later than HEADER. Never rewrite FAIL into PASS.

import pathlib, sys, os, subprocess, json, hashlib, datetime, time, re, traceback, argparse

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'runner_hop3'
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
FORBIDDEN_EXE_PREFIXES = (
    r'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
    r'C:\Users\Administrator\.local\bin',
)
EXPECTED_OFFICIAL_VERSION_PREFIX = 'codex-cli 0.171.0-alpha.13.2'
STAGE = 'IMPLEMENT'
FORBIDDEN_SESSION_PREFIXES = (
    '01a2216d-67d5-7c13-bd82-b6d3cc0b4ac2',
    '01a22165-c96f-7f11-9b74-861a4ab83c47',
    '01a21d0f-b664-7963-98d9-84c35a422a37',
    '01a21db6-078a-7231-a7a1-d6140ac3fc99',
    '01a21fac-eb81-7940-a2a7-f73e088eb90b',
    '01a21e20-c5bf-7972-a599-7a834fc17977',
    '01a220d8-cf51-7a03-a371-b4e88fa2a182',
    '01a21bbb-5f7a-7351-abe4-6502ab9e5dd8',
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
    'PROMPT_IMPLEMENT.md': '50e846fed416e473c53b74979e33d5228d8880e68372057ebc7684b99de0da47',
    'FREEZE_TECH_PLAN.md': '7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9',
    'TECH_PLAN.md': 'c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49',
    'TECH_PLAN.md.bak_freeze_v1_1': 'e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646',
    'TECH_PLAN.md.bak_freeze_v1': 'dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630',
    'CREATIVE_PLAN.md': '931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f',
    'TRIAL_KICKOFF.md': 'b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a',
    'APPROVED_RUNTIME_KEYS.md': '619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71',
    'rules/AGENTS_SECTION6.md': 'ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54',
    'rules/PLAYABLE_DEMO_WORKFLOW.md': 'dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/APPROVED_RUNTIME_KEYS_37_SUBSET.json': '6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096',
    'inputs/MEASUREMENTS_V05_BRICK.md': '2326b6a1993baebc29da49469aaae4f493c58bd6a65ee9c1633a9cc16a9f9186',
}
PREPLACED_INPUT_RELPATHS = set(FROZEN_STATIC.keys()) | {
    'BRIEF_IMPLEMENT_v1_2.md',
    'BRIEF_IMPLEMENT_v1_2.md.pre_deadline_backup',
    'BRIEF_IMPLEMENT_v1_2_hop3.md',
    'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup',
    'PROMPT_IMPLEMENT.md',
    'PROMPT_IMPLEMENT_hop3.md',
    'SHA_MANIFEST.json',
    'inputs/APPROVED_RUNTIME_KEYS_37_SUBSET.NOTE.json',
    'runner/run_implement.py',
    'runner/start_implement.ps1',
    'runner/poll_header_implement.py',
    'runner_hop3/run_implement_hop3.py',
    'runner_hop3/start_implement_hop3.ps1',
    'runner_hop3/poll_header_implement_hop3.py',
}
BRIEF_PRE_DEADLINE_SHA = '72ebb2bdb5736289107abe9453313743e148f0e6357124a95c7dee7ed35ee809'
EXPECTED_WORKDIR = r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2'
FORBIDDEN_WRITE_DIRS = [
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
    r'C:\Users\Administrator\codex-runs\board_next',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
    r'C:\Users\Administrator\codex-runs\006_gemini_codex_trial',
    r'C:\Users\Administrator\k2_replica',
]
OUT_LOG = R / 'codex_implement.out.jsonl'
ERR_LOG = R / 'codex_implement.err.log'
PID_FILE = R / 'codex_implement.pid'
LAST_MSG = R / 'last_message_implement.md'
RUN_LOG = R / 'runner_implement.log'
PROMPT = W / 'PROMPT_IMPLEMENT_hop3.md'
BRIEF = W / 'BRIEF_IMPLEMENT_v1_2_hop3.md'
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
IGNORE_USER_CONFIG_REASON = (
    'Company PC C:\\Users\\Administrator\\.codex\\config.toml currently sets model=gpt-6.2-astra and [windows] sandbox=elevated; '
    '--ignore-user-config is required to pin gpt-6.2-sol / reasoning max / service_tier default. '
    'Authorized this hop only: CLI -c windows.sandbox="elevated" so the sandbox can be workspace-write under ignore-user-config. '
    'Global config.toml was not modified. danger-full-access / bypass were not passed.'
)
exe = None


def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def write(p, d):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_name(p.name + '.tmp')
    q.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(q, p)


def log(t):
    with RUN_LOG.open('a', encoding='utf-8') as f:
        f.write(now() + ' ' + t + '\n')


def normpath(p):
    return os.path.normcase(os.path.normpath(str(p)))


def lock_payload(state='running'):
    return {
        'state': state,
        'pid': os.getpid(),
        'codex_pid': child.pid if child else None,
        'session': hdr['session_id'] if hdr else None,
        'started': started_iso,
        'heartbeat': now(),
        'hop': 3,
        'try': 3,
        'stage': STAGE,
        'machine': MACHINE,
        'machineId': MID,
        'workdir': str(W),
        'model': MODEL,
        'effort': EFFORT,
        'tier': TIER,
        'header_ok': hdr['header_ok_time'] if hdr else None,
        'deadline': hdr['deadline_time'] if hdr else None,
        'machine_change_reason': None,
        'note': 'IMPLEMENT v1.2 hop3 company PC workdir lock only. Never delete any file or directory. Must not touch box RUNNING.lock / RUNNING_IMPLEMENT.lock / RUNNING_IMPLEMENT_v1_1.lock / RUNNING_REVISE_TECH_PLAN.lock / RUNNING_REVISE_TECH_PLAN_v1_2.lock, 007 locks, RUNNING_V05_BRICK.lock, or other task locks.',
    }


def lock(state='running'):
    write(W / 'RUNNING.lock', lock_payload(state))


def terminate_own():
    if child and child.poll() is None:
        subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True)


def preserve_session_exit(exit_path):
    exit_path = pathlib.Path(exit_path)
    if not exit_path.is_file():
        return None
    dest = W / 'EXIT_IMPLEMENT.json.session_written'
    raw = exit_path.read_bytes()
    if dest.exists():
        stamp = datetime.datetime.now(TZ).strftime('%Y%m%d_%H%M%S')
        dest = W / ('EXIT_IMPLEMENT.json.session_written_' + stamp)
    dest.write_bytes(raw)
    return dest


def fail_exit(reason):
    exit_path = W / 'EXIT_IMPLEMENT.json'
    preserved = preserve_session_exit(exit_path)
    d = {
        'result': 'FAIL',
        'stage': STAGE,
        'session': hdr['session_id'] if hdr else None,
        'reason': reason,
        'evidence': [],
    }
    if preserved:
        d['session_exit_preserved'] = str(preserved)
        d['session_exit_preserved_sha256'] = sha(preserved)
    write(exit_path, d)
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
    work = normpath(workdir).rstrip('\\')
    for ent in entries:
        if ent.get('access') != 'write':
            continue
        path = ent.get('path') or {}
        if path.get('type') == 'path':
            p = normpath(path.get('path') or '').rstrip('\\')
            if p == work or work.startswith(p + '\\') or p.startswith(work + '\\'):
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
    if h.get('priority_open') is True:
        return 'HEADER_PRIORITY_OPEN'
    if h.get('ignore_user_config') is not True:
        return 'HEADER_MISSING_IGNORE_USER_CONFIG'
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


def note_cloudflare_auth_if_any():
    texts = []
    for p in (ERR_LOG, OUT_LOG):
        if p.exists() and p.stat().st_size:
            texts.append(p.read_text(encoding='utf-8', errors='replace'))
    blob = '\n'.join(texts)
    if re.search(r'AuthRequired|mcp.*cloudflare|Cloudflare MCP', blob, re.I):
        write(W / 'CLOUDFLARE_MCP_AUTH_NOTE.json', {
            'time': now(),
            'note': 'Cloudflare MCP AuthRequired-like log observed. If the session already continued reading BRIEF, this is not a HEADER failure.',
        })
        log('NOTE cloudflare_mcp_authrequired_seen_not_header_failure')


def session_folders():
    root = pathlib.Path.home() / '.codex' / 'sessions'
    folders = []
    seen = set()
    for dt in (datetime.datetime.now(TZ), datetime.datetime.now(datetime.timezone.utc)):
        y, m, d = dt.strftime('%Y'), dt.strftime('%m'), dt.strftime('%d')
        for cand in (root / y / m / d, root / (y + '-' + m + '-' + d)):
            key = normpath(cand)
            if key not in seen:
                seen.add(key)
                folders.append(cand)
    return [f for f in folders if f.is_dir()]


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
    rollout_candidates = []
    for folder in session_folders():
        rollout_candidates.extend(folder.glob('*' + sid + '*.jsonl'))
    sessions_root = pathlib.Path.home() / '.codex' / 'sessions'
    if not rollout_candidates and sessions_root.is_dir():
        rollout_candidates.extend(sessions_root.rglob('*' + sid + '*.jsonl'))
    for rp in rollout_candidates:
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
            'service_tier_evidence': 'explicit CLI override service_tier=default; no priority flag; --ignore-user-config because user config.toml has model=gpt-6.2-astra and [windows] sandbox=elevated; authorized CLI windows.sandbox=elevated for writable sandbox; thread_settings_applied.service_tier verified',
            'priority_open': False,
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
            'ignore_user_config': True,
            'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
            'windows_sandbox_override': 'elevated',
            'sandbox_cli': 'workspace-write',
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
    backup = W / 'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup'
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
        'newline_policy': 'binary append LF only; body left unchanged',
        'box_original_not_modified': True,
    })


def chapter9_hits(text):
    return [m for m in CHAPTER9_MARKERS if m in text]


def scan_chapter9_produced():
    errors = []
    skip_dirs = {'.git', 'node_modules', '__pycache__', 'runner', 'runner_hop3', 'rules', 'inputs', 'prev_hop1'}
    skip_files = set(PREPLACED_INPUT_RELPATHS) | {
        'BRIEF_IMPLEMENT_v1_2.md',
        'BRIEF_IMPLEMENT_v1_2.md.pre_deadline_backup',
        'BRIEF_IMPLEMENT_v1_2_hop3.md',
        'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup',
        'PROMPT_IMPLEMENT.md',
        'PROMPT_IMPLEMENT_hop3.md',
        'FREEZE_TECH_PLAN.md',
        'TECH_PLAN.md',
        'TECH_PLAN.md.bak_freeze_v1',
        'TECH_PLAN.md.bak_freeze_v1_1',
        'CREATIVE_PLAN.md',
        'TRIAL_KICKOFF.md',
        'APPROVED_RUNTIME_KEYS.md',
    }
    text_suffixes = {'.md', '.ts', '.tsx', '.js', '.jsx', '.json', '.html', '.css', '.txt'}
    for fp in W.rglob('*'):
        if not fp.is_file():
            continue
        if any(part in skip_dirs for part in fp.parts):
            continue
        try:
            rel = str(fp.resolve().relative_to(W.resolve())).replace('\\', '/')
        except Exception:
            continue
        if rel in skip_files or is_preplaced_input(str(fp)):
            continue
        if fp.suffix.lower() not in text_suffixes:
            continue
        if fp.stat().st_size > 2_000_000:
            continue
        try:
            text = fp.read_text(encoding='utf-8', errors='replace')
        except Exception:
            continue
        hits = chapter9_hits(text)
        if hits:
            errors.append('CHAPTER9_VALUES_WRITTEN_INTO_IMPLEMENTATION:' + rel + ':' + ','.join(hits))
    return errors


def implementation_slice_present():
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
            if any(part in {'.git', 'node_modules', '__pycache__', 'runner', 'runner_hop3', 'rules', 'prev_hop1'} for part in fp.parts):
                continue
            return True
    return False


def official_version(path):
    out = subprocess.check_output([str(path), '--version'], text=True).strip()
    return out.splitlines()[0] if out else out


def find_official_exe():
    preferred = pathlib.Path(PREFERRED_OFFICIAL)
    if preferred.is_file():
        return preferred
    return None


def record_models_cache():
    cache = pathlib.Path.home() / '.codex' / 'models_cache.json'
    if not cache.is_file():
        raise RuntimeError('models_cache_json_missing')
    raw = cache.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw)
    models = data.get('models', []) if isinstance(data, dict) else data
    mm = next((m for m in models if (m.get('slug') or m.get('id')) == MODEL), None)
    if not mm:
        raise RuntimeError('model_not_in_available_list_do_not_fallback:' + MODEL)
    efforts = [(x.get('effort') if isinstance(x, dict) else x) for x in mm.get('supported_reasoning_levels', [])]
    if EFFORT not in efforts:
        raise RuntimeError('effort_not_available_do_not_fallback:' + EFFORT + ':have:' + ','.join(map(str, efforts)))
    fetched_at = data.get('fetched_at') if isinstance(data, dict) else None
    rec = {k: mm.get(k) for k in ['slug', 'display_name', 'supported_reasoning_levels', 'service_tiers']}
    rec.update({
        'cache_path': str(cache),
        'cache_sha256': digest,
        'cache_bytes': len(raw),
        'fetched_at': fetched_at,
        'client_version': data.get('client_version') if isinstance(data, dict) else None,
        'has_gpt_6_2_sol': True,
        'has_max': True,
        'efforts': efforts,
    })
    write(W / 'MODEL_AVAILABILITY_IMPLEMENT.json', rec)
    write(W / 'MODELS_CACHE_CHECK.json', {
        'path': str(cache),
        'sha256': digest,
        'bytes': len(raw),
        'fetched_at': fetched_at,
        'fetched_at_shanghai': (
            datetime.datetime.fromisoformat(fetched_at.replace('Z', '+00:00')).astimezone(TZ).isoformat()
            if fetched_at else None
        ),
        'client_version': data.get('client_version') if isinstance(data, dict) else None,
        'has_gpt_6_2_sol': True,
        'has_max': True,
        'efforts': efforts,
    })
    return rec


def evidence_item_error(index, item):
    preview = json.dumps(item, ensure_ascii=False)[:200] if not isinstance(item, bytes) else repr(item)[:200]
    return 'evidence_item_not_object:index=' + str(index) + ':expected_{check,path,sha256}_object:got:' + type(item).__name__ + ':' + preview


def validate_exit(code):
    errors = []
    if not hdr:
        errors.append('HEADER_missing')
    exit_path = W / 'EXIT_IMPLEMENT.json'
    if not exit_path.is_file():
        errors.append('EXIT_missing')
        return fail_exit('validate_exit:' + ';'.join(errors))
    try:
        d = json.loads(exit_path.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append('EXIT_unreadable:' + repr(e))
        preserve_session_exit(exit_path)
        return fail_exit('validate_exit:' + ';'.join(errors))
    if d.get('stage') != STAGE:
        errors.append('wrong_stage')
    if hdr and d.get('session') != hdr['session_id']:
        errors.append('wrong_session')
    if d.get('result') not in ('PASS', 'FAIL'):
        errors.append('bad_result')
    if (W / 'ASK_IMPLEMENT.json').exists() and d.get('result') == 'PASS':
        errors.append('open_ask_cannot_pass')
    ev = d.get('evidence')
    if ev is None:
        errors.append('evidence_missing_field:expected_list_of_{check,path,sha256}_objects')
        ev = []
    elif not isinstance(ev, list):
        errors.append('evidence_not_object_list:expected_list_of_{check,path,sha256}_objects:got:' + type(ev).__name__)
        ev = []
    if d.get('result') == 'PASS' and len(ev) == 0:
        errors.append('empty_evidence_cannot_pass')
    started = datetime.datetime.fromisoformat(hdr['header_ok_time']) if hdr else None
    for i, item in enumerate(ev):
        if not isinstance(item, dict):
            errors.append(evidence_item_error(i, item))
            continue
        path = item.get('path')
        want = item.get('sha256')
        check = item.get('check')
        if not path or not want or not check:
            errors.append('evidence_incomplete:index=' + str(i) + ':' + json.dumps(item, ensure_ascii=False)[:200])
            continue
        fp = W / path if not pathlib.Path(path).is_absolute() else pathlib.Path(path)
        if not fp.is_file():
            errors.append('evidence_missing:' + str(path))
            continue
        got = sha(fp)
        if got != want:
            errors.append('evidence_sha_mismatch:' + str(path) + ':' + got)
        # Hop3: evidence files do not require mtime later than HEADER. SHA is still recomputed.
    for rel in ['HEADER_IMPLEMENT.json', 'STATUS_IMPLEMENT.md']:
        if not (W / rel).is_file():
            errors.append('missing_required:' + rel)
    if (W / 'STATUS_IMPLEMENT.md').is_file():
        raw = (W / 'STATUS_IMPLEMENT.md').read_bytes()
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
    errors.extend(scan_chapter9_produced())
    if d.get('result') == 'PASS' and not implementation_slice_present():
        errors.append('PASS_but_no_implementation_slice')
    if errors:
        preserve_session_exit(exit_path)
        # Never rewrite a FAIL into PASS to satisfy the gate.
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = errors
        write(exit_path, d)
        return d
    if code not in (0, None) and d.get('result') == 'PASS':
        preserve_session_exit(exit_path)
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = ['codex_exec_nonzero:' + str(code)]
        write(exit_path, d)
    return d


def preflight_workdir():
    if normpath(W) != normpath(EXPECTED_WORKDIR):
        raise RuntimeError('unexpected_workdir:' + str(W))
    for d in FORBIDDEN_WRITE_DIRS:
        if normpath(W) == normpath(d) or normpath(W).startswith(normpath(d) + os.sep):
            raise RuntimeError('workdir_inside_forbidden:' + d)


def main():
    global MODEL, EFFORT, TIER, OFFICIAL, exe, hdr, child, done
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True)
    parser.add_argument('--effort', required=True)
    parser.add_argument('--tier', required=True)
    parser.add_argument('--codex-exe', required=True)
    a = parser.parse_args()
    MODEL, EFFORT, TIER = a.model, a.effort, a.tier
    d = None
    code = None
    ver = None
    try:
        preflight_workdir()
        if (MODEL, EFFORT, TIER) != ('gpt-6.2-sol', 'max', 'default'):
            raise RuntimeError('requested_tier_not_authorized:' + str((MODEL, EFFORT, TIER)))
        if TIER == 'priority':
            raise RuntimeError('priority_forbidden')
        if (W / 'RUNNING.lock').exists():
            try:
                lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
                old_pid = lk.get('pid')
            except Exception:
                old_pid = None
            alive = False
            if old_pid:
                tl = subprocess.run(['tasklist', '/FI', 'PID eq ' + str(old_pid)], capture_output=True, text=True).stdout
                alive = ('PID' in tl) and (str(old_pid) in tl) and ('No tasks are running' not in tl)
            if alive:
                raise RuntimeError('existing_same_task_lock_do_not_take_over')
            log('NOTE stale_RUNNING.lock_present_pid_dead_will_overwrite_without_deleting')
        discovered = find_official_exe()
        exe = pathlib.Path(a.codex_exe)
        if not discovered:
            raise RuntimeError('official_windowsapps_codex_not_found:' + PREFERRED_OFFICIAL)
        if normpath(exe) != normpath(discovered):
            raise RuntimeError('codex_exe_not_preferred_official:' + str(exe) + ':expected:' + str(discovered))
        exe_s = str(exe)
        for banned in FORBIDDEN_EXE_PREFIXES:
            if normpath(exe_s).startswith(normpath(banned)):
                raise RuntimeError('codex_exe_is_forbidden_app_binary:' + exe_s)
        if not exe.is_file():
            raise RuntimeError('codex_exact_binary_missing')
        ver = official_version(exe)
        if not ver.startswith(EXPECTED_OFFICIAL_VERSION_PREFIX):
            raise RuntimeError('official_version_mismatch:' + ver + ':expected_prefix:' + EXPECTED_OFFICIAL_VERSION_PREFIX)
        OFFICIAL = str(exe)
        frozen = frozen_static_ok()
        if frozen:
            raise RuntimeError('frozen_files_invalid:' + ';'.join(frozen))
        if not PROMPT.is_file():
            raise RuntimeError('missing_PROMPT')
        if not BRIEF.is_file() or sha(BRIEF) != BRIEF_PRE_DEADLINE_SHA:
            raise RuntimeError('brief_pre_deadline_sha_mismatch:' + (sha(BRIEF) if BRIEF.is_file() else 'missing'))
        record_models_cache()
        lock()
        if not implementation_slice_present():
            raise RuntimeError('implementation_missing_stop_do_not_rewrite_empty_workdir')
        (W / 'STATUS_IMPLEMENT.md').write_text(
            '# 006 工作流 v2 试跑 / IMPLEMENT（冻结技术说明 v1.2 · 第三趟收口）\n状态：执行中，保留第二趟已有实现，禁止任何删除，补齐官方证据；这不是实现完成，不是能玩结论，不是出包或可交实拖。\n工作区：' + str(W) + '\n执行机：公司 PC BJQJPC-0853\nhop=3 try=3\n',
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
        if 'windows.sandbox="elevated"' not in cmd:
            raise RuntimeError('windows_sandbox_elevated_required_this_hop')
        if re.search(r'windows\.sandbox="(?!elevated")', joined):
            raise RuntimeError('windows_sandbox_value_not_authorized:' + joined)
        for attempt in range(1, 7):
            write(W / 'LAUNCH_IMPLEMENT.json', {
                'command': cmd,
                'time': now(),
                'attempt': attempt,
                'runner_pid': os.getpid(),
                'codex_exe': str(exe),
                'official_version': ver,
                'official_windowsapps': True,
                'ignore_user_config': True,
                'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
                'windows_sandbox_override': 'elevated',
                'sandbox_cli': 'workspace-write',
                'service_tier': TIER,
                'model': MODEL,
                'effort': EFFORT,
                'priority_forbidden': True,
                'stage': STAGE,
                'hop': 3,
                'try': 3,
                'prompt_sha256': sha(PROMPT),
                'brief_sha256': sha(BRIEF),
                'not_resume_of': list(FORBIDDEN_SESSION_PREFIXES),
                'machine': MACHINE,
                'machineId': MID,
                'machine_change_reason': None,
            })
            log('START attempt=' + str(attempt) + ' exe=' + str(exe) + ' ver=' + ver)
            if attempt > 1:
                for src_log, kind in ((OUT_LOG, 'out.jsonl'), (ERR_LOG, 'err.log')):
                    if src_log.exists() and src_log.stat().st_size:
                        dest = R / ('codex_implement.attempt_' + str(attempt - 1) + '.' + kind)
                        dest.write_bytes(src_log.read_bytes())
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
                            write(W / 'HEADER_IMPLEMENT.json', hdr)
                            append_brief_deadline(hdr)
                            note_cloudflare_auth_if_any()
                            lock()
                            log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                            blocked = header_block_reason(hdr)
                            if blocked:
                                write(W / 'HEADER_IMPLEMENT_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                                fail_exit(blocked)
                                terminate_own()
                                raise RuntimeError(blocked)
                        elif time.monotonic() - hstart > 300:
                            fail_exit('header_timeout_before_verification')
                            terminate_own()
                            raise RuntimeError('header_timeout')
                    else:
                        hits = real_policy_block()
                        if hits:
                            write(W / 'POLICY_BLOCK_IMPLEMENT.json', {'time': now(), 'hits': hits})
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
            if hdr and not (W / 'HEADER_IMPLEMENT.json').exists():
                write(W / 'HEADER_IMPLEMENT.json', hdr)
                append_brief_deadline(hdr)
            if hdr:
                note_cloudflare_auth_if_any()
                blocked = header_block_reason(hdr)
                if blocked:
                    write(W / 'HEADER_IMPLEMENT_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                    d = fail_exit(blocked)
                    break
            hits = real_policy_block()
            if hits:
                write(W / 'POLICY_BLOCK_IMPLEMENT.json', {'time': now(), 'hits': hits})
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
                write(W / 'CAPACITY_WAIT_IMPLEMENT.json', {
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
                write(W / 'ASK_IMPLEMENT.json', json.loads(ask.group(1)))
                lock('waiting_ask')
                d = fail_exit('waiting_ask_not_approved')
            else:
                d = validate_exit(code)
        done = True
    except BaseException as e:
        log('ERROR ' + repr(e))
        write(R / 'RUNNER_ERROR_IMPLEMENT.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
        d = fail_exit(str(e))
        terminate_own()
    finally:
        if not done and d is None:
            d = fail_exit('abnormal_runner_exit')
        result = d.get('result', 'FAIL') if d else 'FAIL'
        write(R / 'EXIT_runner_IMPLEMENT.flag', {
            'result': result,
            'stage': STAGE,
            'session': hdr['session_id'] if hdr else None,
            'time': now(),
            'exit_path': str(W / 'EXIT_IMPLEMENT.json'),
            'exit_sha256': sha(W / 'EXIT_IMPLEMENT.json') if (W / 'EXIT_IMPLEMENT.json').exists() else None,
            'frozen_after': frozen_static_ok(),
        })
        write(W / 'NOTIFICATION_PENDING_IMPLEMENT.json', {
            'result': result,
            'time': now(),
            'exit': str(W / 'EXIT_IMPLEMENT.json'),
            'reason': '未验通webhook，待通知；未发送外部通知；本岗未自建例程，未把 webhook 当成已通',
        })
        (R / 'STATUS_runner_IMPLEMENT.md').write_text(
            '# runner收尾 IMPLEMENT\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(W / 'EXIT_IMPLEMENT.json') + '\n',
            encoding='utf-8',
        )
        if (W / 'RUNNING.lock').exists():
            try:
                lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
                if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                    if (W / 'ASK_IMPLEMENT.json').exists():
                        lock('waiting_ask')
                    else:
                        write(W / 'RUNNING.lock', dict(lock_payload('exited'), result=result, heartbeat=now()))
            except Exception:
                pass
        log('EXIT ' + result)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# IMPL_CODEX_007P01 runner. NEVER delete any file or directory.
# No rm, rmdir, del, Remove-Item, os.remove, Path.unlink, shutil.rmtree,
# directory emptying, or truncating a file to fake a cleanup.
# FAIL/ASK do not auto-reopen. Empty evidence cannot be PASS.
# Never rewrite FAIL into PASS.
# Do not write into 006 dirs, EFFECT_3 verify dirs, or 007 video/coloring dirs.
# Do not resume forbidden sessions. Do not modify global config.toml.
# This session implements the frozen plan and delivers a runnable official package.
# Do not start or inspect Antigravity. Do not resume the tech-plan session.
# Do not write into 007_tech_plan_007p01.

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
FORBIDDEN_EXE_PREFIXES = (
    r'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
    r'C:\Users\Administrator\.local\bin',
)
EXPECTED_OFFICIAL_VERSION_PREFIX = 'codex-cli 0.171.0-alpha.13.2'
STAGE = 'IMPL_CODEX_007P01'
HOP = 1
LOCK_NAME = 'RUNNING_IMPL_CODEX_007P01.lock'
FORBIDDEN_SESSION_PREFIXES = (
    '01a230bd-481b-7c31-83c9-cdb574cbe753',
    '01a230bd',
    '01a23064-95fe-7f63-b5ab-e06a412f9c50',
    '01a23064',
    '01a22c01-2ce0-7f13-b685-c75064b0cd1e',
    '01a22c01',
    '01a22bd1-1015-7532-bd12-dd38c69d390f',
    '01a22bd1',
    '01a22b44-58d2-7952-9a11-827d963aff60',
    '01a22b44',
    '01a22590-c1e7-7881-ac9d-6f3f2a06a391',
    '01a22590',
    '01a224bc-c8ad-7000-8dbf-78571eb83b57',
    '01a224bc',
    '01a22165',
    '01a2216d',
    '01a221c5',
    '01a21d0f',
    '01a21db6',
    '01a21fac',
    '01a21e20',
    '01a220d8',
    '01a21bbb',
    '01a22267',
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
INPUT_SHA = {'PROMPT_IMPL_CODEX_007P01.md': 'ccdb6e0efc5da7e0397404095012e890518192af74c3886251456796d924491b', 'materials\\BRIEF_IMPL_007P01.md': 'b2bfb68fe53a6b7820f4c1f4efe43e64daed214cdc61196d32d334ddc4faaf90', 'materials\\TECH_PLAN_007P01.md': '919ffd39dc4a3f78bd92d48324010075a43d7b061b6596f67b54d7f58acfdcc1', 'materials\\FREEZE_TECH_PLAN_007P01.md': '74175674bd3d0eeb3e5ca3f5a056b4e1a132b1b58ff8ab867f37379d426327dc', 'materials\\CREATIVE_PLAN.md': '7b75bc6a91fb7966cd6c6919eb7d429ee0c016bdfef3013f8aacb570b5463cb1', 'rules\\START.md': '8d963941ca73786278ed445d1755b62d3ba1597bde11ecda553dd9a442a6cc93', 'rules\\AGENTS.md': '0545bd66bad5b5b0a911149e0fb6d83aba82540a01f0a4b4b131f2c96e6520e4', 'rules\\K2.md': '6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505', 'rules\\PLAYABLE_DEMO_WORKFLOW.md': '474a1539392743cde3acc6acecf0e65c27a5ed347f8b2deb339c304ef7adeabc', 'rules\\PLAYABLE_COMMON_RULES_v1.1.html': '55a9da048290a11648221d34b0e139a6e857f81c0137b478aad77fe3d72ae00a'}
INPUT_BYTES = {'PROMPT_IMPL_CODEX_007P01.md': 9199, 'materials\\BRIEF_IMPL_007P01.md': 8192, 'materials\\TECH_PLAN_007P01.md': 37818, 'materials\\FREEZE_TECH_PLAN_007P01.md': 2069, 'materials\\CREATIVE_PLAN.md': 20469, 'rules\\START.md': 1740, 'rules\\AGENTS.md': 33773, 'rules\\K2.md': 2884, 'rules\\PLAYABLE_DEMO_WORKFLOW.md': 12386, 'rules\\PLAYABLE_COMMON_RULES_v1.1.html': 9602}
EXPECTED_WORKDIR = r'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
FORBIDDEN_WRITE_DIRS = ['C:\\Users\\Administrator\\Documents\\Codex\\2026-12-01\\007_tech_plan_007p01', 'C:\\Users\\Administrator\\Documents\\Codex\\2026-12-01\\006_layout_inertia_v1_5_astra_ultra', 'C:\\Users\\Administrator\\Documents\\Codex\\2026-11-30\\006_layout_inertia_v1_5', 'C:\\Users\\Administrator\\Documents\\Codex\\2026-11-30\\006_expand_combat_v1_4', 'C:\\Users\\Administrator\\Documents\\Codex\\2026-11-30\\006_editor_compare', 'C:\\Users\\Administrator\\k2_replica', 'C:\\Users\\Administrator\\codex-runs\\006_workflow_v2_impl', 'C:\\Users\\Administrator\\codex-runs\\006_workflow_v2_impl_v1_2', 'C:\\Users\\Administrator\\codex-runs\\006_workflow_v2_revise_techplan', 'C:\\Users\\Administrator\\codex-runs\\006_workflow_v2_techplan', 'C:\\Users\\Administrator\\codex-runs\\006_gameplay_v05_brick', 'C:\\Users\\Administrator\\codex-runs\\006_gameplay_v05_wall', 'C:\\Users\\Administrator\\codex-runs\\006_gameplay_v04_scale', 'C:\\Users\\Administrator\\codex-runs\\board_next', 'C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3_r2', 'C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3', 'C:\\Users\\Administrator\\codex-runs\\006_gemini_codex_trial']
OUT_LOG = R / 'codex_impl_codex_007p01.out.jsonl'
ERR_LOG = R / 'codex_impl_codex_007p01.err.log'
PID_FILE = R / 'codex_impl_codex_007p01.pid'
LAST_MSG = R / 'last_message_impl_codex_007p01.md'
RUN_LOG = R / 'runner_impl_codex_007p01.log'
PROMPT = W / 'PROMPT_IMPL_CODEX_007P01.md'
BRIEF = W / 'materials' / 'BRIEF_IMPL_007P01.md'
HEADER_PATH = W / 'HEADER_IMPL_CODEX_007P01.json'
EXIT_PATH = W / 'EXIT_IMPL_CODEX_007P01.json'
STATUS_PATH = W / 'STATUS_IMPL_CODEX_007P01.md'
ASK_PATH = W / 'ASK_IMPL_CODEX_007P01.json'
LOCK_PATH = W / LOCK_NAME
PACKAGE_STATUS_HINT = True  # formal package path must appear in STATUS/evidence; tech plan is input-only
TECH_PLAN_INPUT = W / 'materials' / 'TECH_PLAN_007P01.md'
OFFICIAL = None
IGNORE_USER_CONFIG_REASON = (
    'Company PC C:\\Users\\Administrator\\.codex\\config.toml currently sets model=gpt-6.2-astra and [windows] sandbox=elevated; '
    '--ignore-user-config is required to pin gpt-6.2-astra / reasoning ultra / service_tier default for this K2_007P01 implementation new session. '
    'Authorized this hop only: CLI -c windows.sandbox="elevated" so the sandbox can be workspace-write under ignore-user-config. '
    'Global config.toml was not modified. danger-full-access / bypass were not passed.'
)
exe = None


def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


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
        'hop': HOP,
        'try': 1,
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
        'note': 'IMPL_CODEX_007P01 company PC new workdir lock only. Never delete any file. Must not touch 006 locks, EFFECT_3 verify dirs, 007 video/coloring locks, or 007_tech_plan_007p01. Do not resume 01a230bd-481b-7c31-83c9-cdb574cbe753.',
    }


def lock(state='running'):
    write(LOCK_PATH, lock_payload(state))


def terminate_own():
    if child and child.poll() is None:
        subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True)


def preserve_session_exit(exit_path):
    exit_path = pathlib.Path(exit_path)
    if not exit_path.is_file():
        return None
    dest = W / 'EXIT_IMPL_CODEX_007P01.json.session_written'
    raw = exit_path.read_bytes()
    if dest.exists():
        stamp = datetime.datetime.now(TZ).strftime('%Y%m%d_%H%M%S')
        dest = W / ('EXIT_IMPL_CODEX_007P01.json.session_written_' + stamp)
    dest.write_bytes(raw)
    return dest


def fail_exit(reason):
    preserved = preserve_session_exit(EXIT_PATH)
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
    write(EXIT_PATH, d)
    return d


def input_sha_ok():
    errors = []
    for name, want in INPUT_SHA.items():
        fp = W / name
        if not fp.is_file():
            errors.append('input_missing:' + name)
            continue
        got = sha(fp)
        n = fp.stat().st_size
        if got != want:
            errors.append('input_sha_changed:' + name + ':' + got)
        want_n = INPUT_BYTES.get(name)
        if want_n is not None and n != want_n:
            errors.append('input_bytes_changed:' + name + ':' + str(n))
    return errors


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
            pth = normpath(path.get('path') or '').rstrip('\\')
            if pth == work or work.startswith(pth + '\\') or pth.startswith(work + '\\'):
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
            'hop': HOP,
        }
        write(W / 'HEADER_ROLLOUT_SOURCE.json', {'session_meta': meta, 'turn_context': tc, 'thread_settings_applied': ts})
        return h
    return None


def write_deadline(h):
    write(W / 'DEADLINE_IMPL_CODEX_007P01.json', {
        'header_ok_time': h['header_ok_time'],
        'deadline_time': h['deadline_time'],
        'timezone': 'Asia/Shanghai',
        'rule': 'HEADER_OK+90 minutes; BRIEF bytes left unchanged to keep contract SHA',
        'brief_sha256': sha(BRIEF) if BRIEF.is_file() else None,
        'brief_not_modified': True,
        'box_original_not_modified': True,
    })
    flag = W / 'HEADER_OK.flag'
    flag.write_text(h['header_ok_time'] + ' ' + h['session_id'] + '\n', encoding='utf-8')


def official_version(path):
    out = subprocess.check_output([str(path), '--version'], text=True).strip()
    return out.splitlines()[0] if out else out


def find_official_exe():
    preferred = pathlib.Path(PREFERRED_OFFICIAL)
    if preferred.is_file():
        return preferred
    root = pathlib.Path(r'C:\Program Files\WindowsApps')
    if not root.is_dir():
        return None
    found = []
    for p in root.glob(r'OpenAI.Codex_*\app\resources\codex.exe'):
        if p.is_file():
            found.append(p)
    if not found:
        return None
    found.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    return found[0]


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
        'requested_model': MODEL,
        'has_ultra': EFFORT in efforts, 'requested_effort': EFFORT,
        'efforts': efforts,
    })
    write(W / 'MODEL_AVAILABILITY_IMPL_CODEX_007P01.json', rec)
    return rec


def evidence_item_error(index, item):
    preview = json.dumps(item, ensure_ascii=False)[:200] if not isinstance(item, bytes) else repr(item)[:200]
    return 'evidence_item_not_object:index=' + str(index) + ':expected_{check,path,sha256}_object:got:' + type(item).__name__ + ':' + preview


def header_ok_datetime():
    if not hdr or not hdr.get('header_ok_time'):
        return None
    return datetime.datetime.fromisoformat(hdr['header_ok_time'])


def validate_exit(code):
    errors = []
    if not hdr:
        errors.append('HEADER_missing')
    if not EXIT_PATH.is_file():
        errors.append('EXIT_missing')
        return fail_exit('validate_exit:' + ';'.join(errors))
    try:
        d = json.loads(EXIT_PATH.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append('EXIT_unreadable:' + repr(e))
        preserve_session_exit(EXIT_PATH)
        return fail_exit('validate_exit:' + ';'.join(errors))
    if d.get('stage') != STAGE:
        errors.append('wrong_stage')
    if hdr and d.get('session') != hdr['session_id']:
        errors.append('wrong_session')
    if d.get('result') not in ('PASS', 'FAIL'):
        errors.append('bad_result')
    if ASK_PATH.exists() and d.get('result') == 'PASS':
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
    input_norm = {normpath(W / name) for name in INPUT_SHA}
    t0 = header_ok_datetime()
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
        if t0 and normpath(fp) not in input_norm:
            mtime = datetime.datetime.fromtimestamp(fp.stat().st_mtime, TZ)
            if mtime < t0:
                errors.append('evidence_mtime_before_header_ok:' + str(path))
    for rel_path in [HEADER_PATH, STATUS_PATH]:
        if not rel_path.is_file():
            errors.append('missing_required:' + rel_path.name)
    if d.get('result') == 'PASS':
        extra_keys = sorted(set(d.keys()) - {'result', 'session', 'stage', 'evidence'})
        if extra_keys:
            errors.append('EXIT_unexpected_keys:' + ','.join(extra_keys))
        t0p = header_ok_datetime()
        if STATUS_PATH.is_file() and t0p:
            mtime = datetime.datetime.fromtimestamp(STATUS_PATH.stat().st_mtime, TZ)
            if mtime < t0p:
                errors.append('STATUS_mtime_before_header_ok')
        skip_names = {
            STATUS_PATH.name, EXIT_PATH.name, HEADER_PATH.name, 'HEADER_OK.flag',
            'LAUNCH_IMPL_CODEX_007P01.json', 'DEADLINE_IMPL_CODEX_007P01.json', LOCK_NAME, PROMPT.name,
            'HEADER_ROLLOUT_SOURCE.json', 'MODEL_AVAILABILITY_IMPL_CODEX_007P01.json',
            'NOTIFICATION_PENDING_IMPL_CODEX_007P01.json',
        }
        package_items = []
        for item in ev:
            if not isinstance(item, dict):
                continue
            path = item.get('path') or ''
            fp = W / path if not pathlib.Path(path).is_absolute() else pathlib.Path(path)
            name = fp.name
            if name in skip_names or name in INPUT_SHA or normpath(fp) in input_norm:
                continue
            if any(normpath(fp) == normpath(W / rel) or normpath(fp) == normpath(rel) for rel in INPUT_SHA):
                continue
            package_items.append(item)
        if not package_items:
            errors.append('missing_required:formal_package_evidence')
    if STATUS_PATH.is_file():
        raw = STATUS_PATH.read_bytes()
        if raw.startswith(b'\xef\xbb\xbf'):
            errors.append('STATUS_has_utf8_bom')
        if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'):
            errors.append('STATUS_not_utf8')
        try:
            st = raw.decode('utf-8')
        except UnicodeDecodeError:
            errors.append('STATUS_not_utf8')
            st = ''
        if '\ufffd' in st:
            errors.append('STATUS_has_u+fffd')
        if st and not re.search(r'[\u4e00-\u9fff]', st):
            errors.append('STATUS_missing_chinese')
        if '长决' in st:
            errors.append('STATUS_forbidden_wording_changjue')
        if '长击' in st:
            errors.append('STATUS_forbidden_wording_changji')
        if '甥' in st:
            errors.append('STATUS_forbidden_wording_sheng')
    errors.extend(input_sha_ok())
    if errors:
        preserve_session_exit(EXIT_PATH)
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = errors
        write(EXIT_PATH, d)
        return d
    if code not in (0, None) and d.get('result') == 'PASS':
        preserve_session_exit(EXIT_PATH)
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = ['codex_exec_nonzero:' + str(code)]
        write(EXIT_PATH, d)
    return d


def preflight_workdir():
    if normpath(W) != normpath(EXPECTED_WORKDIR):
        raise RuntimeError('unexpected_workdir:' + str(W))
    for d in FORBIDDEN_WRITE_DIRS:
        if normpath(W) == normpath(d) or normpath(W).startswith(normpath(d) + os.sep):
            raise RuntimeError('workdir_inside_forbidden:' + d)
    name = pathlib.Path(normpath(W)).name
    forbidden_names = ('007_tech_plan_007p01', '006_layout_inertia_v1_5_astra_ultra', '006_layout_inertia_v1_5', '006_expand_combat_v1_4', '006_editor_compare')
    if name in forbidden_names or name.startswith('006_'):
        raise RuntimeError('workdir_name_forbidden:' + str(W))
    low = normpath(W).lower()
    if 'effect_3' in low or '006_layout_inertia' in low or '006_expand_combat' in low or '006_editor_compare' in low or low.endswith('\\007_tech_plan_007p01') or '\\007_tech_plan_007p01\\' in low:
        raise RuntimeError('workdir_path_forbidden:' + str(W))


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
        if (MODEL, EFFORT, TIER) != ('gpt-6.2-astra', 'ultra', 'default'):
            raise RuntimeError('requested_tier_not_authorized:' + str((MODEL, EFFORT, TIER)))
        if TIER == 'priority':
            raise RuntimeError('priority_forbidden')
        if LOCK_PATH.exists():
            try:
                lk = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
                old_pid = lk.get('pid')
            except Exception:
                old_pid = None
            alive = False
            if old_pid:
                tl = subprocess.run(['tasklist', '/FI', 'PID eq ' + str(old_pid)], capture_output=True, text=True).stdout
                alive = ('PID' in tl) and (str(old_pid) in tl) and ('No tasks are running' not in tl)
            if alive:
                raise RuntimeError('existing_same_task_lock_do_not_take_over')
            log('NOTE stale_RUNNING_IMPL_CODEX_007P01.lock_present_pid_dead_will_overwrite_without_deleting')
        discovered = find_official_exe()
        exe = pathlib.Path(a.codex_exe)
        if not discovered:
            raise RuntimeError('official_windowsapps_codex_not_found:' + PREFERRED_OFFICIAL)
        if normpath(exe) != normpath(discovered) and pathlib.Path(PREFERRED_OFFICIAL).is_file():
            raise RuntimeError('codex_exe_not_preferred_official:' + str(exe) + ':expected:' + str(discovered))
        if not pathlib.Path(PREFERRED_OFFICIAL).is_file():
            # version changed; use current WindowsApps official binary discovered above
            if 'WindowsApps' not in str(discovered):
                raise RuntimeError('discovered_exe_not_windowsapps:' + str(discovered))
            if normpath(exe) != normpath(discovered):
                raise RuntimeError('codex_exe_not_current_official:' + str(exe) + ':expected:' + str(discovered))
        exe_s = str(exe)
        for banned in FORBIDDEN_EXE_PREFIXES:
            if normpath(exe_s).startswith(normpath(banned)):
                raise RuntimeError('codex_exe_is_forbidden_app_binary:' + exe_s)
        if not exe.is_file():
            raise RuntimeError('codex_exact_binary_missing')
        ver = official_version(exe)
        if pathlib.Path(PREFERRED_OFFICIAL).is_file() and not ver.startswith(EXPECTED_OFFICIAL_VERSION_PREFIX):
            raise RuntimeError('official_version_mismatch:' + ver + ':expected_prefix:' + EXPECTED_OFFICIAL_VERSION_PREFIX)
        OFFICIAL = str(exe)
        bad = input_sha_ok()
        if bad:
            raise RuntimeError('input_files_invalid:' + ';'.join(bad))
        if not PROMPT.is_file():
            raise RuntimeError('missing_PROMPT')
        if not BRIEF.is_file() or sha(BRIEF) != INPUT_SHA[r'materials\BRIEF_IMPL_007P01.md']:
            raise RuntimeError('brief_sha_mismatch:' + (sha(BRIEF) if BRIEF.is_file() else 'missing'))
        record_models_cache()
        lock()
        STATUS_PATH.write_text(
            '# K2_007P01 实现 / IMPL_CODEX_007P01\n状态：执行中。本会话按冻结方案实现可运行正式包，不查看 Antigravity，不发给浩洋，不改冻结稿。这不是已定稿，也不是实机已验。\n工作区：' + str(W) + '\n执行机：公司 PC BJQJPC-0853\nhop=1\n档位：gpt-6.2-astra / ultra / default。\n',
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
            write(W / 'LAUNCH_IMPL_CODEX_007P01.json', {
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
                'hop': HOP,
                'try': attempt,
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
                        dest = R / ('codex_impl_codex_007p01.attempt_' + str(attempt - 1) + '.' + kind)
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
                            write(HEADER_PATH, hdr)
                            write_deadline(hdr)
                            lock()
                            log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                            blocked = header_block_reason(hdr)
                            if blocked:
                                write(W / 'HEADER_IMPL_CODEX_007P01_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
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
                            write(W / 'POLICY_BLOCK_IMPL_CODEX_007P01.json', {'time': now(), 'hits': hits})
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
            if hdr and not HEADER_PATH.exists():
                write(HEADER_PATH, hdr)
                write_deadline(hdr)
            if hdr:
                blocked = header_block_reason(hdr)
                if blocked:
                    write(W / 'HEADER_IMPL_CODEX_007P01_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                    d = fail_exit(blocked)
                    break
            hits = real_policy_block()
            if hits:
                write(W / 'POLICY_BLOCK_IMPL_CODEX_007P01.json', {'time': now(), 'hits': hits})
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
                if hdr:
                    d = fail_exit('capacity_after_header_ok_do_not_reopen')
                    break
                if attempt == 6:
                    raise RuntimeError('capacity_6_attempts_report_parent_same_machine_same_tier')
                write(W / 'CAPACITY_WAIT_IMPL_CODEX_007P01.json', {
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
                write(ASK_PATH, json.loads(ask.group(1)))
                lock('waiting_ask')
                d = fail_exit('waiting_ask_not_approved')
            else:
                d = validate_exit(code)
        done = True
    except BaseException as e:
        log('ERROR ' + repr(e))
        write(R / 'RUNNER_ERROR_IMPL_CODEX_007P01.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
        d = fail_exit(str(e))
        terminate_own()
    finally:
        if not done and d is None:
            d = fail_exit('abnormal_runner_exit')
        result = d.get('result', 'FAIL') if d else 'FAIL'
        write(R / 'EXIT_runner_IMPL_CODEX_007P01.flag', {
            'result': result,
            'stage': STAGE,
            'session': hdr['session_id'] if hdr else None,
            'time': now(),
            'exit_path': str(EXIT_PATH),
            'exit_sha256': sha(EXIT_PATH) if EXIT_PATH.exists() else None,
        })
        write(W / 'NOTIFICATION_PENDING_IMPL_CODEX_007P01.json', {
            'result': result,
            'time': now(),
            'exit': str(EXIT_PATH),
            'reason': '未验通webhook，待通知；未发送外部通知；本岗未自建例程，未把 webhook 当成已通',
        })
        (R / 'STATUS_runner_IMPL_CODEX_007P01.md').write_text(
            '# runner收尾 IMPL_CODEX_007P01\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(EXIT_PATH) + '\n本会话实现正式包。EXIT=PASS 不等于实机已验或已定稿。不得自行发给浩洋。\n',
            encoding='utf-8',
        )
        if LOCK_PATH.exists():
            try:
                lk = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
                if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                    if ASK_PATH.exists():
                        lock('waiting_ask')
                    else:
                        write(LOCK_PATH, dict(lock_payload('exited'), result=result, heartbeat=now()))
            except Exception:
                pass
        log('EXIT ' + result)


if __name__ == '__main__':
    main()

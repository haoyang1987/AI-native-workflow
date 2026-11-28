#!/usr/bin/env python3
import pathlib, sys, os, subprocess, json, hashlib, datetime, time, re, traceback, argparse, signal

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
MID = '1c4e281f-300d-4b31-ae1e-6f044a08cd59'
MACHINE = 'HaoyangMacBook Pro'
PREFERRED_OFFICIAL = '/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex'
EXPECTED_OFFICIAL_VERSION_PREFIX = 'codex-cli 0.171.0-alpha.13.2'
STAGE = 'IMPLEMENT'
FORBIDDEN_SESSION_PREFIXES = (
    '01a21d0f-b664-7963-98d9-84c35a422a37',
    '01a21db6-078a-7231-a7a1-d6140ac3fc99',
    '01a21e20-c5bf-7972-a599-7a834fc17977',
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
    'PROMPT_IMPLEMENT.md': '06d7b7ee8bffc10a220cfdc9e5b06ca99927fdc5dba20594dc83c107e57c4ebc',
    'FREEZE_TECH_PLAN.md': 'f81890b90bf717c4b8b58b25b41627dff84cf39d150333ebd2e5a6b49a9840aa',
    'TECH_PLAN.md': 'e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646',
    'TECH_PLAN.md.bak_freeze_v1': 'dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630',
    'CREATIVE_PLAN.md': '931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f',
    'TRIAL_KICKOFF.md': 'b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a',
    'APPROVED_RUNTIME_KEYS.md': '619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71',
    'rules/AGENTS_SECTION6.md': 'ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54',
    'rules/PLAYABLE_DEMO_WORKFLOW.md': 'dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
}
PREPLACED_INPUT_RELPATHS = set(FROZEN_STATIC.keys()) | {
    'BRIEF_IMPLEMENT_v1_1.md',
    'SHA_MANIFEST.json',
    'runner/run_implement.py',
    'runner/start_implement.sh',
    'runner/poll_header_implement.py',
}
BRIEF_PRE_DEADLINE_SHA = 'e66ce2705f7d1dc9810bde53efff1f70dbb948215fd68c3827c0938ecde7521e'
EXPECTED_WORKDIR = '/Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_impl_v1_1'
FORBIDDEN_WRITE_DIRS = [
    '/Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-27/006_workflow_v2_trial',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-27/rd_whitebox_editor_eval',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE',
]
OUT_LOG = R / 'codex_implement.out.jsonl'
ERR_LOG = R / 'codex_implement.err.log'
PID_FILE = R / 'codex_implement.pid'
LAST_MSG = R / 'last_message_implement.md'
RUN_LOG = R / 'runner_implement.log'
PROMPT = W / 'PROMPT_IMPLEMENT.md'
BRIEF = W / 'BRIEF_IMPLEMENT_v1_1.md'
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
    'Mac ~/.codex/config.toml currently sets model=gpt-6.2-astra and sandbox_mode=danger-full-access; '
    '--ignore-user-config is required to pin gpt-6.2-sol / reasoning max / service_tier default / sandbox workspace-write. '
    'Global config.toml was not modified.'
)
exe = None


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
        'machine_change_reason': 'Company PC BJQJPC-0853 is reserved this round for authorized 007 RG6 greybox; 006 IMPLEMENT must not share that Codex session. Do not wait for RG6. Do not kill company PC processes. Do not write company PC workdirs or rewrite 007 / v0.5 / old write / old implement / revise locks.',
        'note': 'IMPLEMENT v1.1 Mac workdir lock only. Must not touch box RUNNING.lock / RUNNING_IMPLEMENT.lock / RUNNING_REVISE_TECH_PLAN.lock, company PC locks, RUNNING_V05_BRICK.lock, NETPUB_GATE_COURSE lock, or other task locks.',
    }


def lock(state='running'):
    write(W / 'RUNNING.lock', lock_payload(state))


def terminate_own():
    if not child or child.poll() is not None:
        return
    try:
        os.killpg(child.pid, signal.SIGTERM)
    except Exception:
        try:
            child.terminate()
        except Exception:
            pass
    try:
        child.wait(timeout=10)
    except Exception:
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except Exception:
            try:
                child.kill()
            except Exception:
                pass


def fail_exit(reason):
    d = {'result': 'FAIL', 'stage': STAGE, 'session': hdr['session_id'] if hdr else None, 'reason': reason, 'evidence': []}
    write(W / 'EXIT_IMPLEMENT.json', d)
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
    work = str(workdir).rstrip('/')
    for ent in entries:
        if ent.get('access') != 'write':
            continue
        path = ent.get('path') or {}
        if path.get('type') == 'path':
            p = str(path.get('path') or '').rstrip('/')
            if p == work or work.startswith(p + '/') or p.startswith(work + '/'):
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
    dates = {
        datetime.datetime.now(TZ).strftime('%Y/%m/%d'),
        datetime.datetime.now(datetime.timezone.utc).strftime('%Y/%m/%d'),
    }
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
                'service_tier_evidence': 'explicit CLI override service_tier=default; no priority flag; --ignore-user-config because user config.toml has model=gpt-6.2-astra and sandbox_mode=danger-full-access; no windows.sandbox on Mac; thread_settings_applied.service_tier verified',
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
    backup = W / 'BRIEF_IMPLEMENT_v1_1.md.pre_deadline_backup'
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
    })


def chapter9_hits(text):
    return [m for m in CHAPTER9_MARKERS if m in text]


def scan_chapter9_produced():
    errors = []
    skip_dirs = {'.git', 'node_modules', '__pycache__', 'runner', 'rules', 'inputs'}
    skip_files = set(PREPLACED_INPUT_RELPATHS) | {
        'BRIEF_IMPLEMENT_v1_1.md',
        'BRIEF_IMPLEMENT_v1_1.md.pre_deadline_backup',
        'FREEZE_TECH_PLAN.md',
        'TECH_PLAN.md',
        'TECH_PLAN.md.bak_freeze_v1',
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
            if any(part in {'.git', 'node_modules', '__pycache__', 'runner', 'rules'} for part in fp.parts):
                continue
            return True
    return False


def official_version(path):
    out = subprocess.check_output([str(path), '--version'], text=True).strip()
    return out.splitlines()[0] if out else out


def find_official_exe():
    preferred = pathlib.Path(PREFERRED_OFFICIAL)
    if preferred.is_file() and os.access(preferred, os.X_OK):
        return preferred
    return None


def record_models_cache():
    cache = pathlib.Path.home() / '.codex/models_cache.json'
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
        if started and not is_preplaced_input(path):
            mtime = datetime.datetime.fromtimestamp(fp.stat().st_mtime, TZ)
            if mtime < started:
                errors.append('evidence_mtime_before_header:' + path)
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
        if str(W) == d or str(W).startswith(d.rstrip('/') + '/'):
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
            raise RuntimeError('existing_same_task_lock_do_not_take_over')
        discovered = find_official_exe()
        exe = pathlib.Path(a.codex_exe)
        if not discovered:
            raise RuntimeError('official_chatgpt_app_codex_not_found:' + PREFERRED_OFFICIAL)
        if exe.resolve() != discovered.resolve():
            raise RuntimeError('codex_exe_not_preferred_official:' + str(exe) + ':expected:' + str(discovered))
        if not exe.is_file() or not os.access(exe, os.X_OK):
            raise RuntimeError('codex_exact_binary_missing_or_not_executable')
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
        (W / 'STATUS_IMPLEMENT.md').write_text(
            '# 006 工作流 v2 试跑 / IMPLEMENT（冻结技术说明 v1.1）\n状态：执行中，正在按已冻结技术说明 v1.1 实现垂直切片；这不是实现完成，不是能玩结论，不是出包或可交实拖。\n工作区：' + str(W) + '\n执行机：HaoyangMacBook Pro\n',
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
        if '--resume' in cmd or 'danger-full-access' in joined or 'bypass' in joined or 'windows.sandbox' in joined:
            raise RuntimeError('forbidden_flag_in_command')
        for attempt in range(1, 7):
            write(W / 'LAUNCH_IMPLEMENT.json', {
                'command': cmd,
                'time': now(),
                'attempt': attempt,
                'runner_pid': os.getpid(),
                'codex_exe': str(exe),
                'official_version': ver,
                'official_chatgpt_app': True,
                'ignore_user_config': True,
                'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
                'windows_sandbox_override': None,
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
                'machine': MACHINE,
                'machineId': MID,
                'machine_change_reason': 'Company PC BJQJPC-0853 reserved for authorized 007 RG6 this round.',
            })
            log('START attempt=' + str(attempt) + ' exe=' + str(exe) + ' ver=' + ver)
            with PROMPT.open('rb') as inp, OUT_LOG.open('wb') as out, ERR_LOG.open('wb') as err:
                child = subprocess.Popen(cmd, stdin=inp, stdout=out, stderr=err, cwd=str(W), start_new_session=True)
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
            'reason': '未验通webhook，待父端唯一截止收口；未发送外部通知；本岗未自建例程',
        })
        (R / 'STATUS_runner_IMPLEMENT.md').write_text(
            '# runner收尾 IMPLEMENT\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(W / 'EXIT_IMPLEMENT.json') + '\n',
            encoding='utf-8',
        )
        if not (W / 'ASK_IMPLEMENT.json').exists() and (W / 'RUNNING.lock').exists():
            try:
                lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
                if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                    (W / 'RUNNING.lock').unlink()
            except Exception:
                pass
        log('EXIT ' + result)


if __name__ == '__main__':
    main()

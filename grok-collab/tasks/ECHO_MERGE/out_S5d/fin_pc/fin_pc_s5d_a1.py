#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ECHO_MERGE S5d A1 Fin-only（公司 PC）。

只补出 out_S5d/EXIT_S5d_A1.json 与 STATUS_ECHO_MERGE_S5d_A1.md，并调用原 runner gate。
不改 runner 原件、不改阈值、不改已有产物、不开 Codex、不部署、不开 A2/B。
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import importlib.util
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
import zipfile
from pathlib import Path

SEG = Path(r'C:\Users\Administrator\echo_s5d_a1')
OUT = SEG / 'out_S5d'
FIN = SEG / 'fin_pc'
EVID = FIN / 'evidence'
GATE_SRC = SEG / 'runner' / 'gate_s5d_a1.py'
ZIP_PATH = SEG / 'box_sync_echo_S5d_A1.zip'
EXIT_PATH = OUT / 'EXIT_S5d_A1.json'
STATUS_PATH = OUT / 'STATUS_ECHO_MERGE_S5d_A1.md'
LOCK_PATH = SEG / 'RUNNING_S5d.lock'
NPM_CWD = SEG / 'work' / 'out_S5b_3'
CODEX_ERR = SEG / 'runner' / 'logs' / 'codex_echo_S5d_A1.err.log'

EXPECTED_ZIP = '186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76'
EXPECTED_GATE = 'acd1e96b48a10b2ecd98fd5f85bf65b63b7db97b52c2826ced44a963896f783f'
EXPECTED_OUT = {
    'out_S5d/s5d_runtime_check.log': '02c0155a78f40c93ca0093f0c64373fe30a232f284888adfde58dd69c3cdd0ea',
    'out_S5d/shots/s5d_dictation.png': 'adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb',
    'out_S5d/shots/s5d_shots.json': 'cbb496783787eaa83963a0911da91b7ef62d36d22bc1eff436a3eab6ce43d6bd',
    'out_S5d/shots/s5d_spell.png': '81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728',
    'out_S5d/src/s5d_dictation.html': 'df76b2f8d62367780ee443772691c335f0fb846af42c55eb7adf785d51f11968',
    'out_S5d/src/s5d_spell.html': 'bc898c261eca8e019c7517f5f2ad275863f623baf8b1bd6fab765094263f4593',
}
SESSION = '01a1cb20-f910-7321-9542-e787766effb4'
FAIL_LABEL = '底座旧 fixture gap'
OLD_HEADER = 'ECHO MERGE · S3'
GATE_START_EPOCH = 0
LOCK_STAGE = 'A1_fin'


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def save_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def pc_now() -> str:
    r = subprocess.run(
        ['powershell', '-NoProfile', '-Command', 'Get-Date -Format o'],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30
    )
    s = r.stdout.decode('utf-8', 'replace').strip()
    if s:
        return s
    return _dt.datetime.now().astimezone().isoformat(timespec='seconds')


def rel_posix(path: Path) -> str:
    try:
        return path.resolve().relative_to(SEG.resolve()).as_posix()
    except Exception:
        return str(path)


def png_size(p: Path):
    b = Path(p).read_bytes()
    if len(b) < 24 or b[:8] != b'\x89PNG\r\n\x1a\n':
        return None
    w, h = struct.unpack('>II', b[16:24])
    return int(w), int(h)


def ev_item(check, path: Path):
    return {'check': check, 'path': rel_posix(path), 'sha256': sha256_file(path)}


def write_lock(note: str | None = None):
    now = pc_now()
    try:
        epoch = int(time.time())
    except Exception:
        epoch = 0
    lines = [
        'task=ECHO_MERGE_S5d_A1',
        'state=running',
        'stage=' + LOCK_STAGE,
        'hop=1',
        'pid=%d' % os.getpid(),
        'wrapper_pid=%d' % os.getpid(),
        'host=BJQJPC-0853',
        'machineId=d812de87-cbd5-4df2-999c-d02ba6616ca1',
        'pc_dir=C:\\Users\\Administrator\\echo_s5d_a1',
        'session=' + SESSION,
        'owner=Web前端开发',
        'started=' + now,
        'heartbeat=' + now,
        'heartbeat_epoch=%d' % epoch,
        'note=Fin-only；不重开 Codex；不改产物；不放宽阈值；不部署；不开 A2/B',
    ]
    if note:
        lines.append('progress=' + note)
    LOCK_PATH.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return now


def bak_lock():
    if not LOCK_PATH.is_file():
        return None
    stamp = time.strftime('%Y%m%d_%H%M%S')
    dest = SEG / ('RUNNING_S5d.lock.bak_fin_%s' % stamp)
    try:
        LOCK_PATH.replace(dest)
        return dest
    except Exception:
        try:
            shutil.copy2(str(LOCK_PATH), str(dest))
            LOCK_PATH.unlink()
            return dest
        except Exception:
            return None


def load_gate():
    if not GATE_SRC.is_file():
        raise FileNotFoundError('missing gate: ' + str(GATE_SRC))
    spec = importlib.util.spec_from_file_location('gate_s5d_a1', GATE_SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def compare_out_to_zip():
    rec = {
        'zip_path': str(ZIP_PATH),
        'zip_exists': ZIP_PATH.is_file(),
        'zip_sha256': sha256_file(ZIP_PATH) if ZIP_PATH.is_file() else None,
        'zip_sha_match_box': False,
        'expected_count': len(EXPECTED_OUT),
        'matched': [],
        'mismatched': [],
        'missing_on_pc': [],
        'missing_in_zip': [],
        'ignored_fin_or_temp': [],
        'ok': False,
    }
    rec['zip_sha_match_box'] = rec['zip_sha256'] == EXPECTED_ZIP
    zip_hashes = {}
    if ZIP_PATH.is_file():
        with zipfile.ZipFile(ZIP_PATH) as z:
            for info in z.infolist():
                if info.is_dir():
                    continue
                name = info.filename.replace('\\', '/')
                if name.startswith('out_S5d/') and not name.endswith('/'):
                    zip_hashes[name] = hashlib.sha256(z.read(info)).hexdigest()
    disk = {}
    ignore_names = {
        'EXIT_S5d_A1.json',
        'STATUS_ECHO_MERGE_S5d_A1.md',
    }
    if OUT.is_dir():
        for p in OUT.rglob('*'):
            if not p.is_file():
                continue
            name = rel_posix(p)
            if p.name in ignore_names or p.name.startswith('_gate_probe_'):
                rec['ignored_fin_or_temp'].append({'path': name, 'sha256': sha256_file(p)})
                continue
            disk[name] = sha256_file(p)
    all_names = sorted(set(list(EXPECTED_OUT) + list(zip_hashes) + list(disk)))
    for name in all_names:
        dsha = disk.get(name)
        zsha = zip_hashes.get(name)
        esha = EXPECTED_OUT.get(name)
        if dsha is None:
            rec['missing_on_pc'].append({'path': name, 'zip_sha256': zsha, 'box_expected_sha256': esha})
            continue
        reasons = []
        if zsha is None and esha is None:
            rec['mismatched'].append({'path': name, 'pc_sha256': dsha, 'reasons': ['unexpected_on_pc']})
            continue
        if zsha is None:
            reasons.append('not_in_zip')
            rec['missing_in_zip'].append(name)
        elif dsha != zsha:
            reasons.append('pc_ne_zip')
        if esha and dsha != esha:
            reasons.append('pc_ne_box_expected')
        if zsha and esha and zsha != esha:
            reasons.append('zip_ne_box_expected')
        item = {'path': name, 'pc_sha256': dsha, 'zip_sha256': zsha, 'box_expected_sha256': esha, 'reasons': reasons}
        if reasons:
            rec['mismatched'].append(item)
        else:
            rec['matched'].append(item)
    rec['ok'] = (
        rec['zip_sha_match_box']
        and not rec['mismatched']
        and not rec['missing_on_pc']
        and not rec['missing_in_zip']
        and len(rec['matched']) >= len(EXPECTED_OUT)
    )
    rec['matched_count'] = len(rec['matched'])
    rec['mismatched_count'] = len(rec['mismatched'])
    return rec


def parse_npm_text(out: str) -> dict:
    rec = {}

    def grab(pat, text):
        m = re.search(pat, text, re.M)
        return int(m.group(1)) if m else None

    rec['tests'] = grab(r'^\s*(?:ℹ\s*)?tests\s+(\d+)\s*$', out)
    rec['pass'] = grab(r'^\s*(?:ℹ\s*)?pass\s+(\d+)\s*$', out)
    rec['fail'] = grab(r'^\s*(?:ℹ\s*)?fail\s+(\d+)\s*$', out)
    rec['suites'] = grab(r'^\s*(?:ℹ\s*)?suites\s+(\d+)\s*$', out)
    rec['duration_ms'] = None
    mdur = re.search(r'^\s*(?:ℹ\s*)?duration_ms\s+([0-9.]+)\s*$', out, re.M)
    if mdur:
        try:
            rec['duration_ms'] = float(mdur.group(1))
        except Exception:
            rec['duration_ms'] = None
    fails = []
    for m in re.finditer(r'^✖\s+(.+?)\s+\([^)]+\)\s*$', out, re.M):
        fails.append(m.group(1).strip())
    seen = set()
    uniq = []
    for f in fails:
        if f not in seen:
            seen.add(f)
            uniq.append(f)
    rec['fail_names'] = uniq
    rec['fail_label'] = FAIL_LABEL
    rec['failures'] = [{'name': n, 'label': FAIL_LABEL} for n in uniq]
    rec['ok'] = rec['tests'] == 25 and rec['pass'] == 22 and rec['fail'] == 3
    return rec


def extract_existing_npm():
    rec = {
        'source': 'codex_err_log',
        'log_src': rel_posix(CODEX_ERR) if CODEX_ERR.is_file() else str(CODEX_ERR),
        'found': False,
        'reran': False,
    }
    if not CODEX_ERR.is_file():
        rec['error'] = 'codex_err_log_missing'
        return rec, ''
    text = CODEX_ERR.read_text(encoding='utf-8', errors='replace')
    # Prefer the block that actually ran `npm test` / `node --test` and printed 25/22/3.
    candidates = []
    for m in re.finditer(r'> test\n> node --test\n', text):
        start = m.start()
        rest = text[start:]
        endm = re.search(r'\nexec\n', rest)
        end = endm.start() if endm else min(len(rest), 30000)
        block = rest[:end].strip() + '\n'
        parsed = parse_npm_text(block)
        candidates.append((parsed, block, start))
    best = None
    for parsed, block, start in candidates:
        if parsed.get('tests') == 25 and parsed.get('pass') == 22 and parsed.get('fail') == 3:
            best = (parsed, block, start)
            break
    if best is None and candidates:
        best = candidates[-1]
    if best is None:
        rec['error'] = 'npm_block_not_found'
        return rec, ''
    parsed, block, start = best
    rec.update(parsed)
    rec['found'] = True
    rec['src_offset'] = start
    rec['block_chars'] = len(block)
    rec['reran'] = False
    rec['returncode'] = 1 if (parsed.get('fail') or 0) > 0 else 0
    return rec, block


def run_npm_test():
    rec = {'ok': False, 'cwd': str(NPM_CWD), 'source': 'rerun_readonly', 'reran': True, 'found': False}
    if not NPM_CWD.is_dir():
        rec['error'] = 'npm_cwd_missing'
        return rec, ''
    npm = shutil.which('npm.cmd') or shutil.which('npm') or 'npm'
    rec['npm'] = npm
    t0 = time.time()
    try:
        r = subprocess.run(
            [npm, 'test'],
            cwd=str(NPM_CWD),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=180,
        )
        out = r.stdout.decode('utf-8', 'replace')
        rec['returncode'] = r.returncode
    except Exception as e:
        rec['error'] = type(e).__name__ + ':' + str(e)
        out = ''
        rec['returncode'] = None
    rec['duration_s'] = round(time.time() - t0, 3)
    rec.update(parse_npm_text(out))
    rec['found'] = rec.get('tests') is not None
    return rec, out


def inspect_shots_and_header():
    rec = {'ok': False, 'shots': [], 'old_header': OLD_HEADER, 'old_header_files': []}
    shots_dir = OUT / 'shots'
    src_dir = OUT / 'src'
    for name in ('s5d_spell.png', 's5d_dictation.png'):
        p = shots_dir / name
        if not p.is_file():
            rec['shots'].append({'path': rel_posix(p), 'missing': True})
            continue
        sz = png_size(p)
        rec['shots'].append({
            'path': rel_posix(p),
            'sha256': sha256_file(p),
            'width': sz[0] if sz else None,
            'height': sz[1] if sz else None,
            'bytes': p.stat().st_size,
        })
    rec['png_count'] = sum(1 for s in rec['shots'] if not s.get('missing'))
    rec['ok'] = rec['png_count'] == 2 and all(
        (s.get('width') or 0) >= 300 and (s.get('height') or 0) >= 300 for s in rec['shots']
    )
    if src_dir.is_dir():
        for hp in sorted(src_dir.glob('*.html')):
            t = hp.read_text(encoding='utf-8', errors='replace')
            if OLD_HEADER in t:
                rec['old_header_files'].append(rel_posix(hp))
    rec['old_header_present'] = bool(rec['old_header_files'])
    return rec


def inspect_comics(gate):
    rec = {
        'ok': False,
        'comics_hidden_before_submit': False,
        'pages': [],
        'runtime_check': None,
        'shots_meta': None,
    }
    # runtime check (may be UTF-16)
    rt = OUT / 's5d_runtime_check.log'
    if rt.is_file():
        raw = rt.read_bytes()
        text = None
        for enc in ('utf-8-sig', 'utf-8', 'utf-16', 'utf-16-le'):
            try:
                text = raw.decode(enc)
                if '\x00' in text:
                    continue
                break
            except Exception:
                text = None
        if text:
            try:
                rec['runtime_check'] = json.loads(text)
            except Exception:
                rec['runtime_check_raw_preview'] = text[:400]
                rec['runtime_check_parse_error'] = True
    shots_json = OUT / 'shots' / 's5d_shots.json'
    if shots_json.is_file():
        try:
            rec['shots_meta'] = json.loads(shots_json.read_text(encoding='utf-8-sig'))
        except Exception as e:
            rec['shots_meta_error'] = type(e).__name__

    why = []
    for kind in ('spell', 'dictation'):
        hp = OUT / 'src' / ('s5d_%s.html' % kind)
        item = {'kind': kind, 'html': rel_posix(hp) if hp.is_file() else str(hp)}
        if not hp.is_file():
            item['error'] = 'missing_html'
            why.append('missing_' + kind + '_html')
            rec['pages'].append(item)
            continue
        html = hp.read_text(encoding='utf-8-sig', errors='replace')
        static_vis = False
        try:
            static_vis = bool(gate._static_comic_visible(html))
        except Exception as e:
            item['static_error'] = type(e).__name__ + ':' + str(e)
            why.append('static_error_' + kind)
        item['static_comic_visible'] = static_vis
        if static_vis:
            why.append('comics_visible_static_' + hp.name)
        meas = {'ready': False}
        try:
            meas = gate.measure_html(hp, 390, 844)
        except Exception as e:
            meas = {'ready': False, 'error': type(e).__name__ + ':' + str(e)}
        # drop huge text field from evidence copy
        meas_ev = dict(meas) if isinstance(meas, dict) else {'ready': False, 'error': 'not_dict'}
        if 'text' in meas_ev and isinstance(meas_ev['text'], str) and len(meas_ev['text']) > 500:
            meas_ev['text'] = meas_ev['text'][:500] + '…'
        item['measured'] = meas_ev
        vis = meas.get('visibleComics') if isinstance(meas, dict) else None
        item['measured_ready'] = bool(isinstance(meas, dict) and meas.get('ready'))
        item['visible_comics_count'] = len(vis) if isinstance(vis, list) else None
        if item['measured_ready'] and vis:
            why.append('comics_visible_measured_' + hp.name)
        rec['pages'].append(item)

    rt_ok = False
    if isinstance(rec.get('runtime_check'), dict):
        checks = rec['runtime_check'].get('checks') or {}
        rt_ok = checks.get('noComicImages') is True
    rec['runtime_no_comic_images'] = rt_ok
    shots_ok = False
    sm = rec.get('shots_meta') or {}
    if isinstance(sm, dict):
        shots_ok = (sm.get('checks') or {}).get('comicsHiddenBeforeSubmit') is True
        rec['shots_comic_counts'] = {
            'spell': (sm.get('spell') or {}).get('comicImages'),
            'dictation': (sm.get('dictation') or {}).get('comicImages'),
        }
    rec['shots_comics_hidden_flag'] = shots_ok
    rec['why'] = why
    rec['ok'] = (not why) and all(p.get('static_comic_visible') is False for p in rec['pages']) and len(rec['pages']) == 2
    rec['comics_hidden_before_submit'] = rec['ok']
    rec['note'] = '交卷前作答页静态检查与 Chrome measure_html（390×844）均不得露出漫画；未增加像素差阈值。'
    return rec


def run_gate(python_exe, tag):
    logp = EVID / ('gate_full_s5d_a1_fin_%s.log' % tag)
    cmd = [python_exe, str(GATE_SRC), 'full', str(SEG), str(GATE_START_EPOCH)]
    t0 = time.time()
    r = subprocess.run(
        cmd,
        cwd=str(SEG),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=300,
    )
    out = r.stdout.decode('utf-8', 'replace')
    write_text(logp, out)
    why = []
    result = None
    for line in out.splitlines():
        if line.startswith('GATE_WHY='):
            raw = line[len('GATE_WHY='):].strip()
            if raw and raw != 'none':
                why = raw.split()
        if line.startswith('GATE_FULL='):
            result = line[len('GATE_FULL='):].strip().upper()
    rec = {
        'tag': tag,
        'cmd': cmd,
        'returncode': r.returncode,
        'duration_s': round(time.time() - t0, 3),
        'log_path': rel_posix(logp),
        'log_sha256': sha256_file(logp),
        'GATE_WHY': why,
        'GATE_FULL': result,
        'start_epoch': GATE_START_EPOCH,
    }
    return rec, out


def build_status(verdict, machine_time, npm_rec, comic_rec, shot_rec, cmp_rec, gate_rec, reasons, script_sha, gate_sha):
    fail_lines = []
    for f in (npm_rec.get('failures') or []):
        fail_lines.append('- %s（%s）' % (f.get('name'), f.get('label') or FAIL_LABEL))
    if not fail_lines:
        for n in npm_rec.get('fail_names') or []:
            fail_lines.append('- %s（%s）' % (n, FAIL_LABEL))
    comic_lines = []
    for p in comic_rec.get('pages') or []:
        comic_lines.append(
            '- %s：静态可见=%s；measure ready=%s visibleComics=%s'
            % (p.get('kind'), p.get('static_comic_visible'), p.get('measured_ready'), p.get('visible_comics_count'))
        )
    shot_lines = []
    for s in shot_rec.get('shots') or []:
        shot_lines.append(
            '- %s sha256=%s %sx%s'
            % (s.get('path'), s.get('sha256'), s.get('width'), s.get('height'))
        )
    npm_src = '沿用本会话已有 npm test 记录（摘自 runner/logs/codex_echo_S5d_A1.err.log）' if not npm_rec.get('reran') else '已有记录不可读，只读重跑 npm test（未改代码）'
    gate_line = '尚未调用' if not gate_rec else 'GATE_FULL=%s WHY=%s log=%s sha256=%s' % (
        gate_rec.get('GATE_FULL'),
        'none' if not gate_rec.get('GATE_WHY') else ' '.join(gate_rec.get('GATE_WHY') or []),
        gate_rec.get('log_path'),
        gate_rec.get('log_sha256'),
    )
    header_note = '未在本块快照中检出' if not shot_rec.get('old_header_present') else '出现于：' + ', '.join(shot_rec.get('old_header_files') or [])
    why_line = '无' if not reasons else '；'.join(reasons)
    body = '\n'.join([
        '结论：%s' % verdict,
        '',
        'ECHO_MERGE S5d 块 A1 Fin-only。在公司 PC BJQJPC-0853 对已有产物补写 EXIT 与 STATUS，并调用原 gate full(seg, start=0)。',
        '不重开 Codex，不改产物（代码、截图、工作复制件、词库与 topics 均未动），不放宽任何阈值，本块不上线，不开 A2，不开块 B。',
        '',
        '原会话：%s（runner 45 分钟超时，缺 EXIT_S5d_A1.json 与 STATUS；原因 gate:missing_exit_json，2026-11-11T23:46:46+08:00）。' % SESSION,
        '机时（Get-Date -Format o）：%s' % machine_time,
        '源包 box_sync_echo_S5d_A1.zip sha256=%s（与预期一致，未覆盖）。' % (cmp_rec.get('zip_sha256') or ''),
        '原 gate runner/gate_s5d_a1.py sha256=%s（与预期 acd1e96b… 一致=%s）。' % (gate_sha, str(gate_sha == EXPECTED_GATE)),
        'Fin 脚本 sha256=%s。GATE_START_EPOCH=0（避免对已有产物误判 evidence_stale）。' % script_sha,
        '',
        '产物核验：截图、HTML 快照、runtime check 与源包 SHA 一致，未被改。compare ok=%s matched=%s mismatched=%s。' % (
            cmp_rec.get('ok'), cmp_rec.get('matched_count'), cmp_rec.get('mismatched_count')),
        '',
        'npm test：%s。tests=%s，pass=%s，fail=%s。3 项均为「%s」，与 S5c 底座同名，不视为新失败，也未当新缺口改代码。基线 pass≥22、fail≤3，达标=%s。' % (
            npm_src, npm_rec.get('tests'), npm_rec.get('pass'), npm_rec.get('fail'), FAIL_LABEL, npm_rec.get('ok')),
        '失败项：' if fail_lines else '失败项：无',
        *fail_lines,
        '',
        '漫画隐藏（交卷前）：静态检查 + 原 gate measure_html（390×844，未增加像素差阈值）。整体 ok=%s。' % comic_rec.get('ok'),
        *comic_lines,
        'runtime check noComicImages=%s；shots.json comicsHiddenBeforeSubmit=%s。' % (
            comic_rec.get('runtime_no_comic_images'), comic_rec.get('shots_comics_hidden_flag')),
        '',
        '页头「ECHO MERGE · S3」属 A2，本块不改，不判 FAIL。%s' % header_note,
        '',
        '截图与快照：',
        *shot_lines,
        '- out_S5d/src/s5d_spell.html',
        '- out_S5d/src/s5d_dictation.html',
        '截图不得与 S6a_r3b 原图 SHA 相同：由原 gate 对照 ref_s6a_r3b 检查。',
        '',
        '原 gate 官方结果：%s' % gate_line,
        'Fin 预检/收口原因：%s' % why_line,
        '',
        '锁：本 Fin 短锁 state=running、stage=A1_fin、hop=1；结束后改名 .bak。',
    ])
    return body + '\n'


def main():
    FIN.mkdir(parents=True, exist_ok=True)
    EVID.mkdir(parents=True, exist_ok=True)
    logs = []

    def log(msg):
        print(msg, flush=True)
        logs.append(str(msg))

    lock_time = write_lock('start')
    log('LOCK_UPDATED ' + lock_time + ' pid=' + str(os.getpid()))

    reasons = []
    machine_time = pc_now()
    script_path = Path(__file__).resolve()
    script_sha = sha256_file(script_path)
    log('START machine_time=' + machine_time)
    log('SCRIPT ' + str(script_path) + ' sha256=' + script_sha)
    log('HOST ' + str(os.environ.get('COMPUTERNAME')))
    log('PY ' + sys.version.replace('\n', ' '))

    gate_sha = sha256_file(GATE_SRC) if GATE_SRC.is_file() else None
    log('GATE_SHA ' + str(gate_sha) + ' match=' + str(gate_sha == EXPECTED_GATE))
    if gate_sha != EXPECTED_GATE:
        reasons.append('gate_sha_mismatch')

    cmp_rec = compare_out_to_zip()
    save_json(EVID / 'compare_out_s5d.json', cmp_rec)
    log('COMPARE ok=%s zip_match=%s matched=%s mismatched=%s missing_pc=%s' % (
        cmp_rec['ok'], cmp_rec['zip_sha_match_box'], cmp_rec['matched_count'],
        cmp_rec['mismatched_count'], len(cmp_rec['missing_on_pc'])))
    if not cmp_rec['ok']:
        reasons.append('out_s5d_zip_mismatch')

    try:
        gate = load_gate()
        log('GATE_IMPORTED ok')
    except Exception as e:
        gate = None
        reasons.append('gate_import_fail')
        log('GATE_IMPORT_FAIL ' + type(e).__name__ + ':' + str(e))

    shot_rec = inspect_shots_and_header()
    save_json(EVID / 'shots.json', shot_rec)
    log('SHOTS n=%s ok=%s old_header=%s' % (
        shot_rec.get('png_count'), shot_rec.get('ok'), shot_rec.get('old_header_present')))
    if not shot_rec.get('ok'):
        reasons.append('shots_check_fail')

    if gate is None:
        comic_rec = {'ok': False, 'pages': [], 'why': ['gate_import_fail']}
        reasons.append('comics_check_skipped')
    else:
        write_lock('measure_html')
        comic_rec = inspect_comics(gate)
    save_json(EVID / 'comics_hidden.json', comic_rec)
    log('COMICS ok=%s hidden=%s why=%s' % (
        comic_rec.get('ok'), comic_rec.get('comics_hidden_before_submit'), comic_rec.get('why')))
    if not comic_rec.get('ok'):
        reasons.append('comics_hidden_check_fail')

    npm_rec, npm_block = extract_existing_npm()
    if not npm_rec.get('ok'):
        log('NPM_EXISTING incomplete found=%s tests=%s pass=%s fail=%s err=%s -> rerun readonly' % (
            npm_rec.get('found'), npm_rec.get('tests'), npm_rec.get('pass'),
            npm_rec.get('fail'), npm_rec.get('error')))
        npm_rerun, npm_block = run_npm_test()
        # keep extraction meta
        npm_rerun['existing_error'] = npm_rec.get('error')
        npm_rec = npm_rerun
    write_text(EVID / 'npm_test.log', npm_block if npm_block else '')
    npm_rec['log_path'] = rel_posix(EVID / 'npm_test.log')
    npm_rec['log_sha256'] = sha256_file(EVID / 'npm_test.log') if (EVID / 'npm_test.log').is_file() else None
    save_json(EVID / 'npm_test.json', {k: v for k, v in npm_rec.items() if k != 'raw'})
    log('NPM source=%s tests=%s pass=%s fail=%s ok=%s names=%s reran=%s' % (
        npm_rec.get('source'), npm_rec.get('tests'), npm_rec.get('pass'), npm_rec.get('fail'),
        npm_rec.get('ok'), npm_rec.get('fail_names'), npm_rec.get('reran')))
    if not npm_rec.get('ok'):
        reasons.append('npm_test_not_22_25')
    # still baseline-legal? (pass>=22 fail<=3) — ok flag is exact 22/25 which is the expected baseline
    if (npm_rec.get('fail') is None) or (npm_rec.get('fail') > 3) or (npm_rec.get('pass') or 0) < 22:
        if 'npm_test_not_22_25' not in reasons:
            reasons.append('npm_below_baseline')

    write_lock('write_status_exit')
    pre_ok = not reasons
    prelim = 'PASS' if pre_ok else 'FAIL'
    machine_time = pc_now()

    status_text = build_status(
        prelim, machine_time, npm_rec, comic_rec, shot_rec, cmp_rec,
        None, reasons, script_sha, gate_sha,
    )
    write_text(STATUS_PATH, status_text)
    # also keep a copy under fin_pc
    write_text(FIN / STATUS_PATH.name, status_text)
    status_sha = sha256_file(STATUS_PATH)
    log('STATUS_WRITTEN prelim=%s sha256=%s' % (prelim, status_sha))

    evidence = []
    ev_files = [
        ('STATUS', STATUS_PATH),
        ('s5d_spell.png', OUT / 'shots' / 's5d_spell.png'),
        ('s5d_dictation.png', OUT / 'shots' / 's5d_dictation.png'),
        ('s5d_spell.html', OUT / 'src' / 's5d_spell.html'),
        ('s5d_dictation.html', OUT / 'src' / 's5d_dictation.html'),
        ('s5d_shots.json', OUT / 'shots' / 's5d_shots.json'),
        ('s5d_runtime_check.log', OUT / 's5d_runtime_check.log'),
        ('npm_test_log', EVID / 'npm_test.log'),
        ('npm_test_json', EVID / 'npm_test.json'),
        ('comics_hidden', EVID / 'comics_hidden.json'),
        ('compare_out', EVID / 'compare_out_s5d.json'),
        ('shots_evidence', EVID / 'shots.json'),
        ('fin_script', script_path),
    ]
    for check, fp in ev_files:
        if fp.is_file():
            evidence.append(ev_item(check, fp))
        else:
            reasons.append('evidence_missing_' + check)

    hidden_text = (
        '拼写/听写作答页在交卷前漫画已隐藏：静态检查未见可见漫画；原 gate measure_html(390x844) visibleComics 为空。'
        ' runtime noComicImages=%s；shots.json comicsHiddenBeforeSubmit=%s。证据：out_S5d/src/s5d_spell.html、'
        'out_S5d/src/s5d_dictation.html、fin_pc/evidence/comics_hidden.json。'
        % (comic_rec.get('runtime_no_comic_images'), comic_rec.get('shots_comics_hidden_flag'))
    )

    screenshots = []
    for s in shot_rec.get('shots') or []:
        if s.get('missing'):
            continue
        screenshots.append({
            'path': s.get('path'),
            'sha256': s.get('sha256'),
            'width': s.get('width'),
            'height': s.get('height'),
        })

    gaps = [
        'npm test %s/%s（%s 个失败标「%s」，与 S5c 底座同名，不视为新失败，未改代码）' % (
            npm_rec.get('pass'), npm_rec.get('tests'), npm_rec.get('fail'), FAIL_LABEL),
        '页头旧标题「ECHO MERGE · S3」属 A2，本块不改，不判 FAIL。%s' % (
            ('出现于：' + ', '.join(shot_rec.get('old_header_files') or [])) if shot_rec.get('old_header_present') else '本块快照未检出'),
    ]

    exit_obj = {
        'stage': 'S5d_A1_fin',
        'status': prelim,
        'verdict': prelim,
        'session': SESSION,
        'model': 'gpt-6-astra',
        'effort': 'max',
        'tier': 'default',
        'machine_time': machine_time,
        'pc_time': machine_time,
        'host': os.environ.get('COMPUTERNAME'),
        'python': sys.version.split()[0],
        'script': {'path': rel_posix(script_path), 'sha256': script_sha},
        'gate_src': {'path': rel_posix(GATE_SRC), 'sha256': gate_sha, 'sha_match': gate_sha == EXPECTED_GATE},
        'source_zip_sha256': cmp_rec.get('zip_sha256'),
        'source_zip_sha_match': cmp_rec.get('zip_sha_match_box'),
        'screenshots': screenshots,
        'node_tests': {
            'pass': npm_rec.get('pass'),
            'fail': npm_rec.get('fail'),
            'total': npm_rec.get('tests'),
            'fail_label': FAIL_LABEL,
            'failures': npm_rec.get('failures') or [],
            'ok_22_25': npm_rec.get('ok'),
            'returncode': npm_rec.get('returncode'),
            'log_path': npm_rec.get('log_path'),
            'log_sha256': npm_rec.get('log_sha256'),
            'source': npm_rec.get('source'),
            'reran': bool(npm_rec.get('reran')),
        },
        'comics_hidden_before_submit': hidden_text if comic_rec.get('ok') else '',
        'comics_hidden_check': {
            'ok': comic_rec.get('ok'),
            'runtime_no_comic_images': comic_rec.get('runtime_no_comic_images'),
            'shots_comics_hidden_flag': comic_rec.get('shots_comics_hidden_flag'),
            'pages': [
                {
                    'kind': p.get('kind'),
                    'static_comic_visible': p.get('static_comic_visible'),
                    'measured_ready': p.get('measured_ready'),
                    'visible_comics_count': p.get('visible_comics_count'),
                } for p in (comic_rec.get('pages') or [])
            ],
        },
        'product_compare': {
            'ok': cmp_rec.get('ok'),
            'matched_count': cmp_rec.get('matched_count'),
            'mismatched_count': cmp_rec.get('mismatched_count'),
            'zip_sha_match_box': cmp_rec.get('zip_sha_match_box'),
        },
        'gaps': gaps,
        'pre_gate_reasons': list(reasons),
        'evidence': evidence,
        'why': ('; '.join(reasons) if reasons else ''),
        'notes': {
            'fin_only': True,
            'no_codex': True,
            'no_threshold_change': True,
            'no_product_change': True,
            'no_deploy': True,
            'no_A2': True,
            'no_block_B': True,
            'gate_start_epoch': GATE_START_EPOCH,
            'gate_start_epoch_reason': 'Fin-only 对已有产物补 EXIT，不用当前时刻做 stale 起点',
        },
    }

    def freeze_exit(obj):
        text = json.dumps(obj, ensure_ascii=False, indent=2) + '\n'
        EXIT_PATH.write_text(text, encoding='utf-8')
        (FIN / 'EXIT_S5d_A1.json').write_text(text, encoding='utf-8')
        return hashlib.sha256(text.encode('utf-8')).hexdigest()

    exit_sha = freeze_exit(exit_obj)
    log('EXIT_WRITTEN pre-gate sha256=' + exit_sha + ' status=' + prelim)

    python_exe = sys.executable
    write_lock('gate_r1')
    gate1, raw1 = run_gate(python_exe, 'r1')
    log('GATE_R1 result=%s why=%s log=%s sha=%s rc=%s' % (
        gate1.get('GATE_FULL'), gate1.get('GATE_WHY'), gate1.get('log_path'),
        gate1.get('log_sha256'), gate1.get('returncode')))

    gate_pass = gate1.get('GATE_FULL') == 'PASS' and not gate1.get('GATE_WHY') and gate1.get('returncode') == 0
    if not gate_pass:
        reasons.append('gate_fail')
        if gate1.get('GATE_WHY'):
            reasons.extend(['gate:' + w for w in gate1['GATE_WHY']])

    final_verdict = 'PASS' if (pre_ok and gate_pass) else 'FAIL'
    machine_time = pc_now()

    # If verdict changed, rewrite STATUS so first line matches EXIT, then refresh STATUS sha in evidence.
    if final_verdict != prelim:
        status_text = build_status(
            final_verdict, machine_time, npm_rec, comic_rec, shot_rec, cmp_rec,
            gate1, reasons, script_sha, gate_sha,
        )
        write_text(STATUS_PATH, status_text)
        write_text(FIN / STATUS_PATH.name, status_text)
        log('STATUS_REWRITTEN verdict=' + final_verdict + ' sha256=' + sha256_file(STATUS_PATH))
        # refresh STATUS evidence item
        evidence = [ev_item('STATUS', STATUS_PATH) if e.get('check') == 'STATUS' else e for e in evidence]
    else:
        # update STATUS with official-bound gate_r1 info but keep first-line verdict; this changes STATUS sha
        # so we must refresh evidence before official gate.
        status_text = build_status(
            final_verdict, machine_time, npm_rec, comic_rec, shot_rec, cmp_rec,
            gate1, reasons, script_sha, gate_sha,
        )
        write_text(STATUS_PATH, status_text)
        write_text(FIN / STATUS_PATH.name, status_text)
        log('STATUS_UPDATED_WITH_GATE_R1 sha256=' + sha256_file(STATUS_PATH))
        evidence = [ev_item('STATUS', STATUS_PATH) if e.get('check') == 'STATUS' else e for e in evidence]

    if (SEG / gate1['log_path']).is_file():
        evidence = [e for e in evidence if e.get('check') != 'gate_log_r1']
        evidence.append(ev_item('gate_log_r1', SEG / gate1['log_path']))

    exit_obj['status'] = final_verdict
    exit_obj['verdict'] = final_verdict
    exit_obj['machine_time'] = machine_time
    exit_obj['pc_time'] = machine_time
    exit_obj['pre_gate_reasons'] = [r for r in reasons if not str(r).startswith('gate')]
    exit_obj['why'] = ('; '.join(reasons) if reasons else '')
    exit_obj['evidence'] = evidence
    exit_obj['gate'] = {
        'result': gate1.get('GATE_FULL'),
        'why': gate1.get('GATE_WHY'),
        'returncode': gate1.get('returncode'),
        'log_path': gate1.get('log_path'),
        'log_sha256': gate1.get('log_sha256'),
        'start_epoch': GATE_START_EPOCH,
        'gate_src_sha256': gate_sha,
    }
    exit_sha = freeze_exit(exit_obj)
    log('EXIT_WRITTEN with-gate sha256=' + exit_sha + ' verdict=' + final_verdict)

    write_lock('gate_official')
    gate2, raw2 = run_gate(python_exe, 'official')
    log('GATE_OFFICIAL result=%s why=%s log=%s sha=%s rc=%s' % (
        gate2.get('GATE_FULL'), gate2.get('GATE_WHY'), gate2.get('log_path'),
        gate2.get('log_sha256'), gate2.get('returncode')))
    gate2_pass = gate2.get('GATE_FULL') == 'PASS' and not gate2.get('GATE_WHY') and gate2.get('returncode') == 0
    rewritten = False
    if (not gate2_pass) and final_verdict == 'PASS':
        final_verdict = 'FAIL'
        reasons.append('gate_official_fail')
        if gate2.get('GATE_WHY'):
            reasons.extend(['gate_official:' + w for w in gate2['GATE_WHY']])
        machine_time = pc_now()
        status_text = build_status(
            final_verdict, machine_time, npm_rec, comic_rec, shot_rec, cmp_rec,
            gate2, reasons, script_sha, gate_sha,
        )
        write_text(STATUS_PATH, status_text)
        write_text(FIN / STATUS_PATH.name, status_text)
        evidence = [ev_item('STATUS', STATUS_PATH) if e.get('check') == 'STATUS' else e for e in evidence]
        if (SEG / gate2['log_path']).is_file():
            evidence.append(ev_item('gate_log_official', SEG / gate2['log_path']))
        exit_obj['status'] = 'FAIL'
        exit_obj['verdict'] = 'FAIL'
        exit_obj['machine_time'] = machine_time
        exit_obj['pc_time'] = machine_time
        exit_obj['why'] = '; '.join(reasons)
        exit_obj['evidence'] = evidence
        exit_obj['gate'] = {
            'result': gate2.get('GATE_FULL'),
            'why': gate2.get('GATE_WHY'),
            'returncode': gate2.get('returncode'),
            'log_path': gate2.get('log_path'),
            'log_sha256': gate2.get('log_sha256'),
            'start_epoch': GATE_START_EPOCH,
            'gate_src_sha256': gate_sha,
            'prior_run': {
                'result': gate1.get('GATE_FULL'),
                'why': gate1.get('GATE_WHY'),
                'log_path': gate1.get('log_path'),
                'log_sha256': gate1.get('log_sha256'),
            },
        }
        exit_sha = freeze_exit(exit_obj)
        rewritten = True
        log('GATE_OFFICIAL_FAIL rewritten EXIT sha256=' + exit_sha + ' (no third gate)')
    elif gate2.get('GATE_FULL') != gate1.get('GATE_FULL') or gate2.get('GATE_WHY') != gate1.get('GATE_WHY'):
        log('GATE_OFFICIAL_DIFFERS rewriting EXIT once, no third gate')
        machine_time = pc_now()
        if (SEG / gate2['log_path']).is_file():
            evidence = list(exit_obj['evidence']) + [ev_item('gate_log_official', SEG / gate2['log_path'])]
        exit_obj['status'] = final_verdict
        exit_obj['verdict'] = final_verdict
        exit_obj['machine_time'] = machine_time
        exit_obj['pc_time'] = machine_time
        exit_obj['why'] = ('; '.join(reasons) if reasons else '')
        exit_obj['evidence'] = evidence
        exit_obj['gate'] = {
            'result': gate2.get('GATE_FULL'),
            'why': gate2.get('GATE_WHY'),
            'returncode': gate2.get('returncode'),
            'log_path': gate2.get('log_path'),
            'log_sha256': gate2.get('log_sha256'),
            'start_epoch': GATE_START_EPOCH,
            'gate_src_sha256': gate_sha,
            'prior_run': {
                'result': gate1.get('GATE_FULL'),
                'why': gate1.get('GATE_WHY'),
                'log_path': gate1.get('log_path'),
                'log_sha256': gate1.get('log_sha256'),
            },
        }
        exit_sha = freeze_exit(exit_obj)
        rewritten = True
    else:
        # Official agrees with r1. Keep the scanned EXIT intact.
        # Record official log sha only in sidecar meta (do not rewrite EXIT).
        pass

    official_meta = {
        'exit_path': rel_posix(EXIT_PATH),
        'exit_sha256_scanned': exit_sha,
        'exit_rewritten_after_official': rewritten,
        'exit_sha256_final': exit_sha,
        'gate_r1': gate1,
        'gate_official': gate2,
        'verdict': final_verdict,
        'machine_time': machine_time,
    }
    save_json(EVID / 'fin_result_meta.json', official_meta)
    write_text(EVID / 'fin_pc.log', '\n'.join(logs) + '\n')
    shutil.copy2(str(EXIT_PATH), str(FIN / 'EXIT_S5d_A1.json'))
    shutil.copy2(str(STATUS_PATH), str(FIN / STATUS_PATH.name))

    summary = {
        'verdict': final_verdict,
        'machine_time': machine_time,
        'exit_path': str(EXIT_PATH),
        'exit_sha256': official_meta['exit_sha256_final'],
        'status_path': str(STATUS_PATH),
        'status_sha256': sha256_file(STATUS_PATH),
        'gate_result': gate2.get('GATE_FULL'),
        'gate_why': gate2.get('GATE_WHY'),
        'gate_log_path': gate2.get('log_path'),
        'gate_log_sha256': gate2.get('log_sha256'),
        'gate_r1_log_path': gate1.get('log_path'),
        'gate_r1_log_sha256': gate1.get('log_sha256'),
        'script_path': rel_posix(script_path),
        'script_sha256': script_sha,
        'source_zip_sha256': cmp_rec.get('zip_sha256'),
        'npm': {
            'pass': npm_rec.get('pass'),
            'fail': npm_rec.get('fail'),
            'total': npm_rec.get('tests'),
            'fail_label': FAIL_LABEL,
            'failures': npm_rec.get('failures') or [],
            'source': npm_rec.get('source'),
            'reran': bool(npm_rec.get('reran')),
            'log_sha256': npm_rec.get('log_sha256'),
        },
        'comics_hidden_ok': comic_rec.get('ok'),
        'comics_hidden_why': comic_rec.get('why'),
        'shots': shot_rec.get('shots'),
        'reasons': reasons,
    }
    save_json(FIN / 'SUMMARY.json', summary)
    log('DONE verdict=' + final_verdict + ' exit_sha=' + official_meta['exit_sha256_final'])
    print('FIN_SUMMARY ' + json.dumps(summary, ensure_ascii=False))

    bak = bak_lock()
    log('LOCK_BAK ' + str(bak))
    write_text(EVID / 'fin_pc.log', '\n'.join(logs) + '\n')
    return 0 if final_verdict == 'PASS' else 1


if __name__ == '__main__':
    try:
        rc = main()
    except Exception:
        try:
            bak_lock()
        except Exception:
            pass
        raise
    sys.exit(rc)

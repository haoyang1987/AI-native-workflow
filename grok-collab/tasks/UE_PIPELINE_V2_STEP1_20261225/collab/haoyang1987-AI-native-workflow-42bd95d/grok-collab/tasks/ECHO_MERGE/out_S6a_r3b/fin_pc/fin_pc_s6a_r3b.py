#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ECHO_MERGE S6a_r3b Fin-PC：只复跑 ② 重渲像素差 与 ④ 官方 cmp_spec。

在公司 PC 上用原 runner 的 gate_s6a_r3b.py（只 import，不改文件）
和同一套 headless Chrome / Windows 字体。
不改原产物、不改阈值、不开 Codex。
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

SEG = Path(r'C:\Users\Administrator\echo_s6a_r3b')
PROD = SEG / 'out_S6a_r3b'
FIN = SEG / 'fin_pc'
EVID = FIN / 'evidence'
GATE_SRC = SEG / 'runner' / 'gate_s6a_r3b.py'
ZIP_PATH = SEG / 'box_sync_echo_S6a_r3b.zip'
EXIT_PATH = FIN / 'EXIT_S6a_r3b_fin_pc.json'
EXPECTED_ZIP = '21b93b5b7b4e6cc6d88507326b8789a0817291a06e01ce7128b23c4a81a20945'
EXPECTED_GATE = '3a43a65305f79100ab48856d06ff3fcc30bd11906ecb18e3233e15dc635a90fd'
PNG_DIFF_THRESHOLD = 0.003  # gate full(): if d>0.003
SPEC_TOL = 1.01


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def save_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def pc_now():
    # 与任务要求一致：Get-Date -Format o
    r = subprocess.run(
        ['powershell', '-NoProfile', '-Command', 'Get-Date -Format o'],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30
    )
    return r.stdout.decode('utf-8', 'replace').strip()


def load_gate():
    spec = importlib.util.spec_from_file_location('gate_s6a_r3b', GATE_SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    def _work(_seg):
        d = FIN / ('tmp_render_%d_%d' % (os.getpid(), int(time.time() * 1000) % 100000000))
        d.mkdir(parents=True, exist_ok=True)
        return d
    mod._work = _work
    return mod


def max_delta(a, b):
    if not (isinstance(a, list) and isinstance(b, list) and len(a) == len(b) == 4):
        return None
    return max(abs(float(x) - float(y)) for x, y in zip(a, b))


def write_diff_png(a: Path, b: Path, dest: Path):
    from PIL import Image, ImageChops
    A = Image.open(a).convert('RGB')
    B = Image.open(b).convert('RGB')
    dest.parent.mkdir(parents=True, exist_ok=True)
    if A.size != B.size:
        Image.new('RGB', (8, 8), (255, 0, 0)).save(dest)
        return
    ImageChops.difference(A, B).save(dest)


def main():
    EVID.mkdir(parents=True, exist_ok=True)
    (EVID / 'rerender').mkdir(exist_ok=True)
    (EVID / 'diff').mkdir(exist_ok=True)
    (EVID / 'measure').mkdir(exist_ok=True)

    logs = []
    def log(msg):
        print(msg, flush=True)
        logs.append(msg)

    machine_time = pc_now()
    gate = load_gate()
    zip_sha = sha256_file(ZIP_PATH) if ZIP_PATH.is_file() else None
    gate_sha = sha256_file(GATE_SRC)
    chrome = Path(gate.CHROME)
    chrome_ver = ''
    if chrome.is_file():
        try:
            chrome_ver = chrome.stat()  # placeholder
            r = subprocess.run(
                ['powershell', '-NoProfile', '-Command',
                 "(Get-Item -LiteralPath '{}').VersionInfo.ProductVersion".format(str(chrome).replace("'", "''"))],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30
            )
            chrome_ver = r.stdout.decode('utf-8', 'replace').strip()
        except Exception as e:
            chrome_ver = 'err:' + type(e).__name__

    env = {
        'host': os.environ.get('COMPUTERNAME'),
        'machine_time': machine_time,
        'chrome_path': str(chrome),
        'chrome_version': chrome_ver,
        'python': sys.version.split()[0],
        'gate_src': str(GATE_SRC),
        'gate_sha256': gate_sha,
        'gate_sha_match': gate_sha == EXPECTED_GATE,
        'zip_sha256': zip_sha,
        'zip_sha_match': zip_sha == EXPECTED_ZIP,
        'png_diff_threshold': PNG_DIFF_THRESHOLD,
        'spec_coord_tol_px': SPEC_TOL,
    }
    log('ENV ' + json.dumps(env, ensure_ascii=False))
    if zip_sha != EXPECTED_ZIP or gate_sha != EXPECTED_GATE:
        log('PRECHECK_FAIL zip/gate sha mismatch')

    try:
        spec = json.loads(gate.rtxt(PROD / gate.SPEC))
        spec_err = None
    except Exception as e:
        spec = None
        spec_err = type(e).__name__ + ':' + str(e)

    page_runs = {}
    for name, (mode, ori, W, H) in gate.NAMES.items():
        rec = {'name': name, 'mode': mode, 'orientation': ori, 'viewport': [W, H]}
        src = PROD / 'src' / (name + '.html')
        delivered = PROD / 'shots' / (name + '.png')
        rec['src_exists'] = src.is_file()
        rec['delivered_exists'] = delivered.is_file()
        if src.is_file():
            rec['src_sha256'] = sha256_file(src)
        if delivered.is_file():
            rec['delivered_sha256'] = sha256_file(delivered)
            rec['delivered_size'] = list(gate.png_size(delivered) or [])

        # --- ④ measure + cmp_spec ---
        rec['measure_error'] = None
        rec['spec_cmp_why'] = []
        if not src.is_file():
            rec['measure_error'] = 'src_missing'
        elif spec is None:
            rec['measure_error'] = 'spec_unreadable:' + str(spec_err)
        else:
            try:
                m = gate.measure(src, W, H, SEG)
            except Exception as e:
                m = {'error': 'measure_exception:' + type(e).__name__ + ':' + str(e)}
            if not isinstance(m, dict) or m.get('error'):
                rec['measure_error'] = (m or {}).get('error') if isinstance(m, dict) else 'measure_not_dict'
            else:
                why_m, stats = gate.check_measure(m, name)
                rec['check_measure_why'] = why_m  # 仅记录，不计入 ④ 官方门（④ 以 cmp_spec 为准）
                rec['stats'] = stats
                entry = gate.spec_entry(m, name, stats)
                entry_spec = (spec.get('images') or {}).get(name + '.png')
                rec['spec_cmp_why'] = gate.cmp_spec(entry_spec, entry, name)
                deltas = {}
                if isinstance(entry_spec, dict):
                    deltas['keyboard'] = max_delta(entry_spec.get('keyboard'), entry.get('keyboard'))
                    el_d = {}
                    for k, box in (entry.get('elements') or {}).items():
                        el_d[k] = max_delta((entry_spec.get('elements') or {}).get(k), box)
                    deltas['elements'] = el_d
                    el_vals = [v for v in el_d.values() if v is not None]
                    deltas['elements_max'] = max(el_vals) if el_vals else None
                    if entry_spec.get('return_key') and entry.get('return_key'):
                        deltas['return_key'] = max_delta(entry_spec['return_key'][0], entry['return_key'][0])
                    tb_ds, ct_ds = [], []
                    for a, b in zip(entry_spec.get('texts') or [], entry.get('texts') or []):
                        d1 = max_delta(a.get('text_box'), b.get('text_box'))
                        d2 = max_delta(a.get('container'), b.get('container'))
                        if d1 is not None:
                            tb_ds.append(d1)
                        if d2 is not None:
                            ct_ds.append(d2)
                    deltas['text_box_max'] = max(tb_ds) if tb_ds else None
                    deltas['container_max'] = max(ct_ds) if ct_ds else None
                rec['spec_max_delta_px'] = deltas
                rec['visible_text_count'] = stats.get('visible_text_count')
                rec['above_keyboard_text_count'] = stats.get('above_keyboard_text_count')
                save_json(EVID / 'measure' / (name + '.json'), {
                    'stats': stats,
                    'fresh_entry': entry,
                    'spec_cmp_why': rec['spec_cmp_why'],
                    'spec_max_delta_px': deltas,
                    'check_measure_why': why_m,
                })

        # --- ② rerender + png_diff ---
        rec['rerender_ok'] = False
        rec['png_diff'] = None
        fresh = EVID / 'rerender' / (name + '.png')
        if not src.is_file() or not delivered.is_file():
            rec['png_diff_error'] = 'src_or_delivered_missing'
        else:
            try:
                ok = gate.shot(src, W, H, fresh, SEG)
                rec['rerender_ok'] = bool(ok and fresh.is_file())
                if rec['rerender_ok']:
                    rec['rerender_size'] = list(gate.png_size(fresh) or [])
                    rec['rerender_sha256'] = sha256_file(fresh)
                    rec['png_diff'] = float(gate.png_diff(delivered, fresh))
                    rec['png_diff_ok'] = rec['png_diff'] <= PNG_DIFF_THRESHOLD
                    diff_path = EVID / 'diff' / (name + '_diff.png')
                    write_diff_png(delivered, fresh, diff_path)
                    rec['diff_png'] = str(diff_path)
                    rec['diff_png_sha256'] = sha256_file(diff_path)
                else:
                    rec['png_diff_error'] = 'rerender_failed'
            except Exception as e:
                rec['png_diff_error'] = 'shot_exception:' + type(e).__name__ + ':' + str(e)

        page_runs[name] = rec
        log('PAGE %s measure_err=%s cmp=%s diff=%s text_box_max=%s elements_max=%s' % (
            name, rec.get('measure_error'), rec.get('spec_cmp_why') or 'none',
            rec.get('png_diff'), (rec.get('spec_max_delta_px') or {}).get('text_box_max'),
            (rec.get('spec_max_delta_px') or {}).get('elements_max')))

    save_json(EVID / 'page_runs.json', page_runs)

    # check ②
    diff_values = {}
    diff_fail, diff_und = [], []
    for name, rec in page_runs.items():
        d = rec.get('png_diff')
        diff_values[name] = {
            'diff_ratio': d,
            'threshold': PNG_DIFF_THRESHOLD,
            'ok': rec.get('png_diff_ok'),
            'rerender': str(EVID / 'rerender' / (name + '.png')) if rec.get('rerender_ok') else None,
            'rerender_sha256': rec.get('rerender_sha256'),
            'diff_png': rec.get('diff_png'),
            'diff_png_sha256': rec.get('diff_png_sha256'),
            'error': rec.get('png_diff_error') or rec.get('measure_error'),
        }
        if d is None:
            diff_und.append(name)
        elif d > PNG_DIFF_THRESHOLD:
            diff_fail.append(name)
    ev2 = EVID / 'png_diffs.json'
    save_json(ev2, {'threshold': PNG_DIFF_THRESHOLD,
                    'threshold_source': 'gate_s6a_r3b.py full(): if d>0.003',
                    'values': diff_values})
    if diff_und:
        r2, why2 = 'UNDETERMINED', 'rerender_or_diff_unavailable:' + ','.join(diff_und)
    elif diff_fail:
        r2, why2 = 'FAIL', 'png_diff_over_threshold:' + ','.join('%s=%.5f' % (n, page_runs[n]['png_diff']) for n in diff_fail)
    else:
        r2, why2 = 'PASS', 'all diffs <= 0.003: ' + ', '.join('%s=%.5f' % (n, page_runs[n]['png_diff']) for n in page_runs)
    log('CHECK png_rerender_diff %s %s' % (r2, why2))

    # check ④ official cmp_spec only
    cmp_values = {}
    cmp_fail, cmp_und = [], []
    for name, rec in page_runs.items():
        why = rec.get('spec_cmp_why') or []
        err = rec.get('measure_error')
        cmp_values[name] = {
            'measure_error': err,
            'spec_cmp_why': why,
            'spec_max_delta_px': rec.get('spec_max_delta_px'),
            'visible_text_count': rec.get('visible_text_count'),
            'above_keyboard_text_count': rec.get('above_keyboard_text_count'),
        }
        if err:
            cmp_und.append(name)
        elif why:
            cmp_fail.append(name)
    ev4 = EVID / 'layout_spec_cmp.json'
    save_json(ev4, {'spec_load_error': spec_err, 'tol_px': SPEC_TOL, 'values': cmp_values})
    if cmp_und and not cmp_fail:
        r4, why4 = 'UNDETERMINED', 'measure_failed:' + ','.join(cmp_und)
    elif cmp_fail or cmp_und:
        parts = []
        if cmp_und:
            parts.append('measure_failed:' + ','.join(cmp_und))
        if cmp_fail:
            parts.append('cmp_spec:' + ' | '.join('%s=%s' % (n, page_runs[n].get('spec_cmp_why')) for n in cmp_fail))
        r4, why4 = 'FAIL', '; '.join(parts)
    else:
        maxima = {n: (page_runs[n].get('spec_max_delta_px') or {}).get('text_box_max') for n in page_runs}
        r4, why4 = 'PASS', 'cmp_spec ok; text_box_max=%s; elements/keyboard/container recorded' % maxima
    log('CHECK layout_spec_cmp %s %s' % (r4, why4))

    checks = [
        {
            'name': 'png_rerender_diff',
            'result': r2,
            'evidence': str(ev2),
            'evidence_sha256': sha256_file(ev2),
            'values': diff_values,
            'detail': why2,
            'threshold': PNG_DIFF_THRESHOLD,
        },
        {
            'name': 'layout_spec_consistency',
            'result': r4,
            'evidence': str(ev4),
            'evidence_sha256': sha256_file(ev4),
            'values': cmp_values,
            'detail': why4,
            'threshold_px': SPEC_TOL,
        },
    ]
    results = [c['result'] for c in checks]
    verdict = 'PASS' if results == ['PASS', 'PASS'] else 'FAIL'

    # evidence file hashes (everything under evidence, except we will add log last)
    evidence_sha256 = {}

    script_path = Path(__file__).resolve()
    exit_obj = {
        'stage': 'S6a_r3b_fin_pc',
        'verdict': verdict,
        'machine_time': pc_now(),
        'host': os.environ.get('COMPUTERNAME'),
        'checks': checks,
        'source_zip_sha256': zip_sha,
        'source_zip_path': str(ZIP_PATH),
        'check_script': {'path': str(script_path), 'sha256': sha256_file(script_path)},
        'imported_gate': {'path': str(GATE_SRC), 'sha256': gate_sha},
        'environment': env,
        'product_dir': str(PROD),
        'notes': [
            '只复跑 ② 重渲像素差 与 ④ 官方 cmp_spec；不改阈值、不改原产物、不开 Codex。',
            '④ 以 gate.cmp_spec 为准（文字盒/容器 ±1.01px 等原阈值）；check_measure 仅记录不计入 ④ 门。',
            'STATUS 自写 PASS 不计入。',
        ],
    }
    save_json(EXIT_PATH, exit_obj)

    # hash all evidence files now (including just-written json; log next)
    for f in sorted(EVID.rglob('*')):
        if f.is_file():
            evidence_sha256[str(f)] = sha256_file(f)
    # also hash EXIT itself after we add evidence_sha256 — write log first, then update EXIT once more? 
    # Keep EXIT stable: write log, hash evidence including log, then rewrite EXIT with evidence_sha256 and final machine_time.
    (EVID / 'fin_pc.log').write_text('\n'.join(logs) + '\n', encoding='utf-8')
    evidence_sha256[str(EVID / 'fin_pc.log')] = sha256_file(EVID / 'fin_pc.log')
    exit_obj['evidence_sha256'] = evidence_sha256
    exit_obj['machine_time'] = pc_now()
    save_json(EXIT_PATH, exit_obj)
    exit_sha = sha256_file(EXIT_PATH)
    meta = {'exit_path': str(EXIT_PATH), 'exit_sha256': exit_sha, 'verdict': verdict,
            'check_results': {c['name']: c['result'] for c in checks}}
    save_json(EVID / 'fin_pc_result_meta.json', meta)
    # meta is extra evidence written after EXIT; do not rewrite EXIT again (keep EXIT sha stable).
    log('VERDICT %s EXIT %s sha256=%s' % (verdict, EXIT_PATH, exit_sha))
    print('FIN_PC_RESULT=' + verdict)
    print('EXIT_SHA256=' + exit_sha)
    return 0 if verdict == 'PASS' else 1


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    sys.exit(main())

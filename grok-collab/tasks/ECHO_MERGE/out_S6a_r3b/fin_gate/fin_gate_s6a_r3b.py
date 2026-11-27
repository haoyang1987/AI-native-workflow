#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ECHO_MERGE S6a_r3b Fin-only 机器门（box 复现）。

只检查 Jarvis 指定的 5 项；不改任何原产物；不重开 Codex；不部署。
渲染引擎与原 gate 相同：Google Chrome headless（--dump-dom 实测，--screenshot 出 PNG）。
像素差阈值、文字条数上限、坐标容差一律沿用 gate_s6a_r3b.py，不放宽。
STATUS 自写 PASS 不计入 verdict。
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

ROOT = Path('/workspace/tasks/ECHO_MERGE/out_S6a_r3b')
SEG = ROOT  # 原 gate 的 OUT='out_S6a_r3b'，故 seg/OUT 即产物目录
PROD = ROOT / 'out_S6a_r3b'
FIN = ROOT / 'fin_gate'
EVID = FIN / 'evidence'
ZIP_PATH = ROOT / 'box_sync_echo_S6a_r3b.zip'
EXIT_PATH = ROOT / 'EXIT_S6a_r3b_fin.json'
GATE_SRC = ROOT / 'runner' / 'gate_s6a_r3b.py'
CHROME_STOCK = '/usr/bin/google-chrome'
# box 上 Google Chrome 156 的 --dump-dom/--screenshot 会在 zygote 处挂起（20s+ 无输出）。
# 按任务说明改用已缓存的 Playwright chromium headless shell（同源 Chromium 内核）。
CHROME = '/home/box/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell'
CHROME_FLAGS = [
    '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
    '--hide-scrollbars', '--force-device-scale-factor=1',
    '--disable-extensions', '--no-first-run', '--mute-audio',
]
PNG_DIFF_THRESHOLD = 0.003  # gate_s6a_r3b.py full(): if d>0.003
SPEC_TOL = 1.01             # gate cmp_spec close()
SKIP_MIN = 44
SKIP_GAP = 12

def load_gate():
    spec = importlib.util.spec_from_file_location('gate_s6a_r3b', GATE_SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.CHROME = CHROME
    def _work(_seg):
        d = FIN / ('tmp_render_%d_%d' % (os.getpid(), int(time.time() * 1000) % 100000000))
        d.mkdir(parents=True, exist_ok=True)
        return d
    def _chrome(args, timeout=90):
        r = subprocess.run([CHROME] + CHROME_FLAGS + args,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        return r.stdout.decode('utf-8', 'replace'), r.returncode
    mod._work = _work
    mod._chrome = _chrome
    return mod

def sh(cmd):
    return subprocess.check_output(cmd, text=True).strip()

def sha256_file(p: Path) -> str:
    import hashlib
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def font_present(name: str) -> bool:
    try:
        out = subprocess.check_output(['fc-list', ':family'], text=True, stderr=subprocess.DEVNULL)
    except Exception:
        return False
    return any(name.lower() == fam.strip().lower() for line in out.splitlines() for fam in line.split(','))

def save_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def extract_http_urls(text: str):
    # 证据用：先剥 data: URI，再找 http(s)://。不含裸 //（否则会误伤 base64）。
    # 官方判定仍只走原 gate.ext_links。
    stripped = re.sub(r'data:[a-zA-Z0-9/+.-]+;base64,[A-Za-z0-9+/=\s]+', '', text)
    return re.findall(r'https?://[^\s"\'<>\\)]+', stripped, flags=re.I)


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

    log_lines = []
    def log(msg):
        print(msg, flush=True)
        log_lines.append(msg)

    gate = load_gate()
    machine_time = sh(['date', '-Iseconds'])
    chrome_ver = ''
    try:
        chrome_ver = sh([CHROME, '--version'])
    except Exception as e:
        chrome_ver = 'unavailable:' + type(e).__name__

    env = {
        'chrome_path': CHROME,
        'chrome_version': chrome_ver,
        'chrome_stock_path': CHROME_STOCK,
        'chrome_stock_note': 'google-chrome 156 hung on --dump-dom (zygote); used playwright chromium_headless_shell-1248 instead',
        'renderer_flags': CHROME_FLAGS,
        'python': sys.version.split()[0],
        'font_Georgia': font_present('Georgia'),
        'font_Microsoft_YaHei': font_present('Microsoft YaHei') or font_present('Microsoft YaHei UI'),
        'font_Arial': font_present('Arial'),
        'locale': os.environ.get('LANG') or os.environ.get('LC_ALL') or '',
        'gate_src': str(GATE_SRC),
        'gate_src_sha256': sha256_file(GATE_SRC),
        'png_diff_threshold': PNG_DIFF_THRESHOLD,
        'text_count_caps': dict(gate.R2),
        'spec_coord_tol_px': SPEC_TOL,
    }
    log('ENV ' + json.dumps(env, ensure_ascii=False))

    # --- artifact hashes (recomputed; originals not touched) ---
    artifact_rel = [
        'shots/s6a_r3b_spell_portrait.png',
        'shots/s6a_r3b_spell_landscape.png',
        'shots/s6a_r3b_dictation_portrait.png',
        'shots/s6a_r3b_dictation_landscape.png',
        'src/s6a_r3b_spell_portrait.html',
        'src/s6a_r3b_spell_landscape.html',
        'src/s6a_r3b_dictation_portrait.html',
        'src/s6a_r3b_dictation_landscape.html',
        'LAYOUT_S6a_r3b.html',
        'layout_spec_S6a_r3b.json',
        'STATUS_ECHO_MERGE_S6a_r3b.md',
    ]
    artifacts_sha256 = {}
    zip_members = {}
    if ZIP_PATH.is_file():
        with zipfile.ZipFile(ZIP_PATH) as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                data = zf.read(info.filename)
                import hashlib
                zip_members[info.filename] = hashlib.sha256(data).hexdigest()
    zip_sha = sha256_file(ZIP_PATH) if ZIP_PATH.is_file() else None
    zip_mismatch = []
    for rel in artifact_rel:
        fp = PROD / rel
        if not fp.is_file():
            artifacts_sha256[rel] = None
            continue
        s = sha256_file(fp)
        artifacts_sha256[rel] = s
        zkey = 'out_S6a_r3b/' + rel
        if zkey in zip_members and zip_members[zkey] != s:
            zip_mismatch.append(rel)

    checks = []

    # ========== 1. PNG sizes ==========
    size_values = {}
    size_fail = []
    size_missing = []
    for name, (_mode, _ori, w, h) in gate.NAMES.items():
        png = PROD / 'shots' / (name + '.png')
        got = gate.png_size(png) if png.is_file() else None
        size_values[name] = {'expected': [w, h], 'actual': list(got) if got else None}
        if got is None:
            size_missing.append(name)
        elif got != (w, h):
            size_fail.append(name)
    ev1 = EVID / 'png_sizes.json'
    save_json(ev1, size_values)
    if size_missing:
        r1 = 'UNDETERMINED'
        why1 = 'png_missing:' + ','.join(size_missing)
    elif size_fail:
        r1 = 'FAIL'
        why1 = 'png_size_mismatch:' + ','.join(size_fail)
    else:
        r1 = 'PASS'
        why1 = 'all 4 PNGs match viewport (portrait 820x1180, landscape 1180x820)'
    checks.append({
        'name': 'png_sizes',
        'result': r1,
        'evidence': str(ev1),
        'values': size_values,
        'detail': why1,
    })
    log('CHECK png_sizes %s %s' % (r1, why1))

    # ========== measure + rerender (shared) ==========
    try:
        spec = json.loads(gate.rtxt(PROD / gate.SPEC))
    except Exception as e:
        spec = None
        spec_load_err = type(e).__name__ + ':' + str(e)
    else:
        spec_load_err = None

    page_runs = {}
    measure_ok = True
    for name, (mode, ori, w, h) in gate.NAMES.items():
        src = PROD / 'src' / (name + '.html')
        rec = {
            'name': name, 'mode': mode, 'orientation': ori, 'viewport': [w, h],
            'src_exists': src.is_file(),
        }
        if not src.is_file():
            rec['error'] = 'src_missing'
            measure_ok = False
            page_runs[name] = rec
            continue
        src_text = gate.rtxt(src)
        rec['enterkeyhint_match'] = bool(re.search(r'enterkeyhint\s*=\s*["\']?(done|go)\b', src_text, re.I))
        rec['enterkeyhint_values'] = re.findall(r'enterkeyhint\s*=\s*["\']?(done|go)\b', src_text, re.I)
        rec['src_has_answer'] = bool(gate.has_answer(src_text))
        rec['src_ext_patterns'] = gate.ext_links(src_text)
        rec['src_http_urls'] = extract_http_urls(src_text)
        rec['static_why'] = gate.src_static_checks(src_text, name)
        try:
            m = gate.measure(src, w, h, SEG)
        except Exception as e:
            m = {'error': 'measure_exception:' + type(e).__name__ + ':' + str(e)}
        rec['measure_error'] = m.get('error') if isinstance(m, dict) else 'measure_not_dict'
        if rec['measure_error']:
            measure_ok = False
            save_json(EVID / 'measure' / (name + '.json'), m if isinstance(m, dict) else {'error': rec['measure_error']})
            page_runs[name] = rec
            continue
        why, stats = gate.check_measure(m, name)
        rec['check_measure_why'] = why
        rec['stats'] = stats
        entry = gate.spec_entry(m, name, stats)
        rec['fresh_entry_meta'] = {
            'w': entry.get('w'), 'h': entry.get('h'),
            'mode': entry.get('mode'), 'orientation': entry.get('orientation'),
            'visible_text_count': entry.get('visible_text_count'),
            'above_keyboard_text_count': entry.get('above_keyboard_text_count'),
            'keyboard': entry.get('keyboard'),
        }
        # key-element extraction
        ky, kh = gate.KBD[ori]
        els = m.get('els') or {}
        skip = (els.get('skip') or {}).get('box')
        rec['skip_box'] = skip
        rec['keyboard_top'] = ky
        rec['keyboard_h'] = kh
        rec['keyboard_measured'] = (els.get('keyboard') or {}).get('box')
        if skip:
            rec['skip_w'] = skip[2]
            rec['skip_h'] = skip[3]
            rec['skip_bottom'] = skip[1] + skip[3]
            rec['skip_gap_to_keyboard'] = ky - (skip[1] + skip[3])
            rec['skip_size_ok'] = (skip[2] >= SKIP_MIN - gate.TOL) and (skip[3] >= SKIP_MIN - gate.TOL)
            rec['skip_gap_ok'] = (skip[1] + skip[3]) <= (ky - SKIP_GAP + gate.TOL)
        else:
            rec['skip_size_ok'] = False
            rec['skip_gap_ok'] = False
        rk = [k for k in (m.get('keys') or []) if k.get('key') == 'return']
        rec['return_key_count'] = len(rk)
        if len(rk) == 1:
            rec['return_key_text'] = rk[0].get('text')
            rec['return_key_box'] = rk[0].get('box')
            rec['return_key_in_keyboard'] = bool(rk[0].get('in_keyboard'))
            rec['return_key_has_submit'] = ('提交' in (rk[0].get('text') or ''))
        else:
            rec['return_key_has_submit'] = False
        rec['rendered_has_answer'] = bool(gate.has_answer(''.join(t.get('text') or '' for t in (m.get('texts') or []))))
        rec['visible_text_count'] = stats.get('visible_text_count')
        rec['above_keyboard_text_count'] = stats.get('above_keyboard_text_count')
        rec['text_cap'] = gate.R2[name]
        rec['text_count_ok'] = isinstance(rec['visible_text_count'], int) and rec['visible_text_count'] <= gate.R2[name]

        entry_spec = (spec.get('images') or {}).get(name + '.png') if isinstance(spec, dict) else None
        rec['spec_cmp_why'] = gate.cmp_spec(entry_spec, entry, name) if entry_spec is not None else ['spec_image_missing']

        # max coord delta vs spec (for evidence numbers)
        def max_delta(a, b):
            if not (isinstance(a, list) and isinstance(b, list) and len(a) == len(b) == 4):
                return None
            return max(abs(float(x) - float(y)) for x, y in zip(a, b))
        deltas = {}
        if isinstance(entry_spec, dict):
            deltas['keyboard'] = max_delta(entry_spec.get('keyboard'), entry.get('keyboard'))
            el_d = {}
            for k, box in (entry.get('elements') or {}).items():
                el_d[k] = max_delta((entry_spec.get('elements') or {}).get(k), box)
            deltas['elements'] = el_d
            if entry_spec.get('return_key') and entry.get('return_key'):
                deltas['return_key'] = max_delta(entry_spec['return_key'][0], entry['return_key'][0])
        # text_box / container deltas (cmp_spec uses text_box+container @ 1.01px)
        tb_ds, ct_ds = [], []
        if isinstance(entry_spec, dict):
            et = entry_spec.get('texts') or []
            ft = entry.get('texts') or []
            for a, b in zip(et, ft):
                d1 = max_delta(a.get('text_box'), b.get('text_box'))
                d2 = max_delta(a.get('container'), b.get('container'))
                if d1 is not None:
                    tb_ds.append(d1)
                if d2 is not None:
                    ct_ds.append(d2)
        deltas['text_box_max'] = max(tb_ds) if tb_ds else None
        deltas['container_max'] = max(ct_ds) if ct_ds else None
        el_vals = [v for v in (deltas.get('elements') or {}).values() if v is not None]
        deltas['elements_max'] = max(el_vals) if el_vals else None
        rec['spec_max_delta_px'] = deltas

        save_json(EVID / 'measure' / (name + '.json'), {
            'stats': stats,
            'fresh_entry': entry,
            'measure_meta': {k: m.get(k) for k in ('stage', 'stage_bg', 'dup_els', 'nested_els', 'primaries', 'untracked')},
            'keys': m.get('keys'),
            'skip': skip,
            'spec_cmp_why': rec['spec_cmp_why'],
            'spec_max_delta_px': deltas,
        })
        page_runs[name] = rec

        # rerender
        fresh = EVID / 'rerender' / (name + '.png')
        rec['rerender_ok'] = False
        rec['png_diff'] = None
        delivered = PROD / 'shots' / (name + '.png')
        try:
            ok = gate.shot(src, w, h, fresh, SEG)
            rec['rerender_ok'] = bool(ok and fresh.is_file())
            if rec['rerender_ok'] and delivered.is_file():
                rec['rerender_size'] = list(gate.png_size(fresh) or [])
                rec['png_diff'] = float(gate.png_diff(delivered, fresh))
                rec['png_diff_ok'] = rec['png_diff'] <= PNG_DIFF_THRESHOLD
                write_diff_png(delivered, fresh, EVID / 'diff' / (name + '_diff.png'))
            elif not delivered.is_file():
                rec['png_diff_error'] = 'delivered_png_missing'
            else:
                rec['png_diff_error'] = 'rerender_failed'
        except Exception as e:
            rec['png_diff_error'] = 'shot_exception:' + type(e).__name__ + ':' + str(e)
        page_runs[name] = rec
        log('PAGE %s measure_err=%s count=%s/%s diff=%s skip_gap=%s return=%s' % (
            name, rec.get('measure_error'), rec.get('visible_text_count'), rec.get('text_cap'),
            rec.get('png_diff'), rec.get('skip_gap_to_keyboard'), rec.get('return_key_text')))

    save_json(EVID / 'page_runs.json', page_runs)

    # ========== 2. png rerender pixel diff ==========
    diff_values = {}
    diff_fail = []
    diff_und = []
    for name, rec in page_runs.items():
        d = rec.get('png_diff')
        diff_values[name] = {
            'diff_ratio': d,
            'threshold': PNG_DIFF_THRESHOLD,
            'rerender': str(EVID / 'rerender' / (name + '.png')) if rec.get('rerender_ok') else None,
            'error': rec.get('png_diff_error') or rec.get('measure_error'),
        }
        if d is None:
            diff_und.append(name)
        elif d > PNG_DIFF_THRESHOLD:
            diff_fail.append(name)
    ev2 = EVID / 'png_diffs.json'
    save_json(ev2, {'threshold': PNG_DIFF_THRESHOLD, 'threshold_source': 'gate_s6a_r3b.py full(): if d>0.003', 'values': diff_values})
    if diff_und:
        r2 = 'UNDETERMINED'
        why2 = 'rerender_or_diff_unavailable:' + ','.join(diff_und)
    elif diff_fail:
        r2 = 'FAIL'
        why2 = 'png_diff_over_threshold:' + ','.join('%s=%.5f' % (n, page_runs[n]['png_diff']) for n in diff_fail)
    else:
        r2 = 'PASS'
        why2 = 'all diffs <= 0.003: ' + ', '.join('%s=%.5f' % (n, page_runs[n]['png_diff']) for n in page_runs)
    checks.append({
        'name': 'png_rerender_diff',
        'result': r2,
        'evidence': str(ev2),
        'values': diff_values,
        'detail': why2,
        'threshold': PNG_DIFF_THRESHOLD,
    })
    log('CHECK png_rerender_diff %s %s' % (r2, why2))

    # ========== 3. visible text counts ==========
    count_values = {}
    count_fail = []
    count_und = []
    for name, rec in page_runs.items():
        n = rec.get('visible_text_count')
        cap = rec.get('text_cap')
        count_values[name] = {
            'visible_text_count': n,
            'above_keyboard_text_count': rec.get('above_keyboard_text_count'),
            'cap_r2': cap,
            'ok': rec.get('text_count_ok'),
        }
        if n is None:
            count_und.append(name)
        elif n > cap:
            count_fail.append(name)
    ev3 = EVID / 'text_counts.json'
    save_json(ev3, {'caps_source': 'gate R2 (r2 same-shot); STATUS recorded 15/12 is actual, not the cap', 'values': count_values})
    if count_und:
        r3 = 'UNDETERMINED'
        why3 = 'count_unavailable:' + ','.join(count_und)
    elif count_fail:
        r3 = 'FAIL'
        why3 = 'text_count_above_cap:' + ','.join('%s=%s>%s' % (n, count_values[n]['visible_text_count'], count_values[n]['cap_r2']) for n in count_fail)
    else:
        r3 = 'PASS'
        why3 = 'spell=%s,%s <=41; dictation=%s,%s <=36' % (
            count_values.get('s6a_r3b_spell_portrait', {}).get('visible_text_count'),
            count_values.get('s6a_r3b_spell_landscape', {}).get('visible_text_count'),
            count_values.get('s6a_r3b_dictation_portrait', {}).get('visible_text_count'),
            count_values.get('s6a_r3b_dictation_landscape', {}).get('visible_text_count'),
        )
    checks.append({
        'name': 'visible_text_count',
        'result': r3,
        'evidence': str(ev3),
        'values': count_values,
        'detail': why3,
        'caps': {'spell': 41, 'dictation': 36},
    })
    log('CHECK visible_text_count %s %s' % (r3, why3))

    # ========== 4. layout_spec consistency + key elements ==========
    cons_why = []
    cons_values = {
        'spec_loaded': spec is not None,
        'spec_load_error': spec_load_err,
        'pages': {},
        'layout_html': {},
        'spec_only': None,
        'answer_scan': {},
    }
    if spec is None:
        cons_why.append('spec_unreadable:' + str(spec_load_err))

    # spec-only (no render) — enterkeyhint / keyboard_px / required copy / no answer in spec
    if spec is not None:
        # check_spec_only expects seg/OUT/SPEC
        try:
            spec_only_why = gate.check_spec_only(SEG)
        except Exception as e:
            spec_only_why = ['check_spec_only_exception:' + type(e).__name__]
        cons_values['spec_only'] = {
            'why': spec_only_why,
            'keyboard_assumed': spec.get('keyboard_assumed'),
            'keyboard_state': spec.get('keyboard_state'),
            'keyboard_px': spec.get('keyboard_px'),
            'enterkeyhint': spec.get('enterkeyhint'),
        }
        cons_why += ['spec_only:' + x for x in spec_only_why]

    for name, rec in page_runs.items():
        pv = {
            'enterkeyhint_ok': rec.get('enterkeyhint_match'),
            'enterkeyhint_values': rec.get('enterkeyhint_values'),
            'return_key_count': rec.get('return_key_count'),
            'return_key_has_submit': rec.get('return_key_has_submit'),
            'return_key_text': rec.get('return_key_text'),
            'return_key_box': rec.get('return_key_box'),
            'skip_box': rec.get('skip_box'),
            'skip_w': rec.get('skip_w'),
            'skip_h': rec.get('skip_h'),
            'skip_bottom': rec.get('skip_bottom'),
            'skip_gap_to_keyboard': rec.get('skip_gap_to_keyboard'),
            'skip_size_ok': rec.get('skip_size_ok'),
            'skip_gap_ok': rec.get('skip_gap_ok'),
            'src_has_answer': rec.get('src_has_answer'),
            'rendered_has_answer': rec.get('rendered_has_answer'),
            'spec_cmp_why': rec.get('spec_cmp_why'),
            'spec_max_delta_px': rec.get('spec_max_delta_px'),
            'measure_error': rec.get('measure_error'),
        }
        cons_values['pages'][name] = pv
        P = name + ':'
        if rec.get('measure_error') or not rec.get('src_exists'):
            cons_why.append(P + 'measure_failed_' + str(rec.get('measure_error') or 'src_missing'))
            continue
        if not rec.get('enterkeyhint_match'):
            cons_why.append(P + 'src_lacks_enterkeyhint')
        if rec.get('return_key_count') != 1:
            cons_why.append(P + 'return_key_count_' + str(rec.get('return_key_count')))
        elif not rec.get('return_key_has_submit'):
            cons_why.append(P + 'return_key_lacks_提交')
        if not rec.get('skip_size_ok'):
            cons_why.append(P + 'skip_hit_small_%sx%s' % (rec.get('skip_w'), rec.get('skip_h')))
        if not rec.get('skip_gap_ok'):
            cons_why.append(P + 'skip_too_close_keyboard_bottom%s>%s' % (rec.get('skip_bottom'), rec.get('keyboard_top', 0) - SKIP_GAP))
        if rec.get('src_has_answer') or rec.get('rendered_has_answer'):
            cons_why.append(P + 'has_answer')
        cons_why += rec.get('spec_cmp_why') or []

    # LAYOUT_S6a_r3b.html consistency with shots + no answer + no contradiction
    layout = PROD / gate.HTML
    layout_info = {'exists': layout.is_file()}
    if not layout.is_file():
        cons_why.append('layout_html_missing')
    else:
        lt = gate.rtxt(layout)
        layout_info['has_answer'] = bool(gate.has_answer(lt))
        layout_info['ext_patterns'] = gate.ext_links(lt)
        layout_info['http_urls'] = extract_http_urls(lt)
        if layout_info['has_answer']:
            cons_why.append('layout_html_has_answer')
        # embed SHAs vs delivered PNGs (same as gate.check_html embedding portion)
        import base64, hashlib
        blobs = []
        for m in re.finditer(r'data:image/[a-z+]+;base64,([A-Za-z0-9+/=\s]+)', lt):
            try:
                blobs.append(hashlib.sha256(base64.b64decode(re.sub(r'\s', '', m.group(1)))).hexdigest())
            except Exception:
                cons_why.append('layout_html_bad_base64')
        layout_info['embed_count'] = len(blobs)
        layout_info['embed_unique'] = len(set(blobs))
        shot_shas = {n: artifacts_sha256.get('shots/%s.png' % n) for n in gate.NAMES}
        layout_info['shot_shas'] = shot_shas
        missing_embed = [n for n, s in shot_shas.items() if s and s not in blobs]
        extra_note = None
        if len(blobs) != 4 or len(set(blobs)) != 4:
            cons_why.append('layout_html_embeds_%s_images_not_4' % len(blobs))
        if missing_embed:
            cons_why.append('layout_html_not_embedding:' + ','.join(missing_embed))
        caps = re.findall(r'<figcaption[^>]*>(.*?)</figcaption>', lt, re.S | re.I)
        layout_info['figcaption_count'] = len(caps)
        layout_info['figcaptions'] = [re.sub(r'<[^>]+>', '', c).strip() for c in caps]
        if len(caps) != 4:
            cons_why.append('layout_html_figcaption_count_%s' % len(caps))
        # answer-hidden copy required by original HTML gate, used as consistency cue
        plain = re.sub(r'<[^>]+>', '', re.sub(r'data:[^"\')\s]+', '', lt))
        layout_info['has_typewords_diff_line'] = ('与 TypeWords 不同' in plain) or ('与TypeWords不同' in plain)
        layout_info['has_hide_answer_line'] = '交卷前不显示完整单词' in plain
        if not layout_info['has_typewords_diff_line'] or not layout_info['has_hide_answer_line']:
            cons_why.append('layout_html_lacks_required_copy')
        layout_info['extra_note'] = extra_note
    cons_values['layout_html'] = layout_info

    # answer scan on spec + STATUS (no plaintext logged)
    ans = {}
    if (PROD / gate.SPEC).is_file():
        ans['spec'] = bool(gate.has_answer(gate.rtxt(PROD / gate.SPEC)))
        if ans['spec']:
            cons_why.append('spec_has_answer')
    else:
        ans['spec'] = None
        cons_why.append('spec_missing_for_answer_scan')
    if (PROD / gate.STATUS).is_file():
        ans['status'] = bool(gate.has_answer(gate.rtxt(PROD / gate.STATUS)))
        if ans['status']:
            cons_why.append('status_has_answer')
    else:
        ans['status'] = None
    cons_values['answer_scan'] = ans

    ev4 = EVID / 'layout_spec_consistency.json'
    save_json(ev4, {'why': cons_why, 'values': cons_values})
    if any(('measure_failed' in x) or x.startswith('spec_unreadable') for x in cons_why) and not any(
        (not x.endswith('measure_failed_None')) for x in cons_why
    ):
        r4 = 'UNDETERMINED'
    # If any page could not be measured, overall cannot fully pass; treat as UNDETERMINED only when
    # there is no other concrete FAIL and at least one measure failure.
    measure_fails = [x for x in cons_why if 'measure_failed' in x or x.startswith('spec_unreadable')]
    other_fails = [x for x in cons_why if x not in measure_fails]
    if cons_why:
        if other_fails:
            r4 = 'FAIL'
        elif measure_fails:
            r4 = 'UNDETERMINED'
        else:
            r4 = 'FAIL'
        why4 = 'issues=' + ' | '.join(cons_why)
    else:
        r4 = 'PASS'
        # summarize numeric evidence
        gaps = {n: page_runs[n].get('skip_gap_to_keyboard') for n in page_runs}
        sizes = {n: (page_runs[n].get('skip_w'), page_runs[n].get('skip_h')) for n in page_runs}
        why4 = 'key elements ok; skip gaps=%s; skip sizes=%s; spec coord deltas recorded; LAYOUT embeds 4 shot SHAs; no answer plaintext' % (gaps, sizes)
    checks.append({
        'name': 'layout_spec_consistency',
        'result': r4,
        'evidence': str(ev4),
        'values': {
            'skip_gaps_px': {n: page_runs[n].get('skip_gap_to_keyboard') for n in page_runs},
            'skip_sizes_px': {n: [page_runs[n].get('skip_w'), page_runs[n].get('skip_h')] for n in page_runs},
            'return_key_text': {n: page_runs[n].get('return_key_text') for n in page_runs},
            'enterkeyhint': {n: page_runs[n].get('enterkeyhint_values') for n in page_runs},
            'answer_leaked': any(page_runs[n].get('src_has_answer') or page_runs[n].get('rendered_has_answer') for n in page_runs) or bool(ans.get('spec') or ans.get('status') or layout_info.get('has_answer')),
            'spec_cmp_why': {n: page_runs[n].get('spec_cmp_why') for n in page_runs},
            'why': cons_why,
        },
        'detail': why4,
    })
    log('CHECK layout_spec_consistency %s %s' % (r4, why4))

    # ========== 5. external links ==========
    html_files = [PROD / 'src' / (n + '.html') for n in gate.NAMES] + [PROD / gate.HTML]
    ext_values = {}
    ext_fail = []
    ext_und = []
    total_pattern_hits = 0
    total_urls = 0
    for fp in html_files:
        rel = fp.relative_to(PROD).as_posix() if fp.is_file() or True else fp.name
        try:
            rel = fp.relative_to(PROD).as_posix()
        except Exception:
            rel = fp.name
        if not fp.is_file():
            ext_values[rel] = {'error': 'missing'}
            ext_und.append(rel)
            continue
        t = gate.rtxt(fp)
        patterns = gate.ext_links(t)
        urls = extract_http_urls(t)
        ext_values[rel] = {'pattern_hits': patterns, 'http_urls': urls, 'pattern_hit_count': len(patterns), 'url_count': len(urls)}
        total_pattern_hits += len(patterns)
        total_urls += len(urls)
        # 官方门：只按 gate.ext_links（src/href/url()/import/file:/// 与非 w3.org 的 http(s)）。
        # 剥 data: 后的 https?:// 作为交叉核验；不得用裸 // 以免误伤 base64。
        if patterns or urls:
            ext_fail.append(rel)
    ev5 = EVID / 'external_links.json'
    save_json(ev5, {'values': ext_values, 'total_pattern_hits': total_pattern_hits, 'total_http_urls': total_urls})
    if ext_und:
        r5 = 'UNDETERMINED'
        why5 = 'html_missing:' + ','.join(ext_und)
    elif ext_fail:
        r5 = 'FAIL'
        why5 = 'external_refs_found:%s pattern_hits=%s urls=%s' % (ext_fail, total_pattern_hits, total_urls)
    else:
        r5 = 'PASS'
        why5 = '5 HTML files, pattern_hits=0, http(s) urls=0'
    checks.append({
        'name': 'external_links',
        'result': r5,
        'evidence': str(ev5),
        'values': {'total_pattern_hits': total_pattern_hits, 'total_http_urls': total_urls, 'files': ext_values},
        'detail': why5,
    })
    log('CHECK external_links %s %s' % (r5, why5))

    # verdict: any non-PASS → FAIL (UNDETERMINED does not pass)
    results = [c['result'] for c in checks]
    verdict = 'PASS' if results == ['PASS'] * len(checks) else 'FAIL'

    # script sha after this file is already on disk; computed by wrapper after write of EXIT? 
    # We'll compute sha of this file now (script won't change mid-run).
    script_path = Path(__file__).resolve()
    script_sha = sha256_file(script_path)

    exit_obj = {
        'stage': 'S6a_r3b_fin',
        'verdict': verdict,
        'machine_time': machine_time,
        'checks': checks,
        'artifacts_sha256': artifacts_sha256,
        'source_zip_sha256': zip_sha,
        'source_zip_path': str(ZIP_PATH),
        'zip_member_mismatch_vs_extracted': zip_mismatch,
        'check_script': {
            'path': str(script_path),
            'sha256': script_sha,
        },
        'imported_gate': {
            'path': str(GATE_SRC),
            'sha256': env['gate_src_sha256'],
        },
        'environment': env,
        'product_dir': str(PROD),
        'notes': [
            'STATUS 自写「结论：PASS」不计入本 Fin verdict。',
            '像素差阈值 0.003 沿用 gate_s6a_r3b.py full()（d>0.003 为失败）；未放宽。',
            '可见文字上限沿用 gate R2：拼写 41 / 默写 36（STATUS 所记 15/12 为当时实测条数，不是上限）。',
            '未改动任何原产物；重渲 PNG / 实测 JSON 仅写在 fin_gate/evidence/。',
            '公司 PC 原 runner EXIT 为 FAIL（缺 Codex flag）；本 Fin 不把该 flag 列入 5 项门。',
            '渲染器：Playwright chromium_headless_shell-1248。box 自带 Google Chrome 156 对 --dump-dom/--screenshot 会在 zygote 挂起，无法取证。',
            'box 未安装 Georgia / Microsoft YaHei（源页指定字体）。官方阈值未放宽：像素差仍按 0.003，spec 文字盒仍按 ±1.01px。',
        ],
    }
    # refresh machine_time immediately before write
    exit_obj['machine_time'] = sh(['date', '-Iseconds'])
    save_json(EXIT_PATH, exit_obj)
    # confirm sha of EXIT
    exit_sha = sha256_file(EXIT_PATH)
    meta = {
        'exit_path': str(EXIT_PATH),
        'exit_sha256': exit_sha,
        'verdict': verdict,
        'check_results': {c['name']: c['result'] for c in checks},
    }
    save_json(EVID / 'fin_result_meta.json', meta)
    (EVID / 'fin_gate.log').write_text('\n'.join(log_lines) + '\n', encoding='utf-8')
    log('VERDICT %s EXIT %s sha256=%s' % (verdict, EXIT_PATH, exit_sha))
    print('FIN_RESULT=' + verdict)
    return 0 if verdict == 'PASS' else 1

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    sys.exit(main())

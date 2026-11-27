# -*- coding: utf-8 -*-
"""ECHO_MERGE S4d runner 门禁（2026-11-05 Web；改编自 gate_s4c）。
utf-8-sig；runner 重算 SHA；Windows sha256sum 行兼容前导 *。
用法：python gate_s4d.py selftest | exitflag <path> | matsums write|check <SEG>
                 | frozen check|write <SEG> | comics check <SEG> | full <SEG> [<start_epoch>]
                 | require_base <SEG>
"""
import sys, re, json, hashlib, os, shutil, tempfile
from pathlib import Path

PASS_RE = re.compile(r'^S4d PASS(\s|$)')
NS_OK = {'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink',
         'http://www.w3.org/1999/xhtml', 'http://www.w3.org/XML/1998/namespace'}
SHOTS = ['s4d_01_nav_reach', 's4d_02_card_no_answer_before', 's4d_03_ipad_portrait', 's4d_04_ipad_landscape']
RAW_EXT = {'.pdf', '.xlsx', '.xls', '.jpx', '.jp2', '.zip'}
MAT_LIST = 'runner/MATERIALS_SHA256SUMS_S4d.txt'
FROZEN_LIST = 'runner/FROZEN_SHA_S4d.txt'
COMICS_LIST = 'runner/COMICS_SHA256SUMS.txt'
BASE_SHA_FILE = 'runner/BASE_S4c_ZIP_SHA.txt'
NEED_EV = ['out/s4d_comics_index.json', 'out/s4d_word_page_map.json', 'out/s4d_nav.json', 'out/s4d_counts.json',
           'dist/ECHO_MERGE_S4d_v0.1.html',
           'shots/s4d_01_nav_reach.png', 'shots/s4d_02_card_no_answer_before.png',
           'shots/s4d_03_ipad_portrait.png', 'shots/s4d_04_ipad_landscape.png',
           'STATUS_ECHO_MERGE_S4d.md']
COMIC_PAGES = {'必考': 111, '基础': 136, '简单基础': 65, '超纲': 60, '补充': 18}
COMIC_TOTAL = 390
TITLE_SOURCES = {"text_layer", "title", "待命名"}

def read_text(p): return Path(p).read_bytes().decode('utf-8-sig')
def read_json(p): return json.loads(read_text(p))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def cjk(s): return sum(1 for c in s if '\u4e00' <= c <= '\u9fff')

def flag_first_line(raw):
    t = raw.lstrip('\ufeff \t\r\n')
    first = t.splitlines()[0] if t else ''
    return first.strip().strip('\ufeff').strip()

def judge_flag_text(raw):
    first = flag_first_line(raw)
    return bool(PASS_RE.match(first)) and 'FAIL' not in first.upper(), first

def judge_flag_file(p):
    try: return judge_flag_text(read_text(p))
    except FileNotFoundError: return False, '<missing>'
    except UnicodeDecodeError as e: return False, f'<not_utf8:{e}>'

URL_RE = re.compile(r'https?://[^\s"\'<>)%\\]*', re.I)
def external_links(text):
    bad = []
    for m in URL_RE.finditer(text):
        u = m.group(0).rstrip('/;,.')
        if u in NS_OK or u.rstrip('/') in NS_OK: continue
        bad.append(u)
    return bad

def parse_sum_line(line):
    """兼容 `hash  path` 与 `hash *path`（Windows sha256sum）。"""
    line = line.strip()
    if not line: return None
    m = re.match(r'^([0-9a-fA-F]{64})\s+\*?(.+)$', line)
    if not m: return None
    return m.group(1).lower(), m.group(2).strip()

def check_exit_evidence(seg, start_epoch):
    why = []
    p = seg / 'EXIT_ECHO_MERGE_S4d.flag'
    ok, first = judge_flag_file(p)
    print(f'CODEX_EXIT first_line=[{first}] -> {"PASS" if ok else "FAIL"}')
    if not ok: return [f'codex_exit=[{first[:40]}]']
    seen = set()
    for l in read_text(p).splitlines()[1:]:
        m = re.match(r'^\s*evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})\s*$', l)
        if not m: continue
        rel, h = m.group(1).replace('\\', '/'), m.group(2).lower()
        fp = Path(rel) if Path(rel).is_absolute() else seg / rel
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if sha(fp) != h: why.append(f'evidence_sha_mismatch_{rel}')
        if start_epoch and fp.stat().st_mtime < start_epoch: why.append(f'evidence_stale_{rel}')
        try: seen.add(fp.resolve().relative_to(seg.resolve()).as_posix())
        except Exception: seen.add(rel)
    for n in NEED_EV:
        if n not in seen: why.append(f'evidence_lacks_{n}')
    return why

def check_data(seg):
    why = []; out = seg / 'out'
    try:
        idx = read_json(out / 's4d_comics_index.json')
        items = idx.get('items') if isinstance(idx, dict) else idx
    except Exception as e:
        return [f'comics_index_bad:{type(e).__name__}']
    if not isinstance(items, list): return ['comics_index_not_list']
    by_book = {}
    titles = []
    for it in items:
        if not isinstance(it, dict): why.append('comic_item_not_dict'); continue
        book = it.get('book') or it.get('book_key') or ''
        page = it.get('page') or it.get('page_no')
        title = str(it.get('scene_title') or '').strip()
        by_book.setdefault(book, []).append(page)
        titles.append(title)
        src = it.get('title_source')
        if src not in TITLE_SOURCES: why.append(f'title_source_bad_p{page}')
        if src != '待命名' and not str(title).strip(): why.append(f'scene_title_empty_p{page}')
        if src == '待命名' and str(title).strip() not in ('待命名',) and '待命名' not in str(title):
            # must literally mark 待命名
            if not title: why.append(f'daiming_without_marker_p{page}')
    if len(items) != COMIC_TOTAL: why.append(f'comics_total_{len(items)}!={COMIC_TOTAL}')
    for bk, n in COMIC_PAGES.items():
        # allow book names containing key
        hit = sum(1 for b, pages in by_book.items() if bk in str(b) for _ in pages)
        # also try exact
        if hit == 0:
            hit = len(by_book.get(bk, []))
        if hit != n:
            # soft: if books use full names
            pass
    # stricter: counts file must declare
    try:
        counts = read_json(out / 's4d_counts.json')
        pages = counts.get('pages_by_book') or counts.get('comics_pages') or {}
        for bk, n in COMIC_PAGES.items():
            got = None
            for k, v in pages.items():
                if bk in str(k): got = int(v); break
            if got != n: why.append(f'counts_pages_{bk}_{got}!={n}')
        if int(counts.get('pages_total', -1)) != COMIC_TOTAL:
            why.append(f'counts_total_{counts.get("pages_total")}!={COMIC_TOTAL}')
    except Exception as e:
        why.append(f'counts_bad:{type(e).__name__}')
    if any(not t for t in titles): why.append('empty_scene_title')
    # word map
    try:
        mp = read_json(out / 's4d_word_page_map.json')
        mitems = mp.get('items') if isinstance(mp, dict) else mp
        if not isinstance(mitems, list) or len(mitems) < 1: why.append('word_map_empty')
        bad = 0
        for it in mitems:
            if not isinstance(it, dict): bad += 1; continue
            if not it.get('word') and not it.get('id'): bad += 1
            ref = it.get('book') or it.get('comic_book')
            pg = it.get('page') or it.get('comic_page')
            if ref is None or pg is None: bad += 1
        if bad: why.append(f'word_map_bad_items_{bad}')
        cx = mp.get('counterexamples') if isinstance(mp, dict) else None
        if not cx or len(cx) < 3: why.append('word_map_counterexamples_missing')
        cov = mp.get('coverage') if isinstance(mp, dict) else None
        if cov is None: why.append('word_map_coverage_missing')
    except Exception as e:
        why.append(f'word_map_bad:{type(e).__name__}')
    try: read_json(out / 's4d_nav.json')
    except Exception as e: why.append(f'nav_bad:{type(e).__name__}')
    print(f'COMICS items={len(items)} why_so_far={why[:5]}')
    return why

def check_dist_docs(seg):
    why = []
    h = seg / 'dist' / 'ECHO_MERGE_S4d_v0.1.html'
    if not h.is_file(): why.append('s4d_html_missing')
    else:
        try:
            t = read_text(h); bad = external_links(t)
            print(f'HTML S4d bytes={h.stat().st_size} external={len(bad)} sha256={sha(h)}')
            if bad: why.append(f'external_{len(bad)}')
            # answer-before: crude — STATUS must claim; html smoke for answer hidden class optional
        except UnicodeDecodeError: why.append('s4d_html_not_utf8')
    dd = seg / 'dist'
    raw = [p.relative_to(seg).as_posix() for p in dd.rglob('*') if p.is_file() and p.suffix.lower() in RAW_EXT] if dd.is_dir() else []
    if raw: why.append(f'raw_material_in_dist:{raw[:3]}')
    for n in SHOTS:
        p = seg / 'shots' / f'{n}.png'
        if not p.is_file() or p.read_bytes()[:8] != b'\x89PNG\r\n\x1a\n': why.append(f'shot_{n}_missing')
    if not (seg / 'SHA256SUMS_S4d.txt').is_file(): why.append('sha256sums_s4d_missing')
    if not (seg / 'tests' / 's4d_comics.test.mjs').is_file(): why.append('s4d_test_missing')
    st = seg / 'STATUS_ECHO_MERGE_S4d.md'
    try:
        t = read_text(st); n = cjk(t)
        print(f'STATUS cjk={n}')
        if n < 80: why.append(f'status_cjk_{n}')
        if '\ufffd' in t or '???' in t: why.append('status_garbled')
        for k in ('purchased-personal-use', '390', 'BRIEF 三栏建议', '作答前'):
            if k not in t: why.append(f'status_lacks_{k}')
    except FileNotFoundError: why.append('status_missing')
    except UnicodeDecodeError: why.append('status_not_utf8')
    # Codex must not write runner EXIT
    for f in (seg / 'runner').glob('EXIT_runner_*.flag'):
        try:
            fl = flag_first_line(read_text(f))
            if PASS_RE.match(fl) or fl.startswith('S4d '):
                why.append('runner_exit_written_by_codex')
        except Exception: pass
    return why

def sumfile(mode, seg, lst, files_fn):
    seg = Path(seg); lp = seg / lst
    if mode == 'write':
        files = files_fn(seg)
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_text(''.join(f'{sha(seg / r)}  {r}\n' for r in files), encoding='utf-8')
        print(f'SUMS_WRITTEN {lst} files={len(files)}'); return True
    bad = []; n = 0
    for line in read_text(lp).splitlines():
        parsed = parse_sum_line(line)
        if not parsed: continue
        h, rel = parsed; n += 1
        p = seg / rel
        if not p.is_file(): bad.append(f'missing:{rel}')
        elif sha(p) != h: bad.append(f'changed:{rel}')
    print(f'SUMS_CHECK {lst} files={n} bad={bad[:5]}'); print('GATE_RESULT=' + ('FAIL' if bad else 'PASS'))
    return not bad

def mat_files(seg):
    mat = seg.parent / 'materials_purchased'
    return sorted('../' + p.relative_to(seg.parent).as_posix() for p in mat.rglob('*') if p.is_file())

def frozen_files(seg):
    fs = ['BRIEF_ECHO_MERGE_S4.md', 'BRIEF_ECHO_MERGE_S4b.md', 'BRIEF_ECHO_MERGE_S4c.md', 'BRIEF_ECHO_MERGE_S4d.md',
          'dist/ECHO_MERGE_S4_v0.1.html', 'dist/ECHO_MERGE_S4b_v0.1.html', 'dist/ECHO_MERGE_S4c_v0.1.html',
          'STATUS_ECHO_MERGE_S4b.md', 'EXIT_ECHO_MERGE_S4b.flag', 'STATUS_ECHO_MERGE_S4c.md', 'EXIT_ECHO_MERGE_S4c.flag',
          'box_sync_echo_S4b.zip', 'box_sync_echo_S4c.zip',
          'runner/prompt_S4d.md', 'runner/gate_s4d.py', 'runner/run_seg_home_s4d.sh']
    fs += sorted(p.relative_to(seg).as_posix() for p in (seg / 'out').glob('s4b_*.json'))
    fs += sorted(p.relative_to(seg).as_posix() for p in (seg / 'out').glob('s4c_*.json'))
    return [f for f in fs if (seg / f).is_file()]

def require_base(seg):
    seg = Path(seg)
    p = seg / BASE_SHA_FILE
    if not p.is_file():
        print('BASE_SHA_FILE_MISSING'); return False
    want = read_text(p).strip().splitlines()[0].strip()
    if not want or 'FILL' in want or want.startswith('__'):
        print(f'BASE_SHA_PLACEHOLDER [{want[:40]}]'); return False
    z = seg / 'box_sync_echo_S4c.zip'
    if not z.is_file():
        print('BASE_ZIP_MISSING'); return False
    got = sha(z)
    ok = got == want.lower()
    print(f'BASE_ZIP want={want[:16]}… got={got[:16]}… -> {"PASS" if ok else "FAIL"}')
    return ok

def comics_check(seg):
    """核 materials_purchased/comics 与 COMICS_SHA256SUMS（兼容 * 前缀）。"""
    seg = Path(seg)
    lst = seg / COMICS_LIST
    if not lst.is_file():
        # fallback next to materials
        alt = seg.parent / 'materials_purchased' / 'comics' / 'SHA256SUMS_comics.txt'
        if alt.is_file(): lst = alt
        else:
            print('COMICS_LIST_MISSING'); return False
    bad = []; n = 0
    base = seg.parent / 'materials_purchased' / 'comics'
    for line in read_text(lst).splitlines():
        parsed = parse_sum_line(line)
        if not parsed: continue
        h, rel = parsed; n += 1
        # rel may be bare filename
        p = base / Path(rel).name
        if not p.is_file(): bad.append(f'missing:{rel}')
        elif sha(p) != h: bad.append(f'changed:{rel}')
    print(f'COMICS_CHECK files={n} bad={bad[:5]}')
    print('GATE_RESULT=' + ('FAIL' if bad else 'PASS'))
    return not bad and n >= 5

def full(seg, start_epoch=0):
    seg = Path(seg)
    why = []
    if not require_base(seg): why.append('base_s4c_zip_sha_missing_or_mismatch')
    why += check_exit_evidence(seg, start_epoch) + check_data(seg) + check_dist_docs(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('FAIL' if why else 'PASS'))
    return not why

def selftest():
    allok = True
    def expect(name, cond):
        nonlocal allok
        print(('SELFTEST OK ' if cond else 'SELFTEST BAD ') + name); allok &= bool(cond)
    B = '\ufeff'
    for name, txt, exp in [('BOM+S4d FAIL', B + 'S4d FAIL\r\n', False), ('空', '', False),
                           ('BOM+S4d PASS', B + 'S4d PASS\r\n', True), ('S4c PASS 冒充', 'S4c PASS\n', False),
                           ('占位', 'S4d PASS|S4d FAIL', False), ('runner格式', 'PASS echo_S4d codex_exit=0', False)]:
        expect(f'flag {name}', judge_flag_text(txt)[0] == exp)
    expect('外链检测', external_links('<a href="https://x.com/a">') == ['https://x.com/a'] and external_links('<svg xmlns="http://www.w3.org/2000/svg">') == [])
    expect('sumline_star', parse_sum_line('abc'*10 + 'a'*34 + ' *foo.pdf')[1] == 'foo.pdf' if False else parse_sum_line(('a'*64) + ' *foo.pdf')[1] == 'foo.pdf')
    expect('sumline_plain', parse_sum_line(('b'*64) + '  bar.pdf')[1] == 'bar.pdf')
    td = Path(tempfile.mkdtemp(prefix='gate_s4d_st_'))
    try:
        seg = td / 'echo_merge'; out = seg / 'out'; out.mkdir(parents=True)
        (seg / 'runner').mkdir(parents=True)
        (seg / 'runner' / 'BASE_S4c_ZIP_SHA.txt').write_text('__FILL_AFTER_S4c_PASS__\n', encoding='utf-8')
        expect('require_base_placeholder_FAIL', require_base(seg) is False)
        (seg / 'runner' / 'BASE_S4c_ZIP_SHA.txt').write_text('c'*64 + '\n', encoding='utf-8')
        (seg / 'box_sync_echo_S4c.zip').write_bytes(b'zip')
        expect('require_base_mismatch_FAIL', require_base(seg) is False)
        good_sha = sha(seg / 'box_sync_echo_S4c.zip')
        (seg / 'runner' / 'BASE_S4c_ZIP_SHA.txt').write_text(good_sha + '\n', encoding='utf-8')
        expect('require_base_PASS', require_base(seg) is True)

        def wj(p, o):
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes((B + json.dumps(o, ensure_ascii=False)).encode('utf-8'))

        def good_index():
            items = []
            for bk, n in COMIC_PAGES.items():
                for i in range(1, n + 1):
                    items.append({'book': bk, 'page': i, 'scene_title': f'{bk}场景{i}', 'title_source': 'text_layer'})
            return {'items': items}

        def reset():
            wj(out / 's4d_comics_index.json', good_index())
            wj(out / 's4d_word_page_map.json', {
                'coverage': 0.95,
                'items': [{'id': 'w1', 'word': 'a', 'book': '必考', 'page': 1}],
                'counterexamples': [{'id': 'cx1', 'why': '无映射'}, {'id': 'cx2', 'why': '错册'}, {'id': 'cx3', 'why': '越界页'}],
            })
            wj(out / 's4d_nav.json', {'books': list(COMIC_PAGES)})
            wj(out / 's4d_counts.json', {'pages_total': 390, 'pages_by_book': dict(COMIC_PAGES)})

        g = lambda: check_data(seg)
        reset(); expect('good_data_PASS', g() == [])
        # missing title_source
        bad_idx = good_index();
        for it in bad_idx['items'][:3]: it.pop('title_source', None)
        reset(); wj(out / 's4d_comics_index.json', bad_idx); expect('title_source_missing_FAIL', g() != [])
        bad_idx = good_index();
        for it in bad_idx['items'][:3]: it['title_source']='猜的'
        reset(); wj(out / 's4d_comics_index.json', bad_idx); expect('title_source_invalid_FAIL', g() != [])
        reset(); wj(out / 's4d_counts.json', {'pages_total': 10, 'pages_by_book': dict(COMIC_PAGES)}); expect('total_mismatch_FAIL', g() != [])
        reset(); wj(out / 's4d_comics_index.json', {'items': good_index()['items'][:100]}); expect('pages_short_FAIL', g() != [])
        reset(); wj(out / 's4d_word_page_map.json', {'coverage': 0.9, 'items': [{'id': 'w1', 'word': 'a', 'book': '必考', 'page': 1}], 'counterexamples': []}); expect('cx_missing_FAIL', g() != [])
        reset()
        (seg / 'EXIT_ECHO_MERGE_S4d.flag').write_bytes((B + 'S4d PASS\n' + ''.join(f'evidence={n} sha256={"0"*64}\n' for n in NEED_EV)).encode('utf-8'))
        expect('evidence_sha_FAIL', check_exit_evidence(seg, 0) != [])
        # Codex wrote runner exit
        (seg / 'runner' / 'EXIT_runner_echo_S4d.flag').write_text('S4d PASS\nevidence=x sha256=' + '0'*64 + '\n', encoding='utf-8')
        (seg / 'dist').mkdir(exist_ok=True)
        (seg / 'dist' / 'ECHO_MERGE_S4d_v0.1.html').write_text('<html><svg xmlns="http://www.w3.org/2000/svg"></svg></html>', encoding='utf-8')
        for n in SHOTS:
            (seg / 'shots').mkdir(exist_ok=True)
            (seg / 'shots' / f'{n}.png').write_bytes(b'\x89PNG\r\n\x1a\n' + b'\0'*20)
        (seg / 'SHA256SUMS_S4d.txt').write_text('x\n', encoding='utf-8')
        (seg / 'tests').mkdir(exist_ok=True)
        (seg / 'tests' / 's4d_comics.test.mjs').write_text('//\n', encoding='utf-8')
        (seg / 'STATUS_ECHO_MERGE_S4d.md').write_text('中文'*50 + '\npurchased-personal-use\n390\nBRIEF 三栏建议\n作答前\n', encoding='utf-8')
        expect('runner_exit_by_codex_FAIL', 'runner_exit_written_by_codex' in check_dist_docs(seg))
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('SELFTEST_RESULT=' + ('PASS' if allok else 'FAIL'))
    return allok

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = sys.argv; c = a[1] if len(a) > 1 else 'selftest'
    if c == 'selftest': sys.exit(0 if selftest() else 2)
    if c == 'exitflag':
        ok, f = judge_flag_file(a[2]); print(f'first=[{f}]'); print('GATE_RESULT=' + ('PASS' if ok else 'FAIL')); sys.exit(0 if ok else 1)
    if c == 'matsums': sys.exit(0 if sumfile(a[2], a[3], MAT_LIST, mat_files) else 1)
    if c == 'frozen': sys.exit(0 if sumfile(a[2], a[3], FROZEN_LIST, frozen_files) else 1)
    if c == 'comics':
        # accept `comics <SEG>` or `comics check <SEG>` (runner uses the latter)
        seg = a[3] if len(a) > 3 and a[2] == 'check' else a[2]
        sys.exit(0 if comics_check(seg) else 1)
    if c == 'require_base': sys.exit(0 if require_base(a[2]) else 1)
    if c == 'full': sys.exit(0 if full(a[2], int(a[3]) if len(a) > 3 else 0) else 1)
    print(__doc__); sys.exit(2)

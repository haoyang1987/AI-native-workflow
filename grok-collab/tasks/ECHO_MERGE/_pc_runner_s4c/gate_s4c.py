# -*- coding: utf-8 -*-
"""ECHO_MERGE S4c runner 门禁（2026-11-05 Web 岗，改编自 gate_s4b.py）。
flag/json/STATUS 一律 utf-8-sig 读；flag 首行 strip BOM+空白后比对；runner 自己重算 SHA，不信 STATUS 抄写值。
用法：python gate_s4c.py selftest | exitflag <path> | matsums write|check <SEG> | frozen check <SEG> | full <SEG> [<start_epoch>]
"""
import sys, re, json, hashlib, math, os, shutil, tempfile
from pathlib import Path

PASS_RE = re.compile(r'^S4c PASS(\s|$)')
BRIEF_NAME = 'BRIEF_ECHO_MERGE_S4c.md'
NS_OK = {'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink',
         'http://www.w3.org/1999/xhtml', 'http://www.w3.org/XML/1998/namespace'}
SHOTS = ['s4c_01_topic_filter', 's4c_02_book_unit_nav', 's4c_03_card_no_answer_before']
RAW_EXT = {'.pdf', '.xlsx', '.xls', '.jpx', '.jp2', '.zip'}
MAT_LIST = 'runner/MATERIALS_SHA256SUMS_S4c.txt'
FROZEN_LIST = 'runner/FROZEN_SHA_S4c.txt'
NEED_EV = ['out/s4c_topics_taxonomy.json', 'out/s4c_words.json', 'out/s4c_topic_audit.json', 'out/s4c_nav.json',
           'out/s4c_comics.json', 'out/s4c_counts.json', 'dist/ECHO_MERGE_S4c_v0.1.html',
           'shots/s4c_01_topic_filter.png', 'shots/s4c_02_book_unit_nav.png', 'shots/s4c_03_card_no_answer_before.png',
           'STATUS_ECHO_MERGE_S4c.md']
NOUNIT = {'outline', 'supplement', '', None}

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
    for m in re.finditer(r'https?%3A%2F%2F[^\s"\'<>)]*', text, re.I):
        u = m.group(0).replace('%3A', ':').replace('%3a', ':').replace('%2F', '/').replace('%2f', '/')
        u = re.split(r'%2[27]|%22|%27', u)[0]
        if u.rstrip('/') not in NS_OK: bad.append(u)
    return bad

def items_of(d): return d['items'] if isinstance(d, dict) else d

def check_exit_evidence(seg, start_epoch):
    why = []
    p = seg / 'EXIT_ECHO_MERGE_S4c.flag'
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

def taxonomy_items(tax):
    """接受顶层 topics 或 categories（二选一）；都有/都没有/空值 → 明确 why，不抛异常。"""
    if not isinstance(tax, dict):
        if isinstance(tax, list):
            return tax, []
        return None, ['taxonomy_not_object']
    has_t = 'topics' in tax
    has_c = 'categories' in tax
    if has_t and has_c:
        return None, ['taxonomy_both_topics_and_categories']
    if not has_t and not has_c:
        return None, ['taxonomy_missing_topics_and_categories']
    key = 'topics' if has_t else 'categories'
    items = tax.get(key)
    if items is None:
        return None, [f'taxonomy_{key}_null']
    if not isinstance(items, list):
        return None, [f'taxonomy_{key}_not_list']
    if len(items) == 0:
        return None, [f'taxonomy_{key}_empty']
    return items, []

def check_data(seg):
    why = []; out = seg / 'out'
    try: tax = read_json(out / 's4c_topics_taxonomy.json')
    except Exception as e: return [f'taxonomy_bad:{type(e).__name__}']
    topics, tw = taxonomy_items(tax)
    if tw: return tw
    ids = [t.get('id') for t in topics if isinstance(t, dict)]
    if not (12 <= len(ids) <= 15): why.append(f'taxonomy_count_{len(ids)}')
    if len(set(ids)) != len(ids) or not all(ids): why.append('taxonomy_ids_dup_or_empty')
    for t in topics:
        if not cjk(str(t.get('name_zh', ''))): why.append(f'taxonomy_name_zh_missing_{t.get("id")}')
    tid = set(ids)
    try:
        base = items_of(read_json(out / 's4b_words.json')); cur = items_of(read_json(out / 's4c_words.json'))
    except Exception as e: return why + [f'words_bad:{type(e).__name__}']
    if (out / 's4c_words.json').stat().st_mtime < (out / 's4c_topics_taxonomy.json').stat().st_mtime:
        why.append('taxonomy_not_written_before_words')
    bmap = {i['id']: i for i in base}; cmap = {i['id']: i for i in cur}
    if set(bmap) != set(cmap): why.append(f'word_id_set_changed base={len(bmap)} cur={len(cmap)}')
    cnt = {k: 0 for k in tid}; badt = 0; chg = 0; nounit_bad = 0; nounit_n = 0; nav_missing = 0
    for k, b in bmap.items():
        c = cmap.get(k)
        if not c: continue
        for f in ('word', 'meaningZh', 'example_en', 'sources'):
            if b.get(f) != c.get(f): chg += 1; break
        tp = c.get('topics')
        if not isinstance(tp, list) or not (1 <= len(tp) <= 3) or any(t not in tid for t in tp): badt += 1
        else:
            for t in set(tp): cnt[t] += 1
        nav = c.get('nav')
        if not isinstance(nav, list) or not nav: nav_missing += 1; continue
        if not any(s.get('unit') not in NOUNIT for s in b.get('sources', [])):
            nounit_n += 1
            if not any(isinstance(n, dict) and n.get('book') == '大纲补充' for n in nav): nounit_bad += 1
    N = len(bmap)
    if badt: why.append(f'words_bad_topics_{badt}')
    if chg: why.append(f's4b_fields_changed_{chg}')
    if nav_missing: why.append(f'nav_missing_{nav_missing}')
    if nounit_bad: why.append(f'nounit_not_in_dagangbuchong_{nounit_bad}/{nounit_n}')
    empty = [k for k, v in cnt.items() if v == 0]
    if empty: why.append(f'topic_empty_{",".join(sorted(empty))}')
    mx = max(cnt.values()) / N if N and cnt else 1
    if mx > 0.60: why.append(f'topic_max_share_{mx:.2f}>0.60')
    print(f'WORDS N={N} nounit={nounit_n} max_share={mx:.3f} counts={json.dumps(cnt, ensure_ascii=False)}')
    try:
        au = read_json(out / 's4c_topic_audit.json'); ai = au.get('items') or []
        need = math.ceil(N * 0.05)
        if len(ai) < need or int(au.get('sample_size', 0)) < need: why.append(f'audit_sample_{len(ai)}<{need}')
        if 'seed' not in au: why.append('audit_no_seed')
        miss = sum(1 for a in ai if a.get('id') not in cmap or a.get('verdict') not in ('ok', 'fixed'))
        if miss: why.append(f'audit_bad_items_{miss}')
        if len({a.get('id') for a in ai}) != len(ai): why.append('audit_dup_ids')
        print(f'AUDIT n={len(ai)} need={need} accuracy={au.get("accuracy")}')
    except Exception as e: why.append(f'audit_bad:{type(e).__name__}')
    if not (out / 's4c_topic_audit.md').is_file(): why.append('audit_md_missing')
    try:
        cm = items_of(read_json(out / 's4c_comics.json'))
        titles = [str(p.get('scene_title') or '').strip() for p in cm]
        if len(cm) != 18: why.append(f'comics_pages_{len(cm)}')
        if not all(cjk(t) for t in titles): why.append('comic_scene_title_missing_or_not_zh')
        if len(set(titles)) != len(titles): why.append('comic_scene_title_dup')
    except Exception as e: why.append(f'comics_bad:{type(e).__name__}')
    for f in ('s4c_nav.json', 's4c_counts.json'):
        try: read_json(out / f)
        except Exception as e: why.append(f'{f}_bad:{type(e).__name__}')
    return why

def check_dist_docs(seg):
    why = []
    h = seg / 'dist' / 'ECHO_MERGE_S4c_v0.1.html'
    if not h.is_file(): why.append('s4c_html_missing')
    else:
        try:
            t = read_text(h); bad = external_links(t)
            print(f'HTML S4c bytes={h.stat().st_size} external={len(bad)} {bad[:5]} sha256={sha(h)}')
            if bad: why.append(f'external_{len(bad)}')
            if 'topics' not in t: why.append('s4c_html_no_topics')
        except UnicodeDecodeError: why.append('s4c_html_not_utf8')
    dd = seg / 'dist'
    raw = [p.relative_to(seg).as_posix() for p in dd.rglob('*') if p.is_file() and p.suffix.lower() in RAW_EXT] if dd.is_dir() else []
    if raw: why.append(f'raw_material_in_dist:{raw[:3]}')
    for n in SHOTS:
        p = seg / 'shots' / f'{n}.png'
        if not p.is_file() or p.read_bytes()[:8] != b'\x89PNG\r\n\x1a\n': why.append(f'shot_{n}_missing')
    if not (seg / 'SHA256SUMS_S4c.txt').is_file(): why.append('sha256sums_s4c_missing')
    if not (seg / 'tests' / 's4c_topics.test.mjs').is_file(): why.append('s4c_test_missing')
    st = seg / 'STATUS_ECHO_MERGE_S4c.md'
    try:
        t = read_text(st); n = cjk(t)
        print(f'STATUS cjk={n}')
        if n < 80: why.append(f'status_cjk_{n}')
        if '\ufffd' in t or '???' in t: why.append('status_garbled')
        for k in ('purchased-personal-use', '大纲补充', '抽检', 'BRIEF 三栏建议'):
            if k not in t: why.append(f'status_lacks_{k}')
    except FileNotFoundError: why.append('status_missing')
    except UnicodeDecodeError: why.append('status_not_utf8')
    for f in ('EXIT_runner_echo_S4c.flag',):
        if (seg / 'runner' / f).exists(): why.append('runner_exit_written_by_codex')
    return why

def sumfile(mode, seg, lst, files_fn):
    seg = Path(seg); lp = seg / lst
    if mode == 'write':
        files = files_fn(seg)
        lp.write_text(''.join(f'{sha(seg / r)}  {r}\n' for r in files), encoding='utf-8')
        print(f'SUMS_WRITTEN {lst} files={len(files)}'); return True
    bad = []; n = 0
    for line in read_text(lp).splitlines():
        if not line.strip(): continue
        h, rel = line.split('  ', 1); n += 1
        p = seg / rel
        if not p.is_file(): bad.append(f'missing:{rel}')
        elif sha(p) != h: bad.append(f'changed:{rel}')
    print(f'SUMS_CHECK {lst} files={n} bad={bad[:5]}'); print('GATE_RESULT=' + ('FAIL' if bad else 'PASS'))
    return not bad

def mat_files(seg):
    mat = seg.parent / 'materials_purchased'
    return sorted('../' + p.relative_to(seg.parent).as_posix() for p in mat.rglob('*') if p.is_file())

def frozen_files(seg):
    fs = ['BRIEF_ECHO_MERGE_S4b.md', 'BRIEF_ECHO_MERGE_S4c.md', 'dist/ECHO_MERGE_S4_v0.1.html', 'dist/ECHO_MERGE_S4b_v0.1.html',
          'STATUS_ECHO_MERGE_S4b.md', 'EXIT_ECHO_MERGE_S4b.flag', 'box_sync_echo_S4b.zip', 'runner/EXIT_runner_echo_S4b.flag',
          'runner/s4c_in/AGENTS_s6.md', 'runner/s4c_in/codex-dispatch.SKILL.md', 'runner/s4c_in/S4b_wordbank_topic_check.md',
          'runner/prompt_S4c.md', 'runner/run_seg_home_s4c.sh', 'runner/gate_s4c.py']
    fs += sorted(p.relative_to(seg).as_posix() for p in (seg / 'out').glob('s4b_*.json'))
    fs += sorted(p.relative_to(seg).as_posix() for p in (seg / 'dist' / 's4b').rglob('*') if p.is_file())
    return [f for f in fs if (seg / f).is_file()]

def full(seg, start_epoch=0):
    seg = Path(seg)
    why = check_exit_evidence(seg, start_epoch) + check_data(seg) + check_dist_docs(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('FAIL' if why else 'PASS'))
    return not why

def selftest():
    allok = True
    def expect(name, cond):
        nonlocal allok
        print(('SELFTEST OK ' if cond else 'SELFTEST BAD ') + name); allok &= bool(cond)
    B = '\ufeff'
    for name, txt, exp in [('BOM+S4c FAIL', B + 'S4c FAIL\r\n', False), ('空', '', False), ('仅BOM', B, False),
                           ('BOM+S4c PASS', B + 'S4c PASS\r\n', True), ('S4b PASS 冒充', 'S4b PASS\n', False),
                           ('占位 S4c PASS|S4c FAIL', 'S4c PASS|S4c FAIL', False), ('S4c PASSED', 'S4c PASSED', False),
                           ('runner格式 PASS echo_S4c', 'PASS echo_S4c codex_exit=0 gate_ok', False)]:
        expect(f'flag {name}', judge_flag_text(txt)[0] == exp)
    expect('外链检测', external_links('<a href="https://x.com/a">') == ['https://x.com/a'] and external_links('<svg xmlns="http://www.w3.org/2000/svg">') == [])
    td = Path(tempfile.mkdtemp(prefix='gate_s4c_st_'))
    try:
        seg = td / 'echo_merge'; out = seg / 'out'; out.mkdir(parents=True)
        def wj(p, o): p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes((B + json.dumps(o, ensure_ascii=False)).encode('utf-8'))
        N = 40
        base = [{'id': f'w{i}', 'word': f'w{i}', 'meaningZh': '释义', 'example_en': 'e',
                 'sources': [{'book': '必考词', 'unit': 'Unit1-1', 'comic_page': 1}] if i % 10 else [{'book': '5528大纲', 'unit': 'outline', 'comic_page': None}]} for i in range(N)]
        tax = {'topics': [{'id': f't{k}', 'name_zh': f'类{k}', 'desc': '说明'} for k in range(13)]}
        def good():
            cur = []
            for i, b in enumerate(base):
                c = dict(b); c['topics'] = [f't{i % 13}']
                c['nav'] = [{'book': '必考词', 'unit': 'Unit1-1', 'comic_page': 1}] if i % 10 else [{'book': '5528大纲', 'unit': 'outline'}, {'book': '大纲补充', 'unit': '大纲补充'}]
                cur.append(c)
            return cur
        def reset(cur=None, taxo=None):
            wj(out / 's4b_words.json', {'items': base})
            wj(out / 's4c_topics_taxonomy.json', taxo or tax); os.utime(out / 's4c_topics_taxonomy.json', (1, 1))
            wj(out / 's4c_words.json', {'items': cur or good()})
            wj(out / 's4c_topic_audit.json', {'population': N, 'sample_size': 2, 'seed': 1, 'accuracy': 1.0,
                                             'items': [{'id': 'w1', 'verdict': 'ok'}, {'id': 'w2', 'verdict': 'fixed'}]})
            (out / 's4c_topic_audit.md').write_text('抽检', encoding='utf-8')
            wj(out / 's4c_comics.json', {'items': [{'page': k, 'scene_title': f'场景{k}'} for k in range(18)]})
            wj(out / 's4c_nav.json', {}); wj(out / 's4c_counts.json', {})
        g = lambda: check_data(seg)
        reset(); expect('good_data_PASS', g() == [])
        # categories-only OK
        reset(taxo={'categories': tax['topics']}); expect('categories_only_PASS', g() == [])
        # both keys FAIL
        reset(taxo={'topics': tax['topics'], 'categories': tax['topics']}); expect('both_topics_and_categories_FAIL', g() != [])
        # neither key FAIL
        reset(taxo={'schemaVersion': 1}); expect('neither_topics_nor_categories_FAIL', g() != [])
        # null topics FAIL
        reset(taxo={'topics': None}); expect('topics_null_FAIL', g() != [])
        reset(taxo={'topics': tax['topics'][:10]}); expect('taxonomy_10_FAIL', g() != [])
        c = good(); c[3]['topics'] = ['zz']; reset(c); expect('unknown_topic_FAIL', g() != [])
        c = good(); c[3]['topics'] = []; reset(c); expect('empty_topics_FAIL', g() != [])
        c = good(); c[0]['nav'] = [{'book': '5528大纲', 'unit': 'outline'}]; reset(c); expect('nounit_without_dagang_FAIL', g() != [])
        c = good(); c[5]['meaningZh'] = '改了'; reset(c); expect('s4b_field_changed_FAIL', g() != [])
        c = good()[:-1]; reset(c); expect('word_dropped_FAIL', g() != [])
        c = good(); [x.__setitem__('topics', ['t0']) for x in c]; reset(c); expect('single_topic_dominant_FAIL', g() != [])
        reset(); wj(out / 's4c_comics.json', {'items': [{'page': k, 'scene_title': '同名场景'} for k in range(18)]}); expect('comic_dup_title_FAIL', g() != [])
        reset(); os.utime(out / 's4c_topics_taxonomy.json', None); os.utime(out / 's4c_words.json', (1, 1)); expect('taxonomy_after_words_FAIL', g() != [])
        reset(); (seg / 'EXIT_ECHO_MERGE_S4c.flag').write_bytes((B + 'S4c PASS\n' + ''.join(f'evidence={n} sha256={"0"*64}\n' for n in NEED_EV)).encode('utf-8'))
        expect('evidence_missing_or_sha_FAIL', check_exit_evidence(seg, 0) != [])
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
    if c == 'full': sys.exit(0 if full(a[2], int(a[3]) if len(a) > 3 else 0) else 1)
    print(__doc__); sys.exit(2)

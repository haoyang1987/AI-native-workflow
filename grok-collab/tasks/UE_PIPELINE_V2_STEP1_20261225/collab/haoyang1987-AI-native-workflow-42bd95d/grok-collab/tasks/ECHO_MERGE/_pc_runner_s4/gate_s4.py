# -*- coding: utf-8 -*-
"""ECHO_MERGE S4 runner 门禁（2026-11-04 Web 岗）。
flag/json/STATUS 一律 utf-8-sig 读；flag 首行再 strip BOM(U+FEFF)+空白后比对；
selftest 含必 FAIL 反例（带 BOM 的 FAIL flag 必须判 FAIL；带 BOM 的 PASS 必须判 PASS）。
用法：python gate_s4.py selftest | exitflag <path> | matsums write|check <SEG_DIR> | full <SEG_DIR>
末行 GATE_RESULT=PASS|FAIL；退出码 0=PASS 1=FAIL 2=自检异常。"""
import sys, re, json, hashlib, os
from pathlib import Path

PASS_RE = re.compile(r'^S4 PASS(\s|$)')
BRIEF_SHA = '48c7bc595d9a9802a79e45c06bf5f34ee09d5669fd2210485059952f89ebd3b6'
NS_OK = {'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink',
         'http://www.w3.org/1999/xhtml', 'http://www.w3.org/XML/1998/namespace'}
SHOTS = ['s4_01_word_sources', 's4_02_comic_scene', 's4_03_exam_mcq']
TOOLS = ['tools/s4_words.py', 'tools/s4_comics.py', 'tools/s4_exam.py']
RAW_EXT = {'.pdf', '.xlsx', '.xls', '.jpx', '.jp2', '.zip', '.txt.raw'}
MAT_LIST = 'runner/MATERIALS_SHA256SUMS_S4.txt'

def read_text(p):
    return Path(p).read_bytes().decode('utf-8-sig')   # 有 BOM 去 BOM；非 UTF-8 抛异常

def read_json(p):
    return json.loads(read_text(p))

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

def cjk(s): return sum(1 for c in s if '\u4e00' <= c <= '\u9fff')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def selftest():
    B = '\ufeff'
    cases = [
        ('BOM+FAIL(必FAIL反例)', B + 'FAIL\r\n', False),
        ('BOM+S4 FAIL(必FAIL反例)', B + 'S4 FAIL\r\n精读=FAIL x\r\n', False),
        ('noBOM S4 FAIL', 'S4 FAIL\n', False),
        ('双BOM+S4 FAIL', B + B + 'S4 FAIL', False),
        ('BOM+空白+S4 FAIL', B + '  \r\nS4 FAIL\r\n', False),
        ('空文件', '', False),
        ('仅BOM', B, False),
        ('BOM+S4 PASS CRLF', B + 'S4 PASS\r\nA词库=PASS out/s4_words_sample.json\r\n', True),
        ('noBOM 前导空白 S4 PASS', '  \nS4 PASS 2026-11-04\n', True),
        ('BOM+"S4 PASS|S4 FAIL"占位', B + 'S4 PASS|S4 FAIL\n', False),
        ('S4 PASSED 误写', 'S4 PASSED\n', False),
        ('旧阶段 S3 PASS 不得冒充', B + 'S3 PASS\n', False),
        ('S4 PASS 但含 FAIL 字样', 'S4 PASS (part FAIL)\n', False),
    ]
    allok = True
    tmp = Path(__file__).with_name('_selftest_s4.tmp')
    for name, txt, exp in cases:
        g1, first = judge_flag_text(txt)
        tmp.write_bytes(txt.encode('utf-8')); g2, _ = judge_flag_file(tmp)
        ok = (g1 == exp) and (g2 == exp); allok &= ok
        print(f'SELFTEST {"OK " if ok else "BAD"} {name}: expect={"PASS" if exp else "FAIL"} text={"PASS" if g1 else "FAIL"} file={"PASS" if g2 else "FAIL"} first=[{first}]')
    # JSON：带 BOM 的 json 用 utf-8-sig 必须能读；用纯 utf-8 必须报错（证明 BOM 反例有效）
    tmp.write_bytes(('\ufeff' + json.dumps({'k': '词'}, ensure_ascii=False)).encode('utf-8'))
    try: ok_sig = read_json(tmp) == {'k': '词'}
    except Exception: ok_sig = False
    try: json.loads(tmp.read_text(encoding='utf-8')); plain_fails = False
    except json.JSONDecodeError: plain_fails = True
    ok = ok_sig and plain_fails; allok &= ok
    print(f'SELFTEST {"OK " if ok else "BAD"} BOM-JSON: utf-8-sig读={ok_sig} 纯utf-8必报错={plain_fails}')
    # 非 UTF-8 flag 必 FAIL
    tmp.write_bytes('S4 PASS 中'.encode('gbk')); g, f = judge_flag_file(tmp)
    ok = (g is False); allok &= ok
    print(f'SELFTEST {"OK " if ok else "BAD"} GBK编码flag必FAIL: got={"PASS" if g else "FAIL"} first=[{f[:30]}]')
    tmp.unlink()
    hb = '<link href="https://cdn.x.com/a.css"><img src="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27/%3E">'
    hk = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"></svg>'
    b1, b2 = external_links(hb), external_links(hk)
    ok = b1 == ['https://cdn.x.com/a.css'] and b2 == []; allok &= ok
    print(f'SELFTEST {"OK " if ok else "BAD"} 外链检测: bad={b1} ok={b2}')
    print('SELFTEST_RESULT=' + ('PASS' if allok else 'FAIL'))
    return allok

def matsums(mode, seg):
    seg = Path(seg); mat = seg.parent / 'materials_purchased'; lst = seg / MAT_LIST
    if mode == 'write':
        files = sorted(p for p in mat.rglob('*') if p.is_file())
        lines = [f'{sha(p)}  {p.relative_to(seg.parent).as_posix()}' for p in files]
        lst.write_text('\n'.join(lines) + '\n', encoding='utf-8')
        print(f'MATSUMS_WRITTEN files={len(files)} -> {lst}'); print('GATE_RESULT=PASS'); return True
    bad = []; n = 0
    for line in read_text(lst).splitlines():
        if not line.strip(): continue
        h, rel = line.split('  ', 1); n += 1
        p = seg.parent / rel
        if not p.is_file(): bad.append(f'missing:{rel}')
        elif sha(p) != h: bad.append(f'changed:{rel}')
    cur = sum(1 for p in mat.rglob('*') if p.is_file())
    if cur != n: bad.append(f'count {cur}!={n}')
    print(f'MATSUMS_CHECK files={n} now={cur} bad={bad[:5]}')
    print('GATE_RESULT=' + ('FAIL' if bad else 'PASS')); return not bad

def full(seg):
    seg = Path(seg); why = []
    ok, first = judge_flag_file(seg / 'EXIT_ECHO_MERGE_S4.flag')
    print(f'CODEX_EXIT first_line(utf-8-sig+strip)=[{first}] -> {"PASS" if ok else "FAIL"}')
    if not ok: why.append(f'codex_exit=[{first}]')
    b = seg / 'BRIEF_ECHO_MERGE_S4.md'
    if not b.is_file() or sha(b) != BRIEF_SHA: why.append('brief_changed_or_missing')
    st = seg / 'STATUS_ECHO_MERGE_S4.md'
    if not st.is_file(): why.append('status_missing')
    else:
        try:
            t = read_text(st); n = cjk(t)
            print(f'STATUS utf8_ok cjk={n} fffd={t.count(chr(0xFFFD))}')
            if n < 50: why.append(f'status_cjk_{n}')
            if '\ufffd' in t or '???' in t: why.append('status_garbled')
            if 'purchased-personal-use' not in t: why.append('status_no_license_ref')
        except UnicodeDecodeError: why.append('status_not_utf8')
    for t in TOOLS:
        if not (seg / t).is_file(): why.append(f'{t}_missing')
    ws = seg / 'out' / 's4_words_sample.json'
    try:
        d = read_json(ws); print(f'WORDS json ok type={type(d).__name__} sha256={sha(ws)}')
    except Exception as e: why.append(f'words_json:{type(e).__name__}')
    single = seg / 'dist' / 'ECHO_MERGE_S4_v0.1.html'; site = seg / 'dist' / 'site' / 'index.html'
    if not single.is_file() and not site.is_file(): why.append('dist_missing')
    for h in [single, site]:
        if h.is_file():
            try:
                bad = external_links(read_text(h))
                print(f'HTML {h.relative_to(seg).as_posix()} bytes={h.stat().st_size} external={len(bad)} {bad[:5]} sha256={sha(h)}')
                if bad: why.append(f'external_{h.name}_{len(bad)}')
            except UnicodeDecodeError: why.append(f'{h.name}_not_utf8')
    dd = seg / 'dist'
    raw = [p.relative_to(seg).as_posix() for p in dd.rglob('*') if p.is_file() and p.suffix.lower() in RAW_EXT] if dd.is_dir() else []
    if raw: why.append(f'raw_material_in_dist:{raw[:3]}')
    webps = [p for p in dd.rglob('*.webp')] if dd.is_dir() else []
    big = [p.name for p in webps if p.stat().st_size > 300 * 1024]
    wide = []
    try:
        from PIL import Image
        for p in webps:
            with Image.open(p) as im:
                if im.size[0] > 1080: wide.append(f'{p.name}:{im.size[0]}')
    except ImportError: print('PIL_missing: 跳过宽度检查')
    print(f'WEBP count={len(webps)} over300KB={big[:5]} over1080w={wide[:5]}')
    if big: why.append(f'webp_over_300KB_{len(big)}')
    if wide: why.append(f'webp_over_1080w_{len(wide)}')
    for n in SHOTS:
        if not (seg / 'shots' / f'{n}.png').is_file(): why.append(f'shot_{n}_missing')
    if not (seg / 'SHA256SUMS.txt').is_file(): why.append('sha256sums_missing')
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('FAIL' if why else 'PASS'))
    return not why

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    c = sys.argv[1] if len(sys.argv) > 1 else 'selftest'
    if c == 'selftest': sys.exit(0 if selftest() else 2)
    if c == 'exitflag':
        ok, f = judge_flag_file(sys.argv[2]); print(f'first=[{f}]'); print('GATE_RESULT=' + ('PASS' if ok else 'FAIL')); sys.exit(0 if ok else 1)
    if c == 'matsums': sys.exit(0 if matsums(sys.argv[2], sys.argv[3]) else 1)
    if c == 'full': sys.exit(0 if full(sys.argv[2]) else 1)
    sys.exit(2)

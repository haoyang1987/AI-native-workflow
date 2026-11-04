# -*- coding: utf-8 -*-
"""AI_BOARD S1r3 runner 门禁（2026-11-04 Web 岗）。
修 BOM bug（Jarvis 定）：flag/json 一律 utf-8-sig 读；flag 先 strip BOM(U+FEFF) 与空白再比对；
自检含必 FAIL 反例（带 BOM 的 FAIL flag 必须判 FAIL）。不要求 Codex 写无 BOM。
用法：python gate_s1r2.py selftest | exitflag <path> | full <SEG_DIR>
输出末行 GATE_RESULT=PASS|FAIL；退出码 0=PASS 1=FAIL 2=自检异常。"""
import sys, re, json, struct, hashlib
from pathlib import Path

PASS_RE = re.compile(r'^S1r3 PASS(\s|$)')
NS_OK = {'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink',
         'http://www.w3.org/1999/xhtml', 'http://www.w3.org/XML/1998/namespace'}

def read_text(p):
    # utf-8-sig：有 BOM 去 BOM，无 BOM 照读；errors=strict，非 UTF-8 直接异常
    return Path(p).read_bytes().decode('utf-8-sig')

def flag_first_line(raw_text):
    t = raw_text.lstrip('\ufeff \t\r\n')          # 再剥一次，防双 BOM / 前导空白
    first = t.splitlines()[0] if t else ''
    return first.strip().strip('\ufeff').strip()

def judge_flag_text(raw_text):
    first = flag_first_line(raw_text)
    ok = bool(PASS_RE.match(first)) and 'FAIL' not in first.upper()
    return ok, first

def judge_flag_file(p):
    try:
        return judge_flag_text(read_text(p))
    except FileNotFoundError:
        return False, '<missing>'
    except UnicodeDecodeError as e:
        return False, f'<not_utf8:{e}>'

def png_size(p):
    with open(p, 'rb') as f:
        if f.read(8) != b'\x89PNG\r\n\x1a\n': raise ValueError('not_png')
        ln = struct.unpack('>I', f.read(4))[0]
        if f.read(4) != b'IHDR': raise ValueError('no_IHDR')
        w, h = struct.unpack('>II', f.read(ln)[:8])
    return w, h

URL_RE = re.compile(r'https?://[^\s"\'<>)%]*', re.I)
def external_links(html_text):
    bad = []
    for m in URL_RE.finditer(html_text):
        u = m.group(0).rstrip('/;,')
        if u in NS_OK or u.rstrip('/') in NS_OK:   # xmlns 命名空间 URI 放行
            continue
        bad.append(u)
    # url 编码的 data:image/svg+xml 里的 http%3A%2F%2F 也查
    for m in re.finditer(r'https?%3A%2F%2F[^\s"\'<>)]*', html_text, re.I):
        u = m.group(0).replace('%3A', ':').replace('%3a', ':').replace('%2F', '/').replace('%2f', '/')
        u = re.split(r'%2[27]|%22|%27', u)[0]
        if u.rstrip('/') not in NS_OK:
            bad.append(u)
    return bad

def cjk_count(s):
    return sum(1 for c in s if '\u4e00' <= c <= '\u9fff')

def selftest():
    BOM = '\ufeff'
    cases = [  # (名, 文本, 期望)
        ('BOM+FAIL(必FAIL反例)', BOM + 'FAIL\r\n', False),
        ('BOM+S1r3 FAIL', BOM + 'S1r3 FAIL\r\nreason=x\r\n', False),
        ('noBOM S1r3 FAIL', 'S1r3 FAIL\n', False),
        ('双BOM+FAIL', BOM + BOM + 'FAIL', False),
        ('空文件', '', False),
        ('仅BOM', BOM, False),
        ('BOM+S1r3 PASS CRLF', BOM + 'S1r3 PASS\r\nsession=x\r\n', True),
        ('noBOM 前导空白 S1r3 PASS', '  \nS1r3 PASS 2026-11-04\n', True),
        ('BOM+"S1r3 PASS|S1r3 FAIL"占位', BOM + 'S1r3 PASS|S1r3 FAIL\n', False),
        ('PASSED 误写', 'S1r3 PASSED\n', False),
        ('旧口径 S1 PASS 不得冒充', 'S1 PASS\n', False),
    ]
    allok = True
    for name, txt, exp in cases:
        got, first = judge_flag_text(txt)
        # 同时走一遍 文件读取路径（utf-8-sig）
        tmp = Path(__file__).with_name('_selftest_flag.tmp')
        tmp.write_bytes(txt.encode('utf-8'))
        got2, _ = judge_flag_file(tmp); tmp.unlink()
        ok = (got == exp) and (got2 == exp)
        allok &= ok
        print(f'SELFTEST {"OK " if ok else "BAD"} {name}: expect={"PASS" if exp else "FAIL"} got_text={"PASS" if got else "FAIL"} got_file={"PASS" if got2 else "FAIL"} first=[{first}]')
    # 外链检测反例
    h_bad = '<link href="https://cdn.x.com/a.css"><img src="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27/%3E">'
    h_ok = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"></svg><img src="data:image/png;base64,AAAA">'
    b1, b2 = external_links(h_bad), external_links(h_ok)
    ok = (b1 == ['https://cdn.x.com/a.css']) and (b2 == [])
    allok &= ok
    print(f'SELFTEST {"OK " if ok else "BAD"} 外链检测: bad_case={b1} ok_case={b2}')
    print('SELFTEST_RESULT=' + ('PASS' if allok else 'FAIL'))
    return allok

def full(seg):
    seg = Path(seg); o = seg / 'out_S1r3'; why = []
    for k in ('A', 'B'):
        p = o / f'AI_BOARD_S1r3_style{k}.png'
        if not p.is_file(): why.append(f'png_{k}_missing'); continue
        try:
            w, h = png_size(p)
            print(f'PNG style{k} {w}x{h} sha256={hashlib.sha256(p.read_bytes()).hexdigest()}')
            if w != 1280: why.append(f'png_{k}_width_{w}')
        except Exception as e: why.append(f'png_{k}_bad_{e}')
    pa, pb = o / 'AI_BOARD_S1r3_styleA.png', o / 'AI_BOARD_S1r3_styleB.png'
    if pa.is_file() and pb.is_file() and pa.read_bytes() == pb.read_bytes(): why.append('png_A_eq_B')
    for k in ('A', 'B'):
        p = o / f'style{k}.html'
        if not p.is_file(): why.append(f'html_{k}_missing'); continue
        try: t = read_text(p)
        except UnicodeDecodeError: why.append(f'html_{k}_not_utf8'); continue
        bad = external_links(t)
        print(f'HTML style{k} bytes={p.stat().st_size} external_links={len(bad)} {bad[:5]} sha256={hashlib.sha256(p.read_bytes()).hexdigest()}')
        if bad: why.append(f'html_{k}_external_{len(bad)}')
    st = o / 'STATUS_AI_BOARD_S1r3.md'
    if not st.is_file(): why.append('status_missing')
    else:
        try:
            t = read_text(st); n = cjk_count(t)
            print(f'STATUS utf8_ok cjk={n} fffd={t.count(chr(0xFFFD))} qqq={t.count("???")}')
            if n < 30: why.append(f'status_cjk_{n}')
            if '\ufffd' in t or '???' in t: why.append('status_garbled')
        except UnicodeDecodeError: why.append('status_not_utf8')
    ok, first = judge_flag_file(o / 'EXIT_AI_BOARD_S1r3.flag')
    print(f'CODEX_EXIT first_line(utf-8-sig+strip)=[{first}] -> {"PASS" if ok else "FAIL"}')
    if not ok: why.append(f'codex_exit=[{first}]')
    try:
        d = json.loads(read_text(seg / 'in' / 'sample_data.json'))
        print(f'SAMPLE schema_version={d.get("schema_version")} tasks={len(d.get("tasks", []))}')
    except Exception as e: why.append(f'sample_json_{e}')
    why += skill_check(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('FAIL' if why else 'PASS'))
    return not why

REQ_SKILLS = ('ui-ux-pro-max', 'redesign-existing-projects', 'canvas-design')
def skill_check(seg):
    sf = Path(seg) / 'runner' / 'logs' / 'session_ai_board_s1r3.txt'
    try: sid = sf.read_text(encoding='utf-8-sig').strip()
    except Exception: print('SKILL session_file_missing'); return ['skill_session_missing']
    hits = list((Path.home() / '.codex' / 'sessions').rglob(f'*{sid}*.jsonl')) if sid else []
    if not hits: print(f'SKILL jsonl_missing sid={sid}'); return ['skill_jsonl_missing']
    found = {k: 0 for k in REQ_SKILLS}
    for line in hits[0].read_text(encoding='utf-8', errors='replace').splitlines():
        try: o = json.loads(line)
        except Exception: continue
        pl = o.get('payload') or {}
        if o.get('type') != 'response_item' or pl.get('type') not in ('function_call', 'custom_tool_call', 'local_shell_call'): continue
        blob = json.dumps(pl, ensure_ascii=False).replace('\\\\', '/').replace('\\', '/')
        for k in REQ_SKILLS:
            if re.search(r'skills/+' + re.escape(k) + r'/+SKILL\.md', blob, re.I): found[k] += 1
    print(f'SKILL jsonl={hits[0]} loads={found}')
    return [f'skill_not_loaded_{k}' for k, v in found.items() if v == 0]

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'selftest'
    if cmd == 'selftest': sys.exit(0 if selftest() else 2)
    if cmd == 'exitflag':
        ok, first = judge_flag_file(sys.argv[2]); print(f'first=[{first}]'); print('GATE_RESULT=' + ('PASS' if ok else 'FAIL')); sys.exit(0 if ok else 1)
    if cmd == 'full': sys.exit(0 if full(sys.argv[2]) else 1)
    sys.exit(2)

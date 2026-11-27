# -*- coding: utf-8 -*-
"""ECHO_MERGE S5a r2 门禁（runner 用；照抄 gate_s5a.py 改名扩展尺寸适配门）。读 flag/json/md 一律 utf-8-sig + strip。
满载 reopen（runner NCAP>0）且 out 已有产物时，由 run_seg 跳过 early_out 杀会话；本脚本 early_out 只报是否有 png/html。
用法：gate_s5a_r2.py selftest | full <SEG> [<session_start_epoch>] | skills <SEG> | early_out <SEG>
"""
import sys, re, json, hashlib, os, shutil, struct, tempfile
from pathlib import Path

REQ_SKILLS = ('ui-ux-pro-max', 'redesign-existing-projects', 'canvas-design')
REQ_NODES = ('home','practice','typing_active','typing_done','pack_complete','wordcard_before','wordcard_after','wordbank','reading','review','progress')
TRI_NODES = ('typing_active','typing_done','wordcard_before')
SIZES = {'phone': (390, 844), 'desktop': (1440, 900), 'ipad_portrait': (820, 1180), 'ipad_landscape': (1180, 820)}
FULLPAGE = ('phone', 'desktop')   # 整页完整画板：宽严格 k 倍，高 ≥ 基准 k 倍
MIN_EDGES = 15
MAP_MIN_W = 2400
TAG = 'echo_S5a_r2'; OUT = 'out_S5a_r2'; FIRST = 'S5a_r2 PASS'
MAP_PNG = 'FLOW_MAP_S5a_r2.png'; MAP_HTML = 'FLOW_MAP_S5a_r2.html'
NOTES = 'DESIGN_NOTES_S5a_r2.md'; STATUS = 'STATUS_ECHO_MERGE_S5a_r2.md'; EXITF = 'EXIT_ECHO_MERGE_S5a_r2.flag'
KS = (1, 1.5, 2, 2.5, 3)

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff').strip()

def png_size(p):
    b = Path(p).read_bytes()[:32]
    if len(b) < 24 or b[:8] != b'\x89PNG\r\n\x1a\n' or b[12:16] != b'IHDR': return None
    return struct.unpack('>II', b[16:24])

def size_ok(wh, base, full=False):
    if not wh: return False
    w, h = wh; bw, bh = base
    for k in KS:
        if abs(w - bw * k) <= 2 and (abs(h - bh * k) <= 2 or (full and h >= bh * k - 2)): return True
    return False

def has_cjk(t): return len(re.findall(r'[\u4e00-\u9fff]', t))

def check_flowmap(out):
    why = []
    wh = png_size(out / MAP_PNG) if (out / MAP_PNG).is_file() else None
    if not wh: return ['flowmap_png_missing_or_invalid']
    if wh[0] < MAP_MIN_W: why.append(f'flowmap_width_{wh[0]}<{MAP_MIN_W}')
    try: fm = json.loads(rtxt(out / 'flow_map.json'))
    except Exception as e: return why + [f'flow_map_json_bad:{type(e).__name__}']
    nodes = fm.get('nodes') or []; edges = fm.get('edges') or []
    ids = {n['id']: n for n in nodes if isinstance(n, dict) and n.get('id')}
    for r in REQ_NODES:
        if r not in ids: why.append(f'node_missing_{r}')
    for nid, n in ids.items():
        th = n.get('thumbs') or {}
        for k in FULLPAGE:
            if not th.get(k): why.append(f'thumb_{k}_missing_{nid}')
        for k, rel in th.items():
            if k not in SIZES or not rel: continue
            p = out / rel
            if not p.is_file(): why.append(f'thumb_file_missing_{nid}_{k}'); continue
            if not size_ok(png_size(p), SIZES[k], k in FULLPAGE): why.append(f'thumb_size_bad_{nid}_{k}_{png_size(p)}')
    for t in TRI_NODES:
        th = (ids.get(t) or {}).get('thumbs') or {}
        for k in SIZES:
            if not th.get(k): why.append(f'quad_thumb_missing_{t}_{k}')
    if len(edges) < MIN_EDGES: why.append(f'edges_{len(edges)}<{MIN_EDGES}')
    touched = set(); next_ok = False
    for i, e in enumerate(edges):
        if not isinstance(e, dict): why.append(f'edge_{i}_not_obj'); continue
        b = str(e.get('button') or '').strip()
        if not b: why.append(f'edge_{i}_no_button')
        if e.get('from') not in ids or e.get('to') not in ids: why.append(f'edge_{i}_bad_endpoint'); continue
        touched.add(e['from']); touched.add(e['to'])
        if e['from'] == 'typing_done' and e['to'] == 'typing_active' and '下一句' in b: next_ok = True
        if e['from'] == 'typing_done' and e['to'] == 'pack_complete' and '下一句' in b: why.append('typing_done_to_pack_complete_labeled_下一句')
    if not next_ok: why.append('no_edge_typing_done_to_typing_active_下一句')
    for nid in ids:
        if nid not in touched: why.append(f'node_isolated_{nid}')
    return why

def check_responsive(out):
    why = []
    for f in out.rglob('*'):
        if f.is_file() and f.suffix.lower() in ('.html', '.css', '.json', '.svg', '.js'):
            t = f.read_bytes().decode('utf-8', 'replace')
            if re.search(r'file:/{2,3}', t, re.I): why.append(f'file_url_in_{f.relative_to(out).as_posix()}')
            if re.search(r'[A-Za-z]:[\\/]+Users[\\/]', t) and f.suffix.lower() in ('.html', '.css'): why.append(f'abs_win_path_in_{f.relative_to(out).as_posix()}')
    css = out / 'mockups' / 'styles.css'
    if not css.is_file(): return why + ['styles_css_missing']
    c = css.read_bytes().decode('utf-8', 'replace'); cn = re.sub(r'\s+', '', c)
    medias = re.findall(r'@media[^{]*', c)
    if not any(re.search(r'(min-width|max-width)\s*:\s*(600|599(\.98)?)px', m) for m in medias): why.append('css_no_600_breakpoint')
    if not any(re.search(r'(min-width|max-width)\s*:\s*(1024|1023(\.98)?)px', m) for m in medias): why.append('css_no_1024_breakpoint')
    if 'clamp(' not in c: why.append('css_no_clamp')
    if 'minmax(' not in c: why.append('css_no_minmax')
    if 'min-width:190px' in cn: why.append('css_slot_190px_still_fixed')
    mh = out / MAP_HTML
    if not mh.is_file(): why.append('flowmap_html_missing')
    else:
        t = mh.read_bytes().decode('utf-8', 'replace')
        if '3300px' in t: why.append('flowmap_html_3300px')
        if 'name="viewport"' not in t and "name='viewport'" not in t: why.append('flowmap_html_no_viewport')
        if not re.search(r'overflow\s*:\s*auto', t) and '@media' not in t: why.append('flowmap_html_not_responsive')
    return why

def check_docs(out):
    why = []
    for f, need in ((NOTES, ('配色', '字体', '间距', '组件', '断点', '侧栏', '600', '1024')), (STATUS, ('Skill 使用表', '问题清单对照'))):
        p = out / f
        try: t = rtxt(p)
        except Exception as e: why.append(f'{f}_unreadable:{type(e).__name__}'); continue
        if has_cjk(t) < 80: why.append(f'{f}_not_chinese')
        if '\ufffd' in t or '???' in t: why.append(f'{f}_garbled')
        for k in need:
            if k not in t: why.append(f'{f}_lacks_{k}')
    return why

def check_exit(out, start_epoch=0):
    p = out / EXITF
    try: t = rtxt(p)
    except Exception as e: return [f'exit_unreadable:{type(e).__name__}']
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    if not lines or lines[0] != FIRST: return [f'exit_first_line=[{(lines[0] if lines else "")[:40]}]']
    why = []; seen = set()
    for l in lines[1:]:
        m = re.match(r'^evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})$', l)
        if not m: continue
        rel, h = m.group(1).replace('\\', '/'), m.group(2).lower()
        fp = (out / rel) if not Path(rel).is_absolute() else Path(rel)
        if not fp.is_file():
            alt = out.parent / rel
            fp = alt if alt.is_file() else fp
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if hashlib.sha256(fp.read_bytes()).hexdigest() != h: why.append(f'evidence_sha_mismatch_{rel}')
        if start_epoch and fp.stat().st_mtime < start_epoch: why.append(f'evidence_stale_{rel}')
        if 'prev_out_S5a_r1' in fp.as_posix(): why.append(f'evidence_from_prev_{rel}')
        seen.add(Path(rel).name)
    for need in (MAP_PNG, MAP_HTML, 'flow_map.json', NOTES, STATUS):
        if need not in seen: why.append(f'evidence_lacks_{need}')
    return why

def find_jsonl(seg):
    sf = Path(seg) / 'runner' / 'logs' / f'session_{TAG}.txt'
    try: sid = sf.read_text(encoding='utf-8-sig').strip()
    except Exception: return None, None
    if not sid: return None, None
    hits = list((Path.home() / '.codex' / 'sessions').rglob(f'*{sid}*.jsonl'))
    return sid, (hits[0] if hits else None)

def tool_blobs(jl):
    for line in jl.read_text(encoding='utf-8', errors='replace').splitlines():
        try: o = json.loads(line)
        except Exception: continue
        pl = o.get('payload') or {}
        if o.get('type') != 'response_item' or pl.get('type') not in ('function_call', 'custom_tool_call', 'local_shell_call'): continue
        yield json.dumps(pl, ensure_ascii=False).replace('\\\\\\\\', '/').replace('\\\\', '/')

def skill_loads(jl):
    found = {k: 0 for k in REQ_SKILLS}
    for blob in tool_blobs(jl):
        for k in REQ_SKILLS:
            if re.search(r'skills/+' + re.escape(k) + r'/+SKILL\.md', blob, re.I): found[k] += 1
    return found

def check_skills(seg):
    sid, jl = find_jsonl(seg)
    if not sid: print('SKILL session_file_missing'); return ['skill_session_missing']
    if not jl: print(f'SKILL jsonl_missing sid={sid}'); return ['skill_jsonl_missing']
    found = skill_loads(jl)
    print(f'SKILL jsonl={jl} loads={found}')
    return [f'skill_not_loaded_{k}' for k, v in found.items() if v == 0]

def check_no_echo_merge(seg):
    sid, jl = find_jsonl(seg)
    if not jl: return ['no_jsonl_for_echo_merge_check']
    n = sum(1 for b in tool_blobs(jl) if re.search(r'Codex/+echo_merge', b, re.I))
    print(f'ECHO_MERGE_REFS={n}')
    return [f'touched_echo_merge_path_{n}'] if n else []

def early_out(seg):
    out = Path(seg) / OUT
    return out.is_dir() and any(f.suffix.lower() in ('.png', '.html') for f in out.rglob('*') if f.is_file())

def full(seg, start_epoch=0, with_session=True):
    seg = Path(seg); out = seg / OUT
    why = check_exit(out, start_epoch) + check_flowmap(out) + check_responsive(out) + check_docs(out)
    if with_session: why += check_skills(seg) + check_no_echo_merge(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def selftest():
    import zlib
    ok = True
    def expect(name, cond):
        nonlocal ok
        print(('SELFTEST OK ' if cond else 'SELFTEST BAD ') + name); ok &= bool(cond)
    def mkpng(p, w, h):
        p.parent.mkdir(parents=True, exist_ok=True)
        ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
        def ch(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        p.write_bytes(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', ihdr) + ch(b'IEND', b''))
    td = Path(tempfile.mkdtemp(prefix='gate_s5a_r2_selftest_'))
    try:
        seg = td / 'seg'; out = seg / OUT; out.mkdir(parents=True)
        def wr(n, s, bom=True): (out / n).parent.mkdir(parents=True, exist_ok=True); (out / n).write_bytes((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
        def good():
            nodes = []
            for nid in REQ_NODES:
                th = {'phone': f'frames/phone/{nid}.png', 'desktop': f'frames/desktop/{nid}.png'}
                mkpng(out / th['phone'], 780, 2400); mkpng(out / th['desktop'], 1440, 1800)
                if nid in TRI_NODES:
                    th['ipad_portrait'] = f'frames/ipad_portrait/{nid}.png'; mkpng(out / th['ipad_portrait'], 820, 1180)
                    th['ipad_landscape'] = f'frames/ipad_landscape/{nid}.png'; mkpng(out / th['ipad_landscape'], 2360, 1640)
                nodes.append({'id': nid, 'name_zh': nid, 'thumbs': th})
            edges = [{'from': REQ_NODES[i % 11], 'to': REQ_NODES[(i + 1) % 11], 'button': f'按钮{i}'} for i in range(16)]
            edges.append({'from': 'typing_done', 'to': 'typing_active', 'button': '下一句'})
            edges.append({'from': 'typing_done', 'to': 'pack_complete', 'button': '完成课包'})
            return {'nodes': nodes, 'edges': edges}
        CSS = ':root{--g:clamp(12px,2vw,24px)}.grid{grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}.slot{min-width:clamp(48px,18vw,140px)}@media (min-width:600px){.a{b:c}}@media (min-width:1024px){.side{d:e}}'
        HTML = '<meta name="viewport" content="width=device-width"><div style="overflow:auto"><img src="assets/a.svg"></div>'
        def reset(fm=None, css=CSS, html=HTML):
            mkpng(out / MAP_PNG, 3200, 2400)
            wr('flow_map.json', json.dumps(fm or good(), ensure_ascii=False))
            wr('mockups/styles.css', css, bom=False); wr(MAP_HTML, html, bom=False)
            wr(NOTES, '# 设计说明\n配色 字体 间距 组件 断点 侧栏 600 1024\n' + '中文规范说明' * 20)
            wr(STATUS, '# 状态\n## Skill 使用表\n## 问题清单对照\n' + '中文状态说明' * 20)
            ev = ''.join(f'evidence={n} sha256={hashlib.sha256((out / n).read_bytes()).hexdigest()}\n' for n in (MAP_PNG, MAP_HTML, 'flow_map.json', NOTES, STATUS))
            wr(EXITF, FIRST + '\n' + ev)
        g = lambda: full(seg, 0, with_session=False)
        reset(); expect('good_fixture_with_BOM_PASS', g() == 0)
        reset(); t = rtxt(out / EXITF).replace(FIRST, 'S5a_r2 FAIL'); wr(EXITF, t); expect('FAIL_flag_judged_FAIL', g() != 0)
        reset(); t = rtxt(out / EXITF).replace(FIRST, 'S5a PASS'); wr(EXITF, t); expect('old_r1_PASS_rejected', g() != 0)
        reset(); t = rtxt(out / EXITF).replace(FIRST, 'PASS echo_S5a_r2 codex_exit=0 gate_ok'); wr(EXITF, t); expect('runner_format_in_codex_exit_rejected', g() != 0)
        reset(); mkpng(out / MAP_PNG, 1800, 1200); expect('flowmap_too_narrow_FAIL', g() != 0)
        reset(); fm = good(); del fm['nodes'][0]['thumbs']['desktop']; reset(fm); expect('node_without_desktop_FAIL', g() != 0)
        reset(); fm = good(); del fm['nodes'][REQ_NODES.index('typing_done')]['thumbs']['ipad_portrait']; reset(fm); expect('typing_done_without_ipad_FAIL', g() != 0)
        reset(); mkpng(out / 'frames/phone/home.png', 390, 600); expect('phone_shorter_than_844_FAIL', g() != 0)
        reset(); mkpng(out / 'frames/desktop/home.png', 1200, 900); expect('desktop_wrong_width_FAIL', g() != 0)
        reset(); fm = good(); fm['edges'][-1]['button'] = '下一句'; reset(fm); expect('done_to_complete_下一句_FAIL', g() != 0)
        reset(); fm = good(); fm['edges'] = [e for e in fm['edges'] if not (e['from'] == 'typing_done' and e['to'] == 'typing_active')]; reset(fm); expect('no_next_sentence_loop_FAIL', g() != 0)
        reset(html=HTML + '<img src="file:///C:/Users/Admin/x.svg">'); expect('file_url_FAIL', g() != 0)
        reset(html=HTML + '<div style="width:3300px">'); expect('flowmap_3300px_FAIL', g() != 0)
        reset(css=CSS.replace('600px', '768px')); expect('no_600_breakpoint_FAIL', g() != 0)
        reset(css=CSS + '.slot.wide{min-width: 190px}'); expect('slot_190_FAIL', g() != 0)
        reset(css=CSS.replace('clamp(', 'calc(')); expect('no_clamp_FAIL', g() != 0)
        reset(); (out / NOTES).write_bytes('# notes ??? garbled'.encode('utf-8')); expect('notes_garbled_FAIL', g() != 0)
        reset(); (out / 'flow_map.json').write_bytes(b'\xef\xbb\xbf' + (out / 'flow_map.json').read_bytes()[3:] + b' '); expect('evidence_sha_mismatch_FAIL', g() != 0)
        reset(); (out / EXITF).unlink(); (out / (EXITF + '.tmp')).write_text(FIRST, encoding='utf-8'); expect('tmp_exit_not_counted', g() != 0)
        expect('skills_missing_session_FAIL', check_skills(seg) != [])
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('SELFTEST_RESULT=' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = sys.argv
    if len(a) >= 2 and a[1] == 'selftest': sys.exit(selftest())
    if len(a) >= 3 and a[1] == 'full': sys.exit(full(a[2], int(a[3]) if len(a) > 3 else 0))
    if len(a) >= 3 and a[1] == 'skills':
        w = check_skills(a[2]); print('SKILLS_WHY=' + (' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    if len(a) >= 3 and a[1] == 'early_out': sys.exit(0 if early_out(a[2]) else 1)
    print(__doc__); sys.exit(2)

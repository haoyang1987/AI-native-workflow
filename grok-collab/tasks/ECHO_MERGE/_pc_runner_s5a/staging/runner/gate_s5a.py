# -*- coding: utf-8 -*-
"""ECHO_MERGE S5a 门禁（runner 用）。读 flag/json/md 一律 utf-8-sig + strip。
满载 reopen（runner NCAP>0）且 out 已有产物时，由 run_seg 跳过 early_out 杀会话；本脚本 early_out 仍只报是否有 png/html。
用法：gate_s5a.py selftest | full <SEG> [<session_start_epoch>] | skills <SEG> | early_out <SEG>
"""
import sys, re, json, hashlib, os, shutil, struct, tempfile
from pathlib import Path

REQ_SKILLS = ('ui-ux-pro-max', 'redesign-existing-projects', 'canvas-design')
REQ_NODES = ('home','practice','typing_active','typing_done','pack_complete','wordcard_before','wordcard_after','wordbank','reading','review','progress')
TRI_NODES = ('typing_active','wordcard_before')
SIZES = {'phone': (390, 844), 'ipad_portrait': (820, 1180), 'ipad_landscape': (1180, 820)}
MIN_EDGES = 15
MAP_MIN_W = 2400
TAG = 'echo_S5a'

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff').strip()

def png_size(p):
    b = Path(p).read_bytes()[:32]
    if len(b) < 24 or b[:8] != b'\x89PNG\r\n\x1a\n' or b[12:16] != b'IHDR': return None
    return struct.unpack('>II', b[16:24])

def size_ok(wh, base):
    if not wh: return False
    w, h = wh; bw, bh = base
    for k in (1, 1.5, 2, 2.5, 3):
        if abs(w - bw * k) <= 2 and abs(h - bh * k) <= 2: return True
    return False

def has_cjk(t): return len(re.findall(r'[\u4e00-\u9fff]', t))

def check_flowmap(out):
    why = []
    wh = png_size(out / 'FLOW_MAP_S5a.png') if (out / 'FLOW_MAP_S5a.png').is_file() else None
    if not wh: return ['flowmap_png_missing_or_invalid']
    if wh[0] < MAP_MIN_W: why.append(f'flowmap_width_{wh[0]}<{MAP_MIN_W}')
    try: fm = json.loads(rtxt(out / 'flow_map.json'))
    except Exception as e: return why + [f'flow_map_json_bad:{type(e).__name__}']
    nodes = fm.get('nodes') or []; edges = fm.get('edges') or []
    ids = {}
    for n in nodes:
        if isinstance(n, dict) and n.get('id'): ids[n['id']] = n
    for r in REQ_NODES:
        if r not in ids: why.append(f'node_missing_{r}')
    for nid, n in ids.items():
        th = n.get('thumbs') or {}
        if not th.get('phone'): why.append(f'thumb_phone_missing_{nid}')
        for k, rel in th.items():
            if k not in SIZES or not rel: continue
            p = out / rel
            if not p.is_file(): why.append(f'thumb_file_missing_{nid}_{k}'); continue
            if not size_ok(png_size(p), SIZES[k]): why.append(f'thumb_size_bad_{nid}_{k}_{png_size(p)}')
    for t in TRI_NODES:
        th = (ids.get(t) or {}).get('thumbs') or {}
        for k in SIZES:
            if not th.get(k): why.append(f'tri_thumb_missing_{t}_{k}')
    if len(edges) < MIN_EDGES: why.append(f'edges_{len(edges)}<{MIN_EDGES}')
    touched = set()
    for i, e in enumerate(edges):
        if not isinstance(e, dict): why.append(f'edge_{i}_not_obj'); continue
        if not str(e.get('button') or '').strip(): why.append(f'edge_{i}_no_button')
        if e.get('from') not in ids or e.get('to') not in ids: why.append(f'edge_{i}_bad_endpoint'); continue
        touched.add(e['from']); touched.add(e['to'])
    for nid in ids:
        if nid not in touched: why.append(f'node_isolated_{nid}')
    return why

def check_docs(out):
    why = []
    for f, need in (('DESIGN_NOTES_S5a.md', ('配色', '字体', '间距', '组件')), ('STATUS_ECHO_MERGE_S5a.md', ('Skill 使用表',))):
        p = out / f
        try: t = rtxt(p)
        except Exception as e: why.append(f'{f}_unreadable:{type(e).__name__}'); continue
        if has_cjk(t) < 80: why.append(f'{f}_not_chinese')
        if '\ufffd' in t or '???' in t: why.append(f'{f}_garbled')
        for k in need:
            if k not in t: why.append(f'{f}_lacks_{k}')
    return why

def check_exit(out, start_epoch=0):
    p = out / 'EXIT_ECHO_MERGE_S5a.flag'
    try: t = rtxt(p)
    except Exception as e: return [f'exit_unreadable:{type(e).__name__}']
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    if not lines or lines[0] != 'S5a PASS': return [f'exit_first_line=[{(lines[0] if lines else "")[:40]}]']
    why = []; seen = set()
    for l in lines[1:]:
        m = re.match(r'^evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})$', l)
        if not m: continue
        rel, h = m.group(1), m.group(2).lower()
        fp = (out / rel) if not Path(rel).is_absolute() else Path(rel)
        if not fp.is_file():
            alt = out.parent / rel
            fp = alt if alt.is_file() else fp
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if hashlib.sha256(fp.read_bytes()).hexdigest() != h: why.append(f'evidence_sha_mismatch_{rel}')
        if start_epoch and fp.stat().st_mtime < start_epoch: why.append(f'evidence_stale_{rel}')
        seen.add(Path(rel).name)
    for need in ('FLOW_MAP_S5a.png', 'flow_map.json', 'DESIGN_NOTES_S5a.md', 'STATUS_ECHO_MERGE_S5a.md'):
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
    out = Path(seg) / 'out_S5a'
    return any(f.suffix.lower() in ('.png', '.html') for f in out.rglob('*') if f.is_file())

def full(seg, start_epoch=0, with_session=True):
    seg = Path(seg); out = seg / 'out_S5a'
    why = check_exit(out, start_epoch) + check_flowmap(out) + check_docs(out)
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
    td = Path(tempfile.mkdtemp(prefix='gate_s5a_selftest_'))
    try:
        seg = td / 'seg'; out = seg / 'out_S5a'; out.mkdir(parents=True)
        def wr(n, s, bom=True): (out / n).write_bytes((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
        def good():
            nodes = []
            for nid in REQ_NODES:
                th = {'phone': f'frames/phone/{nid}.png'}; mkpng(out / th['phone'], 780, 1688)
                if nid in TRI_NODES:
                    th['ipad_portrait'] = f'frames/ipad_portrait/{nid}.png'; mkpng(out / th['ipad_portrait'], 820, 1180)
                    th['ipad_landscape'] = f'frames/ipad_landscape/{nid}.png'; mkpng(out / th['ipad_landscape'], 2360, 1640)
                nodes.append({'id': nid, 'name_zh': nid, 'thumbs': th})
            edges = [{'from': REQ_NODES[i % 11], 'to': REQ_NODES[(i + 1) % 11], 'button': f'按钮{i}'} for i in range(16)]
            return {'nodes': nodes, 'edges': edges}
        def reset(fm=None):
            mkpng(out / 'FLOW_MAP_S5a.png', 3200, 2000)
            wr('flow_map.json', json.dumps(fm or good(), ensure_ascii=False))
            wr('DESIGN_NOTES_S5a.md', '# 设计说明\n配色 字体 间距 组件\n' + '中文规范说明' * 20)
            wr('STATUS_ECHO_MERGE_S5a.md', '# 状态\n## Skill 使用表\n' + '中文状态说明' * 20)
            ev = ''.join(f'evidence={n} sha256={hashlib.sha256((out / n).read_bytes()).hexdigest()}\n' for n in ('FLOW_MAP_S5a.png', 'flow_map.json', 'DESIGN_NOTES_S5a.md', 'STATUS_ECHO_MERGE_S5a.md'))
            wr('EXIT_ECHO_MERGE_S5a.flag', 'S5a PASS\n' + ev)
        g = lambda: full(seg, 0, with_session=False)
        reset(); expect('good_fixture_with_BOM_PASS', g() == 0)
        reset(); t = rtxt(out / 'EXIT_ECHO_MERGE_S5a.flag').replace('S5a PASS', 'S5a FAIL'); wr('EXIT_ECHO_MERGE_S5a.flag', t); expect('bom_FAIL_flag_judged_FAIL', g() != 0)
        reset(); t = rtxt(out / 'EXIT_ECHO_MERGE_S5a.flag').replace('S5a PASS', 'S4 PASS'); wr('EXIT_ECHO_MERGE_S5a.flag', t); expect('old_stage_PASS_rejected', g() != 0)
        reset(); mkpng(out / 'FLOW_MAP_S5a.png', 1800, 1200); expect('flowmap_too_narrow_FAIL', g() != 0)
        reset(); fm = good(); fm['nodes'] = [n for n in fm['nodes'] if n['id'] != 'review']; fm['edges'] = [e for e in fm['edges'] if 'review' not in (e['from'], e['to'])] + [{'from': 'home', 'to': 'practice', 'button': 'x'}] * 5; reset(fm); expect('missing_node_FAIL', g() != 0)
        reset(); fm = good(); fm['edges'] = fm['edges'][:10]; reset(fm); expect('too_few_edges_FAIL', g() != 0)
        reset(); fm = good(); fm['edges'][0]['button'] = ''; reset(fm); expect('edge_without_button_FAIL', g() != 0)
        reset(); fm = good(); del fm['nodes'][0]['thumbs']['phone']; reset(fm); expect('node_without_phone_thumb_FAIL', g() != 0)
        reset(); fm = good(); del fm['nodes'][REQ_NODES.index('wordcard_before')]['thumbs']['ipad_landscape']; reset(fm); expect('key_page_without_ipad_landscape_FAIL', g() != 0)
        reset(); mkpng(out / 'frames/phone/home.png', 400, 800); t = rtxt(out / 'EXIT_ECHO_MERGE_S5a.flag'); expect('thumb_wrong_size_FAIL', g() != 0)
        reset(); (out / 'DESIGN_NOTES_S5a.md').write_bytes('# notes ??? garbled'.encode('utf-8')); expect('notes_garbled_FAIL', g() != 0)
        reset(); (out / 'flow_map.json').write_bytes(b'\xef\xbb\xbf' + (out / 'flow_map.json').read_bytes()[3:] + b' '); expect('evidence_sha_mismatch_FAIL', g() != 0)
        reset(); (out / 'EXIT_ECHO_MERGE_S5a.flag').unlink(); (out / 'EXIT_ECHO_MERGE_S5a.flag.tmp').write_text('S5a PASS', encoding='utf-8'); expect('tmp_exit_not_counted', g() != 0)
        expect('skills_missing_session_FAIL', check_skills(seg) != [])
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('SELFTEST_RESULT=' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1

if __name__ == '__main__':
    a = sys.argv
    if len(a) >= 2 and a[1] == 'selftest': sys.exit(selftest())
    if len(a) >= 3 and a[1] == 'full': sys.exit(full(a[2], int(a[3]) if len(a) > 3 else 0))
    if len(a) >= 3 and a[1] == 'skills':
        w = check_skills(a[2]); print('SKILLS_WHY=' + (' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    if len(a) >= 3 and a[1] == 'early_out': sys.exit(0 if early_out(a[2]) else 1)
    print(__doc__); sys.exit(2)

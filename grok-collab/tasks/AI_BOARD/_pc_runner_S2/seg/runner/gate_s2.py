# -*- coding: utf-8 -*-
"""AI_BOARD S2 门禁（runner 用）。读 flag/json 一律 utf-8-sig + strip。
用法：gate_s2.py selftest | full <SEG> | skills <SEG>
"""
import sys, re, json, hashlib, os, shutil, subprocess, tempfile
from pathlib import Path

REQ_SKILLS = ('ui-ux-pro-max', 'redesign-existing-projects', 'canvas-design')
STATE4 = {'异常', '等你拍板', '运行中', '已完成', '暂停', '其他进行中'}
EXT_RE = re.compile(r'https?://', re.I)
XMLNS_OK = re.compile(r'https?://www\.w3\.org/[0-9]{4}/(svg|xlink|xhtml|XML/1998/namespace)[^"\'\s]*', re.I)
PERSONAL_RE = re.compile(r'[A-Za-z]:[\\/]+Users[\\/]|/Users/[A-Za-z]|/home/[A-Za-z]|token=<REDACTED>', re.I)
FIXED_NOW = '2026-11-04T23:30:00+08:00'

def rtxt(p):
    return Path(p).read_bytes().decode('utf-8-sig').strip()

def first_line(p):
    t = rtxt(p).lstrip('\ufeff').strip()
    return t.splitlines()[0].strip() if t else ''

def check_exit(p):
    try: fl = first_line(p)
    except Exception as e: return [f'exit_unreadable:{type(e).__name__}']
    return [] if fl == 'S2 PASS' else [f'exit_first_line=[{fl[:40]}]']

def check_html(p):
    why = []
    try: t = Path(p).read_bytes().decode('utf-8-sig')
    except Exception as e: return [f'html_unreadable:{type(e).__name__}']
    ext = [m for m in EXT_RE.finditer(XMLNS_OK.sub('', t))]
    if ext: why.append(f'html_external_links={len(ext)}')
    if PERSONAL_RE.search(t): why.append('html_personal_path_or_token')
    if '未接入' not in t: why.append('html_no_taskboard_未接入')
    return why

def snapshot_ids(tasks_root):
    r = Path(tasks_root)
    return sorted(d.name for d in r.iterdir() if d.is_dir() and not d.name.startswith(('.', '_')) and (d / 'TASK.md').is_file())

def check_data(p, want_ids):
    why = []
    try: d = json.loads(rtxt(p))
    except Exception as e: return [f'data_unreadable:{type(e).__name__}']
    if d.get('schema_version') != 2: why.append(f"schema_version={d.get('schema_version')}")
    ts = d.get('tasks') or []
    ids = {t.get('id') for t in ts if isinstance(t, dict)}
    miss = [i for i in want_ids if i not in ids]
    if miss: why.append('data_missing_tasks=' + ','.join(miss))
    bad = [t.get('id') for t in ts if isinstance(t, dict) and t.get('state4') not in STATE4]
    if bad: why.append('data_bad_state4=' + ','.join(map(str, bad))[:120])
    if '未接入' not in json.dumps(d, ensure_ascii=False): why.append('data_no_taskboard_未接入')
    return why

def check_cases(p):
    try: d = json.loads(rtxt(p))
    except Exception as e: return [f'cases_unreadable:{type(e).__name__}']
    cs = {c.get('id'): c for c in (d.get('cases') or []) if isinstance(c, dict)}
    why = []
    for i in range(1, 8):
        if i not in cs: why.append(f'case{i}_missing')
        elif cs[i].get('pass') is not True: why.append(f'case{i}_not_pass')
    return why

def check_status(p):
    try: t = Path(p).read_bytes().decode('utf-8-sig')
    except Exception as e: return [f'status_not_utf8:{type(e).__name__}']
    why = []
    cjk = len(re.findall(r'[\u4e00-\u9fff]', t))
    if cjk < 30: why.append(f'status_cjk={cjk}')
    if '\ufffd' in t or '???' in t: why.append('status_garbled')
    if 'Skill 使用表' not in t: why.append('status_no_skill_table')
    print(f'STATUS cjk={cjk}')
    return why

def find_jsonl(seg):
    sf = Path(seg) / 'runner' / 'logs' / 'session_ai_board_s2.txt'
    try: sid = sf.read_text(encoding='utf-8-sig').strip()
    except Exception: return None, None
    if not sid: return None, None
    hits = list((Path.home() / '.codex' / 'sessions').rglob(f'*{sid}*.jsonl'))
    return sid, (hits[0] if hits else None)

def skill_loads(jl):
    found = {k: 0 for k in REQ_SKILLS}
    for line in jl.read_text(encoding='utf-8', errors='replace').splitlines():
        try: o = json.loads(line)
        except Exception: continue
        pl = o.get('payload') or {}
        if o.get('type') != 'response_item' or pl.get('type') not in ('function_call', 'custom_tool_call', 'local_shell_call'): continue
        blob = json.dumps(pl, ensure_ascii=False).replace('\\\\\\\\', '/').replace('\\\\', '/')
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

def regen(seg):
    seg = Path(seg); gp = seg / 'out_S2' / 'gen_board.py'
    if not gp.is_file(): return ['gen_board_missing']
    td = Path(tempfile.mkdtemp(prefix='gate_regen_', dir=str(seg)))
    try:
        r = subprocess.run([sys.executable, str(gp), '--root', str(seg / 'in' / 'tasks_snapshot'), '--out-dir', str(td), '--now', FIXED_NOW],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        print(f'REGEN rc={r.returncode} stderr_tail={r.stderr[-300:]!r}')
        if r.returncode != 0: return [f'regen_rc={r.returncode}']
        if not (td / 'data.json').is_file(): return ['regen_no_data_json']
        return ['regen_' + w for w in check_data(td / 'data.json', snapshot_ids(seg / 'in' / 'tasks_snapshot'))]
    except Exception as e:
        return [f'regen_error:{type(e).__name__}']
    finally:
        shutil.rmtree(td, ignore_errors=True)

def full(seg, with_skills=True, with_regen=True):
    seg = Path(seg); o = seg / 'out_S2'; why = []
    want = snapshot_ids(seg / 'in' / 'tasks_snapshot')
    print(f'SNAPSHOT task_dirs={len(want)}')
    for name, fn in (('data.json', lambda p: check_data(p, want)), ('index.html', check_html),
                     ('selftest_counterexamples.json', check_cases), ('STATUS_AI_BOARD_S2.md', check_status),
                     ('EXIT_AI_BOARD_S2.flag', check_exit)):
        p = o / name
        if not p.is_file(): why.append(f'{name}_missing'); continue
        w = fn(p); why += w; print(f'CHECK {name} -> {"OK" if not w else w}')
    if not (o / 'selftest_counterexamples.log').is_file(): why.append('selftest_log_missing')
    if with_regen: why += regen(seg)
    if with_skills: why += check_skills(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def selftest():
    ok = True
    def expect(name, cond):
        nonlocal ok
        print(('SELFTEST OK ' if cond else 'SELFTEST BAD ') + name); ok &= bool(cond)
    td = Path(tempfile.mkdtemp(prefix='gate_s2_selftest_'))
    try:
        seg = td / 'seg'; (seg / 'out_S2').mkdir(parents=True); snap = seg / 'in' / 'tasks_snapshot'
        for tid in ('K2_X', 'AI_Y'): (snap / tid).mkdir(parents=True); (snap / tid / 'TASK.md').write_text('# t\n', encoding='utf-8')
        (snap / '_template').mkdir(); (snap / '_template' / 'TASK.md').write_text('x', encoding='utf-8')
        o = seg / 'out_S2'
        good_data = {'schema_version': 2, 'taskboard': {'status': '未接入'}, 'tasks': [{'id': 'K2_X', 'state4': '运行中'}, {'id': 'AI_Y', 'state4': '其他进行中'}]}
        def wr(n, s, bom=True): (o / n).write_bytes((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
        def reset():
            wr('data.json', json.dumps(good_data, ensure_ascii=False))
            wr('index.html', '<html><body>B 路：未接入<svg xmlns="http://www.w3.org/2000/svg"></svg></body></html>', bom=False)
            wr('selftest_counterexamples.json', json.dumps({'cases': [{'id': i, 'pass': True} for i in range(1, 8)]}))
            wr('selftest_counterexamples.log', 'ok')
            wr('STATUS_AI_BOARD_S2.md', '# 状态\n' + '中文说明' * 10 + '\n## Skill 使用表\n')
            wr('EXIT_AI_BOARD_S2.flag', 'S2 PASS\nreason=ok\n')
        g = lambda: full(seg, with_skills=False, with_regen=False)
        reset(); expect('good_fixture_with_BOM_PASS', g() == 0)
        reset(); wr('EXIT_AI_BOARD_S2.flag', 'S2 FAIL\n'); expect('bom_FAIL_flag_judged_FAIL', g() != 0)
        reset(); wr('EXIT_AI_BOARD_S2.flag', 'S1r3 PASS\n'); expect('old_S1r3_PASS_not_accepted', g() != 0)
        reset(); wr('EXIT_AI_BOARD_S2.flag', 'S2 PASS|S2 FAIL\n'); expect('template_PASS_or_FAIL_rejected', g() != 0)
        reset(); wr('index.html', '<html>未接入<link href="https://cdn.x/y.css"></html>'); expect('html_external_link_FAIL', g() != 0)
        reset(); wr('index.html', '<html>未接入 C:\\Users\\Admin\\x</html>'); expect('html_personal_path_FAIL', g() != 0)
        reset(); wr('index.html', '<html>未接入 ?token=abc</html>'); expect('html_token_FAIL', g() != 0)
        reset(); wr('selftest_counterexamples.json', json.dumps({'cases': [{'id': i, 'pass': True} for i in range(1, 7)]})); expect('only_6_cases_FAIL', g() != 0)
        reset(); wr('selftest_counterexamples.json', json.dumps({'cases': [{'id': i, 'pass': i != 5} for i in range(1, 8)]})); expect('case5_false_FAIL', g() != 0)
        reset(); d = dict(good_data, schema_version=1); wr('data.json', json.dumps(d, ensure_ascii=False)); expect('schema_v1_FAIL', g() != 0)
        reset(); d = dict(good_data, tasks=[good_data['tasks'][0]]); wr('data.json', json.dumps(d, ensure_ascii=False)); expect('lost_card_FAIL', g() != 0)
        reset(); (o / 'STATUS_AI_BOARD_S2.md').write_bytes('# 状态 ??? 乱码'.encode('utf-8')); expect('status_garbled_FAIL', g() != 0)
        reset(); (o / 'EXIT_AI_BOARD_S2.flag').unlink(); (o / 'EXIT_AI_BOARD_S2.flag.tmp').write_text('S2 PASS', encoding='utf-8'); expect('tmp_exit_not_counted', g() != 0)
        expect('skills_missing_session_FAIL', check_skills(seg) != [])
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('SELFTEST_RESULT=' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1

if __name__ == '__main__':
    if len(sys.argv) >= 2 and sys.argv[1] == 'selftest': sys.exit(selftest())
    if len(sys.argv) >= 3 and sys.argv[1] == 'full': sys.exit(full(sys.argv[2]))
    if len(sys.argv) >= 3 and sys.argv[1] == 'skills':
        w = check_skills(sys.argv[2]); print('SKILLS_WHY=' + (' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    print(__doc__); sys.exit(2)

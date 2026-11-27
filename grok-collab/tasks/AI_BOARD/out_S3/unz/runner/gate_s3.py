# -*- coding: utf-8 -*-
"""AI_BOARD S3 门禁。utf-8-sig；runner 重算 SHA；实际调用 in/render_cards.py。
用法：gate_s3.py selftest | full <SEG> [<start_epoch>] | fake_counterexamples | render_check <SEG>
"""
import sys, re, json, hashlib, os, shutil, subprocess, tempfile, copy
from pathlib import Path

STATE4 = {'异常', '等你拍板', '运行中', '已完成', '暂停', '其他进行中'}
STEPS = {'布局图待审', 'Codex制作', 'EXIT自测', '创意审', '等浩洋实拖/拍板', '未知'}
ACTORS = {'浩洋', '创意', 'Codex', 'Jarvis', 'Web', '未知'}
EXT_RE = re.compile(r'https?://', re.I)
XMLNS_OK = re.compile(r'https?://www\.w3\.org/[0-9]{4}/(svg|xlink|xhtml|XML/1998/namespace)[^"\'\s]*', re.I)
PERSONAL_RE = re.compile(r'[A-Za-z]:[\\/]+Users[\\/]|/Users/[A-Za-z]|/home/[A-Za-z]|token=', re.I)
CARD_MD_RE = re.compile(r'^tasks/[A-Za-z0-9_\-]+/TASK\.md$')
CARD_HTML_RE = re.compile(r'^tasks/[A-Za-z0-9_\-]+/TASK\.html$')
PASS_RE = re.compile(r'^S3 PASS(\s|$)')
FIXED_NOW = '2026-11-05T11:00:00+08:00'
N_CASES = 10

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').strip()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def first_line(p):
    t = Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff \t\r\n')
    return t.splitlines()[0].strip() if t else ''

def check_exit(p):
    try: fl = first_line(p)
    except Exception as e: return [f'exit_unreadable:{type(e).__name__}']
    return [] if PASS_RE.match(fl) else [f'exit_first_line=[{fl[:40]}]']

def check_exit_evidence(seg, start_epoch=0):
    why=[]; p=seg/'out_S3'/'EXIT_AI_BOARD_S3.flag'
    if not p.is_file(): return ['exit_missing']
    why += check_exit(p)
    for l in Path(p).read_bytes().decode('utf-8-sig').splitlines()[1:]:
        m=re.match(r'^\s*evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})\s*$', l)
        if not m: continue
        rel,h=m.group(1).replace('\\','/'), m.group(2).lower()
        fp=Path(rel) if Path(rel).is_absolute() else seg/rel
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if sha(fp)!=h: why.append(f'evidence_sha_mismatch_{rel}')
        if start_epoch and fp.stat().st_mtime < start_epoch: why.append(f'evidence_stale_{rel}')
    return why

def check_html(p):
    why=[]
    try: t=Path(p).read_bytes().decode('utf-8-sig')
    except Exception as e: return [f'html_unreadable:{type(e).__name__}']
    if EXT_RE.findall(XMLNS_OK.sub('', t)): why.append('html_external_links')
    if PERSONAL_RE.search(t): why.append('html_personal_path_or_token')
    if 'taskboard' in t.lower() and '未接入' in t: why.append('html_still_shows_taskboard_未接入')
    if 'pipeline_step' not in t and '当前步' not in t: why.append('html_no_pipeline_step_ui')
    return why

def snapshot_ids(tasks_root):
    r=Path(tasks_root)
    if not r.is_dir(): return []
    return sorted(d.name for d in r.iterdir() if d.is_dir() and not d.name.startswith(('.','_')) and (d/'TASK.md').is_file())

def check_data(p, want_ids):
    why=[]
    try: d=json.loads(rtxt(p))
    except Exception as e: return [f'data_unreadable:{type(e).__name__}']
    if d.get('schema_version')!=3: why.append(f"schema_version={d.get('schema_version')}")
    if 'taskboard' in d: why.append('data_has_taskboard_key')
    ts=d.get('tasks') or []
    ids={t.get('id') for t in ts if isinstance(t, dict)}
    miss=[i for i in want_ids if i not in ids]
    if miss: why.append('data_missing_tasks='+','.join(miss))
    for t in ts:
        if not isinstance(t, dict): continue
        if t.get('state4') not in STATE4: why.append(f"bad_state4_{t.get('id')}")
        if t.get('pipeline_step') not in STEPS: why.append(f"bad_pipeline_{t.get('id')}")
        na=t.get('next_actor')
        if na is not None and na not in ACTORS: why.append(f"bad_actor_{t.get('id')}")
        cl=t.get('card_link')
        if cl is not None and not (CARD_MD_RE.match(str(cl)) or CARD_HTML_RE.match(str(cl))):
            why.append(f'card_link_bad_format_{t.get("id")}')
    return why


def materialize_tasks_root(seg: Path, task_ids: list[str]) -> Path:
    """为 render_cards 准备临时 root/tasks/<ID>/TASK.md（PC 无 /workspace）。"""
    root = Path(tempfile.mkdtemp(prefix='ai_board_tasks_root_'))
    snap = seg / 'in' / 'tasks_snapshot'
    for tid in task_ids:
        dest = root / 'tasks' / tid
        dest.mkdir(parents=True, exist_ok=True)
        src = snap / tid / 'TASK.md' if snap.is_dir() else None
        real = Path('/workspace/tasks') / tid / 'TASK.md'
        if src and src.is_file():
            shutil.copy2(src, dest / 'TASK.md')
        elif real.is_file():
            shutil.copy2(real, dest / 'TASK.md')
        else:
            (dest / 'TASK.md').write_text(f'# {tid}\n', encoding='utf-8')
    return root

def write_local_render_cards(src_py: Path, dest_py: Path, tasks_root: Path) -> None:
    txt = src_py.read_text(encoding='utf-8')
    # 只改 gate 用的临时副本，不改线上/in 原件
    if "root = '/workspace'" in txt:
        txt = txt.replace("root = '/workspace'", f"root = r'{tasks_root.as_posix()}'", 1)
    else:
        txt = "import os\n" + txt
        txt = txt.replace("root = '/workspace'", "root = os.environ.get('AI_BOARD_TASKS_ROOT', '/workspace')", 1)
    dest_py.write_text(txt, encoding='utf-8')

def find_render_cards(seg: Path) -> Path | None:
    for p in (seg/'in'/'render_cards.py', seg/'runner'/'render_cards.py',
              Path('/workspace/side-tools/ai-board/s2/render_cards.py')):
        if p.is_file(): return p
    return None

def run_render_cards(render_py: Path, build_dir: Path) -> tuple[int,str]:
    r=subprocess.run([sys.executable, str(render_py), str(build_dir)],
                     capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
    return r.returncode, (r.stdout or '')+(r.stderr or '')

def check_render_links(seg: Path, data_path: Path | None = None) -> list[str]:
    """把 data.json 拷到临时 build，用临时 tasks root 跑 render_cards.py，逐卡核 TASK.html。"""
    why=[]
    src = data_path or (seg/'out_S3'/'data.json')
    if not src.is_file(): return ['data_missing_for_render']
    render_py = find_render_cards(seg)
    if not render_py: return ['render_cards_py_missing']
    try: d=json.loads(rtxt(src))
    except Exception as e: return [f'data_unreadable:{type(e).__name__}']
    tasks=[t for t in (d.get('tasks') or []) if isinstance(t, dict)]
    if not tasks: return ['no_tasks_for_render']
    for tsk in tasks:
        cl=tsk.get('card_link')
        if not cl or not CARD_MD_RE.match(str(cl)):
            why.append(f'card_link_pre_render_not_md_{tsk.get("id")}')
    if why: return why
    ids=[str(tsk.get('id')) for tsk in tasks if tsk.get('id')]
    td=Path(tempfile.mkdtemp(prefix='gate_render_'))
    tasks_root=None
    try:
        tasks_root = materialize_tasks_root(seg, ids)
        build=td/'build'; build.mkdir()
        (build/'data.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
        local_py = td/'render_cards_local.py'
        write_local_render_cards(render_py, local_py, tasks_root)
        rc, out = run_render_cards(local_py, build)
        print(f'RENDER rc={rc} out_tail={out[-200:]!r}')
        if rc!=0: return [f'render_cards_rc={rc}']
        d2=json.loads((build/'data.json').read_text(encoding='utf-8'))
        for tsk in (d2.get('tasks') or []):
            if not isinstance(tsk, dict): continue
            tid=tsk.get('id'); cl=tsk.get('card_link')
            if not CARD_HTML_RE.match(str(cl or '')):
                why.append(f'card_link_not_html_after_render_{tid}'); continue
            hp=build/cl
            if not hp.is_file(): why.append(f'task_html_missing_{tid}')
    except Exception as e:
        why.append(f'render_check_error:{type(e).__name__}:{e}')
    finally:
        shutil.rmtree(td, ignore_errors=True)
        if tasks_root: shutil.rmtree(tasks_root, ignore_errors=True)
    return why


def check_cases(p):
    try: d=json.loads(rtxt(p))
    except Exception as e: return [f'cases_unreadable:{type(e).__name__}']
    cs={c.get('id'):c for c in (d.get('cases') or []) if isinstance(c,dict)}
    why=[]
    for i in range(1, N_CASES+1):
        if i not in cs: why.append(f'case{i}_missing')
        elif cs[i].get('pass') is not True: why.append(f'case{i}_not_pass')
    return why

def check_status(p):
    try: t=Path(p).read_bytes().decode('utf-8-sig')
    except Exception as e: return [f'status_not_utf8:{type(e).__name__}']
    why=[]; cjk=len(re.findall(r'[\u4e00-\u9fff]', t))
    if cjk<30: why.append(f'status_cjk={cjk}')
    if '\ufffd' in t or '???' in t: why.append('status_garbled')
    if 'pipeline' not in t and '当前步' not in t: why.append('status_no_pipeline')
    print(f'STATUS cjk={cjk}'); return why

def check_codex_wrote_runner_exit(seg):
    why=[]
    rd=seg/'runner'
    if not rd.is_dir(): return why
    for f in rd.glob('EXIT_runner_*.flag'):
        try:
            fl=first_line(f)
            if fl.startswith('S3 PASS') or fl.startswith('S3 FAIL'):
                why.append('runner_exit_written_by_codex')
        except Exception: pass
    return why

def regen(seg):
    seg=Path(seg); gp=seg/'out_S3'/'gen_board.py'
    if not gp.is_file(): return ['gen_board_missing']
    snap=seg/'in'/'tasks_snapshot'
    if not snap.is_dir(): return []
    td=Path(tempfile.mkdtemp(prefix='gate_regen_', dir=str(seg)))
    try:
        r=subprocess.run([sys.executable,str(gp),'--root',str(snap),'--out-dir',str(td),'--now',FIXED_NOW],
                         capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=180)
        print(f'REGEN rc={r.returncode}')
        if r.returncode!=0: return [f'regen_rc={r.returncode}']
        if not (td/'data.json').is_file(): return ['regen_no_data_json']
        return ['regen_'+w for w in check_data(td/'data.json', snapshot_ids(snap))]
    except Exception as e: return [f'regen_error:{type(e).__name__}']
    finally: shutil.rmtree(td, ignore_errors=True)

def full(seg, with_regen=True, start_epoch=0):
    seg=Path(seg); o=seg/'out_S3'; why=[]
    snap=seg/'in'/'tasks_snapshot'
    want=snapshot_ids(snap) if snap.is_dir() else []
    print(f'SNAPSHOT task_dirs={len(want)}')
    for name,fn in (('data.json', lambda p: check_data(p,want)), ('index.html', check_html),
                    ('selftest_counterexamples.json', check_cases), ('STATUS_AI_BOARD_S3.md', check_status),
                    ('EXIT_AI_BOARD_S3.flag', check_exit)):
        p=o/name
        if not p.is_file(): why.append(f'{name}_missing'); continue
        w=fn(p); why+=w; print(f'CHECK {name} -> {"OK" if not w else w}')
    if not (o/'selftest_counterexamples.log').is_file(): why.append('selftest_log_missing')
    why += check_exit_evidence(seg, start_epoch)
    why += check_codex_wrote_runner_exit(seg)
    if (o/'data.json').is_file():
        rw=check_render_links(seg); why+=rw; print(f'CHECK render_cards -> {"OK" if not rw else rw}')
    if with_regen and (o/'gen_board.py').is_file() and snap.is_dir(): why += regen(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def pick_real_task_ids(n=2):
    root=Path('/workspace/tasks')
    ids=[]
    if root.is_dir():
        for d in sorted(root.iterdir()):
            if d.is_dir() and (d/'TASK.md').is_file() and not d.name.startswith(('.','_')):
                ids.append(d.name)
                if len(ids)>=n: break
    return ids or ['ECHO_MERGE','AI_BOARD']

def selftest():
    ok=True
    def expect(name, cond):
        nonlocal ok
        print(('SELFTEST OK ' if cond else 'SELFTEST BAD ') + name); ok &= bool(cond)
    for name,txt,exp in [('S3 PASS','S3 PASS\n',True),('BOM+S3 PASS','\ufeffS3 PASS\n',True),
                         ('S2 PASS','S2 PASS\n',False),('S3 FAIL','S3 FAIL\n',False),
                         ('template','S3 PASS|S3 FAIL\n',False)]:
        fl=txt.lstrip('\ufeff \t\r\n').splitlines()[0].strip() if txt.strip() else ''
        expect(f'flag_{name}', bool(PASS_RE.match(fl))==exp)

    real_ids=pick_real_task_ids(2)
    tid0,tid1=real_ids[0], real_ids[1 if len(real_ids)>1 else 0]
    td=Path(tempfile.mkdtemp(prefix='gate_s3_selftest_'))
    try:
        seg=td/'seg'; (seg/'out_S3').mkdir(parents=True)
        # point render to real script
        (seg/'in').mkdir(parents=True)
        here = Path(__file__).resolve().parent
        cand = [
            here / 'render_cards.py',  # _runner_exec 副本旁
            here.parent / 'in' / 'render_cards.py',  # seg/runner → seg/in
            Path(__file__).resolve().parent.parent / 'in' / 'render_cards.py',
            Path(os.environ['AI_BOARD_SEG']) / 'in' / 'render_cards.py' if os.environ.get('AI_BOARD_SEG') else None,
            Path('/workspace/side-tools/ai-board/s2/render_cards.py'),
        ]
        cand = [c for c in cand if c is not None]
        src_rc = next((c for c in cand if c.is_file()), None)
        if not src_rc:
            print('SELFTEST BAD render_cards_source_missing'); return 1
        shutil.copy2(src_rc, seg/'in'/'render_cards.py')
        snap=seg/'in'/'tasks_snapshot'
        for tid in (tid0,tid1):
            (snap/tid).mkdir(parents=True); (snap/tid/'TASK.md').write_text('# t\n',encoding='utf-8')
        o=seg/'out_S3'
        good={'schema_version':3,'tasks':[
            {'id':tid0,'state4':'运行中','pipeline_step':'Codex制作','next_actor':'Codex',
             'card_link':f'tasks/{tid0}/TASK.md','runs':[{'file':'RUNNING_S4c.lock'}]},
            {'id':tid1,'state4':'其他进行中','pipeline_step':'未知','next_actor':'未知',
             'card_link':f'tasks/{tid1}/TASK.md','runs':[]}]}
        def wr(n,s,bom=True): (o/n).write_bytes((b'\xef\xbb\xbf' if bom else b'')+s.encode('utf-8'))
        def reset():
            wr('data.json', json.dumps(copy.deepcopy(good),ensure_ascii=False))
            wr('index.html','<html><body><div>当前步</div><div class="pipeline_step">Codex制作</div><svg xmlns="http://www.w3.org/2000/svg"></svg></body></html>',bom=False)
            wr('selftest_counterexamples.json', json.dumps({'cases':[{'id':i,'pass':True} for i in range(1,N_CASES+1)]}))
            wr('selftest_counterexamples.log','ok')
            wr('STATUS_AI_BOARD_S3.md','# 状态\n'+'中文说明当前步 pipeline RUNNING 未知 已删 taskboard 字段 card_link\n'*5)
            wr('EXIT_AI_BOARD_S3.flag','S3 PASS\nreason=ok\n')
        g=lambda: full(seg, with_regen=False)
        reset(); expect('good_PASS', g()==0)
        reset(); wr('EXIT_AI_BOARD_S3.flag','S3 FAIL\n'); expect('fail_flag', g()!=0)
        reset(); wr('EXIT_AI_BOARD_S3.flag','S2 PASS\n'); expect('old_s2_rejected', g()!=0)
        reset(); d=copy.deepcopy(good); d['taskboard']={'status':'未接入'}; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('taskboard_key_FAIL', g()!=0)
        reset(); d=copy.deepcopy(good); d['schema_version']=2; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('schema_v2_FAIL', g()!=0)
        reset(); d=copy.deepcopy(good); d['tasks'][0]['pipeline_step']='乱'; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('bad_step_FAIL', g()!=0)
        reset(); wr('index.html','<html>未接入 taskboard</html>'); expect('html_taskboard_未接入_FAIL', g()!=0)
        reset(); wr('index.html','<html><a href="https://cdn.x/a.css">x</a></html>'); expect('html_ext_FAIL', g()!=0)
        reset(); wr('selftest_counterexamples.json', json.dumps({'cases':[{'id':i,'pass':True} for i in range(1,N_CASES)]})); expect('only_9_cases_FAIL', g()!=0)
        reset(); (seg/'runner').mkdir(exist_ok=True); (seg/'runner'/'EXIT_runner_ai_board_s3.flag').write_text('S3 PASS\nevidence=x sha256='+'0'*64+'\n',encoding='utf-8'); expect('codex_wrote_runner_exit_FAIL', g()!=0)
        # card_link bad format
        reset(); d=copy.deepcopy(good); d['tasks'][0]['card_link']='TASK.md'; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('card_link_bad_format_FAIL', g()!=0)
        # missing task id → render cannot produce html
        reset(); d=copy.deepcopy(good); d['tasks'][0]['id']='NO_SUCH_TASK_ZZZ'; d['tasks'][0]['card_link']='tasks/NO_SUCH_TASK_ZZZ/TASK.md'; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('missing_task_html_FAIL', g()!=0)
        expect('fake_cx_ok', run_fake_counterexamples_inline())
        # direct render_check helper
        reset()
        rw=check_render_links(seg)
        expect('render_good_direct', rw==[])
        bad={'schema_version':3,'tasks':[{'id':tid0,'state4':'运行中','pipeline_step':'未知','next_actor':'未知','card_link':'http://evil/x'}]}
        bp=o/'data_bad.json'; bp.write_text(json.dumps(bad),encoding='utf-8')
        # check_data path
        expect('format_detect', bool(check_data(bp, [])))
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('SELFTEST_RESULT='+('PASS' if ok else 'FAIL'))
    return 0 if ok else 1

def infer_step(card, lock, exit_first, status):
    blob=' '.join(filter(None,[card or '', status or '', exit_first or '']))
    st=((lock or {}).get('state') or (lock or {}).get('status') or '')
    stn=st.lower()
    if 'waiting_ask' in stn: return '等浩洋实拖/拍板'
    if stn=='running': return 'Codex制作'
    if re.search(r'布局', blob) and not exit_first: return '布局图待审'
    if exit_first and re.search(r'创意|静音', blob): return '创意审'
    if exit_first and re.search(r'实拖|拍板|等浩洋|待浩洋|AWAITING', blob, re.I): return '等浩洋实拖/拍板'
    if exit_first: return 'EXIT自测'
    if re.search(r'布局', blob): return '布局图待审'
    if re.search(r'创意|静音', blob): return '创意审'
    if re.search(r'实拖|拍板|等浩洋|待浩洋', blob): return '等浩洋实拖/拍板'
    return '未知'

def run_fake_counterexamples_inline():
    cases=[]
    cases.append(infer_step('状态：进行中','',None,'') in ('未知','布局图待审','Codex制作'))
    cases.append(infer_step('', {'state':'running'}, None, '')=='Codex制作')
    cases.append(infer_step('', {'state':'waiting_ask'}, None, '')=='等浩洋实拖/拍板')
    cases.append(infer_step('', {'state':'running','capacity_retries':'3'}, None, '')=='Codex制作')
    cases.append(infer_step('STATUS 写 PASS', {}, 'S3 FAIL gate', '结论 PASS')=='EXIT自测')
    cases.append(infer_step('随便一句无关', {}, None, '')=='未知')
    cases.append(bool(CARD_MD_RE.match('tasks/ECHO_MERGE/TASK.md')))
    cases.append(not CARD_MD_RE.match('TASK.md'))
    return all(cases)

if __name__=='__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    if len(sys.argv)>=2 and sys.argv[1]=='selftest': sys.exit(selftest())
    if len(sys.argv)>=2 and sys.argv[1]=='fake_counterexamples':
        ok=run_fake_counterexamples_inline(); print('FAKE_CX='+('PASS' if ok else 'FAIL')); sys.exit(0 if ok else 1)
    if len(sys.argv)>=3 and sys.argv[1]=='render_check':
        w=check_render_links(Path(sys.argv[2])); print('RENDER_WHY='+(' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    if len(sys.argv)>=3 and sys.argv[1]=='full':
        se=int(sys.argv[3]) if len(sys.argv)>3 else 0; sys.exit(full(sys.argv[2], start_epoch=se))
    print(__doc__); sys.exit(2)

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

SHA_FORM_A=re.compile(r'^\s*sha256=(\S+)\s+([0-9a-fA-F]{64})\s*$')                 # sha256=路径 哈希
SHA_FORM_B=re.compile(r'^\s*evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})\s*$')        # evidence=路径 sha256=哈希

def parse_sha_lines(text):
    """merge 2026-11-05：两种写法都认；凡含 sha256= 却解析不了的行 → unparsable。"""
    pairs=[]; bad=[]
    for n,l in enumerate(text.splitlines()[1:], 2):
        if 'sha256' not in l.lower(): continue
        m=SHA_FORM_A.match(l) or SHA_FORM_B.match(l)
        if m: pairs.append((m.group(1).replace('\\','/'), m.group(2).lower()))
        else: bad.append(n)
    return pairs, bad

PRIOR_SHA_FILE=Path('/workspace/tasks/AI_BOARD/s3_merge/out/PRIOR_SHA256SUMS.txt')

def _relkey(fp):
    """r4：按「相对 /workspace 的路径 + SHA」匹配（路径先 resolve）。"""
    r=Path(fp).resolve()
    try: return r.relative_to('/workspace').as_posix()
    except ValueError: return r.as_posix()

def load_prior_sha(path=PRIOR_SHA_FILE):
    """上一版 SHA 清单（固定文件，sha256sum 格式，绝对路径）：{(relpath, sha)}。不再读环境变量。"""
    out=set(); fp=Path(path)
    if not fp.is_file(): return out
    for l in fp.read_text(encoding='utf-8',errors='replace').splitlines():
        m=re.match(r'^([0-9a-fA-F]{64})\s+\*?(/\S.*)$', l.strip())
        if m: out.add((_relkey(m.group(2).strip()), m.group(1).lower()))
    return out

def check_exit_evidence(seg, start_epoch=0):
    why=[]; p=seg/'out_S3'/'EXIT_AI_BOARD_S3.flag'
    if not p.is_file(): return ['exit_missing']
    why += check_exit(p)
    pairs,bad=parse_sha_lines(Path(p).read_bytes().decode('utf-8-sig'))
    for n in bad: why.append(f'exit_sha_line_unparsable_L{n}')
    if not pairs: why.append('exit_no_sha256_lines')
    for rel,h in pairs:
        fp=Path(rel) if Path(rel).is_absolute() else seg/rel
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if sha(fp)!=h: why.append(f'evidence_sha_mismatch_{rel}')
        if start_epoch and fp.stat().st_mtime < start_epoch:
            # 新鲜度：不认重拷刷 mtime。过旧文件只有「SHA 与上一版清单一致（=未改动）」才豁免
            if (_relkey(fp), h) in PRIOR_SHA:
                print(f'EVIDENCE_SHA_EXEMPT {rel} {h[:12]}')
            else:
                why.append(f'evidence_stale_{rel}')
    print(f'EXIT_SHA parsed={len(pairs)} unparsable={len(bad)}')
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
        for _p,cl in find_card_links(t):
            if not (CARD_MD_RE.match(cl) or CARD_HTML_RE.match(cl)):
                why.append(f'card_link_bad_format_{t.get("id")}@{_p}')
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

RENDER_CHECKED=[]
PRIOR_SHA=set()

def find_card_links(o, path=''):
    """与 render_cards.py fix() 一致：递归找任意层级 key=='card_link' 的值。返回 [(path, str)]。"""
    out=[]
    if isinstance(o, dict):
        for k,v in o.items():
            p=f'{path}.{k}' if path else str(k)
            if k=='card_link': out.append((p, '' if v is None else str(v)))
            else: out+=find_card_links(v, p)
    elif isinstance(o, list):
        for i,v in enumerate(o): out+=find_card_links(v, f'{path}[{i}]')
    return out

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
        links=find_card_links(tsk)
        if not any(CARD_MD_RE.match(v) for _,v in links):
            why.append(f'card_link_pre_render_not_md_{tsk.get("id")}')
        for path,v in links:
            if not CARD_MD_RE.match(v):
                why.append(f'card_link_pre_render_bad_{tsk.get("id")}@{path}')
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
            tid=tsk.get('id'); links=find_card_links(tsk)
            if not links: why.append(f'card_link_missing_after_render_{tid}'); continue
            for path,cl in links:
                if not CARD_HTML_RE.match(cl):
                    why.append(f'card_link_not_html_after_render_{tid}@{path}'); continue
                hp=build/cl
                ok_html=hp.is_file()
                print(f'RENDER_CARD {tid} {path}={cl} html={"OK" if ok_html else "MISSING"}')
                if not ok_html: why.append(f'task_html_missing_{tid}')
                else: RENDER_CHECKED.append(tid)
    except Exception as e:
        why.append(f'render_check_error:{type(e).__name__}:{e}')
    finally:
        shutil.rmtree(td, ignore_errors=True)
        if tasks_root: shutil.rmtree(tasks_root, ignore_errors=True)
    return why


# Fin 2026-11-05：BRIEF B 列的 10 类反例（关键词映射，id+description+evidence 任一命中）
CASE_CATEGORIES = [
    ('missing_exit',        re.compile(r'missing[_ ]?exit|缺\s*EXIT|没有\s*EXIT', re.I)),
    ('stale_lock',          re.compile(r'stale[_ ]?lock|残留|90\s*分钟|90\s*min|heartbeat_timeout', re.I)),
    ('waiting_ask',         re.compile(r'waiting_ask', re.I)),
    ('capacity_retry',      re.compile(r'capacity[_ ]?retr|满载', re.I)),
    ('status_exit_conflict',re.compile(r'status.{0,3}exit.{0,3}conflict|STATUS\s*(↔|与|和)\s*EXIT', re.I)),
    ('unknown',             re.compile(r'(^|[\s_])unknown($|[\s_])|未知', re.I)),
    ('multiple_running',    re.compile(r'multiple[_ ]?running|多\s*个?\s*RUNNING', re.I)),
    ('no_taskboard',        re.compile(r'no[_ ]?taskboard|无\s*taskboard|不再输出\s*taskboard', re.I)),
    ('invalid_card_link',   re.compile(r'(invalid|bad)[_ ]?card[_ ]?link|card_link\s*(格式)?\s*(非法|不符合)', re.I)),
    ('missing_task_html',   re.compile(r'missing[_ ]?task[_ ]?html|缺\s*(对应\s*)?TASK\.html|render\s*后缺', re.I)),
]

def _case_cat(c):
    cid=str(c.get('id'))
    for name,rx in CASE_CATEGORIES:   # id 精确命中优先
        if cid==name: return name
    blob=' '.join(str(c.get(k) or '') for k in ('id','description','evidence','name'))
    hits=[name for name,rx in CASE_CATEGORIES if rx.search(cid) or rx.search(blob)]
    return hits[0] if hits else None

def check_cases(p):
    """Fin 口径：正好 10 条；id 为 int/str、非空、不重复（bool 不算）；pass/passed 二选一且为 True；10 类全覆盖。"""
    try: d=json.loads(rtxt(p))
    except Exception as e: return [f'cases_unreadable:{type(e).__name__}']
    raw=d.get('cases')
    if not isinstance(raw, list): return ['cases_not_list']
    why=[]
    if len(raw)!=N_CASES: why.append(f'cases_count={len(raw)}')
    seen=set(); cats={}
    for i,c in enumerate(raw, 1):
        if not isinstance(c, dict): why.append(f'case_at{i}_not_object'); continue
        cid=c.get('id')
        if isinstance(cid,bool) or not isinstance(cid,(int,str)) or (isinstance(cid,str) and not cid.strip()):
            why.append(f'case_at{i}_bad_id'); continue
        key=str(cid).strip()
        if key in seen: why.append(f'case_dup_id_{key}')
        seen.add(key)
        hp,hd='pass' in c,'passed' in c
        if hp and hd: why.append(f'case_{key}_both_pass_and_passed')
        elif not (hp or hd): why.append(f'case_{key}_no_pass_field')
        elif (c['pass'] if hp else c['passed']) is not True: why.append(f'case_{key}_not_pass')
        cat=_case_cat(c)
        if cat: cats.setdefault(cat, key)
    for name,_ in CASE_CATEGORIES:
        if name not in cats: why.append(f'case_category_missing_{name}')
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

LIVE_ROOT_DEFAULT='/workspace/tasks'

def check_live_render(seg, keep_dir=None):
    """Fin 2026-11-05：用 out_S3/gen_board.py 只读扫全部真实任务（默认 /workspace/tasks），
    产出到临时目录，再对每张卡真跑 render_cards 并逐卡核 TASK.html。卡数须等于任务目录数。"""
    seg=Path(seg); gp=seg/'out_S3'/'gen_board.py'
    root=Path(os.environ.get('AI_BOARD_LIVE_ROOT', LIVE_ROOT_DEFAULT))
    if not gp.is_file(): return ['live_gen_board_missing']
    if not root.is_dir(): return [f'live_root_missing_{root}']
    want=snapshot_ids(root)
    if not want: return ['live_root_no_tasks']
    td=Path(tempfile.mkdtemp(prefix='gate_live_'))
    try:
        r=subprocess.run([sys.executable,str(gp),'--root',str(root),'--out-dir',str(td),'--now',FIXED_NOW],
                         capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=300)
        print(f'LIVE_REGEN rc={r.returncode} root={root} task_dirs={len(want)}')
        if r.returncode!=0: return [f'live_regen_rc={r.returncode}']
        dp=td/'data.json'
        if not dp.is_file(): return ['live_no_data_json']
        if keep_dir:
            Path(keep_dir).mkdir(parents=True, exist_ok=True); shutil.copy2(dp, Path(keep_dir)/'live_data.json')
        why=['live_'+w for w in check_data(dp, want)]
        n=len([t for t in (json.loads(rtxt(dp)).get('tasks') or []) if isinstance(t,dict)])
        if n!=len(want): why.append(f'live_card_count={n}_want={len(want)}')
        RENDER_CHECKED.clear()
        rw=check_render_links(seg, data_path=dp); why+=['live_'+w for w in rw]
        miss=[t for t in want if t not in RENDER_CHECKED]
        if miss: why.append('live_task_html_not_checked='+','.join(miss))
        print(f'LIVE_RENDER cards={n} html_checked={len(set(RENDER_CHECKED))}/{len(want)} -> {"OK" if not why else why}')
        return why
    except Exception as e: return [f'live_render_error:{type(e).__name__}:{e}']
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
        RENDER_CHECKED.clear()
        rw=check_render_links(seg); why+=rw
        if not rw and not RENDER_CHECKED: rw=['render_check_did_not_run']; why+=rw
        print(f'CHECK render_cards -> {"OK" if not rw else rw} html_checked={len(RENDER_CHECKED)}')
        if with_regen or os.environ.get('AI_BOARD_LIVE_ROOT'):
            lw=check_live_render(seg, os.environ.get('AI_BOARD_KEEP_LIVE')); why+=lw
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
            wr('selftest_counterexamples.json', json.dumps({'cases':[{'id':i,'description':CASE_CATEGORIES[i-1][0],'pass':True} for i in range(1,N_CASES+1)]}))
            rx=seg/'runner'/'EXIT_runner_ai_board_s3.flag'
            if rx.exists(): rx.unlink()
            wr('selftest_counterexamples.log','ok')
            wr('STATUS_AI_BOARD_S3.md','# 状态\n'+'中文说明当前步 pipeline RUNNING 未知 已删 taskboard 字段 card_link\n'*5)
            wr('data.json', json.dumps(copy.deepcopy(good),ensure_ascii=False))
            wr('EXIT_AI_BOARD_S3.flag','S3 PASS\nreason=ok\nsha256=out_S3/data.json '+sha(o/'data.json')+'\n')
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
        # ---- Fin 2026-11-05 新口径正/反例 ----
        CATS=['missing_exit', 'stale_lock', 'waiting_ask', 'capacity_retry', 'status_exit_conflict', 'unknown', 'multiple_running', 'no_taskboard', 'invalid_card_link', 'missing_task_html']
        def wcases(cs): wr('selftest_counterexamples.json', json.dumps({'cases':cs},ensure_ascii=False))
        reset(); wcases([{'id':c,'description':c,'passed':True} for c in CATS]); expect('fin_cases_str_id_passed_PASS', g()==0)
        reset(); wcases([{'id':c,'passed':True} for c in CATS[:9]]+[{'id':CATS[8],'passed':True}]); expect('fin_cases_dup_id_FAIL', g()!=0)
        reset(); wcases([{'id':c,'passed':True} for c in CATS[:9]]+[{'id':'other_thing','passed':True}]); expect('fin_cases_category_missing_FAIL', g()!=0)
        reset(); wcases([{'id':c,'passed':True} for c in CATS[:9]]+[{'id':'','description':CATS[9],'passed':True}]); expect('fin_cases_empty_id_FAIL', g()!=0)
        reset(); wcases([{'id':c,'passed':True} for c in CATS[:9]]+[{'id':CATS[9],'passed':'true'}]); expect('fin_cases_nonbool_FAIL', g()!=0)
        reset(); wcases([{'id':c,'pass':True,'passed':True} for c in CATS]); expect('fin_cases_both_fields_FAIL', g()!=0)
        reset(); wcases([{'id':c,'passed':True} for c in CATS]+[{'id':'extra','passed':True}]); expect('fin_cases_11_FAIL', g()!=0)
        reset(); d=copy.deepcopy(good)
        for t in d['tasks']: t['decision']={'card_link':t.pop('card_link')}
        wr('data.json',json.dumps(d,ensure_ascii=False)); wr('EXIT_AI_BOARD_S3.flag','S3 PASS\nsha256=out_S3/data.json '+sha(o/'data.json')+'\n'); expect('fin_nested_card_link_PASS', g()==0)
        reset(); d=copy.deepcopy(good); d['tasks'][0].pop('card_link'); wr('data.json',json.dumps(d,ensure_ascii=False)); expect('fin_no_card_link_FAIL', g()!=0)
        reset(); d=copy.deepcopy(good); d['tasks'][0]['decision']={'card_link':'tasks/x/README.md'}; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('fin_nested_bad_card_link_FAIL', g()!=0)
        reset(); d=copy.deepcopy(good); t0=d['tasks'][0]; t0['id']='NO_SUCH_TASK_ZZZ'; t0.pop('card_link'); t0['decision']={'card_link':'tasks/NO_SUCH_TASK_ZZZ/TASK.md'}; wr('data.json',json.dumps(d,ensure_ascii=False)); expect('fin_nested_missing_html_FAIL', g()!=0)
        # ---- merge 2026-11-05：Codex flag sha256 两种写法 + 真缺 html ----
        def wexit(body): wr('EXIT_AI_BOARD_S3.flag','S3 PASS\n'+body)
        reset(); wexit('evidence=out_S3/data.json sha256='+sha(o/'data.json')+'\n'); expect('mg_sha_formB_PASS', g()==0)
        reset(); wexit('sha256=out_S3/data.json '+sha(o/'data.json')+'\n'); expect('mg_sha_formA_PASS', g()==0)
        reset(); wexit('sha256=out_S3/data.json '+'0'*64+'\n'); expect('mg_sha_mismatch_FAIL', g()!=0)
        reset(); wexit('sha256=out_S3/data.json\n'); expect('mg_sha_unparsable_FAIL', g()!=0)
        reset(); wexit('reason=no sha\n'); expect('mg_sha_none_FAIL', g()!=0)
        reset(); wexit('sha256=out_S3/nope.json '+'1'*64+'\n'); expect('mg_sha_file_missing_FAIL', g()!=0)
        # 真缺 html：任务在 snapshot 里（不触发 data_missing_tasks），render 把链接改成 .html 却不落文件
        reset()
        real_rc=(seg/'in'/'render_cards.py').read_bytes()
        (seg/'in'/'render_cards.py').write_text("import json,sys,os\nbuild=sys.argv[1]; root = '/workspace'\np=os.path.join(build,'data.json'); d=json.load(open(p,encoding='utf-8'))\nfor t in d['tasks']:\n    t['card_link']=t['card_link'][:-3]+'.html'\n    if t['id']!=%r:\n        os.makedirs(os.path.join(build,'tasks',t['id']),exist_ok=True); open(os.path.join(build,'tasks',t['id'],'TASK.html'),'w').write('x')\njson.dump(d,open(p,'w',encoding='utf-8'))\n" % tid0, encoding='utf-8')
        try:
            dw=check_data(o/'data.json', snapshot_ids(seg/'in'/'tasks_snapshot'))
            rw=check_render_links(seg)
            print(f'MG_MISSING_HTML data_why={dw} render_why={rw}')
            expect('mg_real_missing_html_FAIL', dw==[] and f'task_html_missing_{tid0}' in rw and g()!=0)
        finally:
            (seg/'in'/'render_cards.py').write_bytes(real_rc)
        # ---- merge2 2026-11-05：解压副本 EXIT 不影响判定 + check_live_render 正/反例 ----
        gen_src = Path(__file__).resolve().parent.parent/'out_S3'/'gen_board.py'
        if not gen_src.is_file():
            expect('mg2_gen_board_source_present', False)
        else:
            import time as _t
            lr=td/'liveroot'
            for tid in (tid0,tid1):
                (lr/tid).mkdir(parents=True, exist_ok=True); (lr/tid/'TASK.md').write_text(f'# {tid}\n- 状态：进行中\n',encoding='utf-8')
            # 现场 PASS EXIT，解压副本里放更新的 FAIL EXIT
            (lr/tid0/'EXIT_real.flag').write_text('S9 PASS\n',encoding='utf-8')
            old_t=_t.time()-3600; os.utime(lr/tid0/'EXIT_real.flag',(old_t,old_t))
            for sub in ('extracted/runner','unz/out'):
                (lr/tid0/sub).mkdir(parents=True, exist_ok=True); (lr/tid0/sub/'EXIT_copy.flag').write_text('FAIL copy gate:x\n',encoding='utf-8')
            gout=td/'gout'
            r=subprocess.run([sys.executable,str(gen_src),'--root',str(lr),'--out-dir',str(gout),'--now',FIXED_NOW],capture_output=True,text=True,encoding='utf-8',errors='replace')
            t0=[t for t in json.loads((gout/'data.json').read_text(encoding='utf-8'))['tasks'] if t['id']==tid0][0] if r.returncode==0 else {}
            el=t0.get('exit_latest') or {}
            print(f"MG2_COPYDIR exit_latest={el.get('file')} verdict={el.get('verdict')} state4={t0.get('state4')}")
            expect('mg2_copydir_newer_FAIL_ignored', el.get('verdict')=='PASS' and 'EXIT_real.flag' in str(el.get('file')) and t0.get('state4')!='异常')
            # check_live_render：用夹具 seg（含 gen_board 与真 render_cards）
            ls_=td/'liveseg'; (ls_/'out_S3').mkdir(parents=True); (ls_/'in').mkdir()
            shutil.copy2(gen_src, ls_/'out_S3'/'gen_board.py'); shutil.copy2(seg/'in'/'render_cards.py', ls_/'in'/'render_cards.py')
            os.environ['AI_BOARD_LIVE_ROOT']=str(lr)
            try:
                w=check_live_render(ls_); print(f'MG2_LIVE_GOOD {w}'); expect('mg2_live_render_PASS', w==[])
                # 反例 1：卡数≠任务目录数（gen_board 丢一张卡）
                gtxt=gen_src.read_text(encoding='utf-8')
                # 在写 data.json 前删掉一张卡
                (ls_/'out_S3'/'gen_board.py').write_text(gtxt.replace('    (out_dir / "data.json").write_text(json.dumps(data,', '    data["tasks"] = data["tasks"][1:]\n    (out_dir / "data.json").write_text(json.dumps(data,',1), encoding='utf-8')
                w=check_live_render(ls_); print(f'MG2_LIVE_COUNT {w}'); expect('mg2_live_card_count_FAIL', any(x.startswith('live_card_count=') for x in w))
                shutil.copy2(gen_src, ls_/'out_S3'/'gen_board.py')
                # 反例 2：某张卡缺 TASK.html（render 改链接但不落第一张卡的文件）
                (ls_/'in'/'render_cards.py').write_text("import json,sys,os\nbuild=sys.argv[1]; root = '/workspace'\np=os.path.join(build,'data.json'); d=json.load(open(p,encoding='utf-8'))\ndef fx(o):\n    if isinstance(o,dict):\n        for k,v in list(o.items()):\n            if k=='card_link' and isinstance(v,str) and v.endswith('.md'):\n                o[k]=v[:-3]+'.html'; tid=v.split('/')[1]\n                if tid!=%r:\n                    os.makedirs(os.path.join(build,'tasks',tid),exist_ok=True); open(os.path.join(build,'tasks',tid,'TASK.html'),'w').write('x')\n            else: fx(v)\n    elif isinstance(o,list):\n        [fx(x) for x in o]\nfx(d); json.dump(d,open(p,'w',encoding='utf-8'))\n" % tid0, encoding='utf-8')
                w=check_live_render(ls_); print(f'MG2_LIVE_HTML {w}'); expect('mg2_live_missing_html_FAIL', f'live_task_html_missing_{tid0}' in w)
            finally:
                os.environ.pop('AI_BOARD_LIVE_ROOT', None)
        # ---- merge3 2026-11-05：新鲜度 SHA 豁免 / 满载两级 / status_verdict 剔 0 fail ----
        import time as _t2
        reset(); dsha=sha(o/'data.json'); old=_t2.time()-7200; os.utime(o/'data.json',(old,old))
        se_=int(_t2.time())-60
        man=td/'prior_SHA.txt'; man.write_text(f'{dsha}  {(o/"data.json").resolve()}\n',encoding='utf-8')
        PRIOR_SHA.clear(); PRIOR_SHA.update(load_prior_sha(man))
        expect('mg3_stale_but_sha_in_prior_PASS', full(seg, with_regen=False, start_epoch=se_)==0)
        PRIOR_SHA.clear()
        expect('mg3_stale_no_prior_FAIL', full(seg, with_regen=False, start_epoch=se_)!=0)
        d=json.loads(rtxt(o/'data.json')); d['tasks'][0]['next_actor']='Jarvis'; wr('data.json',json.dumps(d,ensure_ascii=False))
        wr('EXIT_AI_BOARD_S3.flag','S3 PASS\nsha256=out_S3/data.json '+sha(o/'data.json')+'\n'); os.utime(o/'data.json',(old,old))
        PRIOR_SHA.update(load_prior_sha(man))
        expect('mg3_sha_changed_but_old_FAIL', full(seg, with_regen=False, start_epoch=se_)!=0)
        # r4：同名同 SHA 但路径不同 → 不豁免
        PRIOR_SHA.clear(); reset(); dsha=sha(o/'data.json'); os.utime(o/'data.json',(old,old))
        other=td/'elsewhere'/'out_S3'/'data.json'; other.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(o/'data.json', other)
        man2=td/'prior_SHA2.txt'; man2.write_text(f'{dsha}  {other.resolve()}\n',encoding='utf-8'); PRIOR_SHA.update(load_prior_sha(man2))
        expect('mg4_same_name_sha_other_path_FAIL', full(seg, with_regen=False, start_epoch=se_)!=0)
        PRIOR_SHA.clear(); reset()
        if gen_src.is_file():
            cr=td/'caproot'
            def capcase(tid, lock):
                (cr/tid).mkdir(parents=True, exist_ok=True); (cr/tid/'TASK.md').write_text(f'# {tid}\n- 状态：进行中\n',encoding='utf-8')
                (cr/tid/'RUNNING_x.lock').write_text(lock,encoding='utf-8')
            capcase('CAP_YELLOW','state=running\ncapacity_retries=2\nstarted=2026-11-04T23:00:00+08:00\nheartbeat=2026-11-05T10:58:00+08:00\n')
            capcase('CAP_RED_ROUNDS','state=running\ncapacity_retries=6\nstarted=2026-11-05T10:50:00+08:00\nheartbeat=2026-11-05T10:58:00+08:00\n')
            capcase('CAP_RED_HOUR','state=running\ncapacity_retries=2\ncapacity_first_at=2026-11-05T09:59:00+08:00\nstarted=2026-11-05T09:50:00+08:00\nheartbeat=2026-11-05T10:58:00+08:00\n')
            (cr/'SV0').mkdir(); (cr/'SV0'/'TASK.md').write_text('# SV0\n- 状态：已交付\n',encoding='utf-8')
            (cr/'SV0'/'STATUS_x.md').write_text('# STATUS\n- 结论 PASS，node test 0 fail，fail=0\n',encoding='utf-8')
            (cr/'SV0'/'EXIT_x.flag').write_text('S1 PASS\n',encoding='utf-8')
            r=subprocess.run([sys.executable,str(gen_src),'--root',str(cr),'--out-dir',str(td/'capout'),'--now','2026-11-05T11:00:00+08:00'],capture_output=True,text=True,encoding='utf-8',errors='replace')
            T={t['id']:t for t in json.loads((td/'capout'/'data.json').read_text(encoding='utf-8'))['tasks']} if r.returncode==0 else {}
            def al(t): return [(a['type'],a.get('level')) for a in T.get(t,{}).get('alerts',[])]
            print('MG3_CAP', {k:(T.get(k,{}).get('state4'),al(k)) for k in ('CAP_YELLOW','CAP_RED_ROUNDS','CAP_RED_HOUR','SV0')})
            expect('mg3_cap_yellow_running', T.get('CAP_YELLOW',{}).get('state4')=='运行中' and ('capacity_retrying','yellow') in al('CAP_YELLOW'))
            expect('mg3_cap_red_6rounds', T.get('CAP_RED_ROUNDS',{}).get('state4')=='异常' and ('capacity_retry','red') in al('CAP_RED_ROUNDS'))
            expect('mg3_cap_red_1hour', T.get('CAP_RED_HOUR',{}).get('state4')=='异常' and ('capacity_retry','red') in al('CAP_RED_HOUR'))
            expect('mg3_status_0fail_no_conflict', not any(x[0]=='status_exit_conflict' for x in al('SV0')))
            # r4 副本目录名单放宽：REGATE_unz / unz_old 跳过（EXIT+STATUS）；unzipper_tool 不误排
            cd=td/'cdroot'
            for tid in ('CD_POS','CD_NEG'):
                (cd/tid).mkdir(parents=True); (cd/tid/'TASK.md').write_text(f'# {tid}\n- 状态：进行中\n',encoding='utf-8')
                (cd/tid/'EXIT_real.flag').write_text('S9 PASS\n',encoding='utf-8'); (cd/tid/'STATUS_real.md').write_text('# STATUS\n- 结论 PASS\n',encoding='utf-8')
                ot=_t2.time()-3600; os.utime(cd/tid/'EXIT_real.flag',(ot,ot)); os.utime(cd/tid/'STATUS_real.md',(ot,ot))
            for sub in ('REGATE_unz','unz_old'):
                (cd/'CD_POS'/sub).mkdir(); (cd/'CD_POS'/sub/'EXIT_copy.flag').write_text('FAIL copy\n',encoding='utf-8'); (cd/'CD_POS'/sub/'STATUS_copy.md').write_text('# STATUS\n- 结论 FAIL\n',encoding='utf-8')
            (cd/'CD_NEG'/'unzipper_tool').mkdir(); (cd/'CD_NEG'/'unzipper_tool'/'EXIT_tool.flag').write_text('FAIL tool\n',encoding='utf-8'); (cd/'CD_NEG'/'unzipper_tool'/'STATUS_tool.md').write_text('# STATUS\n- 结论 FAIL\n',encoding='utf-8')
            r=subprocess.run([sys.executable,str(gen_src),'--root',str(cd),'--out-dir',str(td/'cdout'),'--now','2026-11-05T11:00:00+08:00'],capture_output=True,text=True,encoding='utf-8',errors='replace')
            C={t['id']:t for t in json.loads((td/'cdout'/'data.json').read_text(encoding='utf-8'))['tasks']} if r.returncode==0 else {}
            pe=(C.get('CD_POS',{}).get('exit_latest') or {}); ps=(C.get('CD_POS',{}).get('latest_status') or {})
            ne=(C.get('CD_NEG',{}).get('exit_latest') or {}); ns=(C.get('CD_NEG',{}).get('latest_status') or {})
            print('MG4_COPYDIR', pe.get('file'), ps.get('file'), ne.get('file'), ns.get('file'))
            expect('mg4_copydir_prefix_suffix_skipped', 'EXIT_real' in str(pe.get('file')) and 'STATUS_real' in str(ps.get('file')))
            expect('mg4_unzipper_tool_not_excluded', 'unzipper_tool' in str(ne.get('file')) and 'unzipper_tool' in str(ns.get('file')))
            # r5：EXIT_*.json 判定字段 / DONE≡PASS / DONE FAIL
            jr=td/'jroot'
            def jt(tid, exits, status=None):
                (jr/tid).mkdir(parents=True); (jr/tid/'TASK.md').write_text(f'# {tid}\n- 状态：进行中\n',encoding='utf-8')
                for k,(name,body) in enumerate(exits):
                    fp=jr/tid/name; fp.write_text(body,encoding='utf-8'); tt=_t2.time()-3600+k*60; os.utime(fp,(tt,tt))
                if status: (jr/tid/'STATUS_x.md').write_text(status,encoding='utf-8')
            jt('J_VERDICT',[('EXIT_old.flag','S1 FAIL\n'),('EXIT_new.json','{"verdict":"PASS"}')])
            jt('J_STATUS',[('EXIT_old.flag','S1 PASS\n'),('EXIT_new.json','{"status":"DONE FAIL"}')])
            jt('J_RESULT',[('EXIT_new.json','{"result":"pass","session":"x"}')])
            jt('D_EQ_P',[('EXIT_a.flag','S1 DONE\n')], status='# STATUS\n- 结论 PASS\n')
            jt('D_FAIL',[('EXIT_a.flag','S1 DONE FAIL\n')])
            r=subprocess.run([sys.executable,str(gen_src),'--root',str(jr),'--out-dir',str(td/'jout'),'--now','2026-11-05T11:00:00+08:00'],capture_output=True,text=True,encoding='utf-8',errors='replace')
            J={t['id']:t for t in json.loads((td/'jout'/'data.json').read_text(encoding='utf-8'))['tasks']} if r.returncode==0 else {}
            V=lambda t:(J.get(t,{}).get('exit_latest') or {}).get('verdict'); A=lambda t:[a['type'] for a in J.get(t,{}).get('alerts',[])]
            print('MG5_JSON', {t:(V(t),(J.get(t,{}).get('exit_latest') or {}).get('file'),J.get(t,{}).get('state4'),A(t)) for t in J})
            expect('mg5_json_verdict_PASS', V('J_VERDICT')=='PASS' and 'EXIT_new.json' in str((J['J_VERDICT'].get('exit_latest') or {}).get('file')))
            expect('mg5_json_status_DONE_FAIL', V('J_STATUS')=='FAIL' and 'exit_fail' in A('J_STATUS'))
            expect('mg5_json_result_PASS', V('J_RESULT')=='PASS')
            expect('mg5_done_eq_pass_no_conflict', V('D_EQ_P')=='DONE' and 'status_exit_conflict' not in A('D_EQ_P'))
            expect('mg5_done_fail_is_fail', V('D_FAIL')=='FAIL' and J.get('D_FAIL',{}).get('state4')=='异常')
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
        se=int(sys.argv[3]) if len(sys.argv)>3 else 0
        PRIOR_SHA.update(load_prior_sha()); print(f'PRIOR_SHA file={PRIOR_SHA_FILE} entries={len(PRIOR_SHA)}')
        sys.exit(full(sys.argv[2], start_epoch=se))
    print(__doc__); sys.exit(2)

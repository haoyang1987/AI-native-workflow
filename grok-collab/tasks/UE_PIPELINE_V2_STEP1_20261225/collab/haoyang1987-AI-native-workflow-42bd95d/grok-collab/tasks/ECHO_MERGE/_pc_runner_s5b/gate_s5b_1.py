# -*- coding: utf-8 -*-
"""ECHO_MERGE S5b-1 门禁草稿（间距 token 归并）。不起跑。读文本一律 utf-8-sig。
用法：gate_s5b_1.py selftest | full <SEG> [<start_epoch>] | skills <SEG> | early_out <SEG>
 F 会话 jsonl：三个设计 Skill 有读取；工具调用中 `Codex/echo_merge` 出现 0 次（S4d 隔离）。
SEG 下：base/out_S5a_r2/（底座只读，解自 Fin zip f4a8ff02…）、out_S5b_1/（产物）。
核心门（机器核渲染等价）：
 A 新 css 去掉 :root 中新增的自定义属性、把对它们的 var() 代回值后，空白归一 == 原 css 空白归一（逐字节等价 ⇒ 计算值不变）。
 B 原 css 间距字面值集合 == 新 css（代回后）集合；每个新变量的值 ∈ 原 css 间距字面值集合；新增变量只能放 :root。
 C 至少 N 个间距声明改用 var(--…)；DESIGN_NOTES「## 间距」表每行含 `--` token 名，不再出现「css 未定义」（真缺项须写「gap」并在 STATUS 说明）。
 D 冻结件 SHA 不变（mockups/*.html、frames/、FLOW_MAP*、flow_map.json、assets/）。
 E EXIT 首行 `S5b-1 PASS` + evidence=<相对 out_S5b_1> sha256=<64>，runner 重算，mtime 晚于会话开始；STATUS 抄的 SHA 不作数。
"""
import sys, re, json, hashlib, shutil, tempfile
from pathlib import Path
OUT='out_S5b_1'; BASE='base/out_S5a_r2'; FIRST='S5b-1 PASS'
NOTES='DESIGN_NOTES_S5b_1.md'; STATUS='STATUS_ECHO_MERGE_S5b_1.md'; EXITF='EXIT_ECHO_MERGE_S5b_1.flag'
SP_PROPS=r'(?:padding|margin|gap|row-gap|column-gap|inset|top|right|bottom|left)(?:-[a-z-]+)?'
LEN=r'-?\d*\.?\d+(?:px|rem|em|vw|vh|%)'
FROZEN_GLOBS=('mockups/*.html','frames/**/*.png','FLOW_MAP_S5a_r2.png','FLOW_MAP_S5a_r2.html','flow_map.json','assets/**/*')
MIN_VAR_USES=20

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff')
def norm(c): return re.sub(r'\s+','',re.sub(r'/\*.*?\*/','',c,flags=re.S))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def root_vars(c):
    v={}
    for m in re.finditer(r':root\s*\{([^}]*)\}',c):
        for d in re.finditer(r'(--[\w-]+)\s*:\s*([^;]+);',m.group(1)): v[d.group(1)]=d.group(2).strip()
    return v

def strip_new_vars(c,new):
    def fix(m):
        body=m.group(1)
        for n in new: body=re.sub(r'\s*'+re.escape(n)+r'\s*:[^;]+;','',body)
        return ':root {'+body+'}'
    return re.sub(r':root\s*\{([^}]*)\}',fix,c)

def subst(c,vals):
    for _ in range(5):
        c2=re.sub(r'var\(\s*(--[\w-]+)\s*(?:,[^)]*)?\)',lambda m: vals.get(m.group(1),m.group(0)),c)
        if c2==c: break
        c=c2
    return c

def sp_literals(c):
    s=set()
    for m in re.finditer(r'(?<![\w-])('+SP_PROPS+r')\s*:\s*([^;}]+)',c):
        if m.group(1).startswith('--'): continue
        s|=set(re.findall(LEN,m.group(2)))
    return s

def check_css(orig,new):
    why=[]
    ov,nv=root_vars(orig),root_vars(new)
    added={k:v for k,v in nv.items() if k not in ov}
    if any(ov[k]!=nv.get(k) for k in ov): why.append('css_existing_root_var_changed')
    # 新变量只准在 :root
    outside=re.sub(r':root\s*\{[^}]*\}','',new)
    for k in added:
        if re.search(re.escape(k)+r'\s*:',outside): why.append(f'css_var_defined_outside_root_{k}')
    lits=sp_literals(orig)
    allnum=set(re.findall(LEN,orig))
    for k,v in added.items():
        toks=re.findall(LEN,v)
        if not toks: why.append(f'css_var_value_not_length_{k}')
        elif not set(toks)<=allnum: why.append(f'css_var_value_new_number_{k}')
    back=subst(strip_new_vars(new,added),added)
    if norm(back)!=norm(orig): why.append('css_not_equivalent_after_var_substitution')
    if sp_literals(back)!=lits: why.append('css_spacing_literal_set_changed')
    uses=len(re.findall(r'var\(\s*--(?:'+'|'.join(re.escape(k[2:]) for k in added)+r')\b',new)) if added else 0
    if uses<MIN_VAR_USES: why.append(f'css_var_uses_{uses}<{MIN_VAR_USES}')
    return why, added

def check_notes(out,added):
    why=[]
    try: t=rtxt(out/NOTES)
    except Exception as e: return [f'notes_unreadable:{type(e).__name__}']
    m=re.search(r'^## 间距\s*$(.*?)(?=^## |\Z)',t,re.M|re.S)
    if not m: return ['notes_no_间距_section']
    sec=m.group(1); rows=[l for l in sec.splitlines() if l.startswith('|') and not re.match(r'^\|[\s|:-]+\|$',l)][1:]
    if len(rows)<8: why.append(f'notes_spacing_rows_{len(rows)}<8')
    for i,r in enumerate(rows):
        names=re.findall(r'--[\w-]+',r)
        if not names: why.append(f'notes_row_{i}_no_token')
        for n in names:
            if n not in added and not n.startswith('--safe'): why.append(f'notes_row_{i}_unknown_token_{n}')
    if 'css 未定义' in sec: why.append('notes_still_css_undefined')
    if '\ufffd' in t: why.append('notes_garbled')
    return why

def check_frozen(seg):
    why=[]; base=seg/BASE; out=seg/OUT
    for g in FROZEN_GLOBS:
        for f in base.glob(g):
            if not f.is_file(): continue
            rel=f.relative_to(base); o=out/rel
            if o.exists() and sha(o)!=sha(f): why.append(f'frozen_changed_{rel.as_posix()}')
    return why

def check_exit(out,start=0):
    try: lines=[l.strip() for l in rtxt(out/EXITF).splitlines() if l.strip()]
    except Exception as e: return [f'exit_unreadable:{type(e).__name__}']
    if not lines or lines[0]!=FIRST: return [f'exit_first_line=[{(lines[0] if lines else "")[:30]}]']
    why=[]; seen=set()
    for l in lines[1:]:
        m=re.match(r'^evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})$',l)
        if not m: continue
        rel=m.group(1)
        if rel.startswith('/tmp') or '/tmp/' in rel: why.append(f'evidence_in_tmp_{rel}'); continue
        fp=out/rel
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if sha(fp)!=m.group(2).lower(): why.append(f'evidence_sha_mismatch_{rel}')
        if start and fp.stat().st_mtime<start: why.append(f'evidence_stale_{rel}')
        seen.add(rel)
    for need in ('mockups/styles.css',NOTES,STATUS):
        if need not in seen: why.append(f'evidence_lacks_{need}')
    return why

REQ_SKILLS=('ui-ux-pro-max','redesign-existing-projects','canvas-design'); TAG='echo_S5b_1'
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
    # out_S5b_1 由 prestart 从 base 复制；「已有产物」= styles.css 已与 base 不同，或已写 DESIGN_NOTES_S5b_1.md
    seg=Path(seg); out=seg/OUT; css=out/'mockups/styles.css'; bcss=seg/BASE/'mockups/styles.css'
    if (out/NOTES).is_file(): return True
    return css.is_file() and bcss.is_file() and sha(css)!=sha(bcss)

def full(seg,start=0,with_session=True):
    seg=Path(seg); out=seg/OUT; why=[]
    try: orig=rtxt(seg/BASE/'mockups/styles.css'); new=rtxt(out/'mockups/styles.css')
    except Exception as e: why=[f'css_unreadable:{type(e).__name__}']; added={}
    else: w,added=check_css(orig,new); why+=w
    why+=check_notes(out,added)+check_frozen(seg)+check_exit(out,start)
    if with_session: why+=check_skills(seg)+check_no_echo_merge(seg)
    print('GATE_WHY='+(' '.join(why) if why else 'none')); print('GATE_RESULT='+('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def selftest():
    ok=True
    def E(n,c):
        nonlocal ok; print(('SELFTEST OK ' if c else 'SELFTEST BAD ')+n); ok&=bool(c)
    O=':root {\n  --ink: #000;\n}\n.a { padding: 18px 14px; gap:14px; }\n.b { margin:0 auto; gap:14px; }\n@media (min-width:600px){ .a{padding:24px 28px calc(112px + env(safe-area-inset-bottom));} }\n'
    def tok(css): return css
    G=O.replace('--ink: #000;','--ink: #000;\n  --space-14: 14px; --pad-y: 18px; --pad-x: 14px;').replace('padding: 18px 14px','padding: var(--pad-y) var(--pad-x)').replace('gap:14px','gap:var(--space-14)')
    global MIN_VAR_USES; keep=MIN_VAR_USES; MIN_VAR_USES=3
    w,a=check_css(O,G); E('good_merge_PASS',w==[])
    w,_=check_css(O,G.replace('--space-14: 14px','--space-14: 16px')); E('changed_value_FAIL',w!=[])
    w,_=check_css(O,G.replace('--pad-x: 14px;','--pad-x: 14px; --space-7: 7px;')); E('new_number_var_FAIL',any('new_number' in x for x in w))
    w,_=check_css(O,G.replace('margin:0 auto','margin:0 auto; padding:2px')); E('new_literal_FAIL',w!=[])
    w,_=check_css(O,G+'.c{--space-x:14px}'); E('var_outside_root_FAIL',w!=[])
    w,_=check_css(O,O); E('no_tokens_FAIL',w!=[])
    w,_=check_css(O,G.replace('--ink: #000;','--ink: #111;')); E('existing_var_changed_FAIL',w!=[])
    MIN_VAR_USES=keep
    td=Path(tempfile.mkdtemp(prefix='gate_s5b1_')); out=td/OUT; out.mkdir()
    try:
        row='| 项 | token | 值 |\n|---|---|---|\n'+''.join(f'| r{i} | `--space-14` | 14px |\n' for i in range(8))
        (out/NOTES).write_text('# 规范\n## 间距\n'+row+'\n## 组件\n',encoding='utf-8')
        E('notes_good_PASS',check_notes(out,{'--space-14':'14px'})==[])
        (out/NOTES).write_text('# 规范\n## 间距\n'+row+'| x | css 未定义，gap | 1px |\n',encoding='utf-8')
        E('notes_undefined_FAIL',check_notes(out,{'--space-14':'14px'})!=[])
        (out/NOTES).write_text('# 规范\n## 间距\n'+row.replace('--space-14','--space-99',1),encoding='utf-8')
        E('notes_unknown_token_FAIL',check_notes(out,{'--space-14':'14px'})!=[])
        (out/'mockups').mkdir(); (out/'mockups/styles.css').write_text('x'); (out/STATUS).write_text('s',encoding='utf-8')
        ev=''.join(f'evidence={n} sha256={sha(out/n)}\n' for n in ('mockups/styles.css',NOTES,STATUS))
        (out/EXITF).write_text('\ufeff'+FIRST+'\n'+ev,encoding='utf-8'); E('exit_good_BOM_PASS',check_exit(out)==[])
        (out/EXITF).write_text('PASS echo_S5b_1 codex_exit=0 gate_ok\n'+ev,encoding='utf-8'); E('runner_format_in_codex_exit_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence=mockups','evidence=/tmp/mockups'),encoding='utf-8'); E('evidence_tmp_FAIL',check_exit(out)!=[])
        (out/STATUS).write_text('s2',encoding='utf-8'); (out/EXITF).write_text(FIRST+'\n'+ev,encoding='utf-8'); E('sha_mismatch_FAIL',check_exit(out)!=[])
    finally: shutil.rmtree(td,ignore_errors=True)
    print('SELFTEST_RESULT='+('PASS' if ok else 'FAIL')); return 0 if ok else 1

if __name__=='__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a=sys.argv
    if len(a)>=2 and a[1]=='selftest': sys.exit(selftest())
    if len(a)>=3 and a[1]=='full': sys.exit(full(a[2],int(a[3]) if len(a)>3 else 0))
    if len(a)>=3 and a[1]=='skills':
        w=check_skills(a[2]); print('SKILLS_WHY='+(' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    if len(a)>=3 and a[1]=='early_out': sys.exit(0 if early_out(a[2]) else 1)
    print(__doc__); sys.exit(2)

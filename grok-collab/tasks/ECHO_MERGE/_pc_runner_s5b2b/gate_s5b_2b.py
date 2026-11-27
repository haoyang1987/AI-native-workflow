# -*- coding: utf-8 -*-
"""ECHO_MERGE S5b-2b 门禁（从 gate_s5b_2.py f130539e… 裁出 2b 范围：测量表+7 张截图；站点代码与 2a 包冻结；阈值不变）。读文本一律 utf-8-sig。
用法：gate_s5b_2b.py selftest | full <SEG> [<start_epoch>] | skills <SEG> | early_out <SEG> | zipcheck <ZIP>
SEG 下：base/s5b2a/out_S5b_2a/（S5b-2a PASS zip 7664379e… 解包，只读）、base/s4d/（只取 dist/s4*/comics webp 供测试）、base/s5b1/out_S5b_1/（画板来源）、out_S5b_2b/（产物）。
 A css：src/app/styles.css 仍含 S5b-1 全部 --space-*、var ≥20、600/1024 断点（src 冻结，等同 2a）。
 B 冻结＝base/s5b2a：content/** out/** src/** schema/** 已有 tests、scripts/build_s5b2a.mjs、dist/ECHO_MERGE_S5b2a_v0.1.html。
 C dist/ECHO_MERGE_S5b2a_v0.1.html 存在无外链；out 无 pdf/materials_purchased；webp 仅限与 base/s4d 相同的 dist/s4*/comics/。
 D 截图：7 张 s5b2b_*.png 尺寸＝视口；shots/s5b2b_shots.json passed=true、pageErrors=[]、每张 answerHiddenBefore=true。
 E 测量表 SPACING_MEASURE_S5b2b.md：表头固定、≥1 行、含底栏高度、每行 px 值 + 是/否、画板来源文件存在。
 F node --test：基线通过项无回退、新增失败为 0。
 G 会话 jsonl：三设计 Skill 有读取；`Codex/echo_merge` 0 次。
 H Codex flag 首行 `S5b-2b PASS` + evidence（runner 重算 SHA、mtime 晚于会话开始、不在 /tmp）；STATUS 含 S5b-3、无乱码。
 Z zipcheck：zip 无 pdf/webp/materials、含测量表、dist html 无外链。
"""
import sys, re, json, hashlib, shutil, tempfile, struct, subprocess, zipfile
from pathlib import Path
OUT='out_S5b_2b'; B4='base/s5b2a/out_S5b_2a'; B4D='base/s4d'; B5='base/s5b1/out_S5b_1'; FIRST='S5b-2b PASS'; TAG='echo_S5b2b'
STATUS='STATUS_ECHO_MERGE_S5b2b.md'; EXITF='EXIT_ECHO_MERGE_S5b2b.flag'; MEAS='SPACING_MEASURE_S5b2b.md'
CSS='src/app/styles.css'; HTML='dist/ECHO_MERGE_S5b2a_v0.1.html'; SJ='shots/s5b2b_shots.json'
SHOTS={'s5b2b_phone_typing.png':(390,844),'s5b2b_phone_judged.png':(390,844),'s5b2b_phone_complete.png':(390,844),
 's5b2b_phone_card_before.png':(390,844),'s5b2b_ipad_portrait.png':(820,1180),'s5b2b_ipad_landscape.png':(1180,820),'s5b2b_1440_desktop.png':(1440,900)}
NEED_EV=(MEAS,SJ,'shots/s5b2b_1440_desktop.png','shots/s5b2b_ipad_portrait.png','shots/s5b2b_ipad_landscape.png',STATUS)
FROZEN=('content/**/*','out/**/*','src/**/*','schema/**/*','tests/*.test.mjs','scripts/build_s5b2a.mjs','dist/ECHO_MERGE_S5b2a_v0.1.html')
MIN_VAR_USES=20
BASELINE='runner/logs/node_baseline_S5b2b.tap'
HEADER=['项','画板来源','测量值','是否已应用']

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def root_vars(c):
    v={}
    for m in re.finditer(r':root\s*\{([^}]*)\}',c):
        for d in re.finditer(r'(--[\w-]+)\s*:\s*([^;]+);',m.group(1)): v[d.group(1)]=d.group(2).strip()
    return v

def check_css(s5b1,new):
    why=[]; want={k:v for k,v in root_vars(s5b1).items() if k.startswith('--space-')}; have=root_vars(new)
    if not want: why.append('s5b1_no_space_tokens')
    for k,v in want.items():
        if k not in have: why.append(f'css_missing_{k}')
        elif have[k]!=v: why.append(f'css_value_changed_{k}')
    uses=len(re.findall(r'var\(\s*--space-',new))
    if uses<MIN_VAR_USES: why.append(f'css_space_var_uses_{uses}<{MIN_VAR_USES}')
    for bp in ('600px','1024px'):
        if not re.search(r'min-width\s*:\s*'+bp,new): why.append(f'css_no_breakpoint_{bp}')
    return why

EXT=[r'(?:src|href|action|poster)\s*=\s*\\?["\']?\s*(?:https?:)?//',r'url\(\s*\\?["\']?\s*(?:https?:)?//',r'@import',r'file:///',r'https?://(?!www\.w3\.org/)']
def ext_links(t): return [p for p in EXT if re.search(p,t,re.I)]

def check_dist(seg):
    out=seg/OUT; why=[]; h=out/HTML
    if not h.is_file(): return ['dist_html_missing']
    t=h.read_bytes().decode('utf-8','replace')
    for p in ext_links(t): why.append(f'dist_external_link[{p[:18]}]')
    for f in out.rglob('*'):
        if not f.is_file(): continue
        rel=f.relative_to(out).as_posix()
        if 'materials_purchased' in rel: why.append(f'materials_in_out_{rel}')
        if rel.lower().endswith('.pdf'): why.append(f'pdf_in_out_{rel}')
        if rel.lower().endswith('.webp'):
            b=seg/B4D/rel
            if not re.match(r'dist/s4[^/]*/comics/[^/]+\.webp$',rel,re.I) or not b.is_file() or sha(b)!=sha(f): why.append(f'webp_new_or_changed_{rel}')
    return why

def check_frozen(seg):
    why=[]; base=seg/B4; out=seg/OUT
    for g in FROZEN:
        for f in base.glob(g):
            if not f.is_file(): continue
            rel=f.relative_to(base).as_posix(); o=out/rel
            if not o.is_file(): why.append(f'frozen_missing_{rel}')
            elif sha(o)!=sha(f): why.append(f'frozen_changed_{rel}')
    return why

def png_size(p):
    b=Path(p).read_bytes()[:24]
    if b[:8]!=b'\x89PNG\r\n\x1a\n': return None
    return struct.unpack('>II',b[16:24])

def check_shots(out):
    why=[]
    try: j=json.loads(rtxt(out/SJ))
    except Exception as e: return [f'shots_json_unreadable:{type(e).__name__}']
    if j.get('passed') is not True: why.append('shots_passed_not_true')
    if j.get('pageErrors')!=[]: why.append('shots_pageErrors_nonempty')
    lst=j.get('screenshots') or j.get('shots') or []
    idx={}
    for e in lst:
        if isinstance(e,dict) and e.get('file'): idx[Path(str(e['file'])).name]=e
    for n,(w,h) in SHOTS.items():
        p=out/'shots'/n
        if not p.is_file(): why.append(f'shot_missing_{n}'); continue
        sz=png_size(p)
        if sz!=(w,h): why.append(f'shot_size_{n}_{sz}!=({w},{h})')
        e=idx.get(n)
        if not e: why.append(f'shot_not_in_json_{n}')
        elif e.get('answerHiddenBefore') is not True: why.append(f'shot_answer_not_hidden_{n}')
    return why

def check_measure(seg):
    out=seg/OUT; why=[]
    try: t=rtxt(out/MEAS)
    except Exception as e: return [f'measure_unreadable:{type(e).__name__}']
    if '\ufffd' in t: why.append('measure_garbled')
    lines=[l.strip() for l in t.splitlines() if l.strip().startswith('|')]
    cells=lambda l:[c.strip() for c in l.strip().strip('|').split('|')]
    hi=next((i for i,l in enumerate(lines) if cells(l)==HEADER),None)
    if hi is None: return why+['measure_header_mismatch']
    rows=[cells(l) for l in lines[hi+1:] if not re.match(r'^\|[\s|:-]+\|$',l)]
    if not rows: why.append('measure_no_rows')
    if not any('底栏高度' in r[0] for r in rows if r): why.append('measure_no_底栏高度')
    for i,r in enumerate(rows):
        if len(r)!=4: why.append(f'measure_row_{i}_cols_{len(r)}'); continue
        if not re.search(r'\d+(?:\.\d+)?\s*px',r[2]): why.append(f'measure_row_{i}_no_px')
        if not re.match(r'^(是|否)',r[3]): why.append(f'measure_row_{i}_applied_not_是否')
        toks=re.findall(r'[\w./-]+\.(?:png|html)',r[1])
        ok=False
        for tk in toks:
            tk=tk.lstrip('./'); tk2=re.sub(r'^(?:base/s5b1/)?(?:out_S5b_1/)?','',tk)
            if (seg/B5/tk2).is_file() or (seg/tk).is_file(): ok=True
        if not ok: why.append(f'measure_row_{i}_source_missing')
    return why

def tap(text):
    r={}
    for l in text.splitlines():
        m=re.match(r'^(not ok|ok) \d+ - (.+?)(?:\s+#.*)?$',l)
        if m: r[m.group(2)]=(m.group(1)=='ok')
    return r

def check_tests(seg,run=True,after_text=None):
    try: base=tap(rtxt(seg/BASELINE))
    except Exception as e: return [f'node_baseline_missing:{type(e).__name__}']
    if not base: return ['node_baseline_empty']
    if after_text is None:
        try: p=subprocess.run(['node','--test','--test-reporter=tap','tests/**/*.test.mjs'],cwd=str(seg/OUT),capture_output=True,timeout=900)
        except Exception as e: return [f'node_run_error:{type(e).__name__}']
        after_text=p.stdout.decode('utf-8','replace')
        try: (seg/'runner'/'logs'/'node_after_S5b2b.tap').write_text(after_text,encoding='utf-8')
        except Exception: pass
    after=tap(after_text); why=[]
    for n,ok in base.items():
        if ok and not after.get(n): why.append(f'node_regressed[{n[:40]}]')
    for n,ok in after.items():
        if not ok and n not in base: why.append(f'node_new_fail[{n[:40]}]')
    print(f'NODE baseline_pass={sum(base.values())}/{len(base)} after_pass={sum(after.values())}/{len(after)}')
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
    for need in NEED_EV:
        if need not in seen: why.append(f'evidence_lacks_{need}')
    return why

def check_status(out):
    try: t=rtxt(out/STATUS)
    except Exception as e: return [f'status_unreadable:{type(e).__name__}']
    why=[]
    if 'S5b-3' not in t: why.append('status_no_S5b-3')
    if '\ufffd' in t: why.append('status_garbled')
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('status_not_chinese')
    return why

REQ_SKILLS=('ui-ux-pro-max','redesign-existing-projects','canvas-design')
def find_jsonl(seg):
    sf=Path(seg)/'runner'/'logs'/f'session_{TAG}.txt'
    try: sid=sf.read_text(encoding='utf-8-sig').strip()
    except Exception: return None,None
    if not sid: return None,None
    hits=list((Path.home()/'.codex'/'sessions').rglob(f'*{sid}*.jsonl'))
    return sid,(hits[0] if hits else None)
def tool_blobs(jl):
    for line in jl.read_text(encoding='utf-8',errors='replace').splitlines():
        try: o=json.loads(line)
        except Exception: continue
        pl=o.get('payload') or {}
        if o.get('type')!='response_item' or pl.get('type') not in ('function_call','custom_tool_call','local_shell_call'): continue
        yield json.dumps(pl,ensure_ascii=False).replace('\\\\\\\\','/').replace('\\\\','/')
def check_skills(seg):
    sid,jl=find_jsonl(seg)
    if not sid: print('SKILL session_file_missing'); return ['skill_session_missing']
    if not jl: print(f'SKILL jsonl_missing sid={sid}'); return ['skill_jsonl_missing']
    found={k:0 for k in REQ_SKILLS}
    for b in tool_blobs(jl):
        for k in REQ_SKILLS:
            if re.search(r'skills/+'+re.escape(k)+r'/+SKILL\.md',b,re.I): found[k]+=1
    print(f'SKILL jsonl={jl} loads={found}')
    return [f'skill_not_loaded_{k}' for k,v in found.items() if v==0]
def check_no_echo_merge(seg):
    sid,jl=find_jsonl(seg)
    if not jl: return ['no_jsonl_for_echo_merge_check']
    n=sum(1 for b in tool_blobs(jl) if re.search(r'Codex/+echo_merge',b,re.I))
    print(f'ECHO_MERGE_REFS={n}')
    return [f'touched_echo_merge_path_{n}'] if n else []

def early_out(seg):
    seg=Path(seg); out=seg/OUT
    return (out/MEAS).is_file() or (out/SJ).is_file() or (out/EXITF).is_file()

def zipcheck(zp):
    why=[]
    with zipfile.ZipFile(zp) as z:
        for n in z.namelist():
            if n.lower().endswith(('.pdf','.webp')): why.append(f'zip_has_{n}')
            if 'materials_purchased' in n: why.append(f'zip_materials_{n}')
            if n.endswith(HTML):
                for p in ext_links(z.read(n).decode('utf-8','replace')): why.append(f'zip_html_external[{p[:18]}]')
        if not any(n.endswith(MEAS) for n in z.namelist()): why.append('zip_lacks_measure')
    return why

def full(seg,start=0,with_session=True):
    seg=Path(seg); out=seg/OUT; why=[]
    try: why+=check_css(rtxt(seg/B5/'mockups/styles.css'),rtxt(out/CSS))
    except Exception as e: why.append(f'css_unreadable:{type(e).__name__}')
    why+=check_frozen(seg)+check_dist(seg)+check_shots(out)+check_measure(seg)+check_tests(seg)+check_status(out)+check_exit(out,start)
    if with_session: why+=check_skills(seg)+check_no_echo_merge(seg)
    print('GATE_WHY='+(' '.join(why) if why else 'none')); print('GATE_RESULT='+('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def selftest():
    ok=True
    def E(n,c):
        nonlocal ok; print(('SELFTEST OK ' if c else 'SELFTEST BAD ')+n); ok&=bool(c)
    global MIN_VAR_USES; keep=MIN_VAR_USES; MIN_VAR_USES=2
    S=':root{--ink:#000;--space-8: 8px;--space-12: 12px;}\n'
    G=':root{--space-8: 8px;--space-12: 12px;--nav-h: 64px;}\n.a{gap:var(--space-8);padding:var(--space-12)}@media (min-width: 600px){}@media (min-width:1024px){}'
    E('css_good_PASS',check_css(S,G)==[])
    E('css_value_changed_FAIL',check_css(S,G.replace('--space-12: 12px','--space-12: 14px'))!=[])
    E('css_missing_token_FAIL',check_css(S,G.replace('--space-8: 8px;',''))!=[])
    E('css_no_1024_FAIL',check_css(S,G.replace('1024px','1000px'))!=[])
    MIN_VAR_USES=keep
    E('ext_http_FAIL',ext_links('<img src="https://x.com/a.png">')!=[])
    E('ext_protorel_FAIL',ext_links('<script src="//cdn.x/a.js">')!=[])
    E('ext_file_FAIL',ext_links('url(file:///C:/a.png)')!=[])
    E('ext_svgns_PASS',ext_links('<svg xmlns="http://www.w3.org/2000/svg"></svg><img src="../a.webp">')==[])
    bt='ok 1 - A\nnot ok 2 - B\nok 3 - C\n'
    td=Path(tempfile.mkdtemp(prefix='gate_s5b2_')); seg=td; out=seg/OUT
    try:
        (seg/'runner/logs').mkdir(parents=True); (seg/BASELINE).write_text(bt,encoding='utf-8')
        E('node_same_PASS',check_tests(seg,after_text=bt)==[])
        E('node_fixed_PASS',check_tests(seg,after_text=bt.replace('not ok 2','ok 2'))==[])
        E('node_regress_FAIL',check_tests(seg,after_text=bt.replace('ok 3 - C','not ok 3 - C'))!=[])
        E('node_newfail_FAIL',check_tests(seg,after_text=bt+'not ok 4 - D\n')!=[])
        (seg/B5/'frames/phone').mkdir(parents=True); (seg/B5/'frames/phone/home.png').write_bytes(b'x')
        out.mkdir(); hdr='| 项 | 画板来源 | 测量值 | 是否已应用 |\n|---|---|---|---|\n'
        (out/MEAS).write_text(hdr+'| 底栏高度 | frames/phone/home.png | 64px | 是（--nav-h） |\n',encoding='utf-8')
        E('measure_good_PASS',check_measure(seg)==[])
        (out/MEAS).write_text(hdr+'| 底栏高度 | frames/phone/home.png | 约六十 | 是 |\n',encoding='utf-8'); E('measure_no_px_FAIL',check_measure(seg)!=[])
        (out/MEAS).write_text(hdr+'| 底栏高度 | frames/phone/nope.png | 64px | 是 |\n',encoding='utf-8'); E('measure_src_missing_FAIL',check_measure(seg)!=[])
        (out/MEAS).write_text(hdr+'| 卡片内距 | frames/phone/home.png | 64px | 是 |\n',encoding='utf-8'); E('measure_no_navh_FAIL',check_measure(seg)!=[])
        (out/MEAS).write_text('| 项 | 来源 | 值 | 应用 |\n|---|---|---|---|\n| 底栏高度 | frames/phone/home.png | 64px | 是 |\n',encoding='utf-8'); E('measure_header_FAIL',check_measure(seg)!=[])
        (out/'shots').mkdir()
        def png(w,h): return b'\x89PNG\r\n\x1a\n'+b'\x00\x00\x00\x0dIHDR'+struct.pack('>II',w,h)+b'\x08\x02\x00\x00\x00'
        for n,(w,h) in SHOTS.items(): (out/'shots'/n).write_bytes(png(w,h))
        j={'passed':True,'pageErrors':[],'screenshots':[{'file':'shots/'+n,'width':w,'height':h,'answerHiddenBefore':True} for n,(w,h) in SHOTS.items()]}
        (out/SJ).write_text(json.dumps(j),encoding='utf-8'); E('shots_good_PASS',check_shots(out)==[])
        (out/'shots/s5b2b_1440_desktop.png').write_bytes(png(1280,900)); E('shots_1440_size_FAIL',check_shots(out)!=[])
        (out/'shots/s5b2b_1440_desktop.png').write_bytes(png(1440,900))
        j['screenshots'][0]['answerHiddenBefore']=False; (out/SJ).write_text(json.dumps(j),encoding='utf-8'); E('shots_answer_shown_FAIL',check_shots(out)!=[])
        (out/'shots/s5b2b_1440_desktop.png').unlink(); E('shots_1440_missing_FAIL',check_shots(out)!=[])
        for f in NEED_EV:
            p=out/f; p.parent.mkdir(parents=True,exist_ok=True)
            if not p.exists(): p.write_text('S5b-3 中文',encoding='utf-8')
        ev=''.join(f'evidence={n} sha256={sha(out/n)}\n' for n in NEED_EV)
        (out/EXITF).write_text('\ufeff'+FIRST+'\n'+ev,encoding='utf-8'); E('exit_good_BOM_PASS',check_exit(out)==[])
        (out/EXITF).write_text('PASS echo_S5b2 codex_exit=0 gate_ok\n'+ev,encoding='utf-8'); E('runner_format_in_codex_exit_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence=SPACING','evidence=/tmp/SPACING'),encoding='utf-8'); E('evidence_tmp_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace(f'evidence={SJ} ','evidence=x '),encoding='utf-8'); E('evidence_lacks_FAIL',check_exit(out)!=[])
        (out/STATUS).write_text('S5b-3 中文 改',encoding='utf-8'); (out/EXITF).write_text(FIRST+'\n'+ev,encoding='utf-8'); E('sha_mismatch_FAIL',check_exit(out)!=[])
        E('status_good_PASS',check_status(out)==[])
        (out/STATUS).write_text('中文 无切分',encoding='utf-8'); E('status_no_s5b3_FAIL',check_status(out)!=[])
        zp=td/'z.zip'
        with zipfile.ZipFile(zp,'w') as z: z.writestr('out_S5b_2b/'+MEAS,'x'); z.writestr('out_S5b_2b/dist/s4/comics/a.webp','x')
        E('zip_webp_FAIL',zipcheck(zp)!=[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr('out_S5b_2b/'+MEAS,'x'); z.writestr('out_S5b_2b/'+HTML,'<a href="https://e.com">')
        E('zip_extlink_FAIL',zipcheck(zp)!=[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr('out_S5b_2b/'+MEAS,'x'); z.writestr('out_S5b_2b/'+HTML,'<html></html>')
        E('zip_good_PASS',zipcheck(zp)==[])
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
    if len(a)>=3 and a[1]=='zipcheck':
        w=zipcheck(a[2]); print('ZIPCHECK_WHY='+(' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    print(__doc__); sys.exit(2)

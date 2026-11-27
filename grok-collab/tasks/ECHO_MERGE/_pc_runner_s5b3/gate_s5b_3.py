# -*- coding: utf-8 -*-
"""ECHO_MERGE S5b-3 门禁（从 gate_s5b_2a/2b 派生：侧栏高度落 css + 单独完成页；阈值不放宽）。读文本一律 utf-8-sig。
用法：gate_s5b_3.py selftest | full <SEG> [<start_epoch>] | skills <SEG> | early_out <SEG> | zipcheck <ZIP>
SEG 下：base/s5b2b/（S5b-2b PASS zip ac6c326c… 解包，只读）、out_S5b_3/（产物）。
 A css：种子 --space-* 名值保持；var ≥20；600/1024 断点仍在；底栏/侧栏高度 68/70/772/852 落入对应媒体查询；≥1024 侧栏不得再用 100vh。
 B 冻结＝base/s5b2b：content/** out/** src/core/** src/vendor/** schema/** 已有 tests。
 C dist/ECHO_MERGE_S5b3_v0.1.html 存在无外链；不覆盖旧 2a 包；out 无 pdf/materials_purchased；不新增 webp。
 D 单独完成页：源码含 pack_complete 或独立 #/complete 路由；截图 shots/s5b3_phone_complete.png 尺寸 390×844。
 E node --test：基线通过项无回退、新增失败为 0。
 F 会话 jsonl：三设计 Skill 有读取；`Codex/echo_merge` 0 次。
 H Codex flag 首行 `S5b-3 PASS` + evidence（styles.css、完成页相关文件、新 dist、STATUS、完成页截图）；STATUS 中文无乱码。
 Z zipcheck：zip 无 pdf/webp/materials、含新 dist、html 无外链。
"""
import sys, re, json, hashlib, shutil, tempfile, struct, subprocess, zipfile
from pathlib import Path
OUT='out_S5b_3'; B4='base/s5b2b'; FIRST='S5b-3 PASS'; TAG='echo_S5b3'
STATUS='STATUS_ECHO_MERGE_S5b3.md'; EXITF='EXIT_ECHO_MERGE_S5b3.flag'
CSS='src/app/styles.css'; HTML='dist/ECHO_MERGE_S5b3_v0.1.html'; OLDHTML='dist/ECHO_MERGE_S5b2a_v0.1.html'
SHOT='shots/s5b3_phone_complete.png'; SHOT_WH=(390,844)
NEED_EV=(CSS,HTML,STATUS,SHOT)
FROZEN=('content/**/*','out/**/*','src/core/**/*','src/vendor/**/*','schema/**/*','tests/*.test.mjs')
MIN_VAR_USES=20
BASELINE='runner/logs/node_baseline_S5b3.tap'
OLD_CSS_SHA='8115a4f867b30f8f4c6d9bfb3ec6adc86a96ab01cf57f5521a1239f83d8827a4'
OLD_HTML_SHA='216a69521c6e45df6efb1278b22618a13bb96445f4dd2cd9817bffe121c1e4e8'

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def root_vars(c):
    v={}
    for m in re.finditer(r':root\s*\{([^}]*)\}',c):
        for d in re.finditer(r'(--[\w-]+)\s*:\s*([^;]+);',m.group(1)): v[d.group(1)]=d.group(2).strip()
    return v

def extract_medias(css):
    """Return list of (min_width_or_None, block_text). base = no @media min-width."""
    blocks=[]
    i=0; n=len(css)
    while True:
        m=re.search(r'@media[^{]*\{', css[i:])
        if not m:
            blocks.append((None, css[i:])); break
        abs0=i+m.start(); head=m.group(0)
        # text before this media (only first time as extra base if i==0 handled)
        if abs0>i: blocks.append((None, css[i:abs0]))
        brace=i+m.end()-1; depth=0; j=brace
        while j<n:
            if css[j]=='{': depth+=1
            elif css[j]=='}':
                depth-=1
                if depth==0:
                    body=css[brace+1:j]
                    mw=re.search(r'min-width\s*:\s*(\d+)px', head)
                    blocks.append((int(mw.group(1)) if mw else None, body))
                    i=j+1; break
            j+=1
        else:
            blocks.append((None, css[abs0:])); break
    return blocks

def nav_height_in(text):
    # .bottom-nav { ... height: Npx ... } possibly nested-ish; take height decls inside a .bottom-nav rule
    vals=[]
    for m in re.finditer(r'\.bottom-nav\s*\{([^}]*)\}', text):
        for h in re.finditer(r'(?<!min-)(?<!max-)height\s*:\s*([^;]+);', m.group(1)):
            vals.append(h.group(1).strip())
    return vals

def check_css(seed, new):
    why=[]; want={k:v for k,v in root_vars(seed).items() if k.startswith('--space-')}; have=root_vars(new)
    if not want: why.append('seed_no_space_tokens')
    for k,v in want.items():
        if k not in have: why.append(f'css_missing_{k}')
        elif have[k]!=v: why.append(f'css_value_changed_{k}')
    uses=len(re.findall(r'var\(\s*--space-',new))
    if uses<MIN_VAR_USES: why.append(f'css_space_var_uses_{uses}<{MIN_VAR_USES}')
    for bp in ('600px','1024px'):
        if not re.search(r'min-width\s*:\s*'+bp,new): why.append(f'css_no_breakpoint_{bp}')
    # heights by media
    grouped={None:[],600:[],1024:[],1440:[]}
    for mw, body in extract_medias(new):
        hs=nav_height_in(body)
        if mw is None: grouped[None].extend(hs)
        elif mw in grouped: grouped[mw].extend(hs)
        elif mw>=1440: grouped[1440].extend(hs)
        elif mw>=1024: grouped[1024].extend(hs)
        elif mw>=600: grouped[600].extend(hs)
    def has_px(lst, px):
        return any(re.fullmatch(rf'{px}\s*px', x.replace(' ','')) or x.replace(' ','')==f'{px}px' for x in lst)
    if not has_px(grouped[None], 68): why.append('css_nav_h_390_not_68')
    if not has_px(grouped[600], 70): why.append('css_nav_h_820_not_70')
    if not has_px(grouped[1024], 772): why.append('css_sidebar_h_1180_not_772')
    if not has_px(grouped[1440], 852): why.append('css_sidebar_h_1440_not_852')
    if any(re.search(r'100vh', x) for x in grouped[1024]+grouped[1440]): why.append('css_sidebar_still_100vh')
    return why

EXT=[r'(?:src|href|action|poster)\s*=\s*\\?["\']?\s*(?:https?:)?//',r'url\(\s*\\?["\']?\s*(?:https?:)?//',r'@import',r'file:///',r'https?://(?!www\.w3\.org/)']
def ext_links(t): return [p for p in EXT if re.search(p,t,re.I)]

def check_dist(seg):
    out=seg/OUT; why=[]; h=out/HTML
    if not h.is_file(): return ['dist_html_missing']
    t=h.read_bytes().decode('utf-8','replace')
    for p in ext_links(t): why.append(f'dist_external_link[{p[:18]}]')
    old=out/OLDHTML
    if old.is_file() and sha(old)!=OLD_HTML_SHA and not (seg/B4/OLDHTML).is_file():
        why.append('old_2a_html_overwritten')
    elif old.is_file() and (seg/B4/OLDHTML).is_file() and sha(old)!=sha(seg/B4/OLDHTML):
        why.append('old_2a_html_changed')
    seed_webp={(f.relative_to(seg/B4).as_posix()): sha(f) for f in (seg/B4).rglob('*.webp') if f.is_file()}
    for f in out.rglob('*'):
        if not f.is_file(): continue
        rel=f.relative_to(out).as_posix()
        if 'materials_purchased' in rel: why.append(f'materials_in_out_{rel}')
        if rel.lower().endswith('.pdf'): why.append(f'pdf_in_out_{rel}')
        if rel.lower().endswith('.webp'):
            if rel not in seed_webp or seed_webp[rel]!=sha(f):
                why.append(f'webp_new_or_changed_{rel}')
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

def check_complete(out):
    why=[]
    blobs=[]
    src=out/'src'/'app'
    if src.is_dir():
        for f in src.rglob('*'):
            if f.is_file() and f.suffix.lower() in ('.mjs','.js','.html'):
                try: blobs.append((f.relative_to(out).as_posix(), rtxt(f)))
                except Exception: pass
    text='\n'.join(t for _,t in blobs)
    if not re.search(r'pack_complete|#/?complete\b|data-view=["\'](?:pack[-_])?complete', text, re.I):
        why.append('no_complete_route')
    # dedicated page should mention stats; empty-state only is not enough
    if not re.search(r'准确率|用时|完成句子', text):
        why.append('complete_page_missing_stats')
    # empty-state 句包已完成 alone without pack_complete should already fail route check
    p=out/SHOT
    if not p.is_file(): why.append('shot_missing_s5b3_phone_complete.png')
    else:
        sz=png_size(p)
        if sz!=SHOT_WH: why.append(f'shot_size_s5b3_phone_complete_{sz}!={SHOT_WH}')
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
        try: (seg/'runner'/'logs'/'node_after_S5b3.tap').write_text(after_text,encoding='utf-8')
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
    if not any(('complete' in s.lower()) or s.endswith('views/render.mjs') or s.endswith('src/app/views/render.mjs') for s in seen):
        why.append('evidence_lacks_complete_file')
    return why

def check_status(out):
    try: t=rtxt(out/STATUS)
    except Exception as e: return [f'status_unreadable:{type(e).__name__}']
    why=[]
    if '\ufffd' in t: why.append('status_garbled')
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('status_not_chinese')
    if '完成页' not in t and 'pack_complete' not in t: why.append('status_no_complete_page')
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
    if (out/SHOT).is_file() or (out/HTML).is_file() or (out/EXITF).is_file() or (out/STATUS).is_file():
        return True
    css=out/CSS
    if css.is_file() and sha(css)!=OLD_CSS_SHA: return True
    return False

def zipcheck(zp):
    why=[]
    with zipfile.ZipFile(zp) as z:
        names=z.namelist()
        for n in names:
            if n.lower().endswith(('.pdf','.webp')): why.append(f'zip_has_{n}')
            if 'materials_purchased' in n: why.append(f'zip_materials_{n}')
            if n.endswith(HTML):
                for p in ext_links(z.read(n).decode('utf-8','replace')): why.append(f'zip_html_external[{p[:18]}]')
        if not any(n.endswith(HTML) for n in names): why.append('zip_lacks_dist_html')
        if not any(n.endswith(SHOT) or n.endswith('s5b3_phone_complete.png') for n in names): why.append('zip_lacks_complete_shot')
    return why

def full(seg,start=0,with_session=True):
    seg=Path(seg); out=seg/OUT; why=[]
    try: why+=check_css(rtxt(seg/B4/CSS), rtxt(out/CSS))
    except Exception as e: why.append(f'css_unreadable:{type(e).__name__}')
    why+=check_frozen(seg)+check_dist(seg)+check_complete(out)+check_tests(seg)+check_status(out)+check_exit(out,start)
    if with_session: why+=check_skills(seg)+check_no_echo_merge(seg)
    print('GATE_WHY='+(' '.join(why) if why else 'none')); print('GATE_RESULT='+('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def selftest():
    ok=True
    def E(n,c):
        nonlocal ok; print(('SELFTEST OK ' if c else 'SELFTEST BAD ')+n); ok&=bool(c)
    global MIN_VAR_USES; keep=MIN_VAR_USES; MIN_VAR_USES=2
    S=':root{--space-8: 8px;--space-12: 12px;}\n'
    G=(':root{--space-8: 8px;--space-12: 12px;}\n'
       '.a{gap:var(--space-8);padding:var(--space-12)}\n'
       '.bottom-nav { height: 68px; padding-bottom: 8px; }\n'
       '@media (min-width: 600px){ .bottom-nav { height: 70px; } }\n'
       '@media (min-width:1024px){ .bottom-nav { height: 772px; } }\n'
       '@media (min-width: 1440px){ .bottom-nav { height: 852px; } }\n')
    E('css_good_PASS',check_css(S,G)==[])
    E('css_value_changed_FAIL',check_css(S,G.replace('--space-12: 12px','--space-12: 14px'))!=[])
    E('css_missing_token_FAIL',check_css(S,G.replace('--space-8: 8px;',''))!=[])
    E('css_no_1024_FAIL',check_css(S,G.replace('1024px','1000px'))!=[])
    E('css_no_772_FAIL',check_css(S,G.replace('772px','100vh'))!=[])
    E('css_still_100vh_FAIL',check_css(S,G.replace('height: 772px','height: 100vh'))!=[])
    bad70=G.replace('height: 70px','min-height: 70vh')
    E('css_70vh_not_70px_FAIL',check_css(S,bad70)!=[])
    MIN_VAR_USES=keep
    E('ext_http_FAIL',ext_links('<img src="https://x.com/a.png">')!=[])
    E('ext_protorel_FAIL',ext_links('<script src="//cdn.x/a.js">')!=[])
    E('ext_file_FAIL',ext_links('url(file:///C:/a.png)')!=[])
    E('ext_svgns_PASS',ext_links('<svg xmlns="http://www.w3.org/2000/svg"></svg><img src="../a.webp">')==[])
    bt='ok 1 - A\nnot ok 2 - B\nok 3 - C\n'
    td=Path(tempfile.mkdtemp(prefix='gate_s5b3_')); seg=td; out=seg/OUT
    try:
        (seg/'runner/logs').mkdir(parents=True); (seg/BASELINE).write_text(bt,encoding='utf-8')
        E('node_same_PASS',check_tests(seg,after_text=bt)==[])
        E('node_fixed_PASS',check_tests(seg,after_text=bt.replace('not ok 2','ok 2'))==[])
        E('node_regress_FAIL',check_tests(seg,after_text=bt.replace('ok 3 - C','not ok 3 - C'))!=[])
        E('node_newfail_FAIL',check_tests(seg,after_text=bt+'not ok 4 - D\n')!=[])
        out.mkdir(parents=True)
        app=out/'src'/'app'/'views'; app.mkdir(parents=True)
        (app/'pack_complete.mjs').write_text('export const view="pack_complete"; // 完成句子数 用时 准确率 继续下一课\n',encoding='utf-8')
        (out/'src'/'app'/'index.html').write_text('<a href="#complete">完成</a>',encoding='utf-8')
        (out/'shots').mkdir()
        def png(w,h): return b'\x89PNG\r\n\x1a\n'+b'\x00\x00\x00\x0dIHDR'+struct.pack('>II',w,h)+b'\x08\x02\x00\x00\x00'
        (out/SHOT).write_bytes(png(390,844))
        E('complete_good_PASS',check_complete(out)==[])
        (out/SHOT).write_bytes(png(391,844)); E('complete_shot_size_FAIL',check_complete(out)!=[])
        (out/SHOT).write_bytes(png(390,844))
        (app/'pack_complete.mjs').write_text('export const x=1\n',encoding='utf-8')
        E('complete_no_stats_FAIL',check_complete(out)!=[])
        (app/'pack_complete.mjs').write_text('export const view="pack_complete"; 完成句子 用时 准确率\n',encoding='utf-8')
        (out/STATUS).write_text('完成页 中文',encoding='utf-8')
        (out/HTML).parent.mkdir(parents=True, exist_ok=True); (out/HTML).write_text('<html></html>',encoding='utf-8')
        (out/CSS).parent.mkdir(parents=True, exist_ok=True); (out/CSS).write_text(G,encoding='utf-8')
        ev_files=list(NEED_EV)+['src/app/views/pack_complete.mjs']
        ev=''.join(f'evidence={n} sha256={sha(out/n)}\n' for n in ev_files)
        (out/EXITF).write_text('\ufeff'+FIRST+'\n'+ev,encoding='utf-8'); E('exit_good_BOM_PASS',check_exit(out)==[])
        (out/EXITF).write_text('S5b-3 PASS\\nevidence='+CSS+' sha256='+sha(out/CSS)+'\n',encoding='utf-8')
        E('exit_literal_backslash_n_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text('PASS echo_S5b3 codex_exit=0 gate_ok\n'+ev,encoding='utf-8'); E('runner_format_in_codex_exit_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence=src/app/styles.css ','evidence=/tmp/styles.css '),encoding='utf-8'); E('evidence_tmp_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace(f'evidence={SHOT} ','evidence=x '),encoding='utf-8'); E('evidence_lacks_FAIL',check_exit(out)!=[])
        (out/STATUS).write_text('完成页 中文 改',encoding='utf-8'); (out/EXITF).write_text(FIRST+'\n'+ev,encoding='utf-8'); E('sha_mismatch_FAIL',check_exit(out)!=[])
        (out/STATUS).write_text('完成页 中文',encoding='utf-8'); E('status_good_PASS',check_status(out)==[])
        (out/STATUS).write_text('hello only',encoding='utf-8'); E('status_not_chinese_FAIL',check_status(out)!=[])
        zp=td/'z.zip'
        with zipfile.ZipFile(zp,'w') as z: z.writestr('out_S5b_3/'+HTML,'x'); z.writestr('out_S5b_3/dist/s4/comics/a.webp','x')
        E('zip_webp_FAIL',zipcheck(zp)!=[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr('out_S5b_3/'+HTML,'<a href="https://e.com">'); z.writestr('out_S5b_3/'+SHOT,'x')
        E('zip_extlink_FAIL',zipcheck(zp)!=[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr('out_S5b_3/'+HTML,'<html></html>'); z.writestr('out_S5b_3/'+SHOT,'x')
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

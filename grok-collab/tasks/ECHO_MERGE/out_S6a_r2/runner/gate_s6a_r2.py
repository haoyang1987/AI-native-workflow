# -*- coding: utf-8 -*-
"""ECHO_MERGE S6a_r2 门禁 + 渲染实测工具（打字默写 iPad 软键盘布局示意图返修；2026-11-11 Web前端开发岗）。
读文本一律 utf-8-sig。渲染引擎 = 本机 Google Chrome headless（--dump-dom 实测 getBoundingClientRect/Range/scrollWidth；--screenshot 出 PNG）。
用法：
  gate_s6a_r2.py measure <src.html> <W> <H>      打印实测 JSON（Codex 自检可用）
  gate_s6a_r2.py check   <SEG> <name>            对单图源页做全部页面级检查（Codex 自检可用）
  gate_s6a_r2.py shots   <SEG>                   由 4 个源页渲染 4 张 PNG 到 out_S6a_r2/shots/
  gate_s6a_r2.py buildspec <SEG>                 由实测写 out_S6a_r2/layout_spec_S6a_r2.json
  gate_s6a_r2.py full <SEG> [<start_epoch>]      runner 收尾总门
  gate_s6a_r2.py selftest | render_selftest <SEG> | zipcheck <ZIP>
页面约定（源页 out_S6a_r2/src/<name>.html，单文件、无脚本、无外链、无图片/字体文件引用）：
  根元素 <div id="stage"> 绝对定位 0,0，宽高 = 图尺寸（px）；不得用 vw/vh/vmin/vmax/@media/%高度依赖视口。
  每个界面元素 data-el="<key>"；软键盘占位 data-el="keyboard"；标注 data-annot="<名>"（最多 3 个，字号<=13，不压在界面元素上）。
  所有可见文字必须放在 data-text 叶子元素里（不嵌套），且该元素位于某个 data-el 或 data-annot 内。
  对错色块 data-state="ok"（绿）/"err"（红）；唯一主按钮 data-primary（只能是 submit）。
"""
import sys, re, json, hashlib, struct, base64, shutil, tempfile, zipfile, subprocess, os, html as _html, time
from pathlib import Path
OUT='out_S6a_r2'; FIRST='S6a_r2 PASS'
STATUS='STATUS_ECHO_MERGE_S6a_r2.md'; EXITF='EXIT_ECHO_MERGE_S6a_r2.flag'; HTML='LAYOUT_S6a_r2.html'; SPEC='layout_spec_S6a_r2.json'
NAMES={'s6a_r2_spell_portrait':('spell','portrait',820,1180),
       's6a_r2_spell_landscape':('spell','landscape',1180,820),
       's6a_r2_dictation_portrait':('dictation','portrait',820,1180),
       's6a_r2_dictation_landscape':('dictation','landscape',1180,820)}
KBD={'portrait':(860,320),'landscape':(420,400)}
# r1 基线（box 上统计 out_S6a/scripts/draw_s6a.py 的 ImageDraw.text 非空调用；见 in/r1_text_baseline_S6a.json）
R1={'s6a_r2_spell_portrait':(59,26),'s6a_r2_spell_landscape':(58,25),'s6a_r2_dictation_portrait':(55,22),'s6a_r2_dictation_landscape':(54,21)}
REQ={'spell':('meaning','phonetic','audio_btn','hint','input','feedback','submit','skip','retry_counter'),
     'dictation':('meaning','audio_btn','input','submit','skip','retry_counter')}
OPTIONAL=('feedback','kbd_hint','progress','mode_tag')
SPELL_ONLY=('phonetic','hint')
ABOVE_KBD=('meaning','phonetic','audio_btn','hint','input','feedback','submit','skip','retry_counter')
ASCII_OK={'enter','ipad','echo','space','shift','return','delete','merge','typewords'}
ANSWER_BAN=[r'(?i)persist']
EXT=[r'(?:src|href|action|poster)\s*=\s*\\?["\']?\s*(?:https?:)?//',r'url\(\s*\\?["\']?\s*(?:https?:)?//',r'@import',r'file:///',r'https?://(?!www\.w3\.org/)']
CHROME=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
CFLAGS=['--headless=new','--no-sandbox','--disable-gpu','--in-process-gpu','--disable-gpu-sandbox','--disable-features=Vulkan',
        '--hide-scrollbars','--force-device-scale-factor=1','--disable-extensions','--no-first-run','--mute-audio']
TOL=0.6

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def shab(b): return hashlib.sha256(b).hexdigest()
def ext_links(t): return [p for p in EXT if re.search(p,t,re.I)]
def png_size(p):
    b=Path(p).read_bytes()[:24]
    if b[:8]!=b'\x89PNG\r\n\x1a\n': return None
    return struct.unpack('>II',b[16:24])

MEASURE_JS=r"""<pre id="__m_s6a" style="display:none"></pre><script>(function(){
function R(b){return [Math.round(b.left*100)/100,Math.round(b.top*100)/100,Math.round(b.width*100)/100,Math.round(b.height*100)/100];}
function vis(e){for(var x=e;x&&x.nodeType==1;x=x.parentElement){var c=getComputedStyle(x);if(c.display=='none'||c.visibility=='hidden'||parseFloat(c.opacity)<0.05)return false;}var b=e.getBoundingClientRect();return b.width>0&&b.height>0;}
function own(e){var o=e.closest('[data-el],[data-annot]');if(!o)return [null,null];return [o.hasAttribute('data-el')?o.getAttribute('data-el'):('annot:'+o.getAttribute('data-annot')),R(o.getBoundingClientRect())];}
function run(){var st=document.getElementById('stage');var out={stage:st?R(st.getBoundingClientRect()):null,els:{},dup_els:[],nested_els:[],annots:[],texts:[],nested_text:0,untracked:[],states:[],primaries:[],errs:[]};
if(!st){document.getElementById('__m_s6a').textContent=JSON.stringify(out);return;}
document.querySelectorAll('[data-el]').forEach(function(e){var k=e.getAttribute('data-el');var cs=getComputedStyle(e);if(out.els[k]){out.dup_els.push(k);return;}
 if(e.parentElement&&e.parentElement.closest('[data-el]')&&e.parentElement.closest('[data-el]').getAttribute('data-el')!='keyboard')out.nested_els.push(k);
 out.els[k]={box:R(e.getBoundingClientRect()),bg:cs.backgroundColor,visible:vis(e),in_stage:st.contains(e)};});
document.querySelectorAll('[data-annot]').forEach(function(e){out.annots.push({name:e.getAttribute('data-annot'),box:R(e.getBoundingClientRect()),visible:vis(e)});});
document.querySelectorAll('[data-primary]').forEach(function(e){var o=e.closest('[data-el]');out.primaries.push(o?o.getAttribute('data-el'):null);});
document.querySelectorAll('[data-state]').forEach(function(e){var o=own(e);out.states.push({state:e.getAttribute('data-state'),box:R(e.getBoundingClientRect()),bg:getComputedStyle(e).backgroundColor,el:o[0],visible:vis(e)});});
document.querySelectorAll('[data-text]').forEach(function(e,i){if(e.querySelector('[data-text]'))out.nested_text++;var r=document.createRange();r.selectNodeContents(e);var tb=r.getBoundingClientRect();var rs=r.getClientRects();var tops={};for(var j=0;j<rs.length;j++){if(rs[j].width>0.5&&rs[j].height>0.5)tops[Math.round(rs[j].top+rs[j].height/2)]=1;}
 var lines=0,prev=null;Object.keys(tops).map(Number).sort(function(a,b){return a-b}).forEach(function(t){if(prev===null||t-prev>3)lines++;prev=t;});
 var cs=getComputedStyle(e);var o=own(e);
 out.texts.push({text:e.textContent.replace(/\s+/g,' ').trim(),el:o[0],owner_box:o[1],box:R(tb),container:R(e.getBoundingClientRect()),sw:e.scrollWidth,cw:e.clientWidth,sh:e.scrollHeight,ch:e.clientHeight,lines:lines,font_px:parseFloat(cs.fontSize),weight:cs.fontWeight,color:cs.color,text_overflow:cs.textOverflow,white_space:cs.whiteSpace,display:cs.display,visible:vis(e)});});
var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);var n;while(n=w.nextNode()){if(!n.nodeValue.trim())continue;var p=n.parentElement;if(!p)continue;var tg=p.tagName;if(tg=='SCRIPT'||tg=='STYLE'||p.id=='__m_s6a')continue;if(!p.closest('[data-text]'))out.untracked.push(n.nodeValue.trim().slice(0,40));}
document.getElementById('__m_s6a').textContent=JSON.stringify(out);}
if(document.fonts&&document.fonts.ready){document.fonts.ready.then(run);}else{run();}})();</script>"""

def _work(seg):
    d=Path(seg)/('tmp_render_%d_%d'%(os.getpid(),int(time.time()*1000)%100000000)); d.mkdir(parents=True,exist_ok=True); return d

def _chrome(args,timeout=90):
    r=subprocess.run([CHROME]+CFLAGS+args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout)
    return r.stdout.decode('utf-8','replace'), r.returncode

def measure(src,w,h,seg=None):
    seg=Path(seg) if seg else Path(src).resolve().parents[2]
    wd=_work(seg)
    try:
        t=rtxt(src)
        if '</body>' in t: t=t.replace('</body>',MEASURE_JS+'</body>',1)
        else: t=t+MEASURE_JS
        p=wd/'m.html'; p.write_text(t,encoding='utf-8')
        out,rc=_chrome(['--window-size=%d,%d'%(w,h),'--user-data-dir='+str(wd/'ud'),'--virtual-time-budget=4000','--dump-dom',p.resolve().as_uri()])
        m=re.search(r'<pre id="__m_s6a"[^>]*>(.*?)</pre>',out,re.S)
        if not m or not m.group(1).strip(): return {'error':'measure_no_output rc=%s'%rc}
        return json.loads(_html.unescape(m.group(1)))
    finally: shutil.rmtree(wd,ignore_errors=True)

def shot(src,w,h,png,seg=None):
    seg=Path(seg) if seg else Path(src).resolve().parents[2]
    wd=_work(seg)
    try:
        tmp=wd/'s.png'
        _chrome(['--window-size=%d,%d'%(w,h),'--user-data-dir='+str(wd/'ud'),'--screenshot='+str(tmp),Path(src).resolve().as_uri()])
        if not tmp.is_file(): return False
        Path(png).parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(tmp,png); return True
    finally: shutil.rmtree(wd,ignore_errors=True)

def rgb(s):
    m=re.match(r'rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?',s or '')
    if not m: return None
    a=m.group(4); a=1.0 if a is None else (float(a[:-1])/100 if a.endswith('%') else float(a))
    return (float(m.group(1)),float(m.group(2)),float(m.group(3)),a)
def greenish(c): return c and c[3]>0.2 and c[1]>c[0]+25 and c[1]>=c[2]-10
def reddish(c):  return c and c[3]>0.2 and c[0]>c[1]+25 and c[0]>c[2]+10
def inside(a,b,t=TOL): return a[0]>=b[0]-t and a[1]>=b[1]-t and a[0]+a[2]<=b[0]+b[2]+t and a[1]+a[3]<=b[1]+b[3]+t
def inter(a,b):
    x=min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]); y=min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1])
    return x*y if x>TOL and y>TOL else 0

def src_static_checks(t,name):
    why=[]
    for x in ext_links(t): why.append(f'{name}:src_external[{x[:16]}]')
    if re.search(r'<script',t,re.I): why.append(f'{name}:src_has_script')
    if re.search(r'@media|@font-face|\d(?:vw|vh|vmin|vmax)\b',t,re.I): why.append(f'{name}:src_viewport_or_font_rule')
    if re.search(r'<img|<link|<iframe|<object|<embed',t,re.I): why.append(f'{name}:src_external_element')
    if re.search(r'url\((?!\s*["\']?data:)',t,re.I): why.append(f'{name}:src_url_non_data')
    for b in ANSWER_BAN:
        if re.search(b,t): why.append(f'{name}:src_has_answer')
    return why

def check_measure(m,name):
    """页面级检查（纯函数，selftest 覆盖）。返回 (why, stats)"""
    mode,ori,W,H=NAMES[name]; ky,kh=KBD[ori]; why=[]; P=name+':'
    if not isinstance(m,dict) or m.get('error'): return [P+'measure_failed_'+str((m or {}).get('error'))],{}
    st=m.get('stage')
    if not st or abs(st[0])>TOL or abs(st[1])>TOL or abs(st[2]-W)>TOL or abs(st[3]-H)>TOL: why.append(P+f'stage_geom_{st}')
    els=m.get('els') or {}
    for k in m.get('dup_els') or []: why.append(P+'dup_el_'+k)
    for k in m.get('nested_els') or []: why.append(P+'nested_el_'+k)
    if m.get('nested_text'): why.append(P+'nested_data_text')
    for u in (m.get('untracked') or [])[:5]: why.append(P+'untracked_text['+u[:12]+']')
    kb=els.get('keyboard')
    if not kb: why.append(P+'keyboard_missing')
    elif not (abs(kb['box'][0])<=1 and abs(kb['box'][1]-ky)<=1 and abs(kb['box'][2]-W)<=1 and abs(kb['box'][3]-kh)<=1): why.append(P+f'keyboard_geom_{kb["box"]}')
    allowed=set(REQ[mode])|set(OPTIONAL)|{'keyboard'}
    if mode=='dictation': allowed-=set(SPELL_ONLY)
    for k in els:
        if k not in allowed: why.append(P+'el_not_allowed_'+k)
    for k in REQ[mode]:
        e=els.get(k)
        if not e: why.append(P+'el_missing_'+k); continue
        if not e.get('visible'): why.append(P+'el_hidden_'+k)
    ui={k:e for k,e in els.items() if k!='keyboard'}
    for k,e in ui.items():
        b=e['box']
        if not e.get('in_stage',True) or not inside(b,[0,0,W,H]): why.append(P+'el_outside_stage_'+k)
        if b[1]+b[3]>ky+TOL: why.append(P+f'el_under_keyboard_{k}(bottom={round(b[1]+b[3],1)}>{ky})')
    ks=sorted(ui)
    for i in range(len(ks)):
        for j in range(i+1,len(ks)):
            if inter(ui[ks[i]]['box'],ui[ks[j]]['box']): why.append(P+f'el_overlap_{ks[i]}_{ks[j]}')
    # annotations
    an=m.get('annots') or []
    if len(an)>3: why.append(P+f'annot_too_many_{len(an)}')
    for a in an:
        for k,e in ui.items():
            if inter(a['box'],e['box']): why.append(P+f'annot_on_ui_{a["name"]}_{k}')
    # texts
    tx=[t for t in (m.get('texts') or [])]
    if not tx: why.append(P+'no_texts')
    for t in tx:
        lab=t['text'][:10]
        if not t.get('visible'): why.append(P+f'text_hidden[{lab}]'); continue
        if not t['text']: why.append(P+'text_empty'); continue
        if not t.get('el'): why.append(P+f'text_no_owner[{lab}]'); continue
        if t['sw']>t['cw']+0.5 or t['sh']>t['ch']+0.5: why.append(P+f'text_scroll_overflow[{lab}]sw{t["sw"]}/cw{t["cw"]}sh{t["sh"]}/ch{t["ch"]}')
        if not inside(t['box'],t['container']): why.append(P+f'text_outside_container[{lab}]')
        if t.get('owner_box') and not inside(t['container'],t['owner_box']): why.append(P+f'text_container_outside_owner[{lab}]')
        if not inside(t['box'],[0,0,W,H]): why.append(P+f'text_outside_stage[{lab}]')
        if (t.get('display') or 'block')=='inline': why.append(P+f'text_inline_display[{lab}]')
        if t['lines']>2: why.append(P+f'text_lines_{t["lines"]}[{lab}]')
        if 'ellipsis' in (t.get('text_overflow') or '') or '…' in t['text'] or '...' in t['text']: why.append(P+f'text_ellipsis[{lab}]')
        if t['el'].startswith('annot:') and t['font_px']>13.01: why.append(P+f'annot_font_{t["font_px"]}[{lab}]')
        for run in re.findall(r'[A-Za-z]{5,}',t['text']):
            if run.lower() not in ASCII_OK: why.append(P+f'ascii_word_{run[:3]}…len{len(run)}')
        for b in ANSWER_BAN:
            if re.search(b,t['text']): why.append(P+'text_has_answer')
    vt=[t for t in tx if t.get('visible') and t['text']]
    for i in range(len(vt)):
        for j in range(i+1,len(vt)):
            if inter(vt[i]['box'],vt[j]['box']): why.append(P+f'text_overlap[{vt[i]["text"][:8]}|{vt[j]["text"][:8]}]')
    # hierarchy
    nonkb=[t for t in vt if t['el']!='keyboard' and not t['el'].startswith('annot:')]
    mf=max([t['font_px'] for t in vt if t['el']=='meaning'] or [0])
    if mf<24: why.append(P+f'meaning_font_small_{mf}')
    for t in nonkb:
        if t['el'] not in ('meaning','input') and t['font_px']>mf+0.01: why.append(P+f'font_above_meaning_{t["el"]}_{t["font_px"]}')
    for t in vt:
        if t['el'] in ('retry_counter','kbd_hint','progress','mode_tag') and (t['font_px']>15.01 or t['font_px']>=mf): why.append(P+f'secondary_not_weak_{t["el"]}_{t["font_px"]}')
    if 'input' in ui:
        ia=ui['input']['box'][2]*ui['input']['box'][3]
        if ui['input']['box'][3]<56: why.append(P+'input_too_short')
        for k,e in ui.items():
            if k not in ('input','meaning') and e['box'][2]*e['box'][3]>ia+1: why.append(P+f'input_not_largest_vs_{k}')
    pr=m.get('primaries') or []
    if pr!=['submit']: why.append(P+f'primary_must_be_only_submit_{pr}')
    if 'submit' in els and 'skip' in els:
        sb=rgb(els['submit'].get('bg')); kb2=rgb(els['skip'].get('bg'))
        if not sb or sb[3]<0.9: why.append(P+'submit_bg_not_solid')
        elif kb2 and kb2[3]>0.2 and abs(sb[0]-kb2[0])+abs(sb[1]-kb2[1])+abs(sb[2]-kb2[2])<60: why.append(P+'skip_looks_like_submit')
    sts=[s for s in (m.get('states') or []) if s.get('visible')]
    ok=[s for s in sts if s['state']=='ok']; er=[s for s in sts if s['state']=='err']
    for s in ok:
        if not greenish(rgb(s['bg'])): why.append(P+f'ok_not_green_{s["bg"]}')
    for s in er:
        if not reddish(rgb(s['bg'])): why.append(P+f'err_not_red_{s["bg"]}')
    if mode=='spell' and (not ok or not er): why.append(P+'spell_needs_ok_and_err_blocks')
    if mode=='dictation' and 'feedback' in els and not (ok or er): why.append(P+'dictation_feedback_without_state')
    for s in sts:
        if s['el']=='keyboard' or (s['el'] or '').startswith('annot:'): why.append(P+'state_outside_ui')
    # dictation: no phonetic, no hint
    alltxt=' '.join(t['text'] for t in vt if t['el']!='keyboard')
    if mode=='dictation':
        if re.search(r'/[^/\s]{2,}/|[əɪʃʒθðŋæʌɒʊˈˌ]',alltxt): why.append(P+'dictation_shows_phonetic')
        if '_' in alltxt or re.search(r'首字母|共\s*\d+\s*个?字母|\d+\s*个字母',alltxt): why.append(P+'dictation_shows_hint')
    else:
        ph=' '.join(t['text'] for t in vt if t['el']=='phonetic')
        if not re.search(r'[əɪʃʒθðŋæʌɒʊˈˌ]|/.+/',ph): why.append(P+'spell_phonetic_missing')
    n_all=len(vt); n_above=len([t for t in vt if t['box'][1]+t['box'][3]<=ky+TOL])
    r1t,r1a=R1[name]
    if not n_all<r1t: why.append(P+f'text_count_not_less_total_{n_all}>={r1t}')
    if not n_above<r1a: why.append(P+f'text_count_not_less_above_{n_above}>={r1a}')
    return why,{'visible_text_count':n_all,'above_keyboard_text_count':n_above,'r1_total':r1t,'r1_above_keyboard':r1a}

def spec_entry(m,name,stats):
    mode,ori,W,H=NAMES[name]
    return {'w':W,'h':H,'mode':mode,'orientation':ori,'src':f'src/{name}.html','keyboard':m['els']['keyboard']['box'] if m.get('els',{}).get('keyboard') else None,
            'elements':{k:e['box'] for k,e in sorted(m.get('els',{}).items()) if k!='keyboard'},
            'annotations':[{'name':a['name'],'box':a['box']} for a in m.get('annots',[])],
            'texts':[{'text':t['text'],'el':t['el'],'text_box':t['box'],'container':t['container'],'owner_box':t['owner_box'],'scrollWidth':t['sw'],'clientWidth':t['cw'],'scrollHeight':t['sh'],'clientHeight':t['ch'],'lines':t['lines'],'font_px':t['font_px']} for t in m.get('texts',[])],
            **stats}

def cmp_spec(entry,fresh,name):
    why=[]; P=name+':'
    if not isinstance(entry,dict): return [P+'spec_missing']
    def close(a,b): return isinstance(a,list) and isinstance(b,list) and len(a)==len(b)==4 and all(abs(x-y)<=1.01 for x,y in zip(a,b))
    if not close(entry.get('keyboard'),fresh.get('keyboard')): why.append(P+'spec_keyboard_mismatch')
    if set((entry.get('elements') or {}).keys())!=set(fresh['elements'].keys()): why.append(P+'spec_element_keys_mismatch')
    else:
        for k,b in fresh['elements'].items():
            if not close(entry['elements'][k],b): why.append(P+'spec_el_mismatch_'+k)
    et=entry.get('texts') or []; ft=fresh['texts']
    if len(et)!=len(ft): why.append(P+f'spec_text_count_mismatch_{len(et)}!={len(ft)}')
    else:
        for a,b in zip(et,ft):
            if a.get('text')!=b['text'] or not close(a.get('text_box'),b['text_box']) or not close(a.get('container'),b['container']): why.append(P+f'spec_text_mismatch[{b["text"][:8]}]'); break
    for k in ('visible_text_count','above_keyboard_text_count'):
        if entry.get(k)!=fresh.get(k): why.append(P+'spec_'+k+'_mismatch')
    if entry.get('mode')!=fresh['mode'] or entry.get('orientation')!=fresh['orientation'] or entry.get('w')!=fresh['w'] or entry.get('h')!=fresh['h']: why.append(P+'spec_meta_mismatch')
    return why

def png_diff(a,b):
    from PIL import Image, ImageChops
    A=Image.open(a).convert('RGB'); B=Image.open(b).convert('RGB')
    if A.size!=B.size: return 1.0
    d=ImageChops.difference(A,B).convert('L').point(lambda v:255 if v>24 else 0)
    return sum(d.histogram()[255:])/float(A.size[0]*A.size[1])

def page(seg,name,want_png=None):
    out=Path(seg)/OUT; mode,ori,W,H=NAMES[name]; src=out/'src'/(name+'.html'); why=[]
    if not src.is_file(): return [name+':src_missing'],None,None
    why+=src_static_checks(rtxt(src),name)
    m=measure(src,W,H,seg)
    w2,stats=check_measure(m,name); why+=w2
    entry=spec_entry(m,name,stats) if not m.get('error') else None
    return why,entry,m

def check_pngs(out):
    why=[]; seen={}
    for n,(m,o,w,h) in NAMES.items():
        p=out/'shots'/(n+'.png')
        if not p.is_file(): why.append('png_missing_'+n); continue
        if png_size(p)!=(w,h): why.append(f'png_size_{n}_{png_size(p)}')
        s=sha(p)
        if s in seen: why.append('png_duplicate_'+n)
        seen[s]=n
    return why

def check_html(out):
    p=out/HTML
    if not p.is_file(): return ['html_missing']
    t=rtxt(p); why=[]
    for x in ext_links(t): why.append(f'html_external_link[{x[:18]}]')
    if re.search(r'<script',t,re.I): why.append('html_has_script')
    blobs=set()
    for m in re.finditer(r'data:image/png;base64,([A-Za-z0-9+/=\s]+)',t):
        try: blobs.add(shab(base64.b64decode(re.sub(r'\s','',m.group(1)))))
        except Exception: why.append('html_bad_base64')
    for n in NAMES:
        f=out/'shots'/(n+'.png')
        if f.is_file() and sha(f) not in blobs: why.append('html_not_embedding_'+n)
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('html_no_chinese')
    caps=re.findall(r'<figcaption[^>]*>(.*?)</figcaption>',t,re.S|re.I)
    if len(caps)!=4: why.append(f'html_figcaption_count_{len(caps)}')
    for c in caps:
        c2=re.sub(r'<[^>]+>','',c).strip()
        if len(re.findall(r'[。！？]',c2.rstrip('。！？')))>0 or len(c2)>70: why.append('html_caption_not_one_sentence')
    ch=re.search(r'<(ol|ul)[^>]*id=["\']changes["\'][^>]*>(.*?)</\1>',t,re.S|re.I)
    if not ch: why.append('html_changes_list_missing')
    else:
        n=len(re.findall(r'<li\b',ch.group(2),re.I))
        if n<1 or n>3: why.append(f'html_changes_items_{n}')
    for b in ANSWER_BAN:
        if re.search(b,t): why.append('html_has_answer')
    return why

def check_status(out):
    try: t=rtxt(out/STATUS)
    except Exception as e: return [f'status_unreadable:{type(e).__name__}']
    why=[]
    if '\ufffd' in t: why.append('status_garbled')
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('status_not_chinese')
    for k in ('软键盘','假设','r1'):
        if k not in t: why.append(f'status_lacks_{k}')
    for b in ANSWER_BAN:
        if re.search(b,t): why.append('status_has_answer')
    return why

NEED_EV=tuple(f'shots/{n}.png' for n in NAMES)+tuple(f'src/{n}.html' for n in NAMES)+(HTML,SPEC,STATUS)
def check_exit(out,start=0):
    try: raw=rtxt(out/EXITF)
    except Exception as e: return [f'exit_unreadable:{type(e).__name__}']
    lines=[l.strip() for l in raw.splitlines() if l.strip()]
    if not lines or lines[0]!=FIRST: return [f'exit_first_line=[{(lines[0] if lines else "")[:30]}]']
    if '\\n' in raw: return ['exit_literal_backslash_n']
    why=[]; seen=set()
    for l in lines[1:]:
        m=re.match(r'^evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})$',l)
        if not m: continue
        rel=m.group(1).replace('\\','/')
        if rel.startswith('/tmp') or '/tmp/' in rel or rel.startswith('..') or ':' in rel: why.append(f'evidence_bad_path_{rel}'); continue
        fp=out/rel
        if not fp.is_file(): why.append(f'evidence_missing_{rel}'); continue
        if sha(fp)!=m.group(2).lower(): why.append(f'evidence_sha_mismatch_{rel}')
        if start and fp.stat().st_mtime<start: why.append(f'evidence_stale_{rel}')
        seen.add(rel)
    for need in NEED_EV:
        if need not in seen: why.append(f'evidence_lacks_{need}')
    return why

def check_out(out):
    why=[]
    for f in out.rglob('*'):
        if f.is_file() and f.suffix.lower() in ('.pdf','.webp'): why.append(f'out_has_{f.name}')
        if f.is_file() and f.suffix.lower() in ('.html','.json','.md','.py','.txt','.css','.js'):
            try: t=rtxt(f)
            except Exception: continue
            for b in ANSWER_BAN:
                if re.search(b,t): why.append(f'answer_in_{f.relative_to(out).as_posix()}')
    return why

def build_spec(seg):
    spec={'keyboard_assumed':True,'keyboard_px':{'portrait':320,'landscape':400},'measured_by':'Chrome headless --dump-dom (getBoundingClientRect / Range / scrollWidth)','r1_baseline':'in/r1_text_baseline_S6a.json','images':{}}
    allwhy=[]
    for n in NAMES:
        why,entry,m=page(seg,n); allwhy+=why
        if entry: spec['images'][n+'.png']=entry
    (Path(seg)/OUT/SPEC).write_text(json.dumps(spec,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    return allwhy

def full(seg,start=0):
    seg=Path(seg); out=seg/OUT; why=check_pngs(out)
    try: spec=json.loads(rtxt(out/SPEC))
    except Exception as e: spec={}; why.append(f'spec_unreadable:{type(e).__name__}')
    if spec.get('keyboard_assumed') is not True: why.append('spec_keyboard_assumed_not_true')
    for n,(mode,ori,W,H) in NAMES.items():
        w,entry,m=page(seg,n); why+=w
        if entry: why+=cmp_spec((spec.get('images') or {}).get(n+'.png'),entry,n)
        p=out/'shots'/(n+'.png'); src=out/'src'/(n+'.html')
        if p.is_file() and src.is_file():
            fresh=seg/('tmp_gate_shot_'+n+'.png')
            try:
                if shot(src,W,H,fresh,seg):
                    d=png_diff(p,fresh)
                    print(f'PNG_DIFF {n} {d:.5f}')
                    if d>0.003: why.append(f'{n}:png_not_rendered_from_src_diff{d:.4f}')
                else: why.append(f'{n}:gate_shot_failed')
            finally:
                if fresh.exists(): fresh.unlink()
        if m and not m.get('error'): print(f'COUNT {n} total={entry["visible_text_count"]}/{R1[n][0]} above={entry["above_keyboard_text_count"]}/{R1[n][1]}')
    why+=check_html(out)+check_status(out)+check_exit(out,start)+check_out(out)
    print('GATE_WHY='+(' '.join(why) if why else 'none')); print('GATE_RESULT='+('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def zipcheck(zp):
    why=[]
    with zipfile.ZipFile(zp) as z:
        names=z.namelist()
        for n in names:
            if n.lower().endswith(('.pdf','.webp')): why.append(f'zip_has_{n}')
            if n.endswith(HTML):
                for p in ext_links(z.read(n).decode('utf-8','replace')): why.append(f'zip_html_external[{p[:18]}]')
        if not any(n.endswith(HTML) for n in names): why.append('zip_lacks_html')
        for n in NAMES:
            if not any(x.endswith(f'shots/{n}.png') for x in names): why.append(f'zip_lacks_{n}')
    return why

def _good_measure(name):
    mode,ori,W,H=NAMES[name]; ky,kh=KBD[ori]
    els={'keyboard':{'box':[0,ky,W,kh],'bg':'rgb(216, 221, 231)','visible':True,'in_stage':True}}
    keys=REQ[mode]; y=20
    texts=[]; states=[]
    for k in keys:
        h=60 if k=='input' else 30; w=500 if k in ('input','meaning') else 200
        els[k]={'box':[20,y,w,h],'bg':'rgb(82, 109, 246)' if k=='submit' else 'rgb(238, 241, 255)','visible':True,'in_stage':True}
        fp=28 if k=='meaning' else (13 if k=='retry_counter' else 16)
        tx={'meaning':'n. 坚持；毅力','phonetic':'/pəˈsɪs/','hint':'p _ _ _','submit':'提交','skip':'跳过','retry_counter':'回炉 2','audio_btn':'发音','input':'p','feedback':'对'}[k]
        texts.append({'text':tx,'el':k,'owner_box':[20,y,w,h],'box':[24,y+3,60,22],'container':[22,y+2,120,26],'sw':120,'cw':120,'sh':26,'ch':26,'lines':1,'font_px':fp,'weight':'400','color':'rgb(0,0,0)','text_overflow':'clip','white_space':'normal','visible':True})
        if k=='feedback': states=[{'state':'ok','box':[300,y,30,30],'bg':'rgb(213, 244, 230)','el':'feedback','visible':True},{'state':'err','box':[340,y,30,30],'bg':'rgb(255, 205, 210)','el':'feedback','visible':True}]
        y+=h+6
    return {'stage':[0,0,W,H],'els':els,'dup_els':[],'nested_els':[],'annots':[{'name':'kbd','box':[600,ky-20,200,16],'visible':True}],'texts':texts,'nested_text':0,'untracked':[],'states':states,'primaries':['submit'],'errs':[]}

def selftest():
    ok=True
    def E(n,c):
        nonlocal ok; print(('SELFTEST OK ' if c else 'SELFTEST BAD ')+n); ok&=bool(c)
    import copy
    for n in NAMES:
        w,_=check_measure(_good_measure(n),n); E('good_PASS_'+n,w==[]) 
        if w: print('  ',w)
    sp='s6a_r2_spell_portrait'; dl='s6a_r2_dictation_landscape'; g=_good_measure(sp)
    def bad(name,fn,base=None,key=None):
        m=copy.deepcopy(base or g); fn(m); w,_=check_measure(m,key or sp); E(name+'_FAIL',w!=[])
    bad('scroll_overflow',lambda m:m['texts'][0].update(sw=180))
    bad('text_outside_container',lambda m:m['texts'][0].update(box=[24,24,200,24]))
    bad('container_outside_owner',lambda m:m['texts'][0].update(container=[10,10,700,30]))
    bad('inline_text',lambda m:m['texts'][0].update(display='inline'))
    bad('three_lines',lambda m:m['texts'][0].update(lines=3))
    bad('ellipsis',lambda m:m['texts'][0].update(text='n. 坚持…'))
    bad('text_overlap',lambda m:m['texts'][1].update(box=m['texts'][0]['box'],container=m['texts'][0]['container']))
    bad('el_overlap',lambda m:m['els']['skip'].update(box=m['els']['submit']['box']))
    bad('under_keyboard',lambda m:m['els']['input'].update(box=[20,840,500,80]))
    bad('untracked',lambda m:m.update(untracked=['说明']))
    bad('hidden_text',lambda m:m['texts'][0].update(visible=False))
    bad('two_primary',lambda m:m.update(primaries=['submit','skip']))
    bad('meaning_small',lambda m:[t.update(font_px=18) for t in m['texts'] if t['el']=='meaning'])
    bad('secondary_big',lambda m:[t.update(font_px=20) for t in m['texts'] if t['el']=='retry_counter'])
    bad('no_err_block',lambda m:m.update(states=[s for s in m['states'] if s['state']!='err']))
    bad('ok_not_green',lambda m:m['states'][0].update(bg='rgb(255, 0, 0)'))
    bad('answer_text',lambda m:m['texts'][0].update(text='Persistence'))
    bad('ascii_word',lambda m:m['texts'][0].update(text='abcdefg'))
    bad('annot_on_ui',lambda m:m['annots'][0].update(box=[20,20,100,20]))
    bad('kbd_geom',lambda m:m['els']['keyboard'].update(box=[0,900,820,280]))
    bad('missing_phonetic',lambda m:m['els'].pop('phonetic'))
    bad('count_not_less',lambda m:m['texts'].extend([dict(m['texts'][0],box=[700,10+i*20,10,10],container=[700,10+i*20,10,10],owner_box=[700,10+i*20,10,10],font_px=12,text='注') for i in range(30)]))
    gd=_good_measure(dl)
    bad('dict_has_hint_el',lambda m:m['els'].update(hint={'box':[600,10,50,20],'bg':'','visible':True,'in_stage':True}),gd,dl)
    bad('dict_phonetic_text',lambda m:m['texts'][0].update(text='n. 坚持 /pəˈs/'),gd,dl)
    bad('dict_underscore',lambda m:m['texts'][0].update(text='p _ _ _'),gd,dl)
    E('src_script_FAIL',src_static_checks('<div><script>1</script></div>','x')!=[])
    E('src_vw_FAIL',src_static_checks('<style>a{width:10vw}</style>','x')!=[])
    E('src_ok_PASS',src_static_checks('<style>a{width:10px;background:url(data:image/png;base64,AA)}</style><div id="stage"></div>','x')==[])
    e=spec_entry(g,sp,{'visible_text_count':9,'above_keyboard_text_count':9})
    E('cmp_same_PASS',cmp_spec(json.loads(json.dumps(e)),e,sp)==[])
    e2=json.loads(json.dumps(e)); e2['elements']['input'][1]+=5; E('cmp_moved_FAIL',cmp_spec(e2,e,sp)!=[])
    td=Path(tempfile.mkdtemp(prefix='gate_s6a_r2_')); out=td/OUT
    try:
        out.mkdir(parents=True); (out/STATUS).write_text('结论：PASS 软键盘高度为假设值 r1→r2','utf-8')
        E('status_good_PASS',check_status(out)==[])
        for rel in NEED_EV:
            (out/rel).parent.mkdir(parents=True,exist_ok=True)
            if not (out/rel).exists(): (out/rel).write_text('x '+rel,'utf-8')
        ev=''.join(f'evidence={r} sha256={sha(out/r)}\n' for r in NEED_EV)
        (out/EXITF).write_text('\ufeff'+FIRST+'\n'+ev,encoding='utf-8'); E('exit_good_PASS',check_exit(out)==[])
        (out/EXITF).write_text(FIRST+'\\n'+ev,encoding='utf-8'); E('exit_literal_n_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text('S6a PASS\n'+ev,encoding='utf-8'); E('exit_r1_firstline_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence='+HTML+' ','evidence=x '),encoding='utf-8'); E('exit_lacks_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev,encoding='utf-8'); (out/STATUS).write_text('结论：改','utf-8'); E('exit_sha_mismatch_FAIL',check_exit(out)!=[])
        h='<p>示意</p><figure><figcaption>一句。</figcaption></figure>'*4+'<ol id="changes"><li>a</li><li>b</li></ol>'
        (out/HTML).write_text(h,'utf-8'); E('html_shape_PASS',[x for x in check_html(out) if not x.startswith('html_not_embedding')]==[])
        (out/HTML).write_text(h+'<ul id="changes"></ul>'.replace('</ul>','')+'<ol id="x"></ol>','utf-8')
        (out/HTML).write_text(h.replace('<li>b</li>','<li>b</li><li>c</li><li>d</li>'),'utf-8'); E('html_4changes_FAIL',[x for x in check_html(out) if 'changes' in x]!=[])
        (out/HTML).write_text(h.replace('一句。','第一句。第二句。'),'utf-8'); E('html_two_sentences_FAIL',[x for x in check_html(out) if 'caption' in x]!=[])
        (out/'src'/'a.html').write_text('<!-- persistence -->','utf-8'); E('answer_in_out_FAIL',check_out(out)!=[])
        zp=td/'z.zip'
        with zipfile.ZipFile(zp,'w') as z:
            z.writestr(OUT+'/'+HTML,'<html></html>')
            for n in NAMES: z.writestr(f'{OUT}/shots/{n}.png','x')
        E('zip_good_PASS',zipcheck(zp)==[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr(OUT+'/'+HTML,'<a href="https://e.com">'); z.writestr(OUT+'/a.webp','x')
        E('zip_bad_FAIL',zipcheck(zp)!=[])
    finally: shutil.rmtree(td,ignore_errors=True)
    print('SELFTEST_RESULT='+('PASS' if ok else 'FAIL')); return 0 if ok else 1

def render_selftest(seg):
    """真渲染自检：好页实测无溢出；溢出页 scrollWidth>clientWidth 被抓到；截图尺寸对。"""
    seg=Path(seg); d=seg/'tmp_render_selftest'; d.mkdir(parents=True,exist_ok=True); ok=True
    base='<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0}#stage{position:absolute;left:0;top:0;width:820px;height:1180px;font-family:"Microsoft YaHei"}.b{position:absolute;left:20px;top:20px;width:%s;height:40px;font-size:24px;%s}</style></head><body><div id="stage"><div class="b" data-el="meaning"><span data-text style="display:block;%s">n. 坚持；毅力 占位释义</span></div></div></body></html>'
    try:
        (d/'g.html').write_text(base%('400px','','') ,'utf-8'); (d/'o.html').write_text(base%('80px','overflow:hidden;','white-space:nowrap;overflow:hidden;'),'utf-8')
        g=measure(d/'g.html',820,1180,seg); o=measure(d/'o.html',820,1180,seg)
        gt=(g.get('texts') or [{}])[0]; ot=(o.get('texts') or [{}])[0]
        c1=bool(gt) and gt.get('sw',999)<=gt.get('cw',0) and g.get('stage')==[0,0,820,1180]; print(('RENDER OK ' if c1 else 'RENDER BAD ')+'good_page '+json.dumps(gt,ensure_ascii=False)[:200]); ok&=c1
        c2=bool(ot) and ot.get('sw',0)>ot.get('cw',999); print(('RENDER OK ' if c2 else 'RENDER BAD ')+'overflow_detected sw=%s cw=%s'%(ot.get('sw'),ot.get('cw'))); ok&=c2
        c3=shot(d/'g.html',820,1180,d/'g.png',seg) and png_size(d/'g.png')==(820,1180); print(('RENDER OK ' if c3 else 'RENDER BAD ')+'screenshot_820x1180'); ok&=bool(c3)
    finally: shutil.rmtree(d,ignore_errors=True)
    print('RENDER_SELFTEST='+('PASS' if ok else 'FAIL')); return 0 if ok else 1

if __name__=='__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a=sys.argv
    if len(a)>=2 and a[1]=='selftest': sys.exit(selftest())
    if len(a)>=3 and a[1]=='render_selftest': sys.exit(render_selftest(a[2]))
    if len(a)>=5 and a[1]=='measure': print(json.dumps(measure(a[2],int(a[3]),int(a[4])),ensure_ascii=False,indent=1)); sys.exit(0)
    if len(a)>=4 and a[1]=='check':
        w,entry,m=page(a[2],a[3]); print('CHECK_WHY='+(' '.join(w) if w else 'none'))
        if entry: print(f'COUNT total={entry["visible_text_count"]}/{R1[a[3]][0]} above={entry["above_keyboard_text_count"]}/{R1[a[3]][1]}')
        sys.exit(0 if not w else 1)
    if len(a)>=3 and a[1]=='shots':
        bad=[n for n,(mo,o,W,H) in NAMES.items() if not shot(Path(a[2])/OUT/'src'/(n+'.html'),W,H,Path(a[2])/OUT/'shots'/(n+'.png'),a[2])]
        print('SHOTS_FAIL='+(' '.join(bad) if bad else 'none')); sys.exit(0 if not bad else 1)
    if len(a)>=3 and a[1]=='buildspec':
        w=build_spec(a[2]); print('BUILDSPEC_WHY='+(' '.join(w) if w else 'none')); sys.exit(0)
    if len(a)>=3 and a[1]=='full': sys.exit(full(a[2],int(a[3]) if len(a)>3 else 0))
    if len(a)>=3 and a[1]=='zipcheck':
        w=zipcheck(a[2]); print('ZIPCHECK_WHY='+(' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    print(__doc__); sys.exit(2)

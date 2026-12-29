# -*- coding: utf-8 -*-
"""ECHO_MERGE S6a_r3b 门禁 + 渲染实测工具（打字默写 iPad 软键盘布局示意图 r3b：只补 r3 缺口，TypeWords 式极简；2026-11-11 Web前端开发岗）。
读文本一律 utf-8-sig。渲染引擎 = 本机 Google Chrome headless（--dump-dom 实测；--screenshot 出 PNG）。
用法：
  gate_s6a_r3b.py measure <src.html> <W> <H>      打印实测 JSON（Codex 自检可用）
  gate_s6a_r3b.py check   <SEG> <name>            对单图源页做全部页面级检查（Codex 自检可用）
  gate_s6a_r3b.py shots   <SEG>                   由 4 个源页渲染 4 张 PNG 到 out_S6a_r3b/shots/
  gate_s6a_r3b.py checkspec <SEG>                 只核 layout_spec_S6a_r3b.json（不渲染、不看 HTML/PNG；写 spec 后先跑）
  gate_s6a_r3b.py buildspec <SEG>                 由实测写 out_S6a_r3b/layout_spec_S6a_r3b.json（保留 keyboard_assumed/state/px）
  gate_s6a_r3b.py full <SEG> [<start_epoch>]      runner 收尾总门
  gate_s6a_r3b.py selftest | render_selftest <SEG> | zipcheck <ZIP>
页面约定（源页 out_S6a_r3b/src/<name>.html，单文件、无脚本、无外链、无 <img>/<link>；可用内联 <svg>）：
  根 <div id="stage"> 绝对定位 0,0，宽高=图尺寸 px，背景浅灰（RGB 各分量>=235，max-min<=12）。
  界面元素 data-el（每个 key 一次、互不嵌套、互不重叠）：
    拼写必有 phonetic audio_btn letters submit_text meaning retry_counter skip progress；默写同上但不得有 phonetic。
    可选 nav_prev nav_next mode_tag。软键盘占位 data-el="keyboard"（整宽底块），内含 data-key="return" 的右下角键，文字含「提交」。
  字母位：letters 内每格 data-slot="ok|err|empty"（拼写）或 "typed|open"（默写）；空格只用 border-bottom 下划线，不放任何字母。
    拼写 = ok×4 + err×1 + empty×6（共 11 格 = 词长；首格即首字母）；默写 = typed×1..6 + open×1（只一条开放下划线，不暴露长度）。
  所有可见文字放在 data-text 叶子元素里（非 inline，不嵌套），位于 data-el 或 data-annot 内。data-annot 最多 1 个（含「假设」，<=13px）。
  不得有 data-primary；除键盘内部外，不得有 box-shadow、两条边以上的边框、>3px 边框、高度>6px 的非底色实底块（=无卡片、无实心按钮、无对错色块）。
  源页须含 enterkeyhint="done" 或 "go"（作为实现说明，可写在 letters 的 data-/普通属性上）。
"""
import sys, re, json, hashlib, struct, base64, shutil, tempfile, zipfile, subprocess, os, html as _html, time
from pathlib import Path
OUT='out_S6a_r3b'; FIRST='S6a_r3b PASS'
STATUS='STATUS_ECHO_MERGE_S6a_r3b.md'; EXITF='EXIT_ECHO_MERGE_S6a_r3b.flag'; HTML='LAYOUT_S6a_r3b.html'; SPEC='layout_spec_S6a_r3b.json'
NAMES={'s6a_r3b_spell_portrait':('spell','portrait',820,1180),
       's6a_r3b_spell_landscape':('spell','landscape',1180,820),
       's6a_r3b_dictation_portrait':('dictation','portrait',820,1180),
       's6a_r3b_dictation_landscape':('dictation','landscape',1180,820)}
KBD={'portrait':(860,320),'landscape':(420,400)}
# r2 每图可见文字条数（out_S6a_r2/layout_spec_S6a_r2.json visible_text_count）；r3 不得多于
R2={'s6a_r3b_spell_portrait':41,'s6a_r3b_spell_landscape':41,'s6a_r3b_dictation_portrait':36,'s6a_r3b_dictation_landscape':36}
REQ={'spell':('phonetic','audio_btn','letters','submit_text','meaning','retry_counter','skip','progress'),
     'dictation':('audio_btn','letters','submit_text','meaning','retry_counter','skip','progress')}
OPTIONAL=('nav_prev','nav_next','mode_tag')
SECONDARY=('retry_counter','progress','skip','submit_text','nav_prev','nav_next','mode_tag')
SPELL_SLOTS=['ok']*4+['err']+['empty']*6
LETTER_MIN={'portrait':48,'landscape':36}
SERIF=re.compile(r'(?i)^(serif|georgia|times new roman|times|cambria|constantia|palatino linotype|palatino|book antiqua|garamond|simsun|nsimsun|songti sc|stsong|宋体)$')
ASCII_OK={'enter','ipad','echo','space','shift','return','delete','typewords'}
# 示例答案词只以哈希出现（不在任何文件里写明文）：完整词 / 未打部分（含第 5 位起）
BANH={'ba5285161ba6eed0085fb13784ce5c92f70ebc268b94fd66aa1d68a32884204d':11,'64bf5b2c1836a2bad656866a5c0892c5484abefcae263a935c352335da838b0c':7,'31a5753df8375e8b07e5c16dab098fe94923ee51c63ef43436a637d1e3f8f52d':6}
REF_SHA={'69faceb43287fddd0d05e18574272de70040d6accad9a52a7937e16213712a62','b4fd5582e06e44be8a73b838616542569b0b596983bb02cb1434f2b5df9979d7'}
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
def has_answer(t,lens=(11,7,6)):
    t=re.sub(r'data:[a-z/+.-]+;base64,[A-Za-z0-9+/=\s]+','',t)
    s=re.sub(r'[^a-z]','',t.lower())
    for h,n in BANH.items():
        if n not in lens: continue
        for i in range(0,max(0,len(s)-n+1)):
            if hashlib.sha256(s[i:i+n].encode()).hexdigest()==h: return True
    return False

MEASURE_JS=r"""<pre id="__m_s6a" style="display:none"></pre><script>(function(){
function R(b){return [Math.round(b.left*100)/100,Math.round(b.top*100)/100,Math.round(b.width*100)/100,Math.round(b.height*100)/100];}
function vis(e){for(var x=e;x&&x.nodeType==1;x=x.parentElement){var c=getComputedStyle(x);if(c.display=='none'||c.visibility=='hidden'||parseFloat(c.opacity)<0.05)return false;}var b=e.getBoundingClientRect();return b.width>0&&b.height>0;}
function own(e){var o=e.closest('[data-el],[data-annot]');if(!o)return [null,null];return [o.hasAttribute('data-el')?o.getAttribute('data-el'):('annot:'+o.getAttribute('data-annot')),R(o.getBoundingClientRect())];}
function pw(v){return parseFloat(v)||0;}
function run(){var st=document.getElementById('stage');var out={stage:st?R(st.getBoundingClientRect()):null,stage_bg:st?getComputedStyle(st).backgroundColor:null,body_bg:getComputedStyle(document.body).backgroundColor,els:{},dup_els:[],nested_els:[],annots:[],texts:[],nested_text:0,untracked:[],slots:[],decor:[],keys:[],primaries:0};
if(!st){document.getElementById('__m_s6a').textContent=JSON.stringify(out);return;}
document.querySelectorAll('[data-el]').forEach(function(e){var k=e.getAttribute('data-el');var cs=getComputedStyle(e);if(out.els[k]){out.dup_els.push(k);return;}
 if(e.parentElement&&e.parentElement.closest('[data-el]'))out.nested_els.push(k);
 out.els[k]={box:R(e.getBoundingClientRect()),bg:cs.backgroundColor,visible:vis(e),in_stage:st.contains(e)};});
document.querySelectorAll('[data-annot]').forEach(function(e){out.annots.push({name:e.getAttribute('data-annot'),box:R(e.getBoundingClientRect()),visible:vis(e)});});
out.primaries=document.querySelectorAll('[data-primary]').length;
document.querySelectorAll('[data-slot]').forEach(function(e){var o=own(e);var t=e.querySelector('[data-text]')||e;var cs=getComputedStyle(e);out.slots.push({state:e.getAttribute('data-slot'),text:e.textContent.replace(/\s+/g,'').trim(),color:getComputedStyle(t).color,bg:cs.backgroundColor,bb:pw(cs.borderBottomWidth),box:R(e.getBoundingClientRect()),el:o[0],visible:vis(e)});});
document.querySelectorAll('[data-key]').forEach(function(e){var k=e.closest('[data-el="keyboard"]');out.keys.push({key:e.getAttribute('data-key'),text:e.textContent.replace(/\s+/g,' ').trim(),box:R(e.getBoundingClientRect()),in_keyboard:!!k});});
st.querySelectorAll('*').forEach(function(e){if(e.closest('[data-el="keyboard"]'))return;if(e.closest('svg')&&e.tagName.toLowerCase()!='svg')return;var cs=getComputedStyle(e);var bw=[pw(cs.borderTopWidth),pw(cs.borderRightWidth),pw(cs.borderBottomWidth),pw(cs.borderLeftWidth)];var sh=cs.boxShadow;var bg=cs.backgroundColor;var hasbg=!/rgba\([^)]*,\s*0\)|transparent/.test(bg);
 if(hasbg||bw.some(function(x){return x>0})||(sh&&sh!='none')){var o=own(e);out.decor.push({tag:e.tagName.toLowerCase(),el:o[0],box:R(e.getBoundingClientRect()),bg:bg,border:bw,shadow:sh,slot:e.hasAttribute('data-slot'),visible:vis(e)});}});
document.querySelectorAll('[data-text]').forEach(function(e,i){if(e.querySelector('[data-text]'))out.nested_text++;var r=document.createRange();r.selectNodeContents(e);var tb=r.getBoundingClientRect();var rs=r.getClientRects();var tops={};for(var j=0;j<rs.length;j++){if(rs[j].width>0.5&&rs[j].height>0.5)tops[Math.round(rs[j].top+rs[j].height/2)]=1;}
 var lines=0,prev=null;Object.keys(tops).map(Number).sort(function(a,b){return a-b}).forEach(function(t){if(prev===null||t-prev>3)lines++;prev=t;});
 var cs=getComputedStyle(e);var o=own(e);
 out.texts.push({text:e.textContent.replace(/\s+/g,' ').trim(),el:o[0],owner_box:o[1],box:R(tb),container:R(e.getBoundingClientRect()),sw:e.scrollWidth,cw:e.clientWidth,sh:e.scrollHeight,ch:e.clientHeight,lines:lines,font_px:parseFloat(cs.fontSize),family:cs.fontFamily,weight:cs.fontWeight,color:cs.color,text_overflow:cs.textOverflow,display:cs.display,visible:vis(e),in_keyboard:!!e.closest('[data-el="keyboard"]')});});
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
        t=t.replace('</body>',MEASURE_JS+'</body>',1) if '</body>' in t else t+MEASURE_JS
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
def greenish(c): return bool(c) and c[3]>0.2 and c[1]>c[0]+25 and c[1]>=c[2]-10
def reddish(c):  return bool(c) and c[3]>0.2 and c[0]>c[1]+25 and c[0]>c[2]+10
def grayish(c):  return bool(c) and max(c[:3])-min(c[:3])<=48 and sum(c[:3])/3>=100
def opaque(c):   return bool(c) and c[3]>0.05
def inside(a,b,t=TOL): return a[0]>=b[0]-t and a[1]>=b[1]-t and a[0]+a[2]<=b[0]+b[2]+t and a[1]+a[3]<=b[1]+b[3]+t
def inter(a,b):
    x=min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]); y=min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1])
    return x*y if x>TOL and y>TOL else 0
def cx(b): return b[0]+b[2]/2
def cy(b): return b[1]+b[3]/2
def bot(b): return b[1]+b[3]
def gap(a,b):
    dx=max(0,max(a[0],b[0])-min(a[0]+a[2],b[0]+b[2])); dy=max(0,max(a[1],b[1])-min(a[1]+a[3],b[1]+b[3])); return max(dx,dy)

def src_static_checks(t,name):
    why=[]
    for x in ext_links(t): why.append(f'{name}:src_external[{x[:16]}]')
    if re.search(r'<script',t,re.I): why.append(f'{name}:src_has_script')
    if re.search(r'@media|@font-face|\d(?:vw|vh|vmin|vmax)\b',t,re.I): why.append(f'{name}:src_viewport_or_font_rule')
    if re.search(r'<img|<link|<iframe|<object|<embed',t,re.I): why.append(f'{name}:src_external_element')
    if re.search(r'url\((?!\s*["\']?data:)',t,re.I): why.append(f'{name}:src_url_non_data')
    if re.search(r'data-primary',t,re.I): why.append(f'{name}:src_has_data_primary')
    if not re.search(r'enterkeyhint\s*=\s*["\']?(done|go)\b',t,re.I): why.append(f'{name}:src_lacks_enterkeyhint')
    if has_answer(t): why.append(f'{name}:src_has_answer')
    return why

def check_measure(m,name):
    """页面级检查（纯函数，selftest 覆盖）。返回 (why, stats)"""
    mode,ori,W,H=NAMES[name]; ky,kh=KBD[ori]; why=[]; P=name+':'
    if not isinstance(m,dict) or m.get('error'): return [P+'measure_failed_'+str((m or {}).get('error'))],{}
    st=m.get('stage')
    if not st or abs(st[0])>TOL or abs(st[1])>TOL or abs(st[2]-W)>TOL or abs(st[3]-H)>TOL: why.append(P+f'stage_geom_{st}')
    sb=rgb(m.get('stage_bg'))
    if not opaque(sb): sb=rgb(m.get('body_bg'))
    if not sb or not opaque(sb) or min(sb[:3])<235 or max(sb[:3])-min(sb[:3])>12: why.append(P+f'stage_bg_not_light_gray_{m.get("stage_bg")}')
    els=m.get('els') or {}
    for k in m.get('dup_els') or []: why.append(P+'dup_el_'+k)
    for k in m.get('nested_els') or []: why.append(P+'nested_el_'+k)
    if m.get('nested_text'): why.append(P+'nested_data_text')
    for u in (m.get('untracked') or [])[:5]: why.append(P+'untracked_text['+u[:12]+']')
    if m.get('primaries'): why.append(P+'has_data_primary')
    kb=els.get('keyboard')
    if not kb: why.append(P+'keyboard_missing')
    elif not (abs(kb['box'][0])<=1 and abs(kb['box'][1]-ky)<=1 and abs(kb['box'][2]-W)<=1 and abs(kb['box'][3]-kh)<=1): why.append(P+f'keyboard_geom_{kb["box"]}')
    allowed=set(REQ[mode])|set(OPTIONAL)|{'keyboard'}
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
        if bot(b)>ky+TOL: why.append(P+f'el_under_keyboard_{k}(bottom={round(bot(b),1)}>{ky})')
        if opaque(rgb(e.get('bg'))): why.append(P+f'el_has_bg_{k}')
    ks=sorted(ui)
    for i in range(len(ks)):
        for j in range(i+1,len(ks)):
            if inter(ui[ks[i]]['box'],ui[ks[j]]['box']): why.append(P+f'el_overlap_{ks[i]}_{ks[j]}')
    # 返回键（软键盘右下角，文字含「提交」）
    rk=[k for k in (m.get('keys') or []) if k.get('key')=='return']
    if len(rk)!=1: why.append(P+f'return_key_count_{len(rk)}')
    else:
        r=rk[0]
        if not r.get('in_keyboard') or (kb and not inside(r['box'],kb['box'])): why.append(P+'return_key_not_in_keyboard')
        if '提交' not in r.get('text',''): why.append(P+'return_key_lacks_提交')
        if cx(r['box'])<0.75*W or cy(r['box'])<ky+0.4*kh: why.append(P+f'return_key_not_bottom_right_{r["box"]}')
    # 跳过：>=44x44 透明热区，离键盘上沿>=12
    if 'skip' in ui:
        b=ui['skip']['box']
        if b[2]<44-TOL or b[3]<44-TOL: why.append(P+f'skip_hit_small_{b[2]}x{b[3]}')
        if bot(b)>ky-12+TOL: why.append(P+f'skip_too_close_keyboard_bottom{round(bot(b),1)}>{ky-12}')
        if 'progress' in ui and gap(b,ui['progress']['box'])>40: why.append(P+'skip_not_near_progress')
    # 提交备选入口：输入位右侧淡色文字，热区>=44x44
    if 'submit_text' in ui and 'letters' in ui:
        b=ui['submit_text']['box']; L=ui['letters']['box']
        if b[2]<44-TOL or b[3]<44-TOL: why.append(P+f'submit_text_hit_small_{b[2]}x{b[3]}')
        if b[0]<L[0]+L[2]-TOL: why.append(P+'submit_text_not_right_of_letters')
        ov=min(bot(b),bot(L))-max(b[1],L[1])
        if ov<0.5*min(b[3],L[3]): why.append(P+'submit_text_not_same_row')
    # 单栏居中 + 纵向顺序
    if 'letters' in ui:
        L=ui['letters']['box']
        if abs(cx(L)-W/2)>0.06*W: why.append(P+f'letters_not_centered_cx{round(cx(L))}')
        if 'phonetic' in ui and bot(ui['phonetic']['box'])>L[1]+TOL: why.append(P+'phonetic_not_above_letters')
        if 'audio_btn' in ui and bot(ui['audio_btn']['box'])>L[1]+TOL: why.append(P+'audio_not_above_letters')
        if 'meaning' in ui and ui['meaning']['box'][1]<bot(L)-TOL: why.append(P+'meaning_not_below_letters')
        for k in ('nav_prev','nav_next'):
            if k in ui and bot(ui[k]['box'])>L[1]+TOL: why.append(P+f'{k}_not_on_top')
    for k,tol in (('phonetic',0.15),('meaning',0.15),('progress',0.1)):
        if k in ui and abs(cx(ui[k]['box'])-W/2)>tol*W: why.append(P+f'{k}_not_in_center_column')
    if 'meaning' in ui and ui['meaning']['box'][2]>0.8*W+TOL: why.append(P+'meaning_too_wide')
    if 'progress' in ui:
        pb=ui['progress']['box']
        if pb[2]<0.4*W: why.append(P+'progress_too_narrow')
        for k in ('letters','meaning','retry_counter'):
            if k in ui and bot(ui[k]['box'])>pb[1]+TOL: why.append(P+f'progress_not_below_{k}')
    # 装饰：无卡片/无实心块/无阴影
    bars=[]
    for d in m.get('decor') or []:
        if not d.get('visible',True): continue
        b=d['box']; bw=d.get('border') or [0,0,0,0]; lab=(d.get('el') or '-')+'/'+d.get('tag','')
        if d.get('shadow') and d['shadow']!='none': why.append(P+f'decor_shadow[{lab}]')
        if sum(1 for x in bw if x>0)>=2: why.append(P+f'decor_card_border[{lab}]')
        if any(x>3 for x in bw): why.append(P+f'decor_thick_border[{lab}]')
        c=rgb(d.get('bg'))
        if opaque(c):
            near=sb and abs(c[0]-sb[0])+abs(c[1]-sb[1])+abs(c[2]-sb[2])<=18
            if b[3]>6+TOL and not near: why.append(P+f'decor_solid_block[{lab}]h{b[3]}')
            if b[3]<=6+TOL and d.get('el')=='progress' and b[2]>=0.3*W: bars.append(d)
    if 'progress' in ui and not bars: why.append(P+'progress_bar_missing')
    # 字母位
    sl=[s for s in (m.get('slots') or [])]
    for s in sl:
        if s.get('el')!='letters': why.append(P+'slot_outside_letters')
    states=[s['state'] for s in sl]
    if mode=='spell':
        if states!=SPELL_SLOTS: why.append(P+f'spell_slots_pattern_{"".join(x[0] for x in states)}')
    else:
        if not states or states[-1]!='open' or states.count('open')!=1 or not (1<=states.count('typed')<=6) or set(states)-{'typed','open'}: why.append(P+f'dict_slots_pattern_{"".join(x[0] for x in states)}')
    for s in sl:
        if s['state'] in ('empty','open'):
            if s.get('text'): why.append(P+'empty_slot_has_text')
            if s.get('bb',0)<1: why.append(P+'empty_slot_no_underline')
        else:
            if not re.fullmatch(r'[a-z]',s.get('text') or ''): why.append(P+f'slot_text_not_one_letter[{s.get("text","")[:3]}]')
        c=rgb(s.get('color'))
        if s['state']=='ok' and not greenish(c): why.append(P+'ok_letter_not_green')
        if s['state']=='err' and not reddish(c): why.append(P+'err_letter_not_red')
        if s['state']=='typed' and (greenish(c) or reddish(c)): why.append(P+'dict_typed_letter_colored')
        if opaque(rgb(s.get('bg'))): why.append(P+'slot_has_bg')
    # annotations
    an=m.get('annots') or []
    if len(an)>1: why.append(P+f'annot_too_many_{len(an)}')
    for a in an:
        for k,e in ui.items():
            if inter(a['box'],e['box']): why.append(P+f'annot_on_ui_{a["name"]}_{k}')
    # texts
    tx=m.get('texts') or []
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
        if t['el'].startswith('annot:'):
            if t['font_px']>13.01: why.append(P+f'annot_font_{t["font_px"]}')
            if t['lines']>1: why.append(P+'annot_not_one_line')
            if '假设' not in t['text']: why.append(P+'annot_lacks_假设')
        for run in re.findall(r'[A-Za-z]{5,}',t['text']):
            if run.lower() not in ASCII_OK: why.append(P+f'ascii_word_{run[:2]}_len{len(run)}')
    vt=[t for t in tx if t.get('visible') and t['text']]
    for i in range(len(vt)):
        for j in range(i+1,len(vt)):
            if inter(vt[i]['box'],vt[j]['box']): why.append(P+f'text_overlap[{vt[i]["text"][:8]}|{vt[j]["text"][:8]}]')
    if has_answer(''.join(t['text'] for t in vt)): why.append(P+'text_has_answer')
    # 层级
    lt=[t for t in vt if t['el']=='letters']
    lf=min([t['font_px'] for t in lt] or [0])
    if lf<LETTER_MIN[ori]: why.append(P+f'letters_font_small_{lf}')
    for t in lt:
        fam=(t.get('family') or '').split(',')[0].strip().strip('"\'')
        if not SERIF.match(fam): why.append(P+f'letters_not_serif[{fam[:16]}]'); break
    for t in vt:
        if t['el']!='letters' and t['font_px']>=lf: why.append(P+f'font_not_below_letters_{t["el"]}_{t["font_px"]}')
    mf=max([t['font_px'] for t in vt if t['el']=='meaning'] or [0])
    if mf<18 or mf>32: why.append(P+f'meaning_font_out_of_range_{mf}')
    for t in vt:
        if t['el'] in SECONDARY or t['el'].startswith('annot:'):
            if t['font_px']>15.01 or t['font_px']>=mf: why.append(P+f'secondary_not_small_{t["el"]}_{t["font_px"]}')
            if not grayish(rgb(t.get('color'))): why.append(P+f'secondary_not_gray_{t["el"]}')
        if t['el']=='phonetic' and t['font_px']>mf: why.append(P+'phonetic_above_meaning_font')
    def tof(k): return ' '.join(t['text'] for t in vt if t['el']==k)
    if 'skip' in ui and not ('跳过' in tof('skip') and 'Tab' in tof('skip')): why.append(P+'skip_text_wrong')
    if 'submit_text' in ui and not ('提交' in tof('submit_text') and '↵' in tof('submit_text')): why.append(P+'submit_text_wrong')
    if 'progress' in ui and not re.search(r'\d+\s*/\s*\d+',tof('progress')): why.append(P+'progress_lacks_count')
    if 'retry_counter' in ui and '回炉' not in tof('retry_counter'): why.append(P+'retry_counter_lacks_回炉')
    if 'nav_prev' in ui and '上一词' not in tof('nav_prev'): why.append(P+'nav_prev_text')
    if 'nav_next' in ui and '下一词' not in tof('nav_next'): why.append(P+'nav_next_text')
    alltxt=' '.join(t['text'] for t in vt if not t.get('in_keyboard'))
    if mode=='dictation':
        if 'phonetic' in els: why.append(P+'dictation_has_phonetic_el')
        if re.search(r'/[^/\s]{2,}/|\[[^\]]+\]|[əɪʃʒθðŋæʌɒʊˈˌ]',alltxt): why.append(P+'dictation_shows_phonetic')
        if '_' in alltxt or re.search(r'首字母|\d+\s*个?字母|共\s*\d+',alltxt): why.append(P+'dictation_shows_hint')
    else:
        if not re.search(r'[əɪʃʒθðŋæʌɒʊˈˌ]',tof('phonetic')): why.append(P+'spell_phonetic_missing')
    n_all=len(vt); n_above=len([t for t in vt if bot(t['box'])<=ky+TOL])
    if n_all>R2[name]: why.append(P+f'text_count_above_r2_{n_all}>{R2[name]}')
    return why,{'visible_text_count':n_all,'above_keyboard_text_count':n_above,'r2_total':R2[name]}

def spec_entry(m,name,stats):
    mode,ori,W,H=NAMES[name]
    return {'w':W,'h':H,'mode':mode,'orientation':ori,'src':f'src/{name}.html','keyboard':m['els']['keyboard']['box'] if m.get('els',{}).get('keyboard') else None,
            'elements':{k:e['box'] for k,e in sorted(m.get('els',{}).items()) if k!='keyboard'},
            'return_key':[k['box'] for k in m.get('keys',[]) if k.get('key')=='return'],
            'slots':[{'state':s['state'],'box':s['box']} for s in m.get('slots',[])],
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
    if [s.get('state') for s in entry.get('slots') or []]!=[s['state'] for s in fresh['slots']]: why.append(P+'spec_slots_mismatch')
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

def page(seg,name):
    out=Path(seg)/OUT; mode,ori,W,H=NAMES[name]; src=out/'src'/(name+'.html'); why=[]
    if not src.is_file(): return [name+':src_missing'],None,None
    why+=src_static_checks(rtxt(src),name)
    m=measure(src,W,H,seg)
    w2,stats=check_measure(m,name); why+=w2
    entry=spec_entry(m,name,stats) if not m.get('error') else None
    return why,entry,m

def check_pngs(out):
    why=[]; seen={}
    for n,(mo,o,w,h) in NAMES.items():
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
    blobs=[]
    for m in re.finditer(r'data:image/[a-z+]+;base64,([A-Za-z0-9+/=\s]+)',t):
        try: blobs.append(shab(base64.b64decode(re.sub(r'\s','',m.group(1)))))
        except Exception: why.append('html_bad_base64')
    if len(set(blobs))!=4 or len(blobs)!=4: why.append(f'html_embeds_{len(blobs)}_images_not_4')
    if set(blobs)&REF_SHA: why.append('html_embeds_typewords_ref')
    for n in NAMES:
        f=out/'shots'/(n+'.png')
        if f.is_file() and sha(f) not in blobs: why.append('html_not_embedding_'+n)
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('html_no_chinese')
    plain=re.sub(r'<[^>]+>','',re.sub(r'data:[^"\')\s]+','',t))
    if '与 TypeWords 不同' not in plain and '与TypeWords不同' not in plain: why.append('html_lacks_与TypeWords不同')
    if '交卷前不显示完整单词' not in plain: why.append('html_lacks_交卷前不显示完整单词')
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
    if has_answer(t): why.append('html_has_answer')
    return why

def check_status(out):
    try: t=rtxt(out/STATUS)
    except Exception as e: return [f'status_unreadable:{type(e).__name__}']
    why=[]
    if '\ufffd' in t: why.append('status_garbled')
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('status_not_chinese')
    first=next((l.strip() for l in t.splitlines() if l.strip()),'')
    if not re.match(r'^#*\s*结论[：:]\s*(PASS|FAIL)\b',first): why.append('status_first_line_not_conclusion')
    if '进行中' in t: why.append('status_has_进行中')
    for k in ('软键盘','假设','r2','enterkeyhint','44'):
        if k not in t: why.append(f'status_lacks_{k}')
    if has_answer(t): why.append('status_has_answer')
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
    why=[]; allowed_png={f'shots/{n}.png' for n in NAMES}
    for f in out.rglob('*'):
        if not f.is_file(): continue
        rel=f.relative_to(out).as_posix(); suf=f.suffix.lower()
        if suf in ('.pdf','.webp'): why.append(f'out_has_{f.name}')
        if suf in ('.png','.jpg','.jpeg','.gif') and rel not in allowed_png: why.append(f'out_extra_image_{rel}')
        if sha(f) in REF_SHA: why.append(f'out_has_typewords_ref_{rel}')
        if suf in ('.html','.json','.md','.py','.txt','.css','.js','.svg','.flag'):
            try: t=rtxt(f)
            except Exception: continue
            if has_answer(t,(11,7)): why.append(f'answer_in_{rel}')
    return why


SPEC_COPY=('提交','跳过','Tab','上一词','下一词','回炉','假设')
def check_spec_only(seg):
    """Spec-only 门：不渲染、不读 HTML/PNG。先写 spec 再改页面时用。"""
    p=Path(seg)/OUT/SPEC
    if not p.is_file(): return ['spec_missing']
    try:
        raw=rtxt(p); spec=json.loads(raw)
    except Exception as e:
        return [f'spec_unreadable:{type(e).__name__}']
    why=[]
    if has_answer(raw): why.append('spec_has_answer')
    if spec.get('keyboard_assumed') is not True: why.append('spec_keyboard_assumed_not_true')
    if spec.get('keyboard_state')!='raised' and spec.get('keyboard_raised') is not True:
        why.append('spec_keyboard_state_not_raised')
    kp=spec.get('keyboard_px') or {}
    if kp.get('portrait')!=320 or kp.get('landscape')!=400: why.append(f'spec_keyboard_px_{kp}')
    eh=str(spec.get('enterkeyhint') or '')
    if eh not in ('done','go'): why.append('spec_lacks_enterkeyhint')
    blob=json.dumps(spec,ensure_ascii=False)
    for s in SPEC_COPY:
        if s not in blob: why.append('spec_lacks_'+s)
    if not re.search(r'[əɪʃʒθðŋæʌɒʊˈˌ]',blob) and 'phonetic' not in blob.lower():
        why.append('spec_lacks_音标位')
    images=spec.get('images') or {}
    for n,(mode,ori,W,H) in NAMES.items():
        entry=images.get(n+'.png')
        if not isinstance(entry,dict):
            continue
        texts=' '.join((t.get('text') if isinstance(t,dict) else str(t)) or '' for t in (entry.get('texts') or []))
        if not texts:
            continue
        if '提交' not in texts: why.append(n+':spec_img_lacks_提交')
        if '跳过' not in texts or 'Tab' not in texts: why.append(n+':spec_img_lacks_跳过Tab')
        if '上一词' not in texts: why.append(n+':spec_img_lacks_上一词')
        if '下一词' not in texts: why.append(n+':spec_img_lacks_下一词')
        if '回炉' not in texts: why.append(n+':spec_img_lacks_回炉')
        if '假设' not in texts: why.append(n+':spec_img_lacks_假设')
        if mode=='spell' and not re.search(r'[əɪʃʒθðŋæʌɒʊˈˌ]',texts): why.append(n+':spec_img_lacks_音标')
        if mode=='dictation' and (re.search(r'/[^/\s]{2,}/|\[[^\]]+\]|[əɪʃʒθðŋæʌɒʊˈˌ]',texts) or 'phonetic' in (entry.get('elements') or {})):
            why.append(n+':spec_img_dictation_has_phonetic')
    return why

def build_spec(seg):
    spec={'keyboard_assumed':True,'keyboard_state':'raised','keyboard_px':{'portrait':320,'landscape':400},'enterkeyhint':'done','measured_by':'Chrome headless --dump-dom (getBoundingClientRect / Range / scrollWidth)','r2_text_counts':R2,'images':{}}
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
                    d=png_diff(p,fresh); print(f'PNG_DIFF {n} {d:.5f}')
                    if d>0.003: why.append(f'{n}:png_not_rendered_from_src_diff{d:.4f}')
                else: why.append(f'{n}:gate_shot_failed')
            finally:
                if fresh.exists(): fresh.unlink()
        if entry: print(f'COUNT {n} total={entry["visible_text_count"]}/r2 {R2[n]} above={entry["above_keyboard_text_count"]}')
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
            if n.startswith('in/') or '/ref/' in n: why.append(f'zip_has_input_{n}')
        if not any(n.endswith(HTML) for n in names): why.append('zip_lacks_html')
        for n in NAMES:
            if not any(x.endswith(f'shots/{n}.png') for x in names): why.append(f'zip_lacks_{n}')
    return why

# ---------- selftest ----------
GRAY='rgb(140, 148, 160)'; INK='rgb(24, 34, 56)'; GREEN='rgb(14, 159, 110)'; RED='rgb(196, 79, 95)'
def _good_measure(name):
    mode,ori,W,H=NAMES[name]; ky,kh=KBD[ori]; P=ori=='portrait'
    lay=({'nav_prev':[40,40,120,44],'nav_next':[660,40,120,44],'phonetic':[300,120,160,30],'audio_btn':[470,113,44,44],'letters':[130,180,560,90],'submit_text':[700,203,90,44],
          'meaning':[130,300,560,40],'retry_counter':[130,360,200,30],'skip':[330,740,120,44],'progress':[130,800,560,40]} if P else
         {'nav_prev':[40,10,120,44],'nav_next':[1020,10,120,44],'phonetic':[510,60,160,30],'audio_btn':[680,53,44,44],'letters':[310,100,560,70],'submit_text':[880,113,90,44],
          'meaning':[310,186,560,36],'retry_counter':[310,232,200,24],'skip':[530,300,120,44],'progress':[310,356,560,40]})
    lf=64 if P else 44
    if mode=='dictation':
        lay.pop('phonetic'); L=lay['letters']; lay['letters']=[L[0]+130,L[1],300,L[3]]; lay['submit_text'][0]=L[0]+130+300+10
    els={'keyboard':{'box':[0,ky,W,kh],'bg':'rgb(216, 221, 231)','visible':True,'in_stage':True}}
    texts=[]; slots=[]
    def T(text,el,box,fp,color=GRAY,fam='"Microsoft YaHei"',kbd=False,owner=None):
        texts.append({'text':text,'el':el,'owner_box':owner or els.get(el,{}).get('box') or box,'box':[box[0]+2,box[1]+2,box[2]-4,box[3]-4],'container':[box[0]+1,box[1]+1,box[2]-2,box[3]-2],'sw':10,'cw':10,'sh':10,'ch':10,'lines':1,'font_px':fp,'family':fam,'weight':'400','color':color,'text_overflow':'clip','display':'block','visible':True,'in_keyboard':kbd})
    for k,b in lay.items(): els[k]={'box':b,'bg':'rgba(0, 0, 0, 0)','visible':True,'in_stage':True}
    T('← 上一词','nav_prev',lay['nav_prev'],14); T('下一词 →','nav_next',lay['nav_next'],14)
    if mode=='spell': T('/ɪnˈvaɪ/','phonetic',lay['phonetic'],18,INK)
    L=lay['letters']
    seq=list(zip(SPELL_SLOTS,['e','n','v','i','a']+['']*6)) if mode=='spell' else [('typed','e'),('typed','n'),('typed','v'),('open','')]
    for i,(s,ch) in enumerate(seq):
        b=[L[0]+i*50,L[1],46,L[3]]; col={'ok':GREEN,'err':RED}.get(s,INK)
        slots.append({'state':s,'text':ch,'color':col,'bg':'rgba(0, 0, 0, 0)','bb':0 if ch else 2,'box':b,'el':'letters','visible':True})
        if ch: T(ch,'letters',b,lf,col,'Georgia, serif',owner=L)
    T('提交 ↵','submit_text',lay['submit_text'],14); T('n. 环境；周围状况','meaning',lay['meaning'],24 if P else 22,INK)
    T('回炉 2','retry_counter',lay['retry_counter'],13); T('跳过（Tab）','skip',lay['skip'],14)
    pb=lay['progress']; T('16/20','progress',[pb[0]+pb[2]-60,pb[1],60,24],13,owner=pb)
    rk=[W-120,ky+kh-80,110,70]; T('提交','keyboard',rk,16,INK,kbd=True,owner=[0,ky,W,kh])
    an=[20,ky+kh-30,300,20]; T('软键盘高度为假设值','annot:kbd',an,12,kbd=True,owner=an)
    decor=[{'tag':'div','el':'progress','box':[pb[0],pb[1]+30,pb[2],4],'bg':GREEN,'border':[0,0,0,0],'shadow':'none','slot':False,'visible':True}]
    decor+=[{'tag':'span','el':'letters','box':s['box'],'bg':'rgba(0, 0, 0, 0)','border':[0,0,2,0],'shadow':'none','slot':True,'visible':True} for s in slots if not s['text']]
    return {'stage':[0,0,W,H],'stage_bg':'rgb(244, 245, 247)','body_bg':'rgb(244, 245, 247)','els':els,'dup_els':[],'nested_els':[],'annots':[{'name':'kbd','box':an,'visible':True}],
            'texts':texts,'nested_text':0,'untracked':[],'slots':slots,'decor':decor,'keys':[{'key':'return','text':'提交 ↵','box':rk,'in_keyboard':True}],'primaries':0}

def selftest():
    ok=True
    def E(n,c):
        nonlocal ok; print(('SELFTEST OK ' if c else 'SELFTEST BAD ')+n); ok&=bool(c)
    import copy
    for n in NAMES:
        w,_=check_measure(_good_measure(n),n); E('good_PASS_'+n,w==[])
        if w: print('  ',w)
    sp='s6a_r3b_spell_portrait'; dl='s6a_r3b_dictation_landscape'; g=_good_measure(sp); gd=_good_measure(dl)
    def bad(name,fn,base=None,key=None):
        m=copy.deepcopy(base or g); fn(m); w,_=check_measure(m,key or sp); E(name+'_FAIL',w!=[])
    def tx(m,el): return [t for t in m['texts'] if t['el']==el][0]
    bad('scroll_overflow',lambda m:tx(m,'meaning').update(sw=180))
    bad('text_outside_container',lambda m:tx(m,'meaning').update(box=[24,24,900,24]))
    bad('inline_text',lambda m:tx(m,'meaning').update(display='inline'))
    bad('three_lines',lambda m:tx(m,'meaning').update(lines=3))
    bad('ellipsis',lambda m:tx(m,'meaning').update(text='n. 环境…'))
    bad('el_overlap',lambda m:m['els']['skip'].update(box=m['els']['progress']['box']))
    bad('under_keyboard',lambda m:m['els']['progress'].update(box=[130,830,560,40]))
    bad('untracked',lambda m:m.update(untracked=['说明']))
    bad('hidden_text',lambda m:m['texts'][0].update(visible=False))
    bad('data_primary',lambda m:m.update(primaries=1))
    bad('dark_stage',lambda m:m.update(stage_bg='rgb(30, 30, 30)'))
    bad('card_border',lambda m:m['decor'].append({'tag':'div','el':'meaning','box':[130,300,560,40],'bg':'rgba(0, 0, 0, 0)','border':[1,1,1,1],'shadow':'none','visible':True}))
    bad('card_shadow',lambda m:m['decor'].append({'tag':'div','el':'meaning','box':[130,300,560,40],'bg':'rgba(0, 0, 0, 0)','border':[0,0,0,0],'shadow':'rgba(0,0,0,.1) 0px 2px 4px','visible':True}))
    bad('solid_button',lambda m:m['decor'].append({'tag':'div','el':'submit_text','box':[700,203,90,44],'bg':'rgb(82, 109, 246)','border':[0,0,0,0],'shadow':'none','visible':True}))
    bad('feedback_block',lambda m:m['decor'].append({'tag':'div','el':'letters','box':[130,180,46,90],'bg':'rgb(213, 244, 230)','border':[0,0,0,0],'shadow':'none','visible':True}))
    bad('el_bg',lambda m:m['els']['skip'].update(bg='rgb(238, 241, 255)'))
    bad('no_progress_bar',lambda m:m.update(decor=[d for d in m['decor'] if d['el']!='progress']))
    bad('progress_no_count',lambda m:tx(m,'progress').update(text='进度'))
    bad('skip_small',lambda m:m['els']['skip'].update(box=[330,760,120,30]))
    bad('skip_near_kbd',lambda m:m['els']['skip'].update(box=[330,806,120,44]))
    bad('submit_left',lambda m:m['els']['submit_text'].update(box=[20,203,90,44]))
    bad('submit_no_arrow',lambda m:tx(m,'submit_text').update(text='提交'))
    bad('no_return_key',lambda m:m.update(keys=[]))
    bad('return_key_left',lambda m:m['keys'][0].update(box=[10,1100,110,70]))
    bad('return_key_no_submit',lambda m:m['keys'][0].update(text='return'))
    bad('letters_offcenter',lambda m:m['els']['letters'].update(box=[20,180,560,90]))
    bad('letters_sans',lambda m:[t.update(family='"Microsoft YaHei", sans-serif') for t in m['texts'] if t['el']=='letters'])
    bad('letters_small',lambda m:[t.update(font_px=30) for t in m['texts'] if t['el']=='letters'])
    bad('meaning_above_letters',lambda m:m['els']['meaning'].update(box=[130,130,560,40]))
    bad('secondary_big',lambda m:tx(m,'retry_counter').update(font_px=20))
    bad('secondary_dark',lambda m:tx(m,'skip').update(color='rgb(82, 109, 246)'))
    bad('two_annots',lambda m:m['annots'].append({'name':'x','box':[400,1150,100,16],'visible':True}))
    bad('annot_no_assume',lambda m:tx(m,'annot:kbd').update(text='软键盘 320'))
    bad('slots_reveal_more',lambda m:m['slots'][5].update(text='r',state='ok'))
    bad('empty_slot_letter',lambda m:m['slots'][6].update(text='o'))
    bad('ok_not_green',lambda m:m['slots'][0].update(color=INK))
    bad('err_not_red',lambda m:m['slots'][4].update(color=INK))
    bad('answer_text',lambda m:tx(m,'meaning').update(text='n. 环境 '+bytes.fromhex('656e7669726f6e6d656e74').decode()))
    bad('tail_text',lambda m:tx(m,'meaning').update(text='n. 环境 '+bytes.fromhex('726f6e6d656e74').decode()))
    bad('ascii_word',lambda m:tx(m,'meaning').update(text='abcdefg'))
    bad('kbd_geom',lambda m:m['els']['keyboard'].update(box=[0,900,820,280]))
    bad('missing_phonetic',lambda m:m['els'].pop('phonetic'))
    bad('count_above_r2',lambda m:m['texts'].extend([dict(tx(m,'annot:kbd'),box=[400+i,1100,1,1],container=[400+i,1100,1,1],text='键') for i in range(40)]))
    bad('dict_phonetic_el',lambda m:m['els'].update(phonetic={'box':[500,60,160,30],'bg':'rgba(0, 0, 0, 0)','visible':True,'in_stage':True}),gd,dl)
    bad('dict_phonetic_text',lambda m:tx(m,'meaning').update(text='n. 环境 /ɪnˈv/'),gd,dl)
    bad('dict_length_hint',lambda m:tx(m,'meaning').update(text='n. 环境 11 个字母'),gd,dl)
    bad('dict_reveals_length',lambda m:m.update(slots=m['slots'][:3]+[dict(m['slots'][3]) for _ in range(8)]),gd,dl)
    bad('dict_colored',lambda m:m['slots'][0].update(color=GREEN),gd,dl)
    E('src_script_FAIL',src_static_checks('<div enterkeyhint="done"><script>1</script></div>','x')!=[])
    E('src_vw_FAIL',src_static_checks('<style>a{width:10vw}</style> enterkeyhint="done"','x')!=[])
    E('src_no_enterkeyhint_FAIL',src_static_checks('<div id="stage"></div>','x')!=[])
    E('src_answer_split_FAIL',src_static_checks('<i>e</i><i>n</i><i>v</i><i>i</i><!-- '+bytes.fromhex('726f6e6d656e74').decode()+' --> enterkeyhint="go"','x')!=[])
    E('src_ok_PASS',src_static_checks('<style>a{width:10px;background:url(data:image/png;base64,AA)}</style><div id="stage" data-enterkeyhint="done"></div>','x')==[])
    e=spec_entry(g,sp,{'visible_text_count':9,'above_keyboard_text_count':9})
    E('cmp_same_PASS',cmp_spec(json.loads(json.dumps(e)),e,sp)==[])
    e2=json.loads(json.dumps(e)); e2['elements']['letters'][1]+=5; E('cmp_moved_FAIL',cmp_spec(e2,e,sp)!=[])
    td=Path(tempfile.mkdtemp(prefix='gate_s6a_r3b_')); out=td/OUT
    try:
        out.mkdir(parents=True); (out/STATUS).write_text('结论：PASS\n软键盘高度为假设值 r2→r3 enterkeyhint 44','utf-8')
        E('status_good_PASS',check_status(out)==[])
        (out/STATUS).write_text('结论：进行中\n软键盘 假设 r2 enterkeyhint 44','utf-8'); E('status_inprogress_FAIL',check_status(out)!=[])
        (out/STATUS).write_text('结论：PASS\n软键盘高度为假设值 r2→r3 enterkeyhint 44','utf-8')
        for rel in NEED_EV:
            (out/rel).parent.mkdir(parents=True,exist_ok=True)
            if not (out/rel).exists(): (out/rel).write_text('x '+rel,'utf-8')
        ev=''.join(f'evidence={r} sha256={sha(out/r)}\n' for r in NEED_EV)
        (out/EXITF).write_text('\ufeff'+FIRST+'\n'+ev,encoding='utf-8'); E('exit_good_PASS',check_exit(out)==[])
        (out/EXITF).write_text(FIRST+'\\n'+ev,encoding='utf-8'); E('exit_literal_n_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text('S6a_r2 PASS\n'+ev,encoding='utf-8'); E('exit_r2_firstline_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence='+HTML+' ','evidence=x '),encoding='utf-8'); E('exit_lacks_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev,encoding='utf-8'); (out/STATUS).write_text('结论：改','utf-8'); E('exit_sha_mismatch_FAIL',check_exit(out)!=[])
        h='<p>示意 与 TypeWords 不同：交卷前不显示完整单词</p>'+'<figure><figcaption>一句。</figcaption></figure>'*4+'<ol id="changes"><li>a</li><li>b</li></ol>'
        (out/HTML).write_text(h,'utf-8'); E('html_shape_PASS',[x for x in check_html(out) if not x.startswith(('html_not_embedding','html_embeds_'))]==[])
        (out/HTML).write_text(h.replace('与 TypeWords 不同',''),'utf-8'); E('html_lacks_diff_note_FAIL',[x for x in check_html(out) if 'TypeWords' in x]!=[])
        (out/HTML).write_text(h.replace('<li>b</li>','<li>b</li><li>c</li><li>d</li>'),'utf-8'); E('html_4changes_FAIL',[x for x in check_html(out) if 'changes' in x]!=[])
        (out/HTML).write_text(h.replace('一句。','第一句。第二句。'),'utf-8'); E('html_two_sentences_FAIL',[x for x in check_html(out) if 'caption' in x]!=[])
        (out/'src'/'a.html').write_text('<!-- '+bytes.fromhex('656e7669726f6e6d656e74').decode()+' -->','utf-8'); E('answer_in_out_FAIL',check_out(out)!=[])
        (out/'src'/'a.html').unlink(); (out/'ref.png').write_bytes(b'x'); E('extra_png_FAIL',check_out(out)!=[]); (out/'ref.png').unlink()
        zp=td/'z.zip'
        with zipfile.ZipFile(zp,'w') as z:
            z.writestr(OUT+'/'+HTML,'<html></html>')
            for n in NAMES: z.writestr(f'{OUT}/shots/{n}.png','x')
        E('zip_good_PASS',zipcheck(zp)==[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr(OUT+'/'+HTML,'<a href="https://e.com">'); z.writestr('in/ref/words.png','x')
        E('zip_bad_FAIL',zipcheck(zp)!=[])
        good_spec={'keyboard_assumed':True,'keyboard_state':'raised','keyboard_px':{'portrait':320,'landscape':400},'enterkeyhint':'done',
                   'required_copy':{'submit':'提交','submit_text':'提交 ↵','skip':'跳过（Tab）','nav_prev':'← 上一词','nav_next':'下一词 →','retry_counter':'回炉 2','annot':'软键盘高度为假设值 320px','phonetic':'/ɪnˈvaɪ/'}}
        (out/SPEC).write_text(json.dumps(good_spec,ensure_ascii=False),'utf-8'); E('checkspec_good_PASS',check_spec_only(td)==[])
        bad_spec=dict(good_spec); bad_spec['required_copy']={k:v.replace('提交','').replace('跳过（Tab）','skip') for k,v in good_spec['required_copy'].items()}; bad_spec['keyboard_assumed']=False
        (out/SPEC).write_text(json.dumps(bad_spec,ensure_ascii=False),'utf-8'); E('checkspec_bad_FAIL',check_spec_only(td)!=[])
        (out/SPEC).unlink()
    finally: shutil.rmtree(td,ignore_errors=True)
    print('SELFTEST_RESULT='+('PASS' if ok else 'FAIL')); return 0 if ok else 1

def render_selftest(seg):
    """真渲染自检：好页实测无溢出；溢出页 scrollWidth>clientWidth 被抓到；截图尺寸对；Georgia 衬线可用。"""
    seg=Path(seg); d=seg/'tmp_render_selftest'; d.mkdir(parents=True,exist_ok=True); ok=True
    base='<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0}#stage{position:absolute;left:0;top:0;width:820px;height:1180px;background:#f4f5f7;font-family:"Microsoft YaHei"}.b{position:absolute;left:20px;top:20px;width:%s;height:80px;font-size:24px;%s}</style></head><body><div id="stage"><div class="b" data-el="meaning"><span data-text style="display:block;%s">n. 环境；周围状况 占位释义</span></div><div style="position:absolute;left:20px;top:200px;width:300px;height:80px" data-el="letters"><span data-text style="display:block;font:64px Georgia,serif;line-height:1.3">e</span></div></div></body></html>'
    try:
        (d/'g.html').write_text(base%('400px','',''),'utf-8'); (d/'o.html').write_text(base%('80px','overflow:hidden;','white-space:nowrap;overflow:hidden;'),'utf-8')
        g=measure(d/'g.html',820,1180,seg); o=measure(d/'o.html',820,1180,seg)
        gt=(g.get('texts') or [{}])[0]; ot=(o.get('texts') or [{}])[0]
        c1=bool(gt) and gt.get('sw',999)<=gt.get('cw',0) and g.get('stage')==[0,0,820,1180]; print(('RENDER OK ' if c1 else 'RENDER BAD ')+'good_page '+json.dumps(gt,ensure_ascii=False)[:200]); ok&=c1
        c2=bool(ot) and ot.get('sw',0)>ot.get('cw',999); print(('RENDER OK ' if c2 else 'RENDER BAD ')+'overflow_detected sw=%s cw=%s'%(ot.get('sw'),ot.get('cw'))); ok&=c2
        lt=[t for t in g.get('texts',[]) if t.get('el')=='letters']
        c4=bool(lt) and SERIF.match((lt[0].get('family') or '').split(',')[0].strip().strip('"\'')) is not None; print(('RENDER OK ' if c4 else 'RENDER BAD ')+'serif_family '+str(lt[0].get('family') if lt else None)); ok&=c4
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
        if entry: print(f'COUNT total={entry["visible_text_count"]}/r2 {R2[a[3]]} above={entry["above_keyboard_text_count"]}')
        sys.exit(0 if not w else 1)
    if len(a)>=3 and a[1]=='shots':
        bad=[n for n,(mo,o,W,H) in NAMES.items() if not shot(Path(a[2])/OUT/'src'/(n+'.html'),W,H,Path(a[2])/OUT/'shots'/(n+'.png'),a[2])]
        print('SHOTS_FAIL='+(' '.join(bad) if bad else 'none')); sys.exit(0 if not bad else 1)
    if len(a)>=3 and a[1]=='checkspec':
        w=check_spec_only(a[2]); print('CHECKSPEC_WHY='+(' '.join(w) if w else 'none')); print('CHECKSPEC_RESULT='+('PASS' if not w else 'FAIL')); sys.exit(0 if not w else 1)
    if len(a)>=3 and a[1]=='buildspec':
        w=build_spec(a[2]); print('BUILDSPEC_WHY='+(' '.join(w) if w else 'none')); sys.exit(0)
    if len(a)>=3 and a[1]=='full': sys.exit(full(a[2],int(a[3]) if len(a)>3 else 0))
    if len(a)>=3 and a[1]=='zipcheck':
        w=zipcheck(a[2]); print('ZIPCHECK_WHY='+(' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    print(__doc__); sys.exit(2)

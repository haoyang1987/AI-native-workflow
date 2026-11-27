# -*- coding: utf-8 -*-
"""ECHO_MERGE S6a 门禁（打字默写 iPad 软键盘布局示意图；2026-11-11 Web前端开发岗）。读文本一律 utf-8-sig。
用法：gate_s6a.py selftest | full <SEG> [<start_epoch>] | early_out <SEG> | zipcheck <ZIP>
 P 四张 PNG 存在、尺寸精确（820x1180 / 1180x820）、互不相同。
 J layout_spec_S6a.json：每图 mode/orientation/尺寸对；键盘占位 = 整宽底块（竖 y=860 h=320，横 y=420 h=400）；
   必需元素齐（默写态不得有 phonetic/hint），全部在图内且下边缘 <= 键盘上沿。
 H LAYOUT_S6a.html：内嵌 4 张 PNG（base64 解码字节 SHA 与 shots 一致）、无外链。
 S STATUS 中文 UTF-8 无乱码，提到「软键盘」「假设」。
 E Codex flag 首行 `S6a PASS`，真实换行，evidence 路径+sha256 runner 重算一致、mtime 晚于会话开始、不在 /tmp；必含 4 PNG+html+spec+STATUS。
 O out 内无 pdf/webp。
 Z zipcheck：zip 无 pdf/webp、含 html 与 4 PNG、html 无外链。
"""
import sys, re, json, hashlib, struct, base64, shutil, tempfile, zipfile
from pathlib import Path
OUT='out_S6a'; FIRST='S6a PASS'
STATUS='STATUS_ECHO_MERGE_S6a.md'; EXITF='EXIT_ECHO_MERGE_S6a.flag'; HTML='LAYOUT_S6a.html'; SPEC='layout_spec_S6a.json'
IMGS={'shots/s6a_spell_portrait.png':('spell','portrait',820,1180),
      'shots/s6a_spell_landscape.png':('spell','landscape',1180,820),
      'shots/s6a_dictation_portrait.png':('dictation','portrait',820,1180),
      'shots/s6a_dictation_landscape.png':('dictation','landscape',1180,820)}
KBD={'portrait':(860,320),'landscape':(420,400)}
COMMON=('meaning','audio_btn','input','feedback','retry_counter','submit','skip','kbd_hint')
SPELL_ONLY=('phonetic','hint')
NEED_EV=tuple(IMGS)+(HTML,SPEC,STATUS)
EXT=[r'(?:src|href|action|poster)\s*=\s*\\?["\']?\s*(?:https?:)?//',r'url\(\s*\\?["\']?\s*(?:https?:)?//',r'@import',r'file:///',r'https?://(?!www\.w3\.org/)']

def rtxt(p): return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def shab(b): return hashlib.sha256(b).hexdigest()
def ext_links(t): return [p for p in EXT if re.search(p,t,re.I)]
def png_size(p):
    b=Path(p).read_bytes()[:24]
    if b[:8]!=b'\x89PNG\r\n\x1a\n': return None
    return struct.unpack('>II',b[16:24])

def check_pngs(out):
    why=[]; seen={}
    for rel,(m,o,w,h) in IMGS.items():
        p=out/rel
        if not p.is_file(): why.append(f'png_missing_{rel}'); continue
        sz=png_size(p)
        if sz!=(w,h): why.append(f'png_size_{rel}_{sz}!={(w,h)}')
        s=sha(p)
        if s in seen: why.append(f'png_duplicate_{rel}={seen[s]}')
        seen[s]=rel
    return why

def rect_ok(r):
    return isinstance(r,list) and len(r)==4 and all(isinstance(v,(int,float)) for v in r) and r[2]>0 and r[3]>0

def check_spec(out):
    try: j=json.loads(rtxt(out/SPEC))
    except Exception as e: return [f'spec_unreadable:{type(e).__name__}']
    why=[]
    if j.get('keyboard_assumed') is not True: why.append('spec_keyboard_assumed_not_true')
    imgs=j.get('images') or {}
    for rel,(m,o,w,h) in IMGS.items():
        name=rel.split('/')[-1]
        d=imgs.get(name) or imgs.get(rel)
        if not isinstance(d,dict): why.append(f'spec_missing_{name}'); continue
        if d.get('mode')!=m: why.append(f'spec_mode_{name}')
        if d.get('orientation')!=o: why.append(f'spec_orient_{name}')
        if d.get('w')!=w or d.get('h')!=h: why.append(f'spec_wh_{name}')
        ky,kh=KBD[o]; k=d.get('keyboard')
        if not rect_ok(k): why.append(f'spec_kbd_rect_{name}')
        elif not (abs(k[0])<=1 and abs(k[1]-ky)<=2 and abs(k[2]-w)<=2 and abs(k[3]-kh)<=2): why.append(f'spec_kbd_geom_{name}_{k}')
        el=d.get('elements') or {}
        need=COMMON+(SPELL_ONLY if m=='spell' else ())
        for key in need:
            r=el.get(key)
            if not rect_ok(r): why.append(f'spec_el_missing_{name}_{key}'); continue
            x,y,ww,hh=r
            if x<0 or y<0 or x+ww>w+1 or y+hh>h+1: why.append(f'spec_el_outside_{name}_{key}')
            if y+hh>ky: why.append(f'spec_el_under_keyboard_{name}_{key}(bottom={y+hh}>{ky})')
        if m=='dictation':
            for key in SPELL_ONLY:
                if key in el: why.append(f'spec_dictation_has_{key}_{name}')
    return why

def check_html(out):
    p=out/HTML
    if not p.is_file(): return ['html_missing']
    t=rtxt(p); why=[]
    for x in ext_links(t): why.append(f'html_external_link[{x[:18]}]')
    blobs=set()
    for m in re.finditer(r'data:image/png;base64,([A-Za-z0-9+/=\s]+)',t):
        try: blobs.add(shab(base64.b64decode(re.sub(r'\s','',m.group(1)))))
        except Exception: why.append('html_bad_base64')
    for rel in IMGS:
        f=out/rel
        if f.is_file() and sha(f) not in blobs: why.append(f'html_not_embedding_{rel}')
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('html_no_chinese')
    return why

def check_status(out):
    try: t=rtxt(out/STATUS)
    except Exception as e: return [f'status_unreadable:{type(e).__name__}']
    why=[]
    if '\ufffd' in t: why.append('status_garbled')
    if not re.search(r'[\u4e00-\u9fff]',t): why.append('status_not_chinese')
    for k in ('软键盘','假设'):
        if k not in t: why.append(f'status_lacks_{k}')
    return why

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
        if rel.startswith('/tmp') or '/tmp/' in rel: why.append(f'evidence_in_tmp_{rel}'); continue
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
    return why

def early_out(seg):
    out=Path(seg)/OUT
    return (out/EXITF).is_file()

def zipcheck(zp):
    why=[]
    with zipfile.ZipFile(zp) as z:
        names=z.namelist()
        for n in names:
            if n.lower().endswith(('.pdf','.webp')): why.append(f'zip_has_{n}')
            if n.endswith(HTML):
                for p in ext_links(z.read(n).decode('utf-8','replace')): why.append(f'zip_html_external[{p[:18]}]')
        if not any(n.endswith(HTML) for n in names): why.append('zip_lacks_html')
        for rel in IMGS:
            if not any(n.endswith(rel) for n in names): why.append(f'zip_lacks_{rel}')
    return why

def full(seg,start=0):
    out=Path(seg)/OUT
    why=check_pngs(out)+check_spec(out)+check_html(out)+check_status(out)+check_exit(out,start)+check_out(out)
    print('GATE_WHY='+(' '.join(why) if why else 'none')); print('GATE_RESULT='+('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def selftest():
    ok=True
    def E(n,c):
        nonlocal ok; print(('SELFTEST OK ' if c else 'SELFTEST BAD ')+n); ok&=bool(c)
    import zlib
    def png(w,h,seed):
        raw=b''.join(b'\x00'+bytes([seed%256])*3*w for _ in range(1))  # 1 row is enough for header test
        def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
        return b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b'')+bytes([seed])
    td=Path(tempfile.mkdtemp(prefix='gate_s6a_')); out=td/OUT
    try:
        (out/'shots').mkdir(parents=True)
        spec={'keyboard_assumed':True,'images':{}}
        for i,(rel,(m,o,w,h)) in enumerate(IMGS.items()):
            (out/rel).write_bytes(png(w,h,i+1))
            ky,kh=KBD[o]
            el={k:[20,20+30*j,200,24] for j,k in enumerate(COMMON+(SPELL_ONLY if m=='spell' else ()))}
            spec['images'][rel.split('/')[-1]]={'w':w,'h':h,'mode':m,'orientation':o,'keyboard':[0,ky,w,kh],'elements':el}
        (out/SPEC).write_text(json.dumps(spec,ensure_ascii=False),encoding='utf-8')
        html='<html><body><p>示意</p>'+''.join(f'<img src="data:image/png;base64,{base64.b64encode((out/r).read_bytes()).decode()}">' for r in IMGS)+'<svg xmlns="http://www.w3.org/2000/svg"></svg></body></html>'
        (out/HTML).write_text(html,encoding='utf-8')
        (out/STATUS).write_text('结论：PASS 软键盘高度为假设值',encoding='utf-8')
        E('png_good_PASS',check_pngs(out)==[])
        E('spec_good_PASS',check_spec(out)==[])
        E('html_good_PASS',check_html(out)==[])
        E('status_good_PASS',check_status(out)==[])
        ev=''.join(f'evidence={n} sha256={sha(out/n)}\n' for n in NEED_EV)
        (out/EXITF).write_text('\ufeff'+FIRST+'\n'+ev,encoding='utf-8'); E('exit_good_BOM_PASS',check_exit(out)==[])
        (out/EXITF).write_text(FIRST+'\\n'+ev,encoding='utf-8'); E('exit_literal_backslash_n_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text('PASS echo_S6a codex_exit=0 gate_ok\n'+ev,encoding='utf-8'); E('runner_format_in_codex_exit_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence='+HTML+' ','evidence=x '),encoding='utf-8'); E('evidence_lacks_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev.replace('evidence='+STATUS+' ','evidence=/tmp/'+STATUS+' '),encoding='utf-8'); E('evidence_tmp_FAIL',check_exit(out)!=[])
        (out/EXITF).write_text(FIRST+'\n'+ev,encoding='utf-8'); (out/STATUS).write_text('结论：PASS 软键盘高度为假设值 改',encoding='utf-8'); E('sha_mismatch_FAIL',check_exit(out)!=[])
        (out/STATUS).write_text('hello',encoding='utf-8'); E('status_not_chinese_FAIL',check_status(out)!=[])
        r0='shots/s6a_spell_portrait.png'; good=(out/r0).read_bytes()
        (out/r0).write_bytes(png(821,1180,9)); E('png_size_FAIL',check_pngs(out)!=[]); E('html_not_embedding_FAIL',check_html(out)!=[])
        (out/r0).write_bytes((out/'shots/s6a_dictation_portrait.png').read_bytes()); E('png_dup_FAIL',check_pngs(out)!=[])
        (out/r0).write_bytes(good)
        s2=json.loads(json.dumps(spec)); s2['images']['s6a_spell_portrait.png']['elements']['input']=[20,850,200,40]
        (out/SPEC).write_text(json.dumps(s2),encoding='utf-8'); E('spec_under_kbd_FAIL',check_spec(out)!=[])
        s3=json.loads(json.dumps(spec)); s3['images']['s6a_dictation_landscape.png']['elements']['hint']=[20,20,50,20]
        (out/SPEC).write_text(json.dumps(s3),encoding='utf-8'); E('spec_dictation_hint_FAIL',check_spec(out)!=[])
        s4=json.loads(json.dumps(spec)); del s4['images']['s6a_spell_landscape.png']['elements']['phonetic']
        (out/SPEC).write_text(json.dumps(s4),encoding='utf-8'); E('spec_spell_no_phonetic_FAIL',check_spec(out)!=[])
        s5=json.loads(json.dumps(spec)); s5['images']['s6a_spell_landscape.png']['keyboard']=[0,500,1180,320]
        (out/SPEC).write_text(json.dumps(s5),encoding='utf-8'); E('spec_kbd_geom_FAIL',check_spec(out)!=[])
        (out/HTML).write_text(html.replace('<p>','<img src="https://x.com/a.png"><p>'),encoding='utf-8'); E('html_extlink_FAIL',check_html(out)!=[])
        E('ext_protorel_FAIL',ext_links('<script src="//cdn.x/a.js">')!=[])
        zp=td/'z.zip'
        with zipfile.ZipFile(zp,'w') as z:
            z.writestr(OUT+'/'+HTML,'<html></html>')
            for r in IMGS: z.writestr(OUT+'/'+r,'x')
        E('zip_good_PASS',zipcheck(zp)==[])
        with zipfile.ZipFile(zp,'w') as z: z.writestr(OUT+'/'+HTML,'<a href="https://e.com">'); z.writestr(OUT+'/a.webp','x')
        E('zip_bad_FAIL',zipcheck(zp)!=[])
    finally: shutil.rmtree(td,ignore_errors=True)
    print('SELFTEST_RESULT='+('PASS' if ok else 'FAIL')); return 0 if ok else 1

if __name__=='__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a=sys.argv
    if len(a)>=2 and a[1]=='selftest': sys.exit(selftest())
    if len(a)>=3 and a[1]=='full': sys.exit(full(a[2],int(a[3]) if len(a)>3 else 0))
    if len(a)>=3 and a[1]=='early_out': sys.exit(0 if early_out(a[2]) else 1)
    if len(a)>=3 and a[1]=='zipcheck':
        w=zipcheck(a[2]); print('ZIPCHECK_WHY='+(' '.join(w) if w else 'none')); sys.exit(0 if not w else 1)
    print(__doc__); sys.exit(2)

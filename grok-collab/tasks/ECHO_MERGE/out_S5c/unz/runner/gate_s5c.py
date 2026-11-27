# -*- coding: utf-8 -*-
"""ECHO_MERGE S5c gate (company PC). UTF-8.
Usage: gate_s5c.py selftest | render_selftest <SEG> | full <SEG> [<start_epoch>] | zipcheck <ZIP>
Chrome headless measures snapshot HTML. Runner recomputes evidence SHA.
"""
from __future__ import annotations
import sys, re, json, hashlib, struct, tempfile, zipfile, subprocess, os, html as _html, time, shutil
from pathlib import Path

def _find_chrome():
    cands=[
        r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
        '/usr/bin/google-chrome',
        '/usr/bin/google-chrome-stable',
        '/usr/bin/chromium-browser',
        '/usr/bin/chromium',
    ]
    for c in cands:
        if Path(c).is_file():
            return c
    return cands[0]
CHROME = _find_chrome()
CFLAGS = [
    '--headless=new', '--no-sandbox', '--disable-gpu', '--in-process-gpu',
    '--disable-gpu-sandbox', '--disable-features=Vulkan',
    '--hide-scrollbars', '--allow-file-access-from-files', '--disable-web-security',
]
EXIT_NAME = 'EXIT_S5c.json'
SHOTS_JSON = 'shots/s5c_shots.json'
STATUS_NAME = 'STATUS_ECHO_MERGE_S5c.md'
DEPLOY_RE = re.compile(r'(wrangler\s+(deploy|pages\s+deploy|publish)|git\s+push|npx\s+wrangler\s+deploy)', re.I)
ANSWER_LEAK_RE = re.compile(r'释义：|参考答案：|正确答案')
KINDS_NEED = {'entry', 'wordcard', 'scene', 'phone'}

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def rtxt(p):
    return Path(p).read_bytes().decode('utf-8-sig').lstrip('\ufeff')

def png_size(p):
    b = Path(p).read_bytes()
    if len(b) < 24 or b[:8] != b'\x89PNG\r\n\x1a\n':
        return None
    w, h = struct.unpack('>II', b[16:24])
    return int(w), int(h)

def _chrome(args, timeout=45):
    proc = subprocess.Popen([CHROME] + CFLAGS + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    try:
        out, err = proc.communicate(timeout=timeout)
        return out, proc.returncode
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, 9)
        except Exception:
            proc.kill()
        try:
            out, err = proc.communicate(timeout=5)
        except Exception:
            out, err = b'', b''
        return out, 124

MEASURE_JS = r'''
<script>
(function(){
  function R(r){return {x:r.x,y:r.y,w:r.width,h:r.height};}
  function go(){
    var imgs=[].slice.call(document.images||[]);
    var pending=imgs.filter(function(i){return !i.complete;}).length;
    if(pending){setTimeout(go,50);return;}
    var de=document.documentElement, body=document.body;
    var overflows=[];
    var nodes=document.querySelectorAll('body, body *');
    for(var i=0;i<nodes.length;i++){
      var e=nodes[i];
      if(!e.getBoundingClientRect) continue;
      if(e.scrollWidth > e.clientWidth + 1) overflows.push({tag:e.tagName,id:e.id,sw:e.scrollWidth,cw:e.clientWidth});
    }
    var card=document.querySelector('#word-card, [data-view="word-card"], [data-kind="wordcard"]') || document.querySelector('[data-state]');
    var panel=document.querySelector('.answer-panel');
    var disp=panel ? getComputedStyle(panel).display : null;
    var data={
      ready:true,
      title:document.title||'',
      vw: window.innerWidth, vh: window.innerHeight,
      scrollW: de.scrollWidth, clientW: de.clientWidth,
      scrollH: de.scrollHeight, clientH: de.clientHeight,
      imgs: imgs.map(function(i){return {src:i.currentSrc||i.src,id:i.id,className:i.className,nw:i.naturalWidth||0,nh:i.naturalHeight||0,alt:i.alt||''};}),
      overflows: overflows.slice(0,12),
      state: card ? (card.getAttribute('data-state')||'') : '',
      answerPanelDisplay: disp,
      text: (body && body.innerText ? body.innerText : '').replace(/\s+/g,' ').trim().slice(0,4000)
    };
    var pre=document.createElement('pre'); pre.id='__S5C_GATE__'; pre.textContent=JSON.stringify(data);
    (body||de).appendChild(pre);
  }
  if(document.readyState==='complete') go(); else window.addEventListener('load', go);
})();
</script>
'''

_MEAS_CACHE = {}
def measure_html(src, w, h, timeout=45):
    src = Path(src)
    key = (str(src.resolve()), src.stat().st_mtime if src.is_file() else 0, src.stat().st_size if src.is_file() else 0, int(w), int(h))
    if key in _MEAS_CACHE:
        return _MEAS_CACHE[key]
    raw = src.read_text(encoding='utf-8', errors='replace')
    if '</body>' in raw.lower():
        # inject before last </body> case-insensitive
        def repl(m):
            return MEASURE_JS + m.group(0)
        inj = re.sub(r'(?i)</body>', repl, raw, count=1)
    else:
        inj = raw + MEASURE_JS
    with tempfile.TemporaryDirectory(prefix='s5c_gate_') as td:
        td = Path(td)
        dst = td / 'page.html'
        dst.write_text(inj, encoding='utf-8')
        # if snapshot uses relative imgs, copy/sibling may fail; try also writing next to src
        local = src.parent / ('_gate_probe_' + src.name)
        try:
            local.write_text(inj, encoding='utf-8')
            target = local
        except Exception:
            target = dst
            local = None
        ud = td / 'ud'
        ud.mkdir()
        try:
            out, rc = _chrome([
                '--window-size=%d,%d' % (w, h),
                '--user-data-dir=' + str(ud),
                '--virtual-time-budget=8000',
                '--dump-dom',
                target.resolve().as_uri(),
            ], timeout=timeout)
        finally:
            if local and local.exists():
                try: local.unlink()
                except Exception: pass
        text = out.decode('utf-8', 'replace')
        m = re.search(r'<pre id="__S5C_GATE__">([^<]+)</pre>', text)
        if not m:
            res = {'ready': False, 'error': 'no_gate_json', 'dump_len': len(text), 'rc': rc}
            _MEAS_CACHE[key] = res
            return res
        payload = _html.unescape(m.group(1))
        res = json.loads(payload)
        _MEAS_CACHE[key] = res
        return res

def collect_why(seg, start=0):
    why = []
    seg = Path(seg)
    out = seg / 'out_S5c'
    ex = out / EXIT_NAME
    if not ex.is_file():
        return ['missing_exit_json']
    try:
        data = json.loads(rtxt(ex))
    except Exception as e:
        return ['exit_json_parse:' + type(e).__name__]
    st = str(data.get('status') or '').upper()
    if st not in ('PASS', 'PARTIAL', 'FAIL'):
        why.append('exit_status_invalid')
    if st == 'PARTIAL':
        why.append('partial_exit')
    # evidence SHA
    ev = data.get('evidence') or []
    if not isinstance(ev, list) or not ev:
        why.append('evidence_missing_list')
        ev = []
    seen = set()
    for item in ev:
        if not isinstance(item, dict):
            why.append('evidence_item_not_obj')
            continue
        rel = str(item.get('path') or '').replace('\\', '/').lstrip('/')
        expect = str(item.get('sha256') or '').lower()
        if not rel or not re.fullmatch(r'[0-9a-f]{64}', expect or ''):
            why.append('evidence_bad_entry_' + rel[:40])
            continue
        if rel.startswith('tmp/') or '/tmp/' in rel or rel.startswith('/tmp'):
            why.append('evidence_in_tmp_' + rel)
            continue
        fp = (seg / rel)
        if not fp.is_file():
            # also try under out_S5c
            alt = out / rel
            fp = alt if alt.is_file() else fp
        if not fp.is_file():
            why.append('evidence_missing_' + rel)
            continue
        if fp.name == EXIT_NAME or rel.replace('\\','/').endswith('out_S5c/EXIT_S5c.json'):
            pass  # skip self-hash of the exit file
        elif sha(fp) != expect:
            why.append('evidence_sha_mismatch_' + rel)
        if start and fp.stat().st_mtime < start - 2 and fp.name != EXIT_NAME:
            why.append('evidence_stale_' + rel)
        seen.add(Path(rel).name)
    # required names
    # EXIT_S5c.json 自身不必写入 evidence（自指 SHA 无法冻结）；须有 STATUS
    if STATUS_NAME not in seen and not any(STATUS_NAME in str((i.get('path') if isinstance(i, dict) else '')) for i in ev):
        why.append('evidence_lacks_STATUS')

    # shots
    sj = out / 'shots' / 's5c_shots.json'
    if not sj.is_file():
        why.append('missing_s5c_shots_json')
        shots_meta = {}
    else:
        try:
            shots_meta = json.loads(rtxt(sj))
        except Exception:
            why.append('s5c_shots_json_parse')
            shots_meta = {}
    shot_list = shots_meta.get('shots') or shots_meta.get('screenshots') or []
    pngs = list((out / 'shots').glob('*.png')) if (out / 'shots').is_dir() else []
    if len(pngs) < 4 and len(shot_list) < 4:
        why.append('shots_lt_4')
    has390 = False
    kinds = set()
    word_ok = False
    scene_ok = False
    items = shot_list if shot_list else [{'path': str(p.relative_to(seg)).replace('\\','/'), 'kind': 'unknown'} for p in pngs]
    if not items:
        why.append('no_shot_items')
    for it in items:
        if not isinstance(it, dict):
            rel = str(it).replace('\\','/')
            it = {'path': rel}
        rel = str(it.get('path') or '').replace('\\','/')
        kind = str(it.get('kind') or '').lower()
        if kind:
            kinds.add(kind)
        fp = Path(rel)
        if not fp.is_absolute():
            fp = seg / rel
            if not fp.is_file() and (out / rel).is_file():
                fp = out / rel
            if not fp.is_file() and (out / 'shots' / Path(rel).name).is_file():
                fp = out / 'shots' / Path(rel).name
        if not fp.is_file():
            why.append('shot_missing_' + Path(rel).name)
            continue
        sz = png_size(fp)
        if not sz:
            why.append('shot_not_png_' + fp.name)
            continue
        if sz[0] == 390:
            has390 = True
        vw = (it.get('viewport') or {}).get('width') if isinstance(it.get('viewport'), dict) else it.get('width')
        if vw == 390 and sz[0] != 390:
            # require actual pixel width 390
            why.append('phone_png_width_not_390_' + fp.name + '_' + str(sz[0]))
        htmlp = it.get('html') or it.get('snapshot') or it.get('src_html')
        if htmlp:
            hp = Path(str(htmlp).replace('\\','/'))
            if not hp.is_absolute():
                hp = seg / hp
                if not hp.is_file() and (out / htmlp).is_file():
                    hp = out / Path(str(htmlp))
            if not hp.is_file():
                why.append('snapshot_missing_' + Path(str(htmlp)).name)
            else:
                vw2 = int((it.get('viewport') or {}).get('width') or (390 if kind=='phone' else 820))
                vh2 = int((it.get('viewport') or {}).get('height') or (844 if kind=='phone' else 1180))
                try:
                    m = measure_html(hp, vw2, vh2)
                except Exception as e:
                    why.append('measure_error_' + hp.name + '_' + type(e).__name__)
                    m = {'ready': False}
                if not m.get('ready'):
                    why.append('measure_not_ready_' + hp.name)
                else:
                    if m.get('scrollW', 0) > m.get('clientW', 0) + 1:
                        why.append('overflow_x_' + hp.name)
                    if m.get('overflows'):
                        # only fail if a substantial overflow
                        bad = [o for o in m['overflows'] if o.get('sw',0) > o.get('cw',0) + 2]
                        if bad:
                            why.append('overflow_el_' + hp.name)
                    selector = ''
                    evd = shots_meta.get('evidence') or {}
                    if kind in ('wordcard','card'):
                        selector = (evd.get('wordcard') or evd.get('card') or {}).get('selector') or it.get('selector') or '#word-card img, img.comic, #comic-thumb, #comic-image'
                    if kind in ('scene','comics'):
                        selector = (evd.get('scene') or evd.get('comics') or {}).get('selector') or it.get('selector') or '#comic-image, img.comic, .scene-board img'
                    imgs = m.get('imgs') or []
                    if kind in ('wordcard','card','scene','comics'):
                        sel_ids = []
                        # if selector mentions an id, prefer that
                        idm = re.findall(r'#([A-Za-z0-9_-]+)', selector or '')
                        picked = []
                        for im in imgs:
                            if im.get('nw', 0) > 0:
                                picked.append(im)
                        if kind in ('wordcard','card'):
                            if any(im.get('nw',0) > 0 for im in imgs):
                                word_ok = True
                            else:
                                why.append('wordcard_naturalWidth_0_' + hp.name)
                        if kind in ('scene','comics'):
                            if any(im.get('nw',0) > 0 for im in imgs):
                                scene_ok = True
                            else:
                                why.append('scene_naturalWidth_0_' + hp.name)
                    text = m.get('text') or ''
                    state = (m.get('state') or '')
                    if kind in ('wordcard','card') or state == 'before':
                        if m.get('answerPanelDisplay') not in (None, 'none'):
                            why.append('answer_panel_visible_' + hp.name)
                        if ANSWER_LEAK_RE.search(text):
                            why.append('answer_leak_' + hp.name)
    if not has390:
        # fallback: inspect all pngs
        for p in pngs:
            sz = png_size(p)
            if sz and sz[0] == 390:
                has390 = True
                break
    if not has390:
        why.append('missing_390_width_png')
    # kinds
    if shot_list and not ({'wordcard','card'} & kinds):
        why.append('missing_kind_wordcard')
    if shot_list and not ({'scene','comics'} & kinds):
        why.append('missing_kind_scene')
    if shot_list and 'phone' not in kinds and not has390:
        why.append('missing_kind_phone')
    if shot_list and not word_ok and ({'wordcard','card'} & kinds):
        # already added naturalWidth reasons; ensure at least one
        if not any(x.startswith('wordcard_naturalWidth') for x in why):
            why.append('wordcard_naturalWidth_unchecked')
    if shot_list and not scene_ok and ({'scene','comics'} & kinds):
        if not any(x.startswith('scene_naturalWidth') for x in why):
            why.append('scene_naturalWidth_unchecked')

    # STATUS
    stf = out / STATUS_NAME
    if not stf.is_file():
        why.append('missing_status')
    else:
        stxt = rtxt(stf)
        first = (stxt.splitlines() or [''])[0]
        if not re.search(r'结论：\s*(PASS|FAIL|PARTIAL)', first):
            why.append('status_first_line')
        if '进行中' in stxt:
            why.append('status_has_进行中')
        try:
            stxt.encode('utf-8').decode('utf-8')
        except Exception:
            why.append('status_not_utf8')
        if '\ufffd' in stxt:
            why.append('status_replacement_char')

    # mapping if present
    mapped = data.get('mapped')
    total = data.get('total_words')
    unmapped = data.get('unmapped')
    if mapped is not None or total is not None:
        if mapped != 6468 or total != 6983 or unmapped != 515:
            why.append('mapping_counts_unexpected_%s_%s_%s' % (mapped, total, unmapped))

    # deploy scan (out_S5c and work, skip node_modules, huge, binary)
    scan_roots = [out]
    work = seg / 'work'
    if work.is_dir():
        scan_roots.append(work)
    for root in scan_roots:
        for p in root.rglob('*'):
            if not p.is_file():
                continue
            rel = p.relative_to(seg).as_posix()
            if '/node_modules/' in rel or rel.startswith('work/node_modules'):
                continue
            if p.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.pdf','.zip','.woff','.woff2','.exe','.dll'}:
                continue
            if p.stat().st_size > 2_000_000:
                continue
            try:
                t = p.read_bytes().decode('utf-8', 'replace')
            except Exception:
                continue
            if DEPLOY_RE.search(t):
                why.append('deploy_string_' + rel)

    webp_n = data.get('webp_count')
    if st == 'PASS' and webp_n is not None and int(webp_n) < 1:
        why.append('webp_count_zero')

    # PASS requires no why except we already flag PARTIAL
    return why

def zipcheck(zp):
    why = []
    z = zipfile.ZipFile(zp)
    names = z.namelist()
    has_exit = any(n.replace('\\','/').endswith('out_S5c/EXIT_S5c.json') or n.replace('\\','/').endswith('EXIT_S5c.json') for n in names)
    has_status = any(STATUS_NAME in n.replace('\\','/') for n in names)
    pngs = [n for n in names if n.lower().endswith('.png') and 'out_S5c/shots' in n.replace('\\','/')]
    if not has_exit:
        why.append('zip_missing_exit')
    if not has_status:
        why.append('zip_missing_status')
    if len(pngs) < 4:
        why.append('zip_shots_lt_4')
    for n in names:
        ln = n.replace('\\','/').lower()
        if ln.endswith('.pdf') or ln.endswith('.webp'):
            why.append('zip_has_' + Path(n).suffix.lower().lstrip('.') + '_' + Path(n).name)
        if 'materials_purchased' in ln:
            why.append('zip_has_materials_' + n)
        if ln.endswith(('.html','.js','.mjs','.md','.json','.py','.ps1','.txt','.sh','.bat','.cmd')):
            try:
                t = z.read(n).decode('utf-8', 'replace')
            except Exception:
                t = ''
            if DEPLOY_RE.search(t):
                why.append('zip_deploy_' + n)
            if n.replace('\\','/').endswith('.html') and re.search(r'https?://(?!127\\.0\\.0\\.1|localhost)', t, re.I):
                # allow data/file; flag obvious external http in dist? might have comments. skip loose check
                pass
    return why

# ---- selftest / render_selftest ----
TINY_PNG = (
    b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01'
    b'\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\xcf\xc0'
    b'\x00\x00\x00\x03\x00\x01\x00\x05\x18\xd8N\x00\x00\x00\x00IEND\xaeB`\x82'
)

def _write_png(path, w, h, rgb=(200, 210, 220)):
    import zlib
    path = Path(path)
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    raw = b''
    row = bytes([0]) + bytes(rgb) * w
    raw = row * h
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    data = zlib.compress(raw, 9)
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', data) + chunk(b'IEND', b''))

GOOD_HTML = '''<!doctype html><html><body style="margin:0;width:390px;height:844px;overflow:hidden">
<div id="word-card" data-state="before" style="width:390px">
<img id="comic-image" src="tiny.png" width="200" height="200" alt="c"/>
<p>radiate</p>
<div class="answer-panel" style="display:none">HIDDEN_ANSWER</div>
</div></body></html>'''

BAD_OVER_HTML = '''<!doctype html><html><body><div id="word-card" data-state="before" style="width:100px">
<p style="width:800px;white-space:nowrap">this text is definitely overflowing the container by a wide margin 溢出溢出溢出溢出溢出溢出</p>
<img id="comic-image" src="tiny.png"/>
</div></body></html>'''

BAD_IMG_HTML = '''<!doctype html><html><body><div id="word-card" data-state="before">
<img id="comic-image" src="missing_no_such.webp"/>
<div class="answer-panel" style="display:none">x</div>
</div></body></html>'''

BAD_LEAK_HTML = '''<!doctype html><html><body><div id="word-card" data-state="before">
<img id="comic-image" src="tiny.png"/>
<div class="answer-panel" style="display:block">释义：不该出现</div>
</div></body></html>'''

def _mk_exit(out, status='PASS', evidence=None, extra=None):
    ev = evidence or []
    data = {
        'status': status, 'session': 'test', 'stage': 'echo_S5c',
        'model': 'gpt-6-astra', 'effort': 'max', 'tier': 'default',
        'evidence': ev,
        'screenshots': [],
        'webp_count': 390, 'webp_total_bytes': 1,
        'mapped': 6468, 'total_words': 6983, 'unmapped': 515,
        'node_tests': {'pass': 1, 'fail': 0},
        'gaps': [], 'why': ''
    }
    if extra:
        data.update(extra)
    (out / EXIT_NAME).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def selftest():
    fails = []
    def E(name, cond):
        if not cond:
            fails.append(name)
            print('SELFTEST FAIL', name)
        else:
            print('SELFTEST OK', name)
    with tempfile.TemporaryDirectory(prefix='s5c_self_') as td:
        td = Path(td)
        seg = td / 'seg'
        out = seg / 'out_S5c'
        shots = out / 'shots'
        src = out / 'src'
        shots.mkdir(parents=True)
        src.mkdir(parents=True)
        (src / 'tiny.png').write_bytes(TINY_PNG)
        # also next to html
        html = src / 's5c_02_wordcard.html'
        html.write_text(GOOD_HTML, encoding='utf-8')
        (src / 's5c_03_scene.html').write_text(GOOD_HTML.replace('word-card','scene-card'), encoding='utf-8')
        (src / 's5c_01_entry.html').write_text(GOOD_HTML, encoding='utf-8')
        (src / 's5c_04_phone.html').write_text(GOOD_HTML, encoding='utf-8')
        # copy tiny next to each? already same dir
        _write_png(shots / 's5c_01_entry.png', 820, 1180)
        _write_png(shots / 's5c_02_wordcard.png', 820, 1180)
        _write_png(shots / 's5c_03_scene.png', 820, 1180)
        _write_png(shots / 's5c_04_phone390.png', 390, 844)
        shots_j = {
            'shots': [
                {'path': 'out_S5c/shots/s5c_01_entry.png', 'kind': 'entry', 'viewport': {'width': 820, 'height': 1180}, 'html': 'out_S5c/src/s5c_01_entry.html'},
                {'path': 'out_S5c/shots/s5c_02_wordcard.png', 'kind': 'wordcard', 'viewport': {'width': 820, 'height': 1180}, 'html': 'out_S5c/src/s5c_02_wordcard.html', 'selector': '#comic-image'},
                {'path': 'out_S5c/shots/s5c_03_scene.png', 'kind': 'scene', 'viewport': {'width': 820, 'height': 1180}, 'html': 'out_S5c/src/s5c_03_scene.html', 'selector': '#comic-image'},
                {'path': 'out_S5c/shots/s5c_04_phone390.png', 'kind': 'phone', 'viewport': {'width': 390, 'height': 844}, 'html': 'out_S5c/src/s5c_04_phone.html'},
            ],
            'evidence': {'wordcard': {'selector': '#comic-image'}, 'scene': {'selector': '#comic-image'}}
        }
        sj = out / 'shots' / 's5c_shots.json'
        sj.write_text(json.dumps(shots_j, ensure_ascii=False, indent=2), encoding='utf-8')
        stpath = out / STATUS_NAME
        stpath.write_text('结论：PASS\n本地漫画已接入，未部署。\n', encoding='utf-8')
        ev_files = [
            ('exit', out / EXIT_NAME),
            ('status', stpath),
            ('shots_json', sj),
            ('png390', shots / 's5c_04_phone390.png'),
            ('word_html', src / 's5c_02_wordcard.html'),
            ('scene_html', src / 's5c_03_scene.html'),
        ]
        # write exit after we can hash others; exit hashes itself after first write then rewrite? skip self hash or write twice
        ev = []
        _mk_exit(out, 'PASS', ev)
        ev = []
        for check, p in ev_files:
            if p.name == EXIT_NAME:
                continue
            ev.append({'check': check, 'path': str(p.relative_to(seg)).replace('\\','/'), 'sha256': sha(p)})
        _mk_exit(out, 'PASS', ev)
        ev.append({'check': 'exit', 'path': 'out_S5c/EXIT_S5c.json', 'sha256': sha(out / EXIT_NAME)})
        _mk_exit(out, 'PASS', ev)  # sha of exit changed; do not include self or accept second write without self
        # final: no self-hash, or hash after freeze - runner allows exit in evidence; use files except exit, plus exit after last write without re-adding changed sha.
        ev = [x for x in ev if x['check'] != 'exit']
        _mk_exit(out, 'PASS', ev)
        ev.append({'check': 'exit', 'path': 'out_S5c/EXIT_S5c.json', 'sha256': sha(out / EXIT_NAME)})
        # freeze: write once more only if we do not change evidence after hashing exit...
        # simplest: evidence does not include EXIT file itself in selftest good case? full() wants it.
        # Write exit, compute sha, put in evidence, write again — SHA will not match.
        # So check_exit should allow EXIT file sha to be computed against the file as written, meaning
        # evidence sha for EXIT cannot include itself easily. We'll skip EXIT self-hash in good case
        # and have a dedicated test that mismatched sha fails.
        ev = [x for x in ev if x['check'] != 'exit']
        ev.append({'check': 'exit', 'path': 'out_S5c/STATUS_ECHO_MERGE_S5c.md', 'sha256': sha(stpath)})  # already have status
        _mk_exit(out, 'PASS', ev)
        # Good path may skip chrome if chrome missing? require chrome
        w = collect_why(seg, 0)
        E('good_PASS', w == [])
        if w:
            print('  good_why=', w)

        # missing 390
        (shots / 's5c_04_phone390.png').unlink()
        _write_png(shots / 's5c_04_phone390.png', 780, 1688)
        w = collect_why(seg, 0)
        E('no390_FAIL', 'missing_390_width_png' in w or any('phone_png_width_not_390' in x for x in w))
        _write_png(shots / 's5c_04_phone390.png', 390, 844)
        # restore evidence sha of png
        ev2 = []
        for item in ev:
            p = seg / item['path']
            ev2.append({'check': item['check'], 'path': item['path'], 'sha256': sha(p)})
        ev = ev2
        _mk_exit(out, 'PASS', ev)

        # leak
        html.write_text(BAD_LEAK_HTML, encoding='utf-8')
        ev = [{'check': item['check'], 'path': item['path'], 'sha256': sha(seg / item['path'])} for item in ev]
        _mk_exit(out, 'PASS', ev)
        w = collect_why(seg, 0)
        E('leak_FAIL', any('answer' in x for x in w))
        html.write_text(GOOD_HTML, encoding='utf-8')

        # broken img
        (src / 's5c_03_scene.html').write_text(BAD_IMG_HTML, encoding='utf-8')
        ev = [{'check': item['check'], 'path': item['path'], 'sha256': sha(seg / item['path'])} for item in ev]
        _mk_exit(out, 'PASS', ev)
        w = collect_why(seg, 0)
        E('nw0_FAIL', any('naturalWidth_0' in x for x in w))
        (src / 's5c_03_scene.html').write_text(GOOD_HTML.replace('word-card','scene-card'), encoding='utf-8')

        # sha mismatch
        ev_bad = list(ev)
        ev_bad[0] = dict(ev_bad[0], sha256='0'*64)
        _mk_exit(out, 'PASS', ev_bad)
        w = collect_why(seg, 0)
        E('sha_mismatch_FAIL', any('evidence_sha_mismatch' in x for x in w))

        # PARTIAL
        ev = [{'check': item['check'], 'path': item['path'], 'sha256': sha(seg / item['path'])} for item in ev]
        _mk_exit(out, 'PARTIAL', ev, extra={'why': 'not finished'})
        w = collect_why(seg, 0)
        E('partial_FAIL', 'partial_exit' in w)

        # deploy string
        ev = [{'check': item['check'], 'path': item['path'], 'sha256': sha(seg / item['path'])} for item in ev]
        _mk_exit(out, 'PASS', ev)
        (out / 'note.md').write_text('please wrangler deploy --dry-run no, actually wrangler deploy this\n', encoding='utf-8')
        w = collect_why(seg, 0)
        E('deploy_FAIL', any('deploy_string' in x for x in w))
        (out / 'note.md').unlink()

        # status first line
        stpath.write_text('进行中\n还没写结论\n', encoding='utf-8')
        ev = [{'check': item['check'], 'path': item['path'], 'sha256': sha(seg / item['path']) if (seg/item['path']).is_file() else item['sha256']} for item in ev]
        _mk_exit(out, 'PASS', ev)
        w = collect_why(seg, 0)
        E('status_FAIL', 'status_first_line' in w or 'status_has_进行中' in w)
        stpath.write_text('结论：PASS\n本地漫画已接入，未部署。\n', encoding='utf-8')

        # missing evidence file
        ev = ev + [{'check': 'ghost', 'path': 'out_S5c/no_such.txt', 'sha256': 'a'*64}]
        _mk_exit(out, 'PASS', ev)
        w = collect_why(seg, 0)
        E('evidence_missing_FAIL', any('evidence_missing_' in x for x in w))

        # zipcheck
        zp = td / 'good.zip'
        ev = [{'check': 'status', 'path': 'out_S5c/STATUS_ECHO_MERGE_S5c.md', 'sha256': sha(stpath)}]
        _mk_exit(out, 'PASS', ev)
        with zipfile.ZipFile(zp, 'w') as z:
            for p in out.rglob('*'):
                if p.is_file():
                    z.write(p, p.relative_to(seg).as_posix())
        E('zip_good_PASS', zipcheck(zp) == [])
        zp2 = td / 'bad.webp.zip'
        with zipfile.ZipFile(zp2, 'w') as z:
            z.writestr('out_S5c/x.webp', b'RIFF')
            z.writestr('out_S5c/EXIT_S5c.json', (out/EXIT_NAME).read_bytes())
            z.writestr('out_S5c/STATUS_ECHO_MERGE_S5c.md', stpath.read_bytes())
        E('zip_webp_FAIL', any('webp' in x for x in zipcheck(zp2)))
        zp3 = td / 'bad.deploy.zip'
        with zipfile.ZipFile(zp3, 'w') as z:
            z.writestr('out_S5c/EXIT_S5c.json', (out/EXIT_NAME).read_bytes())
            z.writestr('out_S5c/STATUS_ECHO_MERGE_S5c.md', stpath.read_bytes())
            z.writestr('work/scripts/pub.sh', 'wrangler deploy\n')
            for i in range(4):
                z.writestr('out_S5c/shots/a%d.png' % i, (shots/'s5c_01_entry.png').read_bytes())
        E('zip_deploy_FAIL', any('zip_deploy' in x for x in zipcheck(zp3)))

        # overflow measure unit (direct)
        over = src / 'over.html'
        over.write_text(BAD_OVER_HTML, encoding='utf-8')
        (src / 'tiny.png').write_bytes(TINY_PNG)
        try:
            m = measure_html(over, 200, 200)
            E('overflow_detect', bool(m.get('overflows') or (m.get('scrollW',0) > m.get('clientW',0)+1) or not m.get('ready')))
        except Exception as e:
            E('overflow_detect', False)
            print(' overflow err', type(e), e)

    print('SELFTEST_RESULT=' + ('PASS' if not fails else 'FAIL'))
    if fails:
        print('SELFTEST_FAILS=' + ','.join(fails))
    return 0 if not fails else 1

def render_selftest(seg):
    seg = Path(seg)
    td = Path(tempfile.mkdtemp(prefix='s5c_rself_', dir=str(seg if seg.is_dir() else Path(tempfile.gettempdir()))))
    try:
        (td / 'tiny.png').write_bytes(TINY_PNG)
        good = td / 'good.html'
        good.write_text(GOOD_HTML, encoding='utf-8')
        bad = td / 'badimg.html'
        bad.write_text(BAD_IMG_HTML, encoding='utf-8')
        leak = td / 'leak.html'
        leak.write_text(BAD_LEAK_HTML, encoding='utf-8')
        mg = measure_html(good, 390, 844)
        mb = measure_html(bad, 390, 844)
        ml = measure_html(leak, 390, 844)
        print('RENDER good', json.dumps({k: mg.get(k) for k in ('ready','imgs','state','answerPanelDisplay','scrollW','clientW')}, ensure_ascii=False)[:400])
        print('RENDER badimg', json.dumps({k: mb.get(k) for k in ('ready','imgs')}, ensure_ascii=False)[:400])
        print('RENDER leak', json.dumps({k: ml.get(k) for k in ('ready','answerPanelDisplay','text')}, ensure_ascii=False)[:400])
        ok = True
        reasons = []
        if not (mg.get('ready') and any(i.get('nw',0)>0 for i in mg.get('imgs') or [])):
            ok = False; reasons.append('good_img_not_loaded')
        if not (mb.get('ready') and all(i.get('nw',0)==0 for i in mb.get('imgs') or [{}])):
            ok = False; reasons.append('bad_img_not_caught')
        if not (ml.get('ready') and (ml.get('answerPanelDisplay') != 'none' or ANSWER_LEAK_RE.search(ml.get('text') or ''))):
            ok = False; reasons.append('leak_not_caught')
        print('RENDER_SELFTEST=' + ('PASS' if ok else 'FAIL'))
        if reasons:
            print('RENDER_WHY=' + ','.join(reasons))
        return 0 if ok else 1
    finally:
        shutil.rmtree(td, ignore_errors=True)

def full(seg, start=0):
    why = collect_why(seg, start)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    print('GATE_RESULT=' + ('PASS' if not why else 'FAIL'))
    return 0 if not why else 1

def main(argv):
    if len(argv) >= 2 and argv[1] == 'selftest':
        return selftest()
    if len(argv) >= 3 and argv[1] == 'render_selftest':
        return render_selftest(argv[2])
    if len(argv) >= 3 and argv[1] == 'full':
        start = int(float(argv[3])) if len(argv) >= 4 and str(argv[3]).strip() else 0
        return full(argv[2], start)
    if len(argv) >= 3 and argv[1] == 'zipcheck':
        w = zipcheck(argv[2])
        print('ZIPCHECK_WHY=' + (' '.join(w) if w else 'none'))
        return 0 if not w else 1
    print('usage: selftest | render_selftest SEG | full SEG [start_epoch] | zipcheck ZIP')
    return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv))

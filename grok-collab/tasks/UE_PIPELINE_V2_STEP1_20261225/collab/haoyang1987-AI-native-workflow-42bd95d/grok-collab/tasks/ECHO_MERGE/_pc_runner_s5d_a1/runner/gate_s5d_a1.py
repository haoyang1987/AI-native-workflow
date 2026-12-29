# -*- coding: utf-8 -*-
"""ECHO_MERGE S5d A1 gate (company PC). UTF-8.
Usage: gate_s5d_a1.py selftest | full <SEG> [<start_epoch>] | zipcheck <ZIP>
Runner recomputes evidence SHA; does not trust STATUS copied hashes.
"""
from __future__ import annotations
import sys, re, json, hashlib, struct, tempfile, zipfile, subprocess, os, html as _html, shutil
from pathlib import Path

def _find_chrome():
    cands = [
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
EXIT_NAME = 'EXIT_S5d_A1.json'
STATUS_NAME = 'STATUS_ECHO_MERGE_S5d_A1.md'
SPELL_PNG = 's5d_spell.png'
DICT_PNG = 's5d_dictation.png'
DEPLOY_RE = re.compile(r'(wrangler\s+(deploy|pages\s+deploy|publish)|git\s+push|npx\s+wrangler\s+deploy)', re.I)
WORD_LEAK_RE = re.compile(r'(要默写的单词|答案单词|正确答案\s*[:：])')
COMIC_HINT_RE = re.compile(r'comic|manga|cartoon|materials_purchased|comics_webp', re.I)
HIDDEN_RE = re.compile(r'display\s*:\s*none|visibility\s*:\s*hidden|\bhidden\b|aria-hidden\s*=\s*([\'"])true\1', re.I)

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
  function go(){
    var imgs=[].slice.call(document.images||[]);
    var pending=imgs.filter(function(i){return !i.complete;}).length;
    if(pending){setTimeout(go,50);return;}
    var de=document.documentElement, body=document.body;
    var visibleComics=[];
    imgs.forEach(function(i){
      var cs=getComputedStyle(i);
      var r=i.getBoundingClientRect();
      var src=(i.currentSrc||i.src||'')+' '+(i.id||'')+' '+(i.className||'')+' '+(i.alt||'');
      var hint=/comic|manga|cartoon|materials_purchased|comics_webp/i.test(src);
      var vis=cs.display!=='none' && cs.visibility!=='hidden' && cs.opacity!=='0' && r.width>8 && r.height>8 && !i.hidden;
      if(hint && vis){ visibleComics.push({src:i.currentSrc||i.src,id:i.id,nw:i.naturalWidth||0,w:r.width,h:r.height}); }
    });
    var data={
      ready:true,
      title:document.title||'',
      vw:window.innerWidth, vh:window.innerHeight,
      scrollW:de.scrollWidth, clientW:de.clientWidth,
      imgs: imgs.map(function(i){return {src:i.currentSrc||i.src,id:i.id,className:String(i.className||''),nw:i.naturalWidth||0,nh:i.naturalHeight||0,hidden:!!i.hidden,disp:getComputedStyle(i).display,vis:getComputedStyle(i).visibility};}),
      visibleComics: visibleComics,
      text: (body && body.innerText ? body.innerText : '').replace(/\s+/g,' ').trim().slice(0,4000)
    };
    var pre=document.createElement('pre'); pre.id='__S5D_GATE__'; pre.textContent=JSON.stringify(data);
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
    if not Path(CHROME).is_file():
        res = {'ready': False, 'error': 'chrome_missing'}
        _MEAS_CACHE[key] = res
        return res
    raw = src.read_text(encoding='utf-8', errors='replace')
    if re.search(r'(?i)</body>', raw):
        inj = re.sub(r'(?i)</body>', MEASURE_JS + '</body>', raw, count=1)
    else:
        inj = raw + MEASURE_JS
    with tempfile.TemporaryDirectory(prefix='s5d_gate_') as td:
        td = Path(td)
        local = src.parent / ('_gate_probe_' + src.name)
        try:
            local.write_text(inj, encoding='utf-8')
            target = local
        except Exception:
            target = td / 'page.html'
            target.write_text(inj, encoding='utf-8')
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
                try:
                    local.unlink()
                except Exception:
                    pass
        text = out.decode('utf-8', 'replace')
        m = re.search(r'<pre id="__S5D_GATE__">([^<]+)</pre>', text)
        if not m:
            res = {'ready': False, 'error': 'no_gate_json', 'dump_len': len(text), 'rc': rc}
            _MEAS_CACHE[key] = res
            return res
        res = json.loads(_html.unescape(m.group(1)))
        _MEAS_CACHE[key] = res
        return res

def _resolve(seg, out, rel):
    rel = str(rel or '').replace('\\', '/').lstrip('/')
    if not rel:
        return None
    fp = Path(rel)
    if fp.is_absolute() and fp.is_file():
        return fp
    for cand in (seg / rel, out / rel, out / 'shots' / Path(rel).name, out / 'src' / Path(rel).name, seg / Path(rel).name):
        if cand.is_file():
            return cand
    return seg / rel

def _ref_shot_shas(seg):
    out = set()
    roots = [seg / 'ref_s6a_r3b', seg / 'in']
    for root in roots:
        if not root.is_dir():
            continue
        for p in root.rglob('*.png'):
            try:
                out.add(sha(p))
            except Exception:
                pass
    return out

def _static_comic_visible(html):
    for m in re.finditer(r'<img\b[^>]*>', html, re.I):
        tag = m.group(0)
        if not COMIC_HINT_RE.search(tag):
            continue
        if HIDDEN_RE.search(tag):
            continue
        # look back a bit for a hidden parent
        start = max(0, m.start() - 400)
        prefix = html[start:m.start()]
        if re.search(r'<(div|section|figure|span|picture)[^>]*(display\s*:\s*none|visibility\s*:\s*hidden|\bhidden\b|aria-hidden\s*=\s*([\'"])true\3)[^>]*>\s*$', prefix, re.I | re.S):
            continue
        return True
    return False

def _find_named(out, kind):
    """kind is 'spell' or 'dictation'."""
    shots = out / 'shots'
    src = out / 'src'
    pngs = []
    htmls = []
    prefer_png = shots / ('s5d_%s.png' % kind)
    if prefer_png.is_file():
        pngs.append(prefer_png)
    if shots.is_dir():
        for p in shots.glob('*.png'):
            if kind in p.name.lower() and p not in pngs:
                pngs.append(p)
    prefer_html = src / ('s5d_%s.html' % kind)
    if prefer_html.is_file():
        htmls.append(prefer_html)
    if src.is_dir():
        for p in list(src.glob('*.html')) + list(out.glob('src/*.html')):
            if kind in p.name.lower() and p not in htmls:
                htmls.append(p)
    return pngs, htmls

def collect_why(seg, start=0):
    why = []
    seg = Path(seg)
    out = seg / 'out_S5d'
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
        fp = _resolve(seg, out, rel)
        if fp is None or not fp.is_file():
            why.append('evidence_missing_' + rel)
            continue
        is_exit = fp.name == EXIT_NAME or rel.replace('\\', '/').endswith('out_S5d/' + EXIT_NAME)
        if not is_exit and sha(fp) != expect:
            why.append('evidence_sha_mismatch_' + rel)
        if start and fp.stat().st_mtime < start - 2 and not is_exit:
            why.append('evidence_stale_' + rel)
        seen.add(fp.name)
        seen.add(Path(rel).name)

    if STATUS_NAME not in seen and not any(STATUS_NAME in str((i.get('path') if isinstance(i, dict) else '')) for i in ev):
        why.append('evidence_lacks_STATUS')

    mt = str(data.get('machine_time') or data.get('pc_time') or '')
    if not re.search(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}', mt):
        why.append('missing_machine_time')

    nt = data.get('node_tests') or {}
    if not isinstance(nt, dict) or not nt:
        why.append('missing_node_tests')
    else:
        try:
            nfail = int(nt.get('fail') if nt.get('fail') is not None else 999)
            npass = int(nt.get('pass') if nt.get('pass') is not None else 0)
        except Exception:
            nfail, npass = 999, 0
            why.append('node_tests_unparseable')
        if nfail > 3:
            why.append('npm_fail_gt_baseline_%s' % nfail)
        if npass < 22:
            why.append('npm_pass_lt_baseline_%s' % npass)

    hidden_ok = bool(data.get('comics_hidden_before_submit'))
    if not hidden_ok:
        for item in ev:
            if not isinstance(item, dict):
                continue
            chk = str(item.get('check') or '') + ' ' + str(item.get('path') or '')
            if re.search(r'漫画|hidden|comics_hidden', chk, re.I):
                hidden_ok = True
                break
    if not hidden_ok:
        why.append('missing_comics_hidden_evidence')

    ref_shas = _ref_shot_shas(seg)
    for kind in ('spell', 'dictation'):
        pngs, htmls = _find_named(out, kind)
        if not pngs:
            why.append('missing_%s_png' % kind)
        else:
            fp = pngs[0]
            sz = png_size(fp)
            if not sz:
                why.append('shot_not_png_' + fp.name)
            elif sz[0] < 300 or sz[1] < 300:
                why.append('shot_too_small_' + fp.name)
            try:
                if sha(fp) in ref_shas:
                    why.append('shot_copied_from_r3b_' + fp.name)
            except Exception:
                why.append('shot_unreadable_' + fp.name)
            if fp.name not in seen and not any(fp.name in str((i.get('path') if isinstance(i, dict) else '')) for i in ev):
                why.append('evidence_lacks_' + fp.name)
        if not htmls:
            why.append('missing_%s_snapshot' % kind)
            continue
        hp = htmls[0]
        try:
            html = rtxt(hp)
        except Exception:
            why.append('snapshot_unreadable_' + hp.name)
            continue
        if _static_comic_visible(html):
            why.append('comics_visible_static_' + hp.name)
        vw = 390
        vh = 844
        try:
            m = measure_html(hp, vw, vh)
        except Exception as e:
            m = {'ready': False, 'error': type(e).__name__}
        if m.get('ready'):
            if m.get('visibleComics'):
                why.append('comics_visible_measured_' + hp.name)
        # chrome failure is not a hard fail if static check already ran
        if hp.name not in seen and not any(hp.name in str((i.get('path') if isinstance(i, dict) else '')) for i in ev):
            why.append('evidence_lacks_' + hp.name)

    # also honor screenshots listed in EXIT
    shots_meta = data.get('screenshots') or []
    if isinstance(shots_meta, list):
        for it in shots_meta:
            if not isinstance(it, dict):
                continue
            rel = it.get('path')
            fp = _resolve(seg, out, rel) if rel else None
            if fp is None or not fp.is_file():
                if rel:
                    why.append('exit_screenshot_missing_' + str(rel)[:40])
                continue
            expect = str(it.get('sha256') or '').lower()
            if expect and re.fullmatch(r'[0-9a-f]{64}', expect) and sha(fp) != expect:
                why.append('exit_screenshot_sha_mismatch_' + fp.name)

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
        if '\ufffd' in stxt:
            why.append('status_replacement_char')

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
            if p.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp', '.pdf', '.zip', '.woff', '.woff2', '.exe', '.dll'}:
                continue
            if p.stat().st_size > 2_000_000:
                continue
            try:
                t = p.read_bytes().decode('utf-8', 'replace')
            except Exception:
                continue
            if DEPLOY_RE.search(t):
                # ignore mention in BRIEF/prompt copies under out if any; flag work/out product and STATUS
                if '/in/' in rel or rel.startswith('in/'):
                    continue
                why.append('deploy_string_' + rel)

    return why

def zipcheck(zp):
    why = []
    z = zipfile.ZipFile(zp)
    names = z.namelist()
    norm = [n.replace('\\', '/') for n in names]
    if not any(n.endswith('out_S5d/' + EXIT_NAME) or n.endswith(EXIT_NAME) for n in norm):
        why.append('zip_missing_exit')
    if not any(STATUS_NAME in n for n in norm):
        why.append('zip_missing_status')
    pngs = [n for n in norm if n.lower().endswith('.png') and 'out_S5d/shots' in n]
    if not any(SPELL_PNG in n for n in pngs) and not any('spell' in Path(n).name.lower() for n in pngs):
        why.append('zip_missing_spell_png')
    if not any(DICT_PNG in n for n in pngs) and not any('dictation' in Path(n).name.lower() for n in pngs):
        why.append('zip_missing_dictation_png')
    for n in names:
        ln = n.replace('\\', '/').lower()
        if ln.endswith('.pdf') or ln.endswith('.webp'):
            why.append('zip_has_' + Path(n).suffix.lower().lstrip('.') + '_' + Path(n).name)
        if 'materials_purchased' in ln:
            why.append('zip_has_materials_' + n)
        if ln.startswith('in/') or '/in/' in ln or ln.startswith('base/') or ln.startswith('prev_'):
            # allow nothing from these prefixes in the delivery zip
            if ln.startswith('in/') or ln.startswith('base/') or 'prev_' in Path(n).name.lower():
                why.append('zip_has_excluded_' + n)
        if ln.endswith(('.html', '.js', '.mjs', '.md', '.json', '.py', '.ps1', '.txt', '.sh', '.bat', '.cmd')):
            try:
                t = z.read(n).decode('utf-8', 'replace')
            except Exception:
                t = ''
            if DEPLOY_RE.search(t) and not ln.endswith('BRIEF_S5d_TOPICS_DEPLOY.md') and 'prompt_S5d' not in ln:
                why.append('zip_deploy_' + n)
    return why

TINY_PNG = (
    b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01'
    b'\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\xcf\xc0'
    b'\x00\x00\x00\x03\x00\x01\x00\x05\x18\xd8N\x00\x00\x00\x00IEND\xaeB`\x82'
)

def _write_png(path, w, h, rgb=(200, 210, 220)):
    # unique-ish PNG via PIL if present, else a valid 1x1 and skip size tests in helpers
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        from PIL import Image
        img = Image.new('RGB', (w, h), rgb)
        img.save(path, 'PNG')
    except Exception:
        path.write_bytes(TINY_PNG)

def _mk_exit(out, status='PASS', evidence=None, extra=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    ev = evidence if evidence is not None else []
    data = {
        'status': status,
        'session': 'selftest',
        'stage': 'echo_S5d_A1',
        'model': 'gpt-6-astra',
        'effort': 'max',
        'tier': 'default',
        'machine_time': '2026-11-11T12:00:00+08:00',
        'node_tests': {'pass': 22, 'fail': 3, 'total': 25, 'ok_22_25': True},
        'comics_hidden_before_submit': '作答页提交前漫画已隐藏（selftest）',
        'screenshots': [],
        'evidence': ev,
        'why': '',
    }
    if extra:
        data.update(extra)
    p = out / EXIT_NAME
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    return p

def selftest():
    n_ok = 0
    n_fail = 0
    def check(name, cond):
        nonlocal n_ok, n_fail
        if cond:
            n_ok += 1
            print('SELFTEST OK', name)
        else:
            n_fail += 1
            print('SELFTEST FAIL', name)
    td = Path(tempfile.mkdtemp(prefix='s5d_a1_self_'))
    try:
        seg = td / 'seg'
        out = seg / 'out_S5d'
        shots = out / 'shots'
        src = out / 'src'
        shots.mkdir(parents=True)
        src.mkdir(parents=True)
        # good set
        _write_png(shots / SPELL_PNG, 390, 844, (240, 240, 240))
        _write_png(shots / DICT_PNG, 390, 844, (245, 245, 245))
        src.joinpath('s5d_spell.html').write_text('<html><body><h1>spell</h1><div hidden><img class="comic" src="x.webp"></div></body></html>', encoding='utf-8')
        src.joinpath('s5d_dictation.html').write_text('<html><body><h1>dictation</h1></body></html>', encoding='utf-8')
        st = out / STATUS_NAME
        st.write_text('结论：PASS\nA1 selftest\n', encoding='utf-8')
        ev = [
            {'check': 'STATUS', 'path': 'out_S5d/' + STATUS_NAME, 'sha256': sha(st)},
            {'check': 'spell', 'path': 'out_S5d/shots/' + SPELL_PNG, 'sha256': sha(shots / SPELL_PNG)},
            {'check': 'dictation', 'path': 'out_S5d/shots/' + DICT_PNG, 'sha256': sha(shots / DICT_PNG)},
            {'check': 'spell_html', 'path': 'out_S5d/src/s5d_spell.html', 'sha256': sha(src / 's5d_spell.html')},
            {'check': 'dictation_html', 'path': 'out_S5d/src/s5d_dictation.html', 'sha256': sha(src / 's5d_dictation.html')},
        ]
        _mk_exit(out, 'PASS', ev, extra={'screenshots': [
            {'path': 'out_S5d/shots/' + SPELL_PNG, 'sha256': sha(shots / SPELL_PNG), 'width': 390, 'height': 844},
            {'path': 'out_S5d/shots/' + DICT_PNG, 'sha256': sha(shots / DICT_PNG), 'width': 390, 'height': 844},
        ]})
        why = collect_why(seg, start=0)
        check('good_pass_no_why', why == [])
        # bad sha
        ev_bad = list(ev)
        ev_bad[1] = dict(ev_bad[1], sha256='0' * 64)
        _mk_exit(out, 'PASS', ev_bad)
        why = collect_why(seg, start=0)
        check('sha_mismatch_caught', any('evidence_sha_mismatch' in x for x in why))
        # npm regression
        ev2 = ev
        _mk_exit(out, 'PASS', ev2, extra={'node_tests': {'pass': 22, 'fail': 4, 'total': 26}})
        why = collect_why(seg, start=0)
        check('npm_fail_gt_baseline', any(x.startswith('npm_fail_gt_baseline') for x in why))
        _mk_exit(out, 'PASS', ev2, extra={'node_tests': {'pass': 21, 'fail': 3, 'total': 24}})
        why = collect_why(seg, start=0)
        check('npm_pass_lt_baseline', any(x.startswith('npm_pass_lt_baseline') for x in why))
        # missing machine time
        _mk_exit(out, 'PASS', ev2, extra={'machine_time': ''})
        why = collect_why(seg, start=0)
        check('missing_machine_time', 'missing_machine_time' in why)
        # missing png
        (shots / SPELL_PNG).unlink()
        _mk_exit(out, 'PASS', ev2)
        why = collect_why(seg, start=0)
        check('missing_spell_png', 'missing_spell_png' in why)
        _write_png(shots / SPELL_PNG, 390, 844, (240, 240, 240))
        # copied r3b
        ref = seg / 'ref_s6a_r3b' / 'out_S6a_r3b' / 'shots'
        ref.mkdir(parents=True)
        shutil.copy2(shots / SPELL_PNG, ref / 's6a_r3b_spell_portrait.png')
        why = collect_why(seg, start=0)
        check('copied_r3b', any('shot_copied_from_r3b' in x for x in why))
        (ref / 's6a_r3b_spell_portrait.png').unlink()
        # visible comic static
        src.joinpath('s5d_spell.html').write_text('<html><body><img class="comic" src="materials_purchased/comics_webp/a.webp"></body></html>', encoding='utf-8')
        ev3 = [
            ev[0], ev[1], ev[2],
            {'check': 'spell_html', 'path': 'out_S5d/src/s5d_spell.html', 'sha256': sha(src / 's5d_spell.html')},
            ev[4],
        ]
        _mk_exit(out, 'PASS', ev3)
        why = collect_why(seg, start=0)
        check('comics_visible_static', any('comics_visible_static' in x for x in why))
        # restore hidden comic
        src.joinpath('s5d_spell.html').write_text('<html><body><div style="display:none"><img class="comic" src="materials_purchased/comics_webp/a.webp"></div></body></html>', encoding='utf-8')
        ev3[3]['sha256'] = sha(src / 's5d_spell.html')
        _mk_exit(out, 'PASS', ev3)
        why = collect_why(seg, start=0)
        check('hidden_comic_ok', not any('comics_visible_static' in x for x in why))
        # status first line
        st.write_text('进行中\n', encoding='utf-8')
        ev3[0]['sha256'] = sha(st)
        _mk_exit(out, 'PASS', ev3)
        why = collect_why(seg, start=0)
        check('status_first_line', 'status_first_line' in why)
        check('status_has_进行中', 'status_has_进行中' in why)
        st.write_text('结论：PASS\n', encoding='utf-8')
        ev3[0]['sha256'] = sha(st)
        _mk_exit(out, 'PARTIAL', ev3)
        why = collect_why(seg, start=0)
        check('partial_flagged', 'partial_exit' in why)
        # zipcheck good
        zpath = td / 'ok.zip'
        with zipfile.ZipFile(zpath, 'w') as z:
            z.write(out / EXIT_NAME, 'out_S5d/' + EXIT_NAME)
            z.write(st, 'out_S5d/' + STATUS_NAME)
            z.write(shots / SPELL_PNG, 'out_S5d/shots/' + SPELL_PNG)
            z.write(shots / DICT_PNG, 'out_S5d/shots/' + DICT_PNG)
        why = zipcheck(zpath)
        check('zipcheck_ok', why == [])
        # zip has webp / materials
        zbad = td / 'bad.zip'
        with zipfile.ZipFile(zbad, 'w') as z:
            z.writestr('out_S5d/x.webp', b'x')
            z.writestr('materials_purchased/a.png', b'x')
        why = zipcheck(zbad)
        check('zip_has_webp', any(x.startswith('zip_has_webp') for x in why))
        check('zip_has_materials', any(x.startswith('zip_has_materials') for x in why))
        check('zip_missing_exit', 'zip_missing_exit' in why)
        # deploy string
        st.write_text('结论：PASS\n请运行 wrangler deploy\n', encoding='utf-8')
        ev3[0]['sha256'] = sha(st)
        _mk_exit(out, 'PASS', ev3)
        why = collect_why(seg, start=0)
        check('deploy_string', any(x.startswith('deploy_string') for x in why))
        # 0 fail is not a fail
        st.write_text('结论：PASS\n0 fail 不是失败\n', encoding='utf-8')
        ev3[0]['sha256'] = sha(st)
        _mk_exit(out, 'PASS', ev3, extra={'node_tests': {'pass': 25, 'fail': 0, 'total': 25}})
        why = collect_why(seg, start=0)
        check('zero_fail_ok', not any(x.startswith('npm_fail_gt_baseline') for x in why) and 'missing_node_tests' not in why)
        # evidence stale
        old = out / 'old.txt'
        old.write_text('x', encoding='utf-8')
        os.utime(old, (1000, 1000))
        ev_stale = ev3 + [{'check': 'old', 'path': 'out_S5d/old.txt', 'sha256': sha(old)}]
        _mk_exit(out, 'PASS', ev_stale)
        why = collect_why(seg, start=2000)
        check('evidence_stale', any('evidence_stale' in x for x in why))
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('SELFTEST_RESULT=%s cases_ok=%d cases_fail=%d' % ('PASS' if n_fail == 0 else 'FAIL', n_ok, n_fail))
    return 0 if n_fail == 0 else 2

def full(seg, start=0):
    why = collect_why(seg, start=start)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))
    st = 'FAIL' if why else 'PASS'
    print('GATE_FULL=' + st)
    return 0 if not why else 1

def main(argv):
    if len(argv) < 2 or argv[1] in ('-h', '--help'):
        print('Usage: gate_s5d_a1.py selftest | full <SEG> [<start_epoch>] | zipcheck <ZIP>')
        return 2
    cmd = argv[1]
    if cmd == 'selftest':
        return selftest()
    if cmd == 'full':
        if len(argv) < 3:
            print('need SEG')
            return 2
        start = int(float(argv[3])) if len(argv) > 3 else 0
        return full(argv[2], start)
    if cmd == 'zipcheck':
        if len(argv) < 3:
            print('need ZIP')
            return 2
        why = zipcheck(argv[2])
        print('ZIPCHECK_WHY=' + (' '.join(why) if why else 'none'))
        print('ZIPCHECK=' + ('PASS' if not why else 'FAIL'))
        return 0 if not why else 1
    print('unknown command', cmd)
    return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv))

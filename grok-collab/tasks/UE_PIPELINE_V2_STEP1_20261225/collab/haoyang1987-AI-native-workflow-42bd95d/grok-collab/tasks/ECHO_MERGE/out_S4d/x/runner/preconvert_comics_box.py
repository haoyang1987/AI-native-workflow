#!/usr/bin/env python3
"""Box 前置：四册+补充漫画 PDF → webp（宽≤1080、单张≤300KB），自核页数/尺寸。
输出 staging_comics_webp/<book_key>/page_NNN.webp + MANIFEST.json + SHA256SUMS_webp.txt + text_layer_titles.json
"""
from __future__ import annotations
import hashlib, json, re, subprocess, sys, tempfile, shutil
from pathlib import Path
from PIL import Image

COMICS = Path('/workspace/side-tools/eng-echo/materials_purchased/comics')
OUT = Path('/workspace/tasks/ECHO_MERGE/_pc_runner_s4d/staging_comics_webp')
BOOKS = [
    ('必考', 'bikao', '【1】必考词Unit 01-26漫画合集v1.0.pdf', 111),
    ('基础', 'jichu', '【2】基础词Unit 01-30漫画合集v1.0.pdf', 136),
    ('简单基础', 'jianji', '【3】简单基础词Unit 31漫画合集v1.0.pdf', 65),
    ('超纲', 'chaogang', '【4】超纲词A-Z漫画合集v1.0.pdf', 60),
    ('补充', 'buchong', '【5】补充词1-18漫画版v1.0.pdf', 18),
]
MAX_W, MAX_B = 1080, 300 * 1024

def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def pdf_pages(pdf: Path) -> int:
    info = subprocess.check_output(['pdfinfo', str(pdf)], text=True, errors='replace')
    return int(re.search(r'Pages:\s*(\d+)', info).group(1))

def extract_titles(pdf: Path, n: int) -> list[dict]:
    r = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True)
    t = (r.stdout or b'').decode('utf-8', 'replace')
    chunks = t.split('\f')
    while chunks and not chunks[-1].strip():
        chunks.pop()
    items = []
    for i in range(1, n + 1):
        ch = chunks[i - 1] if i - 1 < len(chunks) else ''
        title = None
        source = '待命名'
        # prefer Unit / A-1 style
        m = re.search(r'(Unit\s*[\d\-]+(?:-\d+)?|[A-Z]-\d+)', ch)
        if m:
            title = m.group(1).replace(' ', '')
            source = 'text_layer'
        else:
            # first non-watermark content line
            for ln in ch.splitlines():
                s = ln.strip()
                if not s or '小红书' in s or re.match(r'^第[０-９\d]', s):
                    continue
                # fullwidth latin → maybe word title for 补充
                title = s[:40]
                source = 'title'
                break
        if not title:
            title = '待命名'
            source = '待命名'
        items.append({'page': i, 'scene_title_hint': title, 'title_source': source})
    return items

def to_webp(png: Path, dest: Path) -> dict:
    im = Image.open(png).convert('RGB')
    w, h = im.size
    if w > MAX_W:
        im = im.resize((MAX_W, max(1, int(h * MAX_W / w))), Image.Resampling.LANCZOS)
        w, h = im.size
    q = 80
    while q >= 40:
        im.save(dest, 'WEBP', quality=q, method=6)
        sz = dest.stat().st_size
        if sz <= MAX_B:
            return {'w': w, 'h': h, 'bytes': sz, 'q': q}
        q -= 10
    # last resort shrink more
    while dest.stat().st_size > MAX_B and w > 640:
        w = int(w * 0.9); h = int(h * 0.9)
        im = im.resize((w, h), Image.Resampling.LANCZOS)
        im.save(dest, 'WEBP', quality=50, method=6)
    return {'w': w, 'h': h, 'bytes': dest.stat().st_size, 'q': 50}

def convert_book(name_zh, key, fname, expect_n):
    pdf = COMICS / fname
    assert pdf.is_file(), pdf
    n = pdf_pages(pdf)
    if n != expect_n:
        raise SystemExit(f'PAGE_MISMATCH {fname} got={n} expect={expect_n}')
    out_dir = OUT / key
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    titles = extract_titles(pdf, n)
    tmp = Path(tempfile.mkdtemp(prefix=f'ppm_{key}_'))
    try:
        # dpi 72 enough for ≤1080 after resize; JP2-heavy PDFs may warn
        pages = []
        for i in range(1, n + 1):
            # 逐页：避免整册 JP2 一次爆内存/磁盘；72dpi 足够再缩到 ≤1080
            subprocess.run(['pdftoppm', '-png', '-r', '72', '-f', str(i), '-l', str(i), str(pdf), str(tmp / 'p')],
                           check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            pngs = list(tmp.glob('p*.png'))
            if not pngs:
                raise SystemExit(f'PNG_MISSING {key} p{i}')
            png = pngs[0]
            dest = out_dir / f'page_{i:03d}.webp'
            meta = to_webp(png, dest)
            png.unlink(missing_ok=True)
            if meta['w'] > MAX_W or meta['bytes'] > MAX_B:
                raise SystemExit(f'SIZE_FAIL {key} p{i} {meta}')
            tip = titles[i - 1]
            pages.append({
                'book': name_zh, 'book_key': key, 'page': i,
                'file': f'{key}/page_{i:03d}.webp', 'sha256': sha(dest),
                **meta, **tip,
            })
            if i % 20 == 0 or i == n:
                print(f'  {key} {i}/{n}', flush=True)
        return pages, titles
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    all_pages = []
    all_titles = {}
    for name_zh, key, fname, expect_n in BOOKS:
        print(f'BOOK {name_zh} {fname}', flush=True)
        pages, titles = convert_book(name_zh, key, fname, expect_n)
        all_pages.extend(pages)
        all_titles[key] = {'book': name_zh, 'pages': expect_n, 'items': titles}
    if len(all_pages) != 390:
        raise SystemExit(f'TOTAL {len(all_pages)}!=390')
    man = {
        'total': 390,
        'max_width': MAX_W,
        'max_bytes': MAX_B,
        'pages_by_book': {b[0]: b[3] for b in BOOKS},
        'items': all_pages,
        'note': '自购资料派生 webp；不进交付 zip；PC 无 pdftoppm/cwebp，于 box 切好待拷',
    }
    (OUT / 'MANIFEST.json').write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding='utf-8')
    (OUT / 'text_layer_titles.json').write_text(json.dumps(all_titles, ensure_ascii=False, indent=1), encoding='utf-8')
    lines = []
    for it in all_pages:
        lines.append(f"{it['sha256']}  {it['file']}")
    lines.append(f"{sha(OUT/'MANIFEST.json')}  MANIFEST.json")
    lines.append(f"{sha(OUT/'text_layer_titles.json')}  text_layer_titles.json")
    (OUT / 'SHA256SUMS_webp.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    # verify
    bad = []
    for it in all_pages:
        p = OUT / it['file']
        if not p.is_file(): bad.append('missing '+it['file'])
        elif sha(p) != it['sha256']: bad.append('sha '+it['file'])
        elif p.stat().st_size > MAX_B: bad.append('bytes '+it['file'])
        elif it['w'] > MAX_W: bad.append('w '+it['file'])
    print('VERIFY bad=', bad[:5], 'n=', len(all_pages))
    print('MANIFEST', sha(OUT/'MANIFEST.json'))
    if bad:
        raise SystemExit(1)
    print('PRECONVERT_OK')

if __name__ == '__main__':
    main()

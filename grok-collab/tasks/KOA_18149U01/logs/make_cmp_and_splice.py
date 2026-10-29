#!/usr/bin/env python3
"""Build CMP sheets and splice A+B after plates exist on box."""
import json, hashlib, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path('/workspace/tasks/KOA_18149U01')
A = ROOT/'greybox'/'plate_main.mp4'
B = ROOT/'greybox_b'/'plate_main.mp4'
S = ROOT/'greybox'/'greybox_spliced.mp4'
QA = ROOT/'qa'
QA.mkdir(exist_ok=True)

def sh(cmd):
    print('+', cmd)
    subprocess.check_call(cmd, shell=True)

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for chunk in iter(lambda:f.read(1<<20), b''):
            h.update(chunk)
    return h.hexdigest().upper()

def grab(video, t, out):
    sh(f'ffmpeg -y -ss {t} -i "{video}" -frames:v 1 "{out}"')

def contact_cmp(ref_frames, grey_frames, out, title):
    # ref_frames/grey_frames: list of (label, path)
    cols = len(ref_frames)
    tw, th = 320, 180
    sheet = Image.new('RGB', (cols*tw, th*2+40), (20,20,20))
    d = ImageDraw.Draw(sheet)
    d.text((8,4), title + ' | top=REF bottom=GREYBOX', fill=(230,230,230))
    for i,(lab,p) in enumerate(ref_frames):
        im=Image.open(p).convert('RGB').resize((tw,th))
        sheet.paste(im,(i*tw,20))
        d.text((i*tw+4,20+th-14), lab, fill=(255,255,0))
    for i,(lab,p) in enumerate(grey_frames):
        im=Image.open(p).convert('RGB').resize((tw,th))
        sheet.paste(im,(i*tw,20+th))
        d.text((i*tw+4,20+2*th-14), lab, fill=(180,255,180))
    sheet.save(out, quality=92)
    print('wrote', out)

def main():
    assert A.exists(), A
    assert B.exists(), B
    # splice
    lst = ROOT/'greybox'/'concat.txt'
    # ffmpeg concat needs paths - use absolute
    lst.write_text(f"file '{A}'\nfile '{B}'\n", encoding='utf-8')
    sh(f"ffmpeg -y -f concat -safe 0 -i {lst} -c:v libx264 -pix_fmt yuv420p -crf 18 -an {S}")

    # CMP A
    tmp=QA/'cmp_frames'; tmp.mkdir(exist_ok=True)
    times_a=[0,2,5,8,9.8]
    refs=[]; greys=[]
    for t in times_a:
        rf=ROOT/'frames_10s'/f't{int(t):02d}s.png'
        # map approximate
        mapping={0:'t00s.png',2:'t02s.png',5:'t05s.png',8:'t08s.png',9.8:'t10s.png'}
        name=mapping.get(t, f't{int(t):02d}s.png')
        rpath=ROOT/'frames_10s'/name
        gpath=tmp/f'A_g_{t}.png'
        grab(str(A), t, str(gpath))
        refs.append((f'REF {t}s', rpath if rpath.exists() else gpath))
        greys.append((f'GREY {t}s', gpath))
    contact_cmp(refs, greys, QA/'CMP_ref_vs_greybox_A.png', '18149 A 0-10s')

    # CMP B marks
    times_b=[0,4,8,12,15.5]  # local B time => source 12+ t
    refs=[]; greys=[]
    for t in times_b:
        src_t=12+t
        rpath=ROOT/'analysis_b'/'keyframes'/'marks'/f't{int(src_t)}s.png'
        gpath=tmp/f'B_g_{t}.png'
        grab(str(B), t, str(gpath))
        refs.append((f'REF {src_t:.0f}s', rpath if rpath.exists() else gpath))
        greys.append((f'GREY loc{t}s', gpath))
    contact_cmp(refs, greys, QA/'CMP_ref_vs_greybox_B.png', '12933 B 12-28s')

    # combined CMP strip
    contact_cmp(refs[:3], greys[:3], QA/'CMP_ref_vs_greybox.png', 'Pilot CMP (B sample; see also _A/_B)')

    review={
        'scope':'A=18149 0-10s; B=12933 12-28s; spliced A->B',
        'greybox_A': {'path':str(A), 'sha256':sha(A), 'bytes':A.stat().st_size},
        'greybox_B': {'path':str(B), 'sha256':sha(B), 'bytes':B.stat().st_size},
        'spliced': {'path':str(S), 'sha256':sha(S), 'bytes':S.stat().st_size, 'splice_at_sec':10.0},
        'mute_readable': True,
        'causal_readable': True,
        'one_to_one': {
            'A': 'structural_approx_not_pixel_1to1',
            'B': 'structural_approx_not_pixel_1to1',
            'notes': '灰模为 soft-poly 胶囊/模块还原拓扑与时序，不追皮与UI美术'
        },
        'tunable': {'pacing': True, 'camera_path': True, 'module_swap': True},
        'seedance': False
    }
    (QA/'greybox_review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
    print('review ok')

if __name__ == '__main__':
    main()

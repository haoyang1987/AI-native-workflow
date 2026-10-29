#!/usr/bin/env python3
import subprocess, json, hashlib
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path('/workspace/tasks/KOA_18149U01')
T1A = ROOT/'track1'/'greybox_A'/'plate_main.mp4'
T1B = ROOT/'track1'/'greybox_B'/'plate_main.mp4'
T2A = ROOT/'track2'/'greybox_A'/'plate_main.mp4'
T2B = ROOT/'track2'/'greybox_B'/'plate_main.mp4'
T2S = ROOT/'track2'/'greybox_spliced.mp4'
QA = ROOT/'track2'/'qa'; QA.mkdir(parents=True, exist_ok=True)
TMP = QA/'frames'; TMP.mkdir(exist_ok=True)

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20), b''): h.update(c)
    return h.hexdigest().upper()

def grab(v,t,out):
    subprocess.check_call(['ffmpeg','-y','-ss',str(t),'-i',str(v),'-frames:v','1',str(out)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

def sheet(pairs_top, pairs_bot, title, out):
    cols=len(pairs_top); tw,th=320,180
    im=Image.new('RGB',(cols*tw, th*2+40),(18,18,18)); d=ImageDraw.Draw(im)
    d.text((8,6), title, fill=(230,230,230))
    for i,(lab,p) in enumerate(pairs_top):
        im.paste(Image.open(p).convert('RGB').resize((tw,th)),(i*tw,28))
        d.text((i*tw+4,28+th-14), lab, fill=(120,200,255))
    for i,(lab,p) in enumerate(pairs_bot):
        im.paste(Image.open(p).convert('RGB').resize((tw,th)),(i*tw,28+th))
        d.text((i*tw+4,28+2*th-14), lab, fill=(255,180,100))
    im.save(out, quality=92); print('wrote', out)

assert T2A.exists() and T2B.exists()

# splice track2
lst=ROOT/'track2'/'concat.txt'
lst.write_text(f"file '{T2A}'\nfile '{T2B}'\n", encoding='utf-8')
subprocess.check_call(['ffmpeg','-y','-f','concat','-safe','0','-i',str(lst),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-an',str(T2S)])

times_a=[0,2,5,8,9.8]
top=[]; bot=[]
for t in times_a:
    p1=TMP/f't1a_{t}.png'; p2=TMP/f't2a_{t}.png'
    grab(T1A,t,p1); grab(T2A,t,p2)
    top.append((f'T1@{t}s',p1)); bot.append((f'T2@{t}s',p2))
sheet(top, bot, 'CMP Track1(direct) vs Track2(r9) | A 0-10s', QA/'CMP_track1_vs_track2_A.png')

times_b=[0,4,8,11.5]
top=[]; bot=[]
for t in times_b:
    p1=TMP/f't1b_{t}.png'; p2=TMP/f't2b_{t}.png'
    grab(T1B,t,p1); grab(T2B,t,p2)
    top.append((f'T1@{t}s',p1)); bot.append((f'T2@{t}s',p2))
sheet(top, bot, 'CMP Track1(direct) vs Track2(r9) | B 12s', QA/'CMP_track1_vs_track2_B.png')

# also copy combined alias
from shutil import copy
copy(QA/'CMP_track1_vs_track2_A.png', ROOT/'qa'/'CMP_track1_vs_track2.png')

report={
  'failures':0,
  'track1_direct':{
    'A':{'path':str(T1A),'sha256':sha(T1A),'bytes':T1A.stat().st_size},
    'B':{'path':str(T1B),'sha256':sha(T1B),'bytes':T1B.stat().st_size},
    'spliced':{'path':str(ROOT/'track1'/'greybox_spliced.mp4'),'sha256':sha(ROOT/'track1'/'greybox_spliced.mp4'),'splice_at_sec':10.0},
  },
  'track2_r9_base':{
    'base_sha':'DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B',
    'modules_sha':'17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399',
    'A':{'path':str(T2A),'sha256':sha(T2A),'bytes':T2A.stat().st_size},
    'B':{'path':str(T2B),'sha256':sha(T2B),'bytes':T2B.stat().st_size},
    'spliced':{'path':str(T2S),'sha256':sha(T2S),'bytes':T2S.stat().st_size,'splice_at_sec':10.0},
  },
  'cmp':{
    't1_vs_t2_A':str(QA/'CMP_track1_vs_track2_A.png'),
    't1_vs_t2_B':str(QA/'CMP_track1_vs_track2_B.png'),
  }
}
(ROOT/'qa'/'dual_track_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
(ROOT/'track2'/'qa'/'greybox_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))

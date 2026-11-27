#!/usr/bin/env python3
from pathlib import Path
import subprocess, json, hashlib, re
import numpy as np
from PIL import Image, ImageDraw

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-9_origvoice')
W = R / 'alignment'
O = R / 'output'
Q = W / 'qa'
Q.mkdir(exist_ok=True)
BASE = '网络出版物内容把关要点_前9页原声示例_字幕校时版'
f = O / f'{BASE}.mp4'
probe = json.loads(subprocess.check_output(
    ['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(f)]
))
(W / 'final_ffprobe.json').write_text(json.dumps(probe, ensure_ascii=False, indent=2))
cues = json.loads((W / 'corrected_cues.json').read_text())
timing = json.loads((W / 'page_timing.json').read_text())
# frames around selected cue ends and page boundaries
sel = [(5, 5), (5, 17), (5, 21), (5, 26),
       (6, 2), (6, 10),
       (7, 9), (7, 12),
       (8, 4), (8, 11), (8, 21), (8, 22),
       (9, 1), (9, 9)]
frames = []
for p, i in sel:
    c = next(x for x in cues if x['page'] == p and x['cue'] == i)
    for label, t in [('during', max(c['start'] + .08, c['end'] - .10)),
                     ('after', c['end'] + .10)]:
        out = Q / f'p{p}_cue{i:02d}_{label}_{t:.3f}.jpg'
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                        '-ss', str(t), '-i', str(f), '-frames:v', '1', '-q:v', '2', str(out)],
                       check=True)
        im = np.array(Image.open(out).convert('RGB'))
        # bar must exist; ink should stay within y>=918
        bar = im[918:]
        y, x = np.where(bar.max(2) > 160)
        # also check no bright ink in the lower 8px of the slide area (y=910-918) from subtitles
        overlap = im[900:918]
        oy, ox = np.where(overlap.max(2) > 200)
        bounds = None if len(y) == 0 else [int(x.min()), int(y.min() + 918), int(x.max()), int(y.max() + 918)]
        frames.append({'page': p, 'cue': i, 'label': label, 'time': t, 'path': str(out),
                       'ink_bounds': bounds, 'ink_above_bar_900_918': int(len(oy))})

# page boundaries 4→5 ... 8→9 and also 9 end
cuts = [x['audio_page_pts'] for x in timing if x['page'] >= 5]
# also last of p4 / first of p5
for idx, t in enumerate(cuts):
    p = idx + 4  # cut from page p to p+1
    for label, delta in [('before', -.067), ('after', .067)]:
        out = Q / f'page{p}to{p+1}_{label}_{t+delta:.3f}.jpg'
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                        '-ss', str(t + delta), '-i', str(f), '-frames:v', '1', '-q:v', '2', str(out)],
                       check=True)
        frames.append({'label': f'page_boundary_{p}_{label}', 'time': t + delta, 'path': str(out)})

thumbs = []
for x in frames:
    im = Image.open(x['path']).convert('RGB').resize((480, 270))
    tile = Image.new('RGB', (480, 302), (25, 29, 40))
    tile.paste(im, (0, 0))
    d = ImageDraw.Draw(tile)
    d.text((6, 278), Path(x['path']).stem[:46], fill='white')
    thumbs.append(tile)
cols = 4
rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new('RGB', (1920, 302 * rows), (25, 29, 40))
for i, im in enumerate(thumbs):
    sheet.paste(im, ((i % cols) * 480, (i // cols) * 302))
sheet.save(Q / 'timing_contact_sheet.jpg', quality=90)
(W / 'render_checks.json').write_text(json.dumps(frames, ensure_ascii=False, indent=2))

v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
# compare p1-4 cue times with previous file
old = json.loads((Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice') / 'alignment' / 'corrected_cues.json').read_text())
new14 = [x for x in cues if x['page'] <= 4]
assert len(old) == len(new14) == 88
same_times = all(abs(o['start'] - n['start']) < 1e-9 and abs(o['end'] - n['end']) < 1e-9
                 and o['text'] == n['text'] for o, n in zip(old, new14))
stats = {
    'path': str(f),
    'bytes': f.stat().st_size,
    'sha256': hashlib.sha256(f.read_bytes()).hexdigest(),
    'duration': probe['format']['duration'],
    'video': {'w': v['width'], 'h': v['height'], 'codec': v['codec_name'],
              'profile': v.get('profile'), 'fps': v.get('r_frame_rate'),
              'pix_fmt': v.get('pix_fmt')},
    'audio': {'codec': a['codec_name'], 'sr': a.get('sample_rate'),
              'channels': a.get('channels'), 'bit_rate': a.get('bit_rate')},
    'cue_count': len(cues),
    'cue_count_p1_4': 88,
    'cue_count_p5_9': len(cues) - 88,
    'p1_4_cues_reused_exactly': same_times,
    'rendered_frames': len(frames),
    'ink_above_bar_hits': sum(x.get('ink_above_bar_900_918') or 0 for x in frames),
}
(W / 'FINAL_QA.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2))
print(json.dumps(stats, ensure_ascii=False, indent=2))

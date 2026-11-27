#!/usr/bin/env python3
from pathlib import Path
import subprocess, json, hashlib, re
import numpy as np
from PIL import Image, ImageDraw

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
W = R / 'alignment'
O = R / 'output'
Q = W / 'qa'
Q.mkdir(exist_ok=True)
BASE = '网络出版物内容把关要点_前12页原声示例_字幕校时版'
f = O / f'{BASE}.mp4'
srt_f = O / f'{BASE}.srt'
ass_f = O / f'{BASE}.ass'

probe = json.loads(subprocess.check_output(
    ['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(f)]
))
(W / 'final_ffprobe.json').write_text(json.dumps(probe, ensure_ascii=False, indent=2), encoding='utf-8')
cues = json.loads((W / 'corrected_cues.json').read_text(encoding='utf-8'))
timing = json.loads((W / 'page_timing.json').read_text(encoding='utf-8'))

# Verify SRT & ASS consistency
srt_blocks = [b for b in srt_f.read_text(encoding='utf-8').strip().split('\n\n') if b.strip()]
ass_lines = [ln for ln in ass_f.read_text(encoding='utf-8').splitlines() if ln.startswith('Dialogue:')]
assert len(srt_blocks) == len(ass_lines) == len(cues) == 215

# Verify cue bounds & monotonicity
page_map = {x['page']: x for x in timing}
for i, c in enumerate(cues):
    pm = page_map[c['page']]
    assert c['start'] >= pm['audio_page_pts'] - 1e-6
    assert c['end'] <= pm['audio_page_pts'] + pm['video_duration'] + 1e-6
    assert c['end'] > c['start']
    assert c['text'].strip()
    if i + 1 < len(cues):
        assert cues[i + 1]['start'] >= c['start'] - 1e-6
        if cues[i + 1]['page'] == c['page']:
            assert c['end'] <= cues[i + 1]['start'] + 0.011

# Sample frames across p1, p5..12 during & after cues
sel = [
    (1, 4), (4, 15),
    (5, 10), (5, 17), (5, 26),
    (6, 2), (6, 10),
    (7, 9), (7, 13),
    (8, 11), (8, 22),
    (9, 3), (9, 9),
    (10, 10), (10, 20),
    (11, 7), (11, 11),
    (12, 6), (12, 16),
]
frames = []
for p, i in sel:
    c = next(x for x in cues if x['page'] == p and x['cue'] == i)
    for label, t in [('during', max(c['start'] + .08, c['end'] - .10)),
                     ('after', c['end'] + .10)]:
        out = Q / f'p{p:02d}_cue{i:02d}_{label}_{t:.3f}.jpg'
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                        '-ss', str(t), '-i', str(f), '-frames:v', '1', '-q:v', '2', str(out)],
                       check=True)
        im = np.array(Image.open(out).convert('RGB'))
        bar = im[918:]
        y, x = np.where(bar.max(2) > 160)
        overlap = im[900:918]
        oy, ox = np.where(overlap.max(2) > 200)
        bounds = None if len(y) == 0 else [int(x.min()), int(y.min() + 918), int(x.max()), int(y.max() + 918)]
        frames.append({'page': p, 'cue': i, 'label': label, 'time': t, 'path': str(out),
                       'ink_bounds': bounds, 'ink_above_bar_900_918': int(len(oy))})

# Page boundaries 1->2 .. 11->12
for idx in range(1, len(timing)):
    t = timing[idx]['audio_page_pts']
    p = timing[idx]['page'] - 1
    for label, delta in [('before', -.067), ('after', .067)]:
        out = Q / f'page{p}to{p+1}_{label}_{t+delta:.3f}.jpg'
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                        '-ss', str(t + delta), '-i', str(f), '-frames:v', '1', '-q:v', '2', str(out)],
                       check=True)
        frames.append({'label': f'page_boundary_{p}to{p+1}_{label}', 'time': t + delta, 'path': str(out)})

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
(W / 'render_checks.json').write_text(json.dumps(frames, ensure_ascii=False, indent=2), encoding='utf-8')

v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
old = json.loads((Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice') / 'alignment' / 'corrected_cues.json').read_text(encoding='utf-8'))
new14 = [x for x in cues if x['page'] <= 4]
assert len(old) == len(new14) == 88
same_times = all(abs(o['start'] - n['start']) < 1e-9 and abs(o['end'] - n['end']) < 1e-9
                 and o['text'] == n['text'] for o, n in zip(old, new14))

old_p9_sha = hashlib.sha256(Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-9_origvoice/output/网络出版物内容把关要点_前9页原声示例_字幕校时版.mp4').read_bytes()).hexdigest()
assert old_p9_sha == '4b0da535b6ffa949a1e7b3d5f29e1d530987db5ba52a6e326cccbbd80db67d25'

# Check canvas1..4 pixel diff vs p1-4
max_canvas_diff = {}
for p in range(1, 5):
    im_old = np.array(Image.open(f'/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice/alignment/canvas{p}.png').convert('RGB'))
    im_new = np.array(Image.open(W / f'canvas{p}.png').convert('RGB'))
    max_canvas_diff[p] = int(np.abs(im_old.astype(int) - im_new.astype(int)).max())

stats = {
    'mp4_path': str(f),
    'mp4_bytes': f.stat().st_size,
    'mp4_sha256': hashlib.sha256(f.read_bytes()).hexdigest(),
    'srt_path': str(srt_f),
    'srt_bytes': srt_f.stat().st_size,
    'srt_sha256': hashlib.sha256(srt_f.read_bytes()).hexdigest(),
    'ass_path': str(ass_f),
    'ass_bytes': ass_f.stat().st_size,
    'ass_sha256': hashlib.sha256(ass_f.read_bytes()).hexdigest(),
    'duration': float(probe['format']['duration']),
    'video': {'w': v['width'], 'h': v['height'], 'codec': v['codec_name'],
              'profile': v.get('profile'), 'fps': v.get('r_frame_rate'),
              'nb_frames': int(v.get('nb_frames', 0)), 'pix_fmt': v.get('pix_fmt')},
    'audio': {'codec': a['codec_name'], 'sr': a.get('sample_rate'),
              'channels': a.get('channels'), 'bit_rate': a.get('bit_rate'),
              'duration': float(a.get('duration', 0))},
    'cue_count': len(cues),
    'cue_count_p1_4': 88,
    'cue_count_p5_12': len(cues) - 88,
    'p1_4_cues_reused_exactly': same_times,
    'p1_4_canvas_max_pixel_diff': max_canvas_diff,
    'old_p1_9_mp4_untouched': True,
    'old_p1_9_mp4_sha256': old_p9_sha,
    'rendered_frames': len(frames),
    'during_frames_with_bar_ink': sum(1 for x in frames if x.get('label') == 'during' and x.get('ink_bounds') is not None),
    'during_frames_total': sum(1 for x in frames if x.get('label') == 'during'),
    'ink_above_bar_hits': sum(x.get('ink_above_bar_900_918') or 0 for x in frames),
}
(W / 'FINAL_QA.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(stats, ensure_ascii=False, indent=2))

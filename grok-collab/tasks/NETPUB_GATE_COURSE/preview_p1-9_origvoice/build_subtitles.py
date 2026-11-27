#!/usr/bin/env python3
"""Apply the p1-4 校时版 cue boundary rules to pages 5-9, reuse p1-4 cues as-is."""
from pathlib import Path
import re, json, math, subprocess, hashlib

PREV = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice')
R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-9_origvoice')
W = R / 'alignment'
O = R / 'output'
O.mkdir(exist_ok=True)

# p1-4 video page lengths in frames/30, from 校时版 (do not recompute)
P14_FRAMES = [2782, 3860, 2943, 2142]
P14_DURS = [f / 30 for f in P14_FRAMES]  # 92.7333..., 128.666..., 98.1, 71.4
P14_OFFSETS = [0.0]
for d in P14_DURS[:-1]:
    P14_OFFSETS.append(P14_OFFSETS[-1] + d)
assert abs(sum(P14_DURS) - 390.9) < 1e-9

# p5-9: ceil(audio*30) so video is never shorter than source audio
AUDIO_DUR = {5: 99.264, 6: 37.312, 7: 47.296, 8: 100.160, 9: 38.208}
P59_FRAMES = {p: math.ceil(AUDIO_DUR[p] * 30) for p in range(5, 10)}
P59_DURS = {p: P59_FRAMES[p] / 30 for p in range(5, 10)}

offsets = list(P14_OFFSETS)
durs = list(P14_DURS)
t = 390.9
page_offsets = {1: 0.0, 2: P14_OFFSETS[1], 3: P14_OFFSETS[2], 4: P14_OFFSETS[3]}
page_durs = {1: P14_DURS[0], 2: P14_DURS[1], 3: P14_DURS[2], 4: P14_DURS[3]}
for p in range(5, 10):
    page_offsets[p] = t
    page_durs[p] = P59_DURS[p]
    offsets.append(t)
    durs.append(P59_DURS[p])
    t += P59_DURS[p]
TOTAL = t
print('page offsets', page_offsets)
print('page durs', page_durs)
print('total', TOTAL)


def parse(t):
    h, m, s = t.split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


def ast(t):
    x = round(t * 100)
    h, x = divmod(x, 360000)
    m, x = divmod(x, 6000)
    s, cs = divmod(x, 100)
    return f'{h}:{m:02d}:{s:02d}.{cs:02d}'


def srt(t):
    x = round(t * 1000)
    h, x = divmod(x, 3600000)
    m, x = divmod(x, 60000)
    s, ms = divmod(x, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


# Reuse p1-4 corrected cues exactly (global times already on the 390.9s timeline)
old = json.loads((PREV / 'alignment' / 'corrected_cues.json').read_text())
assert len(old) == 88
new = []
for rec in old:
    # shallow copy; keep all evidence fields
    new.append(dict(rec))

# Pages 5-9 from CTC + silence rules identical to build_corrected.py
for p in range(5, 10):
    a = json.loads((W / f'page{p}_ctc_alignment.json').read_text())
    chars, cues = a['chars'], a['cues']
    wav = R / f'wav16k/audio_att{p}_16k.wav'
    log = subprocess.run(
        ['ffmpeg', '-hide_banner', '-i', str(wav),
         '-af', 'silencedetect=noise=-35dB:d=0.16', '-f', 'null', '-'],
        capture_output=True, text=True,
    ).stderr
    (W / f'page{p}_silencedetect.log').write_text(log)
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
    ends = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
    voiced = []
    for j, c in enumerate(cues, 1):
        g = [x for x in chars if x['cue'] == j]
        s, e = g[0]['start'], g[-1]['end']
        prior = [x for x in ends if s - .28 <= x <= s + .015]
        if c['text'].startswith('呃'):
            prior = [x for x in ends if s - .6 <= x <= s + .015]
        if prior:
            s = min(s, max(prior))
        after = [x for x in starts if e - .03 <= x <= e + .32]
        if after:
            e = max(e, min(after))
        voiced.append({'s': s, 'e': e, 'ctc_s': g[0]['start'], 'ctc_e': g[-1]['end'],
                       'first': g[0], 'last': g[-1]})
    duration = page_durs[p]
    for j, (c, v) in enumerate(zip(cues, voiced)):
        s = max(0, v['s'] - .035)
        nexts = voiced[j + 1]['s'] - .035 if j + 1 < len(voiced) else duration
        gap = nexts - v['e']
        e = nexts if 0 <= gap <= .40 else min(v['e'] + .20, nexts)
        e = min(e, duration)
        assert e > s, (p, j + 1, s, e)
        ns, ne = round(s, 2), round(e, 2)
        rec = {
            'page': p,
            'cue': j + 1,
            'start_local': ns,
            'end_local': ne,
            'start': round(page_offsets[p] + ns, 3),
            'end': round(page_offsets[p] + ne, 3),
            'text': c['text'],
            'ctc_first': v['ctc_s'],
            'ctc_last': v['ctc_e'],
            'voice_start': v['s'],
            'voice_end': v['e'],
            'tail_hold': round(e - v['e'], 3),
            'boundary_first_char': v['first'],
            'boundary_last_char': v['last'],
        }
        new.append(rec)

# Monotonicity / no truncation
for i, x in enumerate(new):
    assert x['end_local'] >= x['ctc_last'] - .011, (x['page'], x['cue'], x)
    if i + 1 < len(new) and new[i + 1]['page'] == x['page']:
        assert x['end'] <= new[i + 1]['start'] + .011, (x, new[i + 1])
    # also global page-nondecreasing
    if i + 1 < len(new):
        assert new[i + 1]['start'] >= x['start'] - 1e-6

(W / 'corrected_cues.json').write_text(json.dumps(new, ensure_ascii=False, indent=2))
timing = []
for p in range(1, 10):
    pc = [x for x in new if x['page'] == p]
    timing.append({
        'page': p,
        'audio_page_pts': page_offsets[p],
        'video_duration': page_durs[p],
        'video_frames': P14_FRAMES[p - 1] if p <= 4 else P59_FRAMES[p],
        'cues': len(pc),
        'first_cue_global': pc[0]['start'],
        'last_cue_global': pc[-1]['end'],
    })
(W / 'page_timing.json').write_text(json.dumps(timing, ensure_ascii=False, indent=2))

ASS_HEADER = (PREV / 'output' / '网络出版物内容把关要点_前4页原声示例_字幕校时版.ass').read_text().split('Dialogue:')[0]
# keep the same header (PlayRes, font 72, comment about 162px bar)
base = '网络出版物内容把关要点_前9页原声示例_字幕校时版'
(O / (base + '.ass')).write_text(
    ASS_HEADER + ''.join(
        f"Dialogue: 0,{ast(x['start'])},{ast(x['end'])},Default,,0,0,0,,{{\\pos(960,993)}}{x['text']}\n"
        for x in new
    )
)
(O / (base + '.srt')).write_text(
    '\n'.join(
        f"{i}\n{srt(x['start'])} --> {srt(x['end'])}\n" + x['text'].replace(r'\N', '\n') + '\n'
        for i, x in enumerate(new, 1)
    )
)
# ffconcat of canvases
ff = 'ffconcat version 1.0\n'
for p, d in zip(range(1, 10), durs):
    ff += f"file '{W}/canvas{p}.png'\noption framerate 30\nduration {d:.9f}\n"
ff += f"file '{W}/canvas9.png'\noption framerate 30\n"
(W / 'canvases.ffconcat').write_text(ff)
print('cues', len(new), 'p1-4', 88, 'p5-9', len(new) - 88, 'total_duration', TOTAL)
print('wrote', base)

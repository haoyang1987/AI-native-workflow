#!/usr/bin/env python3
"""Build full-course cues/SRT/ASS. Reuse p1-12 revised cues; p13-24 from CTC+silence rules."""
from pathlib import Path
import re, json, math, subprocess

PREV12 = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice')
W = R / 'alignment'
O = R / 'output'
B = R / 'build'
O.mkdir(exist_ok=True)
B.mkdir(exist_ok=True)

# Exact p1-12 video lengths from the revised 12-page film (do not recompute)
old_timing = json.loads((PREV12 / 'alignment' / 'page_timing.json').read_text())
page_offsets = {}
page_durs = {}
page_frames = {}
t = 0.0
for rec in old_timing:
    p = rec['page']
    page_offsets[p] = rec['audio_page_pts']
    page_durs[p] = rec['video_duration']
    page_frames[p] = rec['video_frames']
    t = rec['audio_page_pts'] + rec['video_duration']
assert abs(t - 919.8666666666667) < 1e-6 or abs(t - 919.866667) < 1e-5
# floating: 857.4666...+62.4 = 919.8666...

MAP = {
    13: 'ab0a9ce694c290915004137545ad7235df187e26478299f7b72c8199755ad73a',
    14: '28d14a326065d6341f50668aa35c7ccdefa452ea06855f724b9cc2d9edda0658',
    15: 'p15', 16: 'p16', 17: 'p17', 18: 'p18', 19: 'p19',
    20: 'p20', 21: 'p21', 22: 'p22', 23: 'p23',
}

# New pages: ceil(decoded*30)/30, except p23/p24 split of the same recording
AUDIO_DUR = {}
for p in range(13, 24):
    a = json.loads((W / f'page{p}_ctc_alignment.json').read_text())
    AUDIO_DUR[p] = float(a['duration_decoded'])

# p23/p24 split at CTC onset of 「今天的课程就到这里」≈188.76s
P23_SPLIT_FRAMES = 5663  # 188.766666...s
P23_FULL_FRAMES = math.ceil(AUDIO_DUR[23] * 30)
assert P23_FULL_FRAMES == 5774, P23_FULL_FRAMES
page_frames[23] = P23_SPLIT_FRAMES
page_durs[23] = P23_SPLIT_FRAMES / 30
page_frames[24] = P23_FULL_FRAMES - P23_SPLIT_FRAMES
page_durs[24] = page_frames[24] / 30
AUDIO_DUR[24] = AUDIO_DUR[23] - page_durs[23]

for p in range(13, 23):
    page_frames[p] = math.ceil(AUDIO_DUR[p] * 30)
    page_durs[p] = page_frames[p] / 30

for p in range(13, 25):
    page_offsets[p] = t
    t += page_durs[p]
TOTAL = t
TOTAL_FRAMES = sum(page_frames[p] for p in range(1, 25))
print('page offsets:', {k: round(v, 3) for k, v in page_offsets.items()})
print('page durs:', {k: round(v, 3) for k, v in page_durs.items()})
print('page frames:', page_frames)
print('total:', TOTAL, 'frames:', TOTAL_FRAMES, 'p24_dur', page_durs[24])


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


def silence_bounds(wav):
    log = subprocess.run(
        ['ffmpeg', '-hide_banner', '-i', str(wav),
         '-af', 'silencedetect=noise=-35dB:d=0.16', '-f', 'null', '-'],
        capture_output=True, text=True,
    ).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
    ends = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
    return starts, ends, log


# Reuse p1-12 revised cues (local times unchanged; recompute global)
old = json.loads((PREV12 / 'alignment' / 'corrected_cues_rev.json').read_text())
assert len(old) == 215, len(old)
new = []
for rec in old:
    rec = dict(rec)
    p = rec['page']
    rec['start'] = round(page_offsets[p] + rec['start_local'], 3)
    rec['end'] = round(page_offsets[p] + rec['end_local'], 3)
    new.append(rec)


def apply_silence_rules(p, cues, chars, starts, ends, duration, nexts_cap=None):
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
    out = []
    for j, (c, v) in enumerate(zip(cues, voiced)):
        s = max(0, v['s'] - .035)
        if j + 1 < len(voiced):
            nexts = voiced[j + 1]['s'] - .035
        else:
            nexts = duration if nexts_cap is None else nexts_cap
        gap = nexts - v['e']
        e = nexts if 0 <= gap <= .40 else min(v['e'] + .20, nexts)
        e = min(e, duration if nexts_cap is None else max(duration, nexts_cap))
        # clamp into the page window later for p24
        e = min(e, nexts if nexts_cap is not None and j + 1 >= len(voiced) else e)
        assert e > s, (p, j + 1, s, e)
        out.append((c, v, round(s, 2), round(e, 2)))
    return out


# Pages 13-22
for p in range(13, 23):
    a = json.loads((W / f'page{p}_ctc_alignment.json').read_text())
    chars, cues = a['chars'], a['cues']
    stem = MAP[p]
    wav = R / 'wav16k' / f'{stem}_16k.wav'
    starts, ends, log = silence_bounds(wav)
    (W / f'page{p}_silencedetect.log').write_text(log)
    duration = page_durs[p]
    rows = apply_silence_rules(p, cues, chars, starts, ends, duration)
    for j, (c, v, ns, ne) in enumerate(rows, 1):
        ne = min(ne, duration)
        rec = {
            'page': p, 'cue': j,
            'start_local': ns, 'end_local': ne,
            'start': round(page_offsets[p] + ns, 3),
            'end': round(page_offsets[p] + ne, 3),
            'text': c['text'],
            'ctc_first': v['ctc_s'], 'ctc_last': v['ctc_e'],
            'voice_start': v['s'], 'voice_end': v['e'],
            'tail_hold': round(ne - v['e'], 3),
            'boundary_first_char': v['first'],
            'boundary_last_char': v['last'],
        }
        new.append(rec)

# Page 23+24 from the same alignment (55 cues on p23 wav)
a = json.loads((W / 'page23_ctc_alignment.json').read_text())
chars, cues = a['chars'], a['cues']
assert len(cues) == 55
wav = R / 'wav16k' / 'p23_16k.wav'
starts, ends, log = silence_bounds(wav)
(W / 'page23_silencedetect.log').write_text(log)
cues23, cues24 = cues[:54], cues[55-1:]
# split chars by cue id
# apply rules for 54 cues with nexts_cap = page_durs[23]
rows23 = apply_silence_rules(23, cues23, chars, starts, ends, page_durs[23], nexts_cap=page_durs[23])
for j, (c, v, ns, ne) in enumerate(rows23, 1):
    ne = min(ne, page_durs[23])
    rec = {
        'page': 23, 'cue': j,
        'start_local': ns, 'end_local': ne,
        'start': round(page_offsets[23] + ns, 3),
        'end': round(page_offsets[23] + ne, 3),
        'text': c['text'],
        'ctc_first': v['ctc_s'], 'ctc_last': v['ctc_e'],
        'voice_start': v['s'], 'voice_end': v['e'],
        'tail_hold': round(ne - v['e'], 3),
        'boundary_first_char': v['first'],
        'boundary_last_char': v['last'],
    }
    new.append(rec)

# cue 55 in full-file time, then convert to p24 local
# reuse silence on full wav
c55 = cues[54]
g = [x for x in chars if x['cue'] == 55]
s, e = g[0]['start'], g[-1]['end']
prior = [x for x in ends if s - .28 <= x <= s + .015]
if prior:
    s = min(s, max(prior))
after = [x for x in starts if e - .03 <= x <= e + .32]
if after:
    e = max(e, min(after))
# page 24 window in full-file time is [page_durs[23], AUDIO_DUR[23] padded to page_durs[23]+page_durs[24]]
full_end = page_durs[23] + page_durs[24]
s24 = max(page_durs[23], s - .035)
nexts = full_end
gap = nexts - e
e24 = nexts if 0 <= gap <= .40 else min(e + .20, nexts)
e24 = min(e24, full_end)
assert e24 > s24, (s24, e24)
ns = round(s24 - page_durs[23], 2)
ne = round(e24 - page_durs[23], 2)
ne = min(ne, page_durs[24])
rec = {
    'page': 24, 'cue': 1,
    'start_local': ns, 'end_local': ne,
    'start': round(page_offsets[24] + ns, 3),
    'end': round(page_offsets[24] + ne, 3),
    'text': c55['text'],
    'ctc_first': round(g[0]['start'] - page_durs[23], 3),
    'ctc_last': round(g[-1]['end'] - page_durs[23], 3),
    'voice_start': s - page_durs[23], 'voice_end': e - page_durs[23],
    'tail_hold': round(e24 - e, 3),
    'boundary_first_char': g[0], 'boundary_last_char': g[-1],
    'source': 'p23.m4a split at 188.766667s',
}
new.append(rec)

# Sanity
for i, x in enumerate(new):
    assert x['end_local'] >= x.get('ctc_last', x['end_local']) - .05, (x['page'], x['cue'], x['end_local'], x.get('ctc_last'))
    assert x['start'] >= page_offsets[x['page']] - 1e-6
    assert x['end'] <= page_offsets[x['page']] + page_durs[x['page']] + 1e-6, (x['page'], x['cue'], x['end'], page_offsets[x['page']]+page_durs[x['page']])
    if i + 1 < len(new) and new[i + 1]['page'] == x['page']:
        assert x['end'] <= new[i + 1]['start'] + .011, (x, new[i + 1])
    if i + 1 < len(new):
        assert new[i + 1]['start'] >= x['start'] - 1e-6

(W / 'corrected_cues.json').write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding='utf-8')
timing = []
for p in range(1, 25):
    pc = [x for x in new if x['page'] == p]
    timing.append({
        'page': p,
        'stem': MAP.get(p, 'p1-12_rev' if p <= 12 else 'p23_split' if p == 24 else ''),
        'audio_page_pts': page_offsets[p],
        'audio_decoded_dur': AUDIO_DUR.get(p, page_durs[p]),
        'video_duration': page_durs[p],
        'video_frames': page_frames[p],
        'cues': len(pc),
        'first_cue_global': pc[0]['start'] if pc else None,
        'last_cue_global': pc[-1]['end'] if pc else None,
    })
(W / 'page_timing.json').write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding='utf-8')

ASS_HEADER = (PREV12 / 'output' / '网络出版物内容把关要点_前12页原声示例_字幕校时修订版.ass').read_text(encoding='utf-8').split('Dialogue:')[0]
ass_body = ''.join(
    f"Dialogue: 0,{ast(x['start'])},{ast(x['end'])},Default,,0,0,0,,{{\\pos(960,993)}}{x['text']}\n"
    for x in new
)
base = '网络出版物内容把关要点_全课件原声_字幕校时候选版'
(O / (base + '.ass')).write_text(ASS_HEADER + ass_body, encoding='utf-8')
(B / 'subs_full.ass').write_text(ASS_HEADER + ass_body, encoding='utf-8')
(O / (base + '.srt')).write_text(
    '\n'.join(
        f"{i}\n{srt(x['start'])} --> {srt(x['end'])}\n" + x['text'].replace(r'\N', '\n') + '\n'
        for i, x in enumerate(new, 1)
    ),
    encoding='utf-8'
)

ff = 'ffconcat version 1.0\n'
for p in range(1, 25):
    ff += f"file '{W}/canvas{p}.png'\noption framerate 30\nduration {page_durs[p]:.9f}\n"
ff += f"file '{W}/canvas24.png'\noption framerate 30\n"
(W / 'canvases.ffconcat').write_text(ff, encoding='utf-8')
print('cues', len(new), 'p1-12', 215, 'p13-24', len(new) - 215, 'total_duration', TOTAL)
print('wrote', base)

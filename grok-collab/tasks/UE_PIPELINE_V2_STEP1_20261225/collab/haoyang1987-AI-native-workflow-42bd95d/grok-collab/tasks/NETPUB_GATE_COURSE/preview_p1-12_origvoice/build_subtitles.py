#!/usr/bin/env python3
"""Apply the p1-4 校时版 cue boundary rules to pages 5-12, reuse p1-4 cues as-is."""
from pathlib import Path
import re, json, math, subprocess

PREV = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice')
R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
W = R / 'alignment'
O = R / 'output'
B = R / 'build'
O.mkdir(exist_ok=True)
B.mkdir(exist_ok=True)

# p1-4 video page lengths in frames/30, from 校时版 (do not recompute)
P14_FRAMES = [2782, 3860, 2943, 2142]
P14_DURS = [f / 30 for f in P14_FRAMES]
P14_OFFSETS = [0.0]
for d in P14_DURS[:-1]:
    P14_OFFSETS.append(P14_OFFSETS[-1] + d)
assert abs(sum(P14_DURS) - 390.9) < 1e-9

MAP = {
    5: '0fbb603a32db24c39a7699dd999112fa15c3f44b7917393819cdb3cb39d56b6f',
    6: '7163c2e5f44789ef6e82fec6555ec5cd5e962a71ef7c236392acd404c5c42eb3',
    7: '141147d821adc3b83b9fec8710a26bdafb07a98ee56b04cecde73aeeb80e2716',
    8: 'e62bd6efcb07a4fbaaf21fa3009c7c32d2ec46ffd151c5702c8e7f4f2abdc8c3',
    9: '2191cc1c427773959bfbbc2c916fc36102a83474de0d2b6b62dfa561586e014c',
    10: 'ee1fc76b65260064c31190d43f1443fb35869836011dc3a84f261b00360d6c54',
    11: '2d041ed2ef7e8534d929e79fdbe5fbcc5223d043efda72d238ccb0d700083296',
    12: 'b28958cbc5d4312ced3e16ee98f0cbdd3464b15f7b51930fb51078ba32345944',
}

AUDIO_DUR = {}
for p in range(5, 13):
    a = json.loads((W / f'page{p}_ctc_alignment.json').read_text())
    AUDIO_DUR[p] = float(a['duration_decoded'])

P512_FRAMES = {p: math.ceil(AUDIO_DUR[p] * 30) for p in range(5, 13)}
P512_DURS = {p: P512_FRAMES[p] / 30 for p in range(5, 13)}

offsets = list(P14_OFFSETS)
durs = list(P14_DURS)
t = 390.9
page_offsets = {1: 0.0, 2: P14_OFFSETS[1], 3: P14_OFFSETS[2], 4: P14_OFFSETS[3]}
page_durs = {1: P14_DURS[0], 2: P14_DURS[1], 3: P14_DURS[2], 4: P14_DURS[3]}
for p in range(5, 13):
    page_offsets[p] = t
    page_durs[p] = P512_DURS[p]
    offsets.append(t)
    durs.append(P512_DURS[p])
    t += P512_DURS[p]
TOTAL = t
print('page offsets:', {k: round(v, 3) for k, v in page_offsets.items()})
print('page durs:', {k: round(v, 3) for k, v in page_durs.items()})
print('total:', TOTAL, 'frames:', sum(P14_FRAMES) + sum(P512_FRAMES.values()))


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
new = [dict(rec) for rec in old]

# Pages 5-12 from CTC + silence rules identical to build_corrected.py
for p in range(5, 13):
    a = json.loads((W / f'page{p}_ctc_alignment.json').read_text())
    chars, cues = a['chars'], a['cues']
    stem = MAP[p]
    wav = R / 'wav16k' / f'{stem}_16k.wav'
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

# Monotonicity / no truncation / no out-of-bounds
for i, x in enumerate(new):
    assert x['end_local'] >= x['ctc_last'] - .011, (x['page'], x['cue'], x)
    assert x['start'] >= page_offsets[x['page']] - 1e-6
    assert x['end'] <= page_offsets[x['page']] + page_durs[x['page']] + 1e-6
    if i + 1 < len(new) and new[i + 1]['page'] == x['page']:
        assert x['end'] <= new[i + 1]['start'] + .011, (x, new[i + 1])
    if i + 1 < len(new):
        assert new[i + 1]['start'] >= x['start'] - 1e-6

(W / 'corrected_cues.json').write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding='utf-8')
timing = []
for p in range(1, 13):
    pc = [x for x in new if x['page'] == p]
    timing.append({
        'page': p,
        'stem': MAP.get(p, 'p1-4_from_jiaoshi'),
        'audio_page_pts': page_offsets[p],
        'audio_decoded_dur': AUDIO_DUR.get(p, page_durs[p]),
        'video_duration': page_durs[p],
        'video_frames': P14_FRAMES[p - 1] if p <= 4 else P512_FRAMES[p],
        'cues': len(pc),
        'first_cue_global': pc[0]['start'],
        'last_cue_global': pc[-1]['end'],
    })
(W / 'page_timing.json').write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding='utf-8')

ASS_HEADER = (PREV / 'output' / '网络出版物内容把关要点_前4页原声示例_字幕校时版.ass').read_text(encoding='utf-8').split('Dialogue:')[0]
ass_body = ''.join(
    f"Dialogue: 0,{ast(x['start'])},{ast(x['end'])},Default,,0,0,0,,{{\\pos(960,993)}}{x['text']}\n"
    for x in new
)
base = '网络出版物内容把关要点_前12页原声示例_字幕校时版'
(O / (base + '.ass')).write_text(ASS_HEADER + ass_body, encoding='utf-8')
(B / 'subs_p1-12.ass').write_text(ASS_HEADER + ass_body, encoding='utf-8')
(O / (base + '.srt')).write_text(
    '\n'.join(
        f"{i}\n{srt(x['start'])} --> {srt(x['end'])}\n" + x['text'].replace(r'\N', '\n') + '\n'
        for i, x in enumerate(new, 1)
    ),
    encoding='utf-8'
)

ff = 'ffconcat version 1.0\n'
for p, d in zip(range(1, 13), durs):
    ff += f"file '{W}/canvas{p}.png'\noption framerate 30\nduration {d:.9f}\n"
ff += f"file '{W}/canvas12.png'\noption framerate 30\n"
(W / 'canvases.ffconcat').write_text(ff, encoding='utf-8')
print('cues', len(new), 'p1-4', 88, 'p5-12', len(new) - 88, 'total_duration', TOTAL)
print('wrote', base)

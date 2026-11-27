#!/usr/bin/env python3
"""Build revised 12-page video/SRT/ASS after verifying Gemini review findings."""
from __future__ import annotations
from pathlib import Path
import json, subprocess, hashlib, shutil

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
W = R / 'alignment'
O = R / 'output'
B = R / 'build'
FONTDIR = Path('/home/box/.local/share/fonts/netpub-tencent')
BASE = '网络出版物内容把关要点_前12页原声示例_字幕校时修订版'

# 1) Create revised cues (only verified p10.15 punctuation & p10.20 的->地)
cues = json.loads((W / 'corrected_cues.json').read_text(encoding='utf-8'))
edits = []
for c in cues:
    if c['page'] == 10 and c['cue'] == 15:
        old = c['text']
        assert old == '有攻击率、魔法防御等随机只加一款，', old
        c['text'] = '有攻击率、魔法、防御等，随机只加一款，'
        edits.append(('p10.15', old, c['text']))
    elif c['page'] == 10 and c['cue'] == 20:
        old = c['text']
        assert old == '图中强化界面，\\N清晰的展示了成功率数值与失败损耗的几率。', old
        c['text'] = '图中强化界面，\\N清晰地展示了成功率数值与失败损耗的几率。'
        edits.append(('p10.20', old, c['text']))
assert len(edits) == 2, edits
(W / 'corrected_cues_rev.json').write_text(json.dumps(cues, ensure_ascii=False, indent=2), encoding='utf-8')

# Also update cues_p5_p12_rev.json
cues_in = json.loads((R / 'cues_p5_p12.json').read_text(encoding='utf-8'))
cues_in['10'][14] = '有攻击率、魔法、防御等，随机只加一款，'
cues_in['10'][19] = '图中强化界面，\n清晰地展示了成功率数值与失败损耗的几率。'
(R / 'cues_p5_p12_rev.json').write_text(json.dumps(cues_in, ensure_ascii=False, indent=2), encoding='utf-8')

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

ASS_HEADER = (O / '网络出版物内容把关要点_前12页原声示例_字幕校时版.ass').read_text(encoding='utf-8').split('Dialogue:')[0]
ass_body = ''.join(
    f"Dialogue: 0,{ast(x['start'])},{ast(x['end'])},Default,,0,0,0,,{{\\pos(960,993)}}{x['text']}\n"
    for x in cues
)
ASCII_ASS = B / 'subs_p1-12_rev.ass'
ASCII_ASS.write_text(ASS_HEADER + ass_body, encoding='utf-8')
(O / (BASE + '.ass')).write_text(ASS_HEADER + ass_body, encoding='utf-8')
(O / (BASE + '.srt')).write_text(
    '\n'.join(
        f"{i}\n{srt(x['start'])} --> {srt(x['end'])}\n" + x['text'].replace(r'\N', '\n') + '\n'
        for i, x in enumerate(cues, 1)
    ),
    encoding='utf-8'
)

# 2) ffconcat using canvas3_rev.png for page 3
timing = json.loads((W / 'page_timing.json').read_text(encoding='utf-8'))
ff = 'ffconcat version 1.0\n'
for x in timing:
    p = x['page']
    img = W / ('canvas3_rev.png' if p == 3 else f'canvas{p}.png')
    ff += f"file '{img}'\noption framerate 30\nduration {x['video_duration']:.9f}\n"
ff += f"file '{W}/canvas12.png'\noption framerate 30\n"
ffconcat = W / 'canvases_rev.ffconcat'
ffconcat.write_text(ff, encoding='utf-8')

# 3) Render temporary MP4, ffprobe verify, move to output
all_audio = B / 'audio' / 'p1-12.m4a'
total = sum(x['video_frames'] for x in timing) / 30
TMP_MP4 = B / 'p1-12_rev_encode.tmp.mp4'
OUT_MP4 = O / f'{BASE}.mp4'
vf = (
    f"fps=30,"
    f"subtitles={ASCII_ASS.as_posix()}:fontsdir={FONTDIR.as_posix()}:"
    f"charenc=UTF-8,"
    f"format=yuv420p"
)
cmd = [
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'warning',
    '-f', 'concat', '-safe', '0', '-i', str(ffconcat),
    '-i', str(all_audio),
    '-vf', vf,
    '-c:v', 'libx264', '-profile:v', 'high', '-level:v', '4.1',
    '-pix_fmt', 'yuv420p', '-r', '30', '-video_track_timescale', '15360',
    '-tune', 'stillimage', '-preset', 'slow', '-crf', '18',
    '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
    '-t', f'{total:.9f}',
    '-movflags', '+faststart',
    str(TMP_MP4),
]
print('RENDER:', ' '.join(cmd), flush=True)
subprocess.check_call(cmd)

probe = json.loads(subprocess.check_output([
    'ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(TMP_MP4)
]))
v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
assert v['width'] == 1920 and v['height'] == 1080
assert int(v['nb_frames']) == sum(x['video_frames'] for x in timing)
assert abs(float(probe['format']['duration']) - total) < 0.05

shutil.move(str(TMP_MP4), str(OUT_MP4))
print('EDITS:', edits)
print('OUT_MP4:', OUT_MP4, OUT_MP4.stat().st_size)
print('SHA256:', hashlib.sha256(OUT_MP4.read_bytes()).hexdigest())

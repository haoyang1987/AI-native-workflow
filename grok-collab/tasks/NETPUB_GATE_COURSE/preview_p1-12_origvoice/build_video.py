#!/usr/bin/env python3
"""Render the 12-page original-voice video in the exact p1-4/p1-9 校时版 style."""
from __future__ import annotations
from pathlib import Path
import json, subprocess, hashlib, shutil

PREV4_MP4 = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice/output/网络出版物内容把关要点_前4页原声示例_字幕校时版.mp4')
R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
W = R / 'alignment'
O = R / 'output'
B = R / 'build'
BA = B / 'audio'
BA.mkdir(parents=True, exist_ok=True)
FONTDIR = Path('/home/box/.local/share/fonts/netpub-tencent')
BASE = '网络出版物内容把关要点_前12页原声示例_字幕校时版'
ASCII_ASS = B / 'subs_p1-12.ass'
TMP_MP4 = B / 'p1-12_jiaoshi_encode.tmp.mp4'
OUT_MP4 = O / f'{BASE}.mp4'

timing = json.loads((W / 'page_timing.json').read_text(encoding='utf-8'))
p14_dur = sum(x['video_duration'] for x in timing if x['page'] <= 4)
assert abs(p14_dur - 390.9) < 1e-6

# Decode p1-4 audio from 校时版 mp4 and pad to exact 390.900s in 48kHz stereo PCM
p14_wav = BA / 'p1-4_390.9.wav'
subprocess.check_call([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
    '-i', str(PREV4_MP4),
    '-vn', '-af', f'apad=whole_dur={p14_dur:.9f}', '-t', f'{p14_dur:.9f}',
    '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le',
    str(p14_wav),
])

wav_list = [p14_wav]
for x in timing:
    p = x['page']
    if p <= 4:
        continue
    src_m4a = R / 'audio' / f"{x['stem']}.m4a"
    dur = x['video_duration']
    pwav = BA / f'page{p}.wav'
    subprocess.check_call([
        'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
        '-i', str(src_m4a),
        '-af', f'apad=whole_dur={dur:.9f}', '-t', f'{dur:.9f}',
        '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le',
        str(pwav),
    ])
    wav_list.append(pwav)

concat_wav_txt = BA / 'concat_wav.txt'
concat_wav_txt.write_text(''.join(f"file '{w.as_posix()}'\n" for w in wav_list), encoding='utf-8')
all_audio = BA / 'p1-12.m4a'
subprocess.check_call([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', str(concat_wav_txt),
    '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
    str(all_audio),
])
print('AUDIO CONCAT done:', all_audio, flush=True)

total = sum(x['video_frames'] for x in timing) / 30
print('expected video duration:', total, 'frames:', sum(x['video_frames'] for x in timing), flush=True)

ffconcat = W / 'canvases.ffconcat'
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

# Verify temp mp4 with ffprobe before moving to output
probe = json.loads(subprocess.check_output([
    'ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(TMP_MP4)
]))
v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert v['width'] == 1920 and v['height'] == 1080
assert int(v['nb_frames']) == sum(x['video_frames'] for x in timing)
assert abs(float(probe['format']['duration']) - total) < 0.05

shutil.move(str(TMP_MP4), str(OUT_MP4))
print('MOVED TO:', OUT_MP4, OUT_MP4.stat().st_size, flush=True)
print('SHA256:', hashlib.sha256(OUT_MP4.read_bytes()).hexdigest(), flush=True)

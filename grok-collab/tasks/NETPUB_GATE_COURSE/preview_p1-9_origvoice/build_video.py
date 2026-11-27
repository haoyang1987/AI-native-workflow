#!/usr/bin/env python3
"""Render the 9-page original-voice video in the p1-4 校时版 style."""
from pathlib import Path
import json, subprocess, hashlib, math

PREV = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice')
R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-9_origvoice')
W = R / 'alignment'
O = R / 'output'
B = R / 'build'
FONTDIR = Path('/home/box/.local/share/fonts/netpub-tencent')
BASE = '网络出版物内容把关要点_前9页原声示例_字幕校时版'
ASS = O / f'{BASE}.ass'
timing = json.loads((W / 'page_timing.json').read_text())
# Concat audio: p1-4 bitstream from 校时版 + newly encoded p5-9 (48k stereo aac 160k)
# Pad p1-4 audio (390.879333s) to the 390.900s page cut, then concat p5-9.
p14_padded = B / 'audio' / 'p1-4_padded_390.9.m4a'
subprocess.check_call([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
    '-i', str(B / 'audio' / 'p1-4_from_jiaoshi.m4a'),
    '-af', 'apad=whole_dur=390.9', '-t', '390.900000',
    '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
    str(p14_padded),
])
audio_list = B / 'audio' / 'concat_audio.txt'
audio_list.write_text(
    "file '" + str(p14_padded) + "'\n" +
    ''.join(f"file '{B / 'audio' / f'page{p}.m4a'}'\n" for p in range(5, 10))
)
all_audio = B / 'audio' / 'p1-9.m4a'
# Re-encode the join to a single AAC stream with exact total length later via -t on the mux.
subprocess.check_call([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', str(audio_list),
    '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
    str(all_audio),
])
print('AUDIO CONCAT done', all_audio, flush=True)

# Duration from timing (frame-quantized stills)
total = sum(x['video_frames'] for x in timing) / 30
print('expected video duration', total, flush=True)

ffconcat = W / 'canvases.ffconcat'
# Fontconfig must see TencentSans W7
vf = (
    f"subtitles={ASS.as_posix()}:fontsdir={FONTDIR.as_posix()}:"
    f"charenc=UTF-8,"
    f"format=yuv420p"
)
out = O / f'{BASE}.mp4'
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
    str(out),
]
# Prefer copying the concatenated audio if we kept the bitstream.
# But the first segment is 390.879s while video p1-4 is 390.900s; plus new pages.
# Safer to re-encode the full audio to the exact video length (tiny pad at end).
# If we want to preserve p1-4 packets, we'd need the concat-copy video approach.
# This unified render uses same visual geometry and p1-4 cue times; audio is
# p1-4 source from 校时版 plus p5-9 160k/48k stereo.
print('RENDER', ' '.join(cmd), flush=True)
subprocess.check_call(cmd)
print('wrote', out, out.stat().st_size, flush=True)
print('sha256', hashlib.sha256(out.read_bytes()).hexdigest(), flush=True)

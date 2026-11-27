#!/usr/bin/env python3
"""Render the full-course original-voice candidate. Do not overwrite old films."""
from __future__ import annotations
from pathlib import Path
import json, subprocess, hashlib, shutil

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice')
W = R / 'alignment'
O = R / 'output'
B = R / 'build'
BA = B / 'audio'
FONTDIR = Path('/home/box/.local/share/fonts/netpub-tencent')
BASE = '网络出版物内容把关要点_全课件原声_字幕校时候选版'
ASCII_ASS = B / 'subs_full.ass'
TMP_MP4 = B / 'full_candidate_encode.tmp.mp4'
OUT_MP4 = O / f'{BASE}.mp4'
PCM = BA / 'full_48k.wav'
FFCONCAT = W / 'canvases.ffconcat'

timing = json.loads((W / 'page_timing.json').read_text(encoding='utf-8'))
total_frames = sum(x['video_frames'] for x in timing)
total = total_frames / 30
assert total_frames == 53690, total_frames
assert ASCII_ASS.exists()
assert PCM.exists()
assert all(c.isascii() for c in ASCII_ASS.as_posix())

# AAC once from the processed PCM (do not transcode twice)
AAC = BA / 'full_48k.m4a'
subprocess.check_call([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
    '-i', str(PCM),
    '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
    str(AAC),
])
print('AAC done', AAC, AAC.stat().st_size, flush=True)

vf = (
    f"fps=30,"
    f"subtitles={ASCII_ASS.as_posix()}:fontsdir={FONTDIR.as_posix()}:"
    f"charenc=UTF-8,"
    f"format=yuv420p"
)
cmd = [
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'warning',
    '-f', 'concat', '-safe', '0', '-i', str(FFCONCAT),
    '-i', str(AAC),
    '-vf', vf,
    '-c:v', 'libx264', '-profile:v', 'high', '-level:v', '4.1',
    '-pix_fmt', 'yuv420p', '-r', '30', '-video_track_timescale', '15360',
    '-tune', 'stillimage', '-preset', 'slow', '-crf', '18',
    '-c:a', 'copy',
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
a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert v['width'] == 1920 and v['height'] == 1080, v
nb = int(v.get('nb_frames') or v.get('nb_read_frames') or 0)
if nb == 0:
    # fallback
    nb = int(round(float(v['duration']) * 30))
assert nb == total_frames, (nb, total_frames, v)
assert abs(float(probe['format']['duration']) - total) < 0.08, probe['format']['duration']
assert a['sample_rate'] == '48000' and int(a['channels']) == 2

(W / 'final_ffprobe.json').write_text(json.dumps(probe, indent=2), encoding='utf-8')
shutil.move(str(TMP_MP4), str(OUT_MP4))
sha = hashlib.sha256(OUT_MP4.read_bytes()).hexdigest()
print('MOVED TO:', OUT_MP4, OUT_MP4.stat().st_size, flush=True)
print('SHA256:', sha, flush=True)
print('DURATION', probe['format']['duration'], 'FRAMES', nb, flush=True)

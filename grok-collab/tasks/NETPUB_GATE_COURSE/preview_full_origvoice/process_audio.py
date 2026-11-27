#!/usr/bin/env python3
"""Gentle loudness + light EQ. No pitch shift, no TTS. Target I=-17.2 LUFS, TP~-1.5 dBTP."""
from __future__ import annotations
from pathlib import Path
import json, re, subprocess, math
import numpy as np

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice')
BA = R / 'build' / 'audio'
BA.mkdir(parents=True, exist_ok=True)
OUTM = R / 'audio_proc'
OUTM.mkdir(exist_ok=True)
TARGET_I = -17.2
TP_CEIL = -1.5  # dBTP
LIMIT = 10 ** (TP_CEIL / 20.0)  # ~0.8414

timing = json.loads((R / 'alignment' / 'page_timing.json').read_text())
durs = {x['page']: x['video_duration'] for x in timing}

# Pre-measured I from ebur128=peak=true
pre = {
    1: -17.6, 2: -16.7, 3: -16.0, 4: -16.9,
    5: -17.2, 6: -16.7, 7: -17.3, 8: -17.3,
    9: -17.4, 10: -17.7, 11: -17.6, 12: -19.0,
    13: -18.1, 14: -19.2,
    15: -17.6, 16: -18.5, 17: -17.8, 18: -18.4,
    19: -17.5, 20: -18.6, 21: -18.1, 22: -18.4, 23: -17.6,
}
# p24 is the tail of p23; treat same as p23 pre I (will measure after cut too)
pre[24] = -17.6

# Sources (48k stereo). p23/p24 split from the same m4a.
SRC = {}
for p in range(1, 5):
    SRC[p] = R / 'audio_proc' / 'ebur128_pre' / f'page{p:02d}_src.wav'
for p in range(5, 13):
    SRC[p] = R / 'build' / 'audio_p1_12_src' / f'page{p}.wav'
SRC[13] = R / 'audio' / 'ab0a9ce694c290915004137545ad7235df187e26478299f7b72c8199755ad73a.m4a'
SRC[14] = R / 'audio' / '28d14a326065d6341f50668aa35c7ccdefa452ea06855f724b9cc2d9edda0658.m4a'
for p in range(15, 24):
    SRC[p] = R / 'audio' / f'p{p}.m4a'
SRC[24] = R / 'audio' / 'p23.m4a'  # same file, ss=page23 dur

# Light EQ (dB). No EQ if already close.
# p1-4: more low-mid, less 2-4 kHz vs p5-12
# p13-14: 4 kHz about -4.7 dB vs p5-12
EQ = {}
eq_p14 = 'lowshelf=f=200:t=q:w=0.7:g=-1,highshelf=f=3000:t=q:w=0.7:g=2.2'
eq_4k = 'highshelf=f=4000:t=q:w=0.7:g=2.0'
for p in range(1, 5):
    EQ[p] = eq_p14
for p in (13, 14):
    EQ[p] = eq_4k
# p15-24: phone recordings; apply a milder 4 kHz lift (same family as p13/p14)
for p in range(15, 25):
    EQ[p] = 'highshelf=f=4000:t=q:w=0.7:g=1.5'
# p5-12 already in the reference group; no spectral tilt EQ, only loudness
for p in range(5, 13):
    EQ[p] = None


def ebur128(path):
    log = subprocess.run(
        ['ffmpeg', '-hide_banner', '-nostats', '-i', str(path),
         '-af', 'ebur128=peak=true', '-f', 'null', '-'],
        capture_output=True, text=True,
    ).stderr
    def last(pat):
        ms = re.findall(pat, log)
        return float(ms[-1]) if ms else None
    return {
        'I': last(r'I:\s+([-\d.]+)\s+LUFS'),
        'LRA': last(r'LRA:\s+([-\d.]+)\s+LU'),
        'TP': last(r'Peak:\s+([-\d.]+)\s+dBFS'),
        'log_tail': '\n'.join(log.strip().splitlines()[-12:]),
    }


def render(src, dst, dur, af, ss=None):
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error']
    if ss is not None:
        cmd += ['-ss', f'{ss:.9f}']
    cmd += ['-i', str(src), '-af', af, '-t', f'{dur:.9f}',
            '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', str(dst)]
    subprocess.check_call(cmd)


records = []
for rec in timing:
    p = rec['page']
    dur = durs[p]
    src = SRC[p]
    ss = durs[23] if p == 24 else None
    dst = BA / f'page{p:02d}.wav'
    eq = EQ[p]
    # First pass: EQ only (if any), measure, then gain+limit+pad
    tmp_eq = OUTM / f'page{p:02d}_eq.wav'
    if eq:
        af_eq = eq
        if ss is not None:
            render(src, tmp_eq, dur, af_eq, ss=ss)
        else:
            render(src, tmp_eq, min(dur, 10_000), af_eq, ss=None)
            # keep natural length for measurement; will pad later
        mid_src = tmp_eq
        mid = ebur128(tmp_eq)
        mid_I = mid['I']
    else:
        mid_src = src
        mid_I = pre[p]
        mid = {'I': pre[p], 'LRA': None, 'TP': None, 'note': 'no EQ, use pre I'}
        if p == 24:
            # measure the raw tail
            tmp_tail = OUTM / 'page24_rawtail.wav'
            render(src, tmp_tail, dur, 'anull', ss=ss)
            mid = ebur128(tmp_tail)
            mid_I = mid['I']
            mid_src = tmp_tail

    gain = TARGET_I - mid_I
    # Safety: do not boost more than +3.5 dB (would fight limiter on already-hot peaks)
    # Still apply and let limiter catch TP; record if limiter is expected to work hard.
    parts = []
    if eq and p != 24:
        parts.append(eq)
    elif eq and p == 24:
        parts.append(eq)
    parts.append(f'volume={gain:.3f}dB')
    parts.append(f'alimiter=limit={LIMIT:.6f}:attack=5:release=50:level=false')
    parts.append(f'apad=whole_dur={dur:.9f}')
    af = ','.join(parts)
    # For p24, ss + eq already in mid_src if we built tmp; if eq, mid_src is already cut+eq
    if p == 24:
        # mid_src is already the cut (and maybe EQ) segment; apply gain+limit+pad only
        af24 = ','.join([
            f'volume={gain:.3f}dB',
            f'alimiter=limit={LIMIT:.6f}:attack=5:release=50:level=false',
            f'apad=whole_dur={dur:.9f}',
        ])
        render(mid_src, dst, dur, af24, ss=None)
        used_ss = durs[23]
        used_af = (eq + ',' if eq else '') + af24
    elif eq:
        # apply full chain from original in one go for quality (EQ+gain+limit+pad)
        af_all = ','.join([eq, f'volume={gain:.3f}dB',
                           f'alimiter=limit={LIMIT:.6f}:attack=5:release=50:level=false',
                           f'apad=whole_dur={dur:.9f}'])
        render(src, dst, dur, af_all, ss=None)
        used_ss = None
        used_af = af_all
    else:
        af_all = ','.join([f'volume={gain:.3f}dB',
                           f'alimiter=limit={LIMIT:.6f}:attack=5:release=50:level=false',
                           f'apad=whole_dur={dur:.9f}'])
        render(src, dst, dur, af_all, ss=None)
        used_ss = None
        used_af = af_all

    post = ebur128(dst)
    # duration check
    import soundfile as sf
    info = sf.info(str(dst))
    ok_dur = abs(info.duration - dur) < 0.02
    row = {
        'page': p,
        'src': str(src),
        'dst': str(dst),
        'pre_I': pre[p],
        'after_eq_I': mid_I,
        'gain_dB': round(gain, 3),
        'eq': eq,
        'af': used_af,
        'ss': used_ss,
        'target_I': TARGET_I,
        'post_I': post['I'],
        'post_LRA': post['LRA'],
        'post_TP': post['TP'],
        'duration': info.duration,
        'expected_dur': dur,
        'dur_ok': ok_dur,
        'channels': info.channels,
        'samplerate': info.samplerate,
    }
    records.append(row)
    print(f"p{p:02d} preI={pre[p]:+.1f} midI={mid_I:+.2f} gain={gain:+.2f} postI={post['I']:+.2f} TP={post['TP']:+.2f} dur={info.duration:.3f}/{dur:.3f}", flush=True)

# Concat all page wavs to one PCM then we will AAC in build_video
concat_txt = BA / 'concat_wav.txt'
wavs = [BA / f'page{p:02d}.wav' for p in range(1, 25)]
concat_txt.write_text(''.join(f"file '{w.as_posix()}'\n" for w in wavs), encoding='utf-8')
all_wav = BA / 'full_48k.wav'
subprocess.check_call([
    'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', str(concat_txt),
    '-c', 'pcm_s16le', str(all_wav),
])
whole = ebur128(all_wav)
print('FULL mix', whole, flush=True)
(OUTM / 'loudness_process_log.json').write_text(
    json.dumps({'pages': records, 'full': whole, 'target_I': TARGET_I, 'tp_ceil': TP_CEIL},
               ensure_ascii=False, indent=2), encoding='utf-8')
print('WROTE loudness_process_log.json', flush=True)

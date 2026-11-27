#!/usr/bin/env python3
"""Forced alignment for pages 5-9, same Wav2Vec2 CTC Viterbi as the p1-4 校时版."""
from pathlib import Path
import json, re, time
import numpy as np
import soundfile as sf
import torch
from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-9_origvoice')
W = R / 'alignment'
torch.set_num_threads(4)
P = Path((W / 'ctc_model_path.txt').read_text().strip())
vocab = json.loads((P / 'vocab.json').read_text())
rev = {v: k for k, v in vocab.items()}
print('loading model', P, flush=True)
model = Wav2Vec2ForCTC.from_pretrained(P).eval()
processor = Wav2Vec2FeatureExtractor.from_pretrained(P)
cues_all = json.loads((R / 'cues_p5_p9.json').read_text())

# Homophone / digit aliases used only for acoustic tokens. Screen text is unchanged.
CHAR_ALIAS = {'佣': '用', '兑': '对', '蔽': '闭', '馈': '溃', '呃': '恶', '衍': '演', '宠': '崇', '锤': '垂'}

def norm(t: str) -> str:
    t = t.replace(r'\N', '').replace('\n', '')
    # longest-first spoken-form numbers
    for a, b in (
        ('2016', '二零一六'), ('2007', '二零零七'),
        ('100', '一百'), ('400', '四百'),
        ('50', '五十'), ('24', '二十四'), ('10', '十'),
        ('1万', '一万'),
    ):
        t = t.replace(a, b)
    t = ''.join({'0': '零', '1': '一', '2': '二', '3': '三', '4': '四',
                 '5': '五', '6': '六', '7': '七', '8': '八', '9': '九'}.get(c, c) for c in t)
    t = re.sub(r'[^\u4e00-\u9fffA-Z]', '', t.upper())
    return t


def align(lp, ids):
    ids = np.array(ids, dtype=np.int32)
    states = np.zeros(len(ids) * 2 + 1, dtype=np.int32)
    states[1::2] = ids
    S = len(states)
    T = len(lp)
    skip = np.zeros(S, dtype=bool)
    skip[2:] = (states[2:] != 0) & (states[2:] != states[:-2])
    prev = np.full(S, -1e20, dtype=np.float32)
    prev[0] = 0
    back = np.zeros((T, S), dtype=np.uint8)
    for i in range(T):
        p1 = np.concatenate(([-1e20], prev[:-1])).astype(np.float32)
        p2 = np.concatenate(([-1e20, -1e20], prev[:-2])).astype(np.float32)
        p2[~skip] = -1e20
        choices = np.stack([prev, p1, p2])
        best = np.argmax(choices, axis=0)
        prev = np.max(choices, axis=0) + lp[i, states]
        back[i] = best
    st = S - 1 if prev[-1] > prev[-2] else S - 2
    path = np.empty(T, dtype=np.int32)
    for i in range(T - 1, -1, -1):
        path[i] = st
        st -= int(back[i, st])
    out = []
    for j, tok in enumerate(ids):
        frames = np.where(path == j * 2 + 1)[0]
        if not len(frames):
            raise ValueError(('no frames', j, rev.get(int(tok), '?')))
        a = int(frames[0])
        b = int(frames[-1] + 1)
        out.append({
            'start': round(a * .02, 3),
            'end': round(b * .02, 3),
            'score': float(lp[frames, tok].mean()),
            'frames': len(frames),
        })
    return out, float(max(prev[-1], prev[-2])), path


def emissions(audio, sr):
    nframes = int(np.ceil(len(audio) / 320))
    lp = np.full((nframes, len(vocab)), -np.inf, dtype=np.float32)
    for start in range(0, len(audio), 16 * sr):
        end = min(len(audio), start + 16 * sr)
        c0 = max(0, start - 2 * sr)
        c1 = min(len(audio), end + 2 * sr)
        inp = processor(audio[c0:c1], sampling_rate=sr, return_tensors='pt')
        with torch.inference_mode():
            logits = model(inp.input_values).logits[0].log_softmax(-1).numpy()
        g0 = start // 320
        g1 = min(end // 320, nframes)
        l0 = (start - c0) // 320
        have = min(len(logits) - l0, g1 - g0)
        lp[g0:g0 + have] = logits[l0:l0 + have]
        print(f'  emit {start/sr:.1f}-{end/sr:.1f}s frames {g0}:{g0+have}', flush=True)
    return lp


def align_text_for_page(page, texts):
    """Apply alignment-only disfluency tokens; display text unchanged."""
    out = []
    for j, t in enumerate(texts):
        nt = norm(t)
        if page == 5 and '就也具备了货币的性质' in t.replace('\n', ''):
            nt = nt.replace('就也具备了', '就就也具备了', 1)
        if page == 7 and t.startswith('如果玩家想刷新奖池'):
            nt = nt.replace('刷新奖池', '刷新奖奖池', 1)
        out.append(nt)
    return out


for p in range(5, 10):
    t0 = time.time()
    a, sr = sf.read(R / f'wav16k/audio_att{p}_16k.wav')
    assert sr == 16000
    raw_cues = cues_all[str(p)]
    cue = [{'text': t.replace('\n', r'\N')} for t in raw_cues]
    chars, owners, unsupported = [], [], []
    for j, nt in enumerate(align_text_for_page(p, raw_cues)):
        for ch in nt:
            if ch not in vocab and ch not in CHAR_ALIAS:
                unsupported.append({'cue': j + 1, 'char': ch})
            chars.append(ch)
            owners.append(j)
    if unsupported:
        raise SystemExit(f'unsupported chars page {p}: {unsupported}')
    ids = [vocab[CHAR_ALIAS.get(c, c)] for c in chars]
    (W / f'page{p}_align_text.txt').write_text(''.join(chars))
    lpfile = W / f'page{p}_ctc_logprobs.npy'
    if lpfile.exists():
        lp = np.load(lpfile)
        print(f'page {p} loaded logprobs {lp.shape}', flush=True)
    else:
        print(f'page {p} computing logprobs dur={len(a)/sr:.3f}s chars={len(chars)}', flush=True)
        lp = emissions(a, sr)
        np.save(lpfile, lp)
    spans, score, path = align(lp, ids)
    recs = []
    for i, (ch, owner, sp) in enumerate(zip(chars, owners, spans)):
        recs.append({
            'i': i, 'char': ch, 'display_char': ch, 'cue': owner + 1,
            'token': CHAR_ALIAS.get(ch, ch),
            **sp,
        })
    cues_out = []
    for j, c in enumerate(cue):
        g = [x for x in recs if x['cue'] == j + 1]
        cues_out.append({
            'text': c['text'],
            'old_start': None,
            'old_end': None,
            'n_chars': len(g),
            'ctc_first': g[0]['start'],
            'ctc_last': g[-1]['end'],
        })
    payload = {
        'page': p,
        'duration_decoded': len(a) / sr,
        'n_frames': int(lp.shape[0]),
        'path_score': score,
        'chars': recs,
        'cues': cues_out,
        'elapsed_sec': round(time.time() - t0, 3),
    }
    (W / f'page{p}_ctc_alignment.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    print(f'PAGE {p} done score={score:.1f} chars={len(chars)} cues={len(cue)} time={time.time()-t0:.1f}s', flush=True)
print('ALIGN ALL DONE', flush=True)

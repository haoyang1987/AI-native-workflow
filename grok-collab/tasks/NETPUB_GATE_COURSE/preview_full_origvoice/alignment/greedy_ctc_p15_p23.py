#!/usr/bin/env python3
from pathlib import Path
import json, time
import numpy as np
import soundfile as sf
import torch
from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor

torch.set_num_threads(4)
WORK = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice')
W = WORK / 'alignment'
P = Path('/workspace/tools/hf-cache/models--jonatasgrosman--wav2vec2-large-xlsr-53-chinese-zh-cn/snapshots/99ccb2737be22b8bb50dcfcc39ad4d567fb90cfd')
vocab = json.loads((P / 'vocab.json').read_text())
rev = {v: k for k, v in vocab.items()}

print('Loading Wav2Vec2ForCTC...', flush=True)
model = Wav2Vec2ForCTC.from_pretrained(P).eval()
processor = Wav2Vec2FeatureExtractor.from_pretrained(P)

MAP = {
    15: 'p15',
    16: 'p16',
    17: 'p17',
    18: 'p18',
    19: 'p19',
    20: 'p20',
    21: 'p21',
    22: 'p22',
    23: 'p23',
}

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
    # copy last finite frame over any trailing -inf row
    finite = np.isfinite(lp).all(axis=1)
    if finite.any() and not finite[-1]:
        last = np.where(finite)[0][-1]
        lp[~finite] = lp[last]
    return lp

greedy_all = {}
for p, stem in MAP.items():
    t0 = time.time()
    a, sr = sf.read(WORK / 'wav16k' / f'{stem}_16k.wav')
    assert sr == 16000
    lp = emissions(a, sr)
    np.save(W / f'page{p}_ctc_logprobs.npy', lp)
    ids = lp.argmax(axis=1)
    # Collapse repeats and blank(0) or pad/unk
    blank_id = vocab.get('<pad>', 0)
    unk_id = vocab.get('<unk>', -1)
    pipe_id = vocab.get('|', -1)
    toks = []
    prev = None
    for idx, tid in enumerate(ids):
        if tid != prev:
            if tid not in (blank_id, unk_id, pipe_id):
                toks.append((round(idx * 0.02, 2), rev[int(tid)]))
        prev = tid
    text = ''.join(ch for _, ch in toks)
    greedy_all[str(p)] = {'stem': stem, 'duration_s': len(a)/sr, 'greedy_text': text, 'tokens': toks}
    print(f'=== PAGE {p} ({len(a)/sr:.3f}s, {time.time()-t0:.1f}s) ===', flush=True)
    print(text, flush=True)

(W / 'greedy_ctc_p15_p23.json').write_text(json.dumps(greedy_all, ensure_ascii=False, indent=2), encoding='utf-8')
print('GREEDY ALL DONE', flush=True)

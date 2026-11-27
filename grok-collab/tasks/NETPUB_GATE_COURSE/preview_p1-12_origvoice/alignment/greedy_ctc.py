#!/usr/bin/env python3
from pathlib import Path
import json, time
import numpy as np
import soundfile as sf
import torch
from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor

torch.set_num_threads(4)
WORK = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
W = WORK / 'alignment'
P = Path('/workspace/tools/hf-cache/models--jonatasgrosman--wav2vec2-large-xlsr-53-chinese-zh-cn/snapshots/99ccb2737be22b8bb50dcfcc39ad4d567fb90cfd')
vocab = json.loads((P / 'vocab.json').read_text())
rev = {v: k for k, v in vocab.items()}

print('Loading Wav2Vec2ForCTC...', flush=True)
model = Wav2Vec2ForCTC.from_pretrained(P).eval()
processor = Wav2Vec2FeatureExtractor.from_pretrained(P)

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

(W / 'greedy_ctc_p5_p12.json').write_text(json.dumps(greedy_all, ensure_ascii=False, indent=2), encoding='utf-8')
print('GREEDY ALL DONE', flush=True)

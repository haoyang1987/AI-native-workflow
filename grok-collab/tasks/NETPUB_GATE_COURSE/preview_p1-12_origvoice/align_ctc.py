#!/usr/bin/env python3
"""Forced alignment for pages 5-12, same Wav2Vec2 CTC Viterbi as p1-4/p1-9 校时版."""
from pathlib import Path
import json, re, time
import numpy as np
import soundfile as sf

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
W = R / 'alignment'
P = Path('/workspace/tools/hf-cache/models--jonatasgrosman--wav2vec2-large-xlsr-53-chinese-zh-cn/snapshots/99ccb2737be22b8bb50dcfcc39ad4d567fb90cfd')
vocab = json.loads((P / 'vocab.json').read_text())
rev = {v: k for k, v in vocab.items()}
cues_all = json.loads((R / 'cues_p5_p12.json').read_text())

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

# Homophone / digit aliases used only for acoustic tokens if char missing from vocab.
CHAR_ALIAS = {
    '佣': '用', '兑': '对', '蔽': '闭', '馈': '溃',
    '呃': '恶', '衍': '演', '宠': '崇', '锤': '垂',
    '炼': '恋', '砸': '杂', '稀': '希', '粹': '翠', '铸': '柱',
}

def norm(t: str) -> str:
    t = t.replace(r'\N', '').replace('\n', '')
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


def align_text_for_page(page, texts):
    """Apply alignment-only disfluency / acoustic tokens; display text unchanged."""
    out = []
    for t in texts:
        nt = norm(t)
        if page == 7:
            nt = nt.replace('钱能全部得到', '前能全部得到', 1)
        if page == 10:
            nt = nt.replace('但每次加点都可能不是魔法属性', '但每次加点都不可能是都可能不是魔法属性', 1)
            nt = nt.replace('图中强化界面', '图冲强化界面', 1)
        if page == 11:
            nt = nt.replace('有不增加或降低的情况', '有不增加或降基低的情况', 1)
        if page == 12:
            nt = nt.replace('道具去鉴定', '道具去鉴鉴定', 1)
        out.append(nt)
    return out


for p in range(5, 13):
    t0 = time.time()
    stem = MAP[p]
    a, sr = sf.read(R / 'wav16k' / f'{stem}_16k.wav')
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
    (W / f'page{p}_align_text.txt').write_text(''.join(chars), encoding='utf-8')
    lp = np.load(W / f'page{p}_ctc_logprobs.npy')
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
        'stem': stem,
        'duration_decoded': len(a) / sr,
        'n_frames': int(lp.shape[0]),
        'path_score': score,
        'chars': recs,
        'cues': cues_out,
        'elapsed_sec': round(time.time() - t0, 3),
    }
    (W / f'page{p}_ctc_alignment.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    avg_score = score / max(1, lp.shape[0])
    min_char_score = min(r['score'] for r in recs)
    worst = sorted(recs, key=lambda r: r['score'])[:3]
    print(f'PAGE {p} done score={score:.1f} ({avg_score:.3f}/frame) chars={len(chars)} cues={len(cue)} worst={[ (w["cue"], w["char"], round(w["score"],2)) for w in worst ]}', flush=True)
print('ALIGN ALL DONE', flush=True)

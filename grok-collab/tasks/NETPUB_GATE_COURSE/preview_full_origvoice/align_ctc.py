#!/usr/bin/env python3
"""Forced alignment for pages 13-24. Page 24 cues are aligned on the same p23 wav."""
from pathlib import Path
import json, re, time
import numpy as np
import soundfile as sf

R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice')
W = R / 'alignment'
P = Path('/workspace/tools/hf-cache/models--jonatasgrosman--wav2vec2-large-xlsr-53-chinese-zh-cn/snapshots/99ccb2737be22b8bb50dcfcc39ad4d567fb90cfd')
vocab = json.loads((P / 'vocab.json').read_text())
rev = {v: k for k, v in vocab.items()}
cues_all = json.loads((R / 'cues_p13_p24.json').read_text())

MAP = {
    13: 'ab0a9ce694c290915004137545ad7235df187e26478299f7b72c8199755ad73a',
    14: '28d14a326065d6341f50668aa35c7ccdefa452ea06855f724b9cc2d9edda0658',
    15: 'p15', 16: 'p16', 17: 'p17', 18: 'p18', 19: 'p19',
    20: 'p20', 21: 'p21', 22: 'p22', 23: 'p23',
}

CHAR_ALIAS = {
    '佣': '用', '兑': '对', '蔽': '闭', '馈': '溃',
    '呃': '恶', '衍': '演', '宠': '崇', '锤': '垂',
    '炼': '恋', '砸': '杂', '稀': '希', '粹': '翠', '铸': '柱',
    '俏': '巧', '唤': '换', '链': '连', '辨': '辩', '镖': '标',
}

def norm(t: str) -> str:
    t = t.replace(r'\N', '').replace('\n', '')
    for a, b in (
        ('2016', '二零一六'), ('2007', '二零零七'),
        ('550', '五百五十'),
        ('百分之二百', '百分之二百'),  # keep
        ('200', '两百'),
        ('100', '一百'),
        ('90%', '百分之九十'), ('20%', '百分之二十'), ('2%', '百分之二'),
        ('50', '五十'), ('24', '二十四'), ('10', '十'),
        ('1万', '一万'),
        ('6类', '六类'), ('4条', '四条'),
        ('MMO', '癌慕兰欧'),
        ('boss', '暴死'), ('BOSS', '暴死'),
    ):
        t = t.replace(a, b)
    t = ''.join({'0': '零', '1': '一', '2': '二', '3': '三', '4': '四',
                 '5': '五', '6': '六', '7': '七', '8': '八', '9': '九'}.get(c, c) for c in t)
    t = re.sub(r'[^\u4e00-\u9fffA-Z]', '', t.upper())
    return t


def align_text_for_page(page, texts):
    """Alignment-only acoustic tokens; display text unchanged."""
    out = []
    for t in texts:
        nt = norm(t)
        if page == 13:
            nt = nt.replace('附加时效', '附加石效')
            nt = nt.replace('不同宝图', '不同保图')
            nt = nt.replace('博几率', '博际率')
        if page == 14:
            nt = nt.replace('博几率', '搏击律')
        if page == 15:
            nt = nt.replace('与召唤', '与招')
            nt = nt.replace('召唤等', '召等')
            nt = nt.replace('博几率', '搏击律')
        if page == 16:
            nt = nt.replace('博几率', '薄极律')
        if page == 17:
            pass
        if page == 18:
            nt = nt.replace('博几率', '博击律')
            nt = nt.replace('限时开放', '现时开放')
        if page == 19:
            nt = nt.replace('仙玉换一批', '先欲幻异批')
            nt = nt.replace('博几率', '柏击律')
        if page == 20:
            nt = nt.replace('商城', '商成')
        if page == 21:
            nt = nt.replace('MMO游戏里', '癌慕兰欧游系力')  # already MMO→癌慕兰欧 in norm
            nt = nt.replace('游戏里', '游系力')
            nt = nt.replace('押镖刷车', '押彪刷车')
            nt = nt.replace('押镖、刷车', '押彪刷车')  # punctuation already stripped
            nt = nt.replace('劫镖车', '节标车')
            nt = nt.replace('镖车', '标车')
            nt = nt.replace('博几率', '柏击律')
            nt = nt.replace('百分之二百', '百分之两板')
        if page == 22:
            nt = nt.replace('博几率', '搏击律')
        if page == 23:
            nt = nt.replace('博几率', '薄击律')
            nt = nt.replace('查禁', '查件')
            nt = nt.replace('押镖车', '压标车')
            nt = nt.replace('锦鲤礼包', '紧理李包')
            nt = nt.replace('礼盒', '李和')
            nt = nt.replace('锦囊', '紧囊')
            nt = nt.replace('变现', '变线')
        out.append(nt)
    return out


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


def load_lp(path):
    lp = np.load(path)
    finite = np.isfinite(lp).all(axis=1)
    if finite.any() and not finite.all():
        last = np.where(finite)[0][-1]
        lp[~finite] = lp[last]
    return lp


# Page 23 alignment includes the single page-24 closing cue (same wav).
pages = list(range(13, 24))
for p in pages:
    t0 = time.time()
    stem = MAP[p]
    a, sr = sf.read(R / 'wav16k' / f'{stem}_16k.wav')
    assert sr == 16000
    raw_cues = list(cues_all[str(p)])
    if p == 23:
        raw_cues = raw_cues + list(cues_all['24'])
    cue = [{'text': t.replace('\n', r'\N')} for t in raw_cues]
    chars, owners, unsupported = [], [], []
    for j, nt in enumerate(align_text_for_page(p, raw_cues)):
        for ch in nt:
            if ch not in vocab and ch not in CHAR_ALIAS:
                unsupported.append({'cue': j + 1, 'char': ch, 'nt': nt})
            chars.append(ch)
            owners.append(j)
    if unsupported:
        raise SystemExit(f'unsupported chars page {p}: {unsupported}')
    ids = [vocab[CHAR_ALIAS.get(c, c)] for c in chars]
    (W / f'page{p}_align_text.txt').write_text(''.join(chars), encoding='utf-8')
    lp = load_lp(W / f'page{p}_ctc_logprobs.npy')
    # trim/pad lp to audio frames
    nframes = int(np.ceil(len(a) / 320))
    if len(lp) < nframes:
        pad = np.repeat(lp[-1:], nframes - len(lp), axis=0)
        lp = np.concatenate([lp, pad], axis=0)
    elif len(lp) > nframes + 2:
        lp = lp[:nframes]
    try:
        spans, score, path = align(lp, ids)
    except ValueError as e:
        raise SystemExit(f'ALIGN FAIL page {p}: {e}')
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
        'n_cues_display_p23': 54 if p == 23 else None,
        'elapsed_sec': round(time.time() - t0, 3),
    }
    (W / f'page{p}_ctc_alignment.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    avg_score = score / max(1, lp.shape[0])
    worst = sorted(recs, key=lambda r: r['score'])[:5]
    print(f'PAGE {p} done score={score:.1f} ({avg_score:.3f}/frame) chars={len(chars)} cues={len(cue)} worst={[(w["cue"], w["char"], round(w["score"],2)) for w in worst]}', flush=True)
print('ALIGN ALL DONE', flush=True)

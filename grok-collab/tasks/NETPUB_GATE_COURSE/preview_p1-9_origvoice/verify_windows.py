#!/usr/bin/env python3
"""Independent SenseVoice checks on selected p5-9 cues. Not a listening review."""
from pathlib import Path
import json, os
import soundfile as sf
from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess

os.environ.setdefault('MODELSCOPE_CACHE', '/workspace/tools/modelscope-cache')
R = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-9_origvoice')
W = R / 'alignment'
D = R / 'verification_clips'
D.mkdir(exist_ok=True)
allc = json.loads((W / 'corrected_cues.json').read_text())
# head / mid / tail, numbers, long, stutter, lexicon terms
sel = {
    5: [1, 5, 11, 17, 21, 24, 26],
    6: [1, 2, 5, 9, 10],
    7: [1, 8, 9, 10, 12],
    8: [1, 4, 7, 11, 13, 17, 20, 22],
    9: [1, 3, 7, 8, 9],
}
print('loading SenseVoice', flush=True)
m = AutoModel(model='iic/SenseVoiceSmall', device='cpu', disable_update=True, hub='ms')
result = []
for p, ids in sel.items():
    a, sr = sf.read(R / f'wav16k/audio_att{p}_16k.wav')
    for i in ids:
        c = next(x for x in allc if x['page'] == p and x['cue'] == i)
        s = max(0, c['start_local'] - .08)
        e = min(len(a) / sr, c['end_local'] + .06)
        f = D / f'p{p}_cue{i:02d}_{s:.3f}-{e:.3f}.wav'
        sf.write(f, a[int(s * sr):int(e * sr)], sr)
        raw = m.generate(input=str(f), cache={}, language='zh', use_itn=True, batch_size_s=60)
        txt = rich_transcription_postprocess(raw[0]['text'])
        rec = {
            'page': p, 'cue': i, 'clip_start': s, 'clip_end': e,
            'display_text': c['text'], 'independent_asr': txt, 'file': str(f),
            'ctc_start': c['ctc_first'], 'ctc_end': c['ctc_last'],
            'display_start': c['start_local'], 'display_end': c['end_local'],
        }
        result.append(rec)
        (W / 'independent_asr_checks.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
        print('CHECK', p, i, f'{s:.3f}-{e:.3f}', txt, flush=True)
print('DONE', len(result), 'windows', flush=True)

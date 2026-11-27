"""同一 Whisper 权重/解码器，约 22–28 秒处找能量低谷，逐窗独立推理。"""
import argparse
from collections import Counter
import hashlib
import json
import time
import sys
from pathlib import Path
import numpy as np
from pywhispercpp.model import Model
from transcribe_whisper import STAGE, RAW, WEIGHTS, DECODE, HARDWARE, decode_pcm, stamp

RATE=16000
OUT=STAGE/'evidence'

def slices(audio):
    win=RATE//50
    usable=len(audio)//win*win
    values=audio[:usable].reshape((-1,win))
    energy=(values*values).mean(axis=1)
    smooth=np.convolve(energy,np.ones(11)/11.0,mode='same')
    pos=0
    while len(audio)-pos>RATE*29:
        lo=(pos+22*RATE)//win; hi=(pos+28*RATE)//win
        best=int(np.argmin(smooth[lo:hi+1]))+lo
        cut=best*win+win//2
        yield pos,cut
        pos=cut
    if len(audio)>pos: yield pos,len(audio)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['probe','full'])
    args=parser.parse_args()
    assert WEIGHTS.is_file()
    model=Model(str(WEIGHTS),params_sampling_strategy=1,context_params=HARDWARE,**DECODE)
    for k in 'AB':
        source=next(RAW.glob(f'ref_audio_{k}_*.m4a'))
        audio=decode_pcm(source,None)
        clipstart=0
        if args.mode=='probe':
            clipstart=240 if k=='A' else 0
            audio=audio[clipstart*RATE:(clipstart+60)*RATE]
        sourcehash=hashlib.sha256(source.read_bytes()).hexdigest()
        segments=[]; windows=[]; start=stamp(); tic=time.monotonic()
        for i,(a,b) in enumerate(slices(audio),1):
            z=audio[a:b]
            rows=model.transcribe(z,extract_probability=True)
            left=clipstart+a/RATE; right=clipstart+b/RATE
            counts=Counter()
            for row in rows:
                txt=row.text.strip()
                if not txt: continue
                local_start=row.t0/100
                local_end=row.t1/100
                # 独立窗返回的时间可能按百分之一秒刻度向上取整。保留原值，并约束回听时间到实有采样。
                start_s=round(min(right,left+max(0,local_start)),5)
                end_s=round(max(start_s,min(right,left+local_end)),5)
                segments.append({'start':start_s,'end':end_s,'window':i,'raw_window_start':local_start,
                                 'raw_window_end':local_end,'text':txt,
                                 'model_score':round(float(row.probability),5) if np.isfinite(row.probability) else None})
                counts[txt]+=1
            windows.append({'id':i,'start':left,'end':right,'rms':round(float(np.sqrt(np.mean(z*z))),6),
                            'model_rows':len(rows),'max_identical_rows':max(counts.values(),default=0)})
        meta={'source':str(source.relative_to(STAGE.parents[1])),'source_sha256':sourcehash,
              'start':start,'finish':stamp(),'elapsed_s':round(time.monotonic()-tic,3),
              'clip_start_s':clipstart,'input_duration_s':len(audio)/RATE,'language':'zh',
              'engine':'pywhispercpp 1.5.1 / whisper.cpp','model':WEIGHTS.name,
              'decoder':DECODE,'context':HARDWARE,'sampling':'beam_search','prompt':None,
              'windowing':'在 22–28 秒处选能量最低的 220 ms 区域中点；窗互不重叠。最后一窗可至 29 秒。每窗独立调用 transcribe。',
              'windows':windows,'segments':segments}
        name=OUT/f'{k}_whisper_window_{args.mode}.json'
        tmp=name.with_suffix('.tmp')
        tmp.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
        tmp.replace(name)
        print(k,args.mode,len(windows),len(segments),meta['elapsed_s'],flush=True)

if __name__=='__main__': main()

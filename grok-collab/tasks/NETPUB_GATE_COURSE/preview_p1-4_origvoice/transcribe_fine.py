#!/usr/bin/env python3
from __future__ import annotations
import gc, json, os, sys, time
from pathlib import Path
import soundfile as sf

sys.path.insert(0, "/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/work")
from transcribe_funasr import (
    apply_lexicon, extract_text_and_ts, load_hotwords,
    maybe_postprocess_sensevoice, ms_to_ts, now_sh, cut_wav,
)
os.environ.setdefault("MODELSCOPE_CACHE", "/workspace/tools/modelscope-cache")

ROOT = Path("/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice")
OUT = ROOT / "asr_fine"
OUT.mkdir(exist_ok=True)
HOTWORDS = Path("/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/lexicon/hotwords.txt")
CLIPS = [ROOT / f"wav16k/audio_att{i}_16k.wav" for i in range(1,5)]

def log(msg):
    line = f"[{now_sh()}] {msg}"
    print(line, flush=True)
    with (OUT/"run.log").open("a", encoding="utf-8") as f:
        f.write(line+"\n")

def main():
    from funasr import AutoModel
    hotwords = load_hotwords(HOTWORDS)
    hotword_str = " ".join(w for w in hotwords if " " not in w and len(w) <= 30)[:2000]
    log("Loading vad + sensevoice")
    vad = AutoModel(model="fsmn-vad", device="cpu", disable_update=True, hub="ms",
                    vad_kwargs={"max_single_segment_time": 15000})
    asr = AutoModel(model="iic/SenseVoiceSmall", device="cpu", disable_update=True, hub="ms")
    all_out = {}
    for wav_path in CLIPS:
        audio, sr = sf.read(str(wav_path), dtype="float32")
        if audio.ndim>1: audio=audio.mean(axis=1)
        duration_ms = int(round(len(audio)/sr*1000))
        vad_res = vad.generate(input=str(wav_path))
        segments=[]
        item = vad_res[0] if isinstance(vad_res, list) else vad_res
        value = item.get("value") if isinstance(item, dict) else item
        if isinstance(value, list) and value and isinstance(value[0], (list, tuple)):
            for pair in value:
                if len(pair)>=2:
                    segments.append([int(pair[0]), int(pair[1])])
        # merge only very tiny gaps (<180ms) and keep segs reasonably short
        merged=[]
        for s,e in segments:
            s=max(0,s); e=min(duration_ms,e)
            if e<=s: continue
            if merged and s-merged[-1][1] < 180 and (e-merged[-1][0]) <= 12000:
                merged[-1][1]=e
            else:
                merged.append([s,e])
        segments=merged
        log(f"==== {wav_path.name} segs={len(segments)} dur={duration_ms}")
        results=[]
        for i,(s,e) in enumerate(segments):
            clip=cut_wav(audio,sr,s,e)
            if len(clip)<int(0.15*sr):
                continue
            tmp=OUT/f"_c_{wav_path.stem}_{i:04d}.wav"
            sf.write(str(tmp), clip, sr)
            raw=asr.generate(input=str(tmp), cache={}, language="zh", use_itn=True, batch_size_s=60, hotword=hotword_str)
            item=raw[0] if isinstance(raw,list) and raw else (raw or {})
            raw_text, ts = extract_text_and_ts(item if isinstance(item,dict) else {"text":str(item)})
            cleaned=maybe_postprocess_sensevoice(raw_text)
            corrected, changes = apply_lexicon(cleaned)
            rec={"i":i,"start_ms":s,"end_ms":e,"start":ms_to_ts(s),"end":ms_to_ts(e),
                 "asr_text":corrected,"asr_before_lex":cleaned,"lex":changes}
            results.append(rec)
            log(f"  {ms_to_ts(s)}-{ms_to_ts(e)} {corrected}")
            try: tmp.unlink()
            except OSError: pass
        all_out[wav_path.name]={"duration_ms":duration_ms,"segments":results}
        (OUT/f"{wav_path.stem}.txt").write_text(
            "\n".join(f"[{r['start']}–{r['end']}] {r['asr_text']}" for r in results), encoding="utf-8")
    (OUT/"asr_fine.json").write_text(json.dumps(all_out, ensure_ascii=False, indent=2), encoding="utf-8")
    log("DONE")

if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Transcribe the 4 original narration clips with FunASR SenseVoice + lexicon."""
from __future__ import annotations

import gc
import json
import os
import re
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf

# Reuse lexicon + helpers from the existing course script
sys.path.insert(0, "/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/work")
from transcribe_funasr import (
    apply_lexicon,
    extract_text_and_ts,
    find_uncertain,
    load_hotwords,
    maybe_postprocess_sensevoice,
    ms_to_ts,
    now_sh,
    cut_wav,
)

os.environ.setdefault("MODELSCOPE_CACHE", "/workspace/tools/modelscope-cache")
os.environ.setdefault("HYDRA_FULL_ERROR", "1")

ROOT = Path("/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice")
OUT = ROOT / "asr"
OUT.mkdir(exist_ok=True)
HOTWORDS = Path("/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/lexicon/hotwords.txt")
CLIPS = [
    ROOT / "wav16k/audio_att1_16k.wav",
    ROOT / "wav16k/audio_att2_16k.wav",
    ROOT / "wav16k/audio_att3_16k.wav",
    ROOT / "wav16k/audio_att4_16k.wav",
]


def log(msg: str):
    line = f"[{now_sh()}] {msg}"
    print(line, flush=True)
    with (OUT / "run.log").open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    from funasr import AutoModel

    hotwords = load_hotwords(HOTWORDS)
    hotword_str = " ".join(w for w in hotwords if " " not in w and len(w) <= 30)[:2000]

    log("Loading fsmn-vad")
    t0 = time.time()
    vad = AutoModel(model="fsmn-vad", device="cpu", disable_update=True, hub="ms",
                    vad_kwargs={"max_single_segment_time": 30000})
    log(f"VAD loaded in {time.time()-t0:.1f}s")

    log("Loading SenseVoiceSmall")
    t0 = time.time()
    asr = AutoModel(model="iic/SenseVoiceSmall", device="cpu", disable_update=True, hub="ms")
    log(f"SenseVoice loaded in {time.time()-t0:.1f}s")

    all_out = {}
    for wav_path in CLIPS:
        audio, sr = sf.read(str(wav_path), dtype="float32")
        if audio.ndim > 1:
            audio = audio.mean(axis=1)
        duration_ms = int(round(len(audio) / sr * 1000))
        log(f"==== {wav_path.name} duration_ms={duration_ms} sr={sr} ====")

        vad_res = vad.generate(input=str(wav_path))
        segments = []
        if vad_res:
            item = vad_res[0] if isinstance(vad_res, list) else vad_res
            value = item.get("value") if isinstance(item, dict) else item
            if isinstance(value, list) and value and isinstance(value[0], (list, tuple)):
                for pair in value:
                    if len(pair) >= 2:
                        segments.append([int(pair[0]), int(pair[1])])
        if not segments:
            log("WARNING: no VAD segments, use full utterance")
            segments = [[0, duration_ms]]
        merged = []
        for s, e in segments:
            s = max(0, s)
            e = min(duration_ms, e)
            if e <= s:
                continue
            if merged and s - merged[-1][1] < 400 and (e - merged[-1][0]) <= 35000:
                merged[-1][1] = e
            else:
                merged.append([s, e])
        segments = merged
        log(f"VAD segments: {len(segments)} {segments}")

        results = []
        for i, (s, e) in enumerate(segments):
            clip = cut_wav(audio, sr, s, e)
            if len(clip) < int(0.2 * sr):
                log(f"skip too-short {i} {s}-{e}")
                continue
            tmp = OUT / f"_clip_{wav_path.stem}_{i:04d}.wav"
            sf.write(str(tmp), clip, sr)
            t1 = time.time()
            gen_kwargs = dict(input=str(tmp), cache={}, language="zh", use_itn=True, batch_size_s=60)
            try:
                gen_kwargs["hotword"] = hotword_str
                raw = asr.generate(**gen_kwargs)
            except TypeError:
                gen_kwargs.pop("hotword", None)
                raw = asr.generate(**gen_kwargs)
            elapsed = time.time() - t1
            item = raw[0] if isinstance(raw, list) and raw else (raw or {})
            raw_text, ts = extract_text_and_ts(item if isinstance(item, dict) else {"text": str(item)})
            cleaned = maybe_postprocess_sensevoice(raw_text)
            rec = {
                "i": i,
                "start_ms": s,
                "end_ms": e,
                "start": ms_to_ts(s),
                "end": ms_to_ts(e),
                "asr_raw_text": raw_text,
                "asr_text": cleaned,
                "elapsed_s": round(elapsed, 3),
                "timestamp": ts,
            }
            results.append(rec)
            log(f"SEG {i:03d} {ms_to_ts(s)}-{ms_to_ts(e)} {elapsed:.2f}s | {cleaned}")
            try:
                tmp.unlink()
            except OSError:
                pass

        need_punc = any(len(r["asr_text"]) >= 40 and not re.search(r"[，。？！、,.!?]", r["asr_text"]) for r in results)
        if need_punc:
            log("Loading ct-punc")
            try:
                punc = AutoModel(model="ct-punc", device="cpu", disable_update=True, hub="ms")
                for r in results:
                    t = r["asr_text"]
                    if len(t) >= 20 and not re.search(r"[，。？！、]", t):
                        pr = punc.generate(input=t)
                        pitem = pr[0] if isinstance(pr, list) and pr else pr
                        ptext = pitem.get("text") if isinstance(pitem, dict) else str(pitem)
                        r["asr_text_before_punc"] = t
                        r["asr_text"] = ptext or t
                del punc
                gc.collect()
            except Exception as e:
                log(f"ct-punc failed: {e}")

        for r in results:
            corrected, changes = apply_lexicon(r["asr_text"])
            r["asr_text_before_lexicon"] = r["asr_text"]
            r["asr_text"] = corrected
            r["lexicon_changes"] = changes
            r["uncertain"] = find_uncertain(corrected)
            if changes:
                log(f"LEX {r['i']:03d} {changes}")

        all_out[wav_path.name] = {
            "wav": str(wav_path),
            "duration_ms": duration_ms,
            "segments": results,
            "full_text": "".join(r["asr_text"] for r in results),
        }

        # write per-file text immediately
        txt = OUT / f"{wav_path.stem}.txt"
        lines = [f"# {wav_path.name}  duration={duration_ms}ms", ""]
        for r in results:
            flag = " 【待核实】" if r.get("uncertain") else ""
            lines.append(f"[{r['start']}–{r['end']}] {r['asr_text']}{flag}")
        lines.append("")
        lines.append(all_out[wav_path.name]["full_text"])
        txt.write_text("\n".join(lines), encoding="utf-8")
        log(f"wrote {txt}")

    (OUT / "asr_all.json").write_text(json.dumps(all_out, ensure_ascii=False, indent=2), encoding="utf-8")
    log("DONE")


if __name__ == "__main__":
    main()

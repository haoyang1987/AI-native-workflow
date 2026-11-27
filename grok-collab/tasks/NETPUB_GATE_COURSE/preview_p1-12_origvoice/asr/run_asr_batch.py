#!/usr/bin/env python3
from __future__ import annotations
import json, os, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf

sys.path.insert(0, '/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/work')
import transcribe_funasr as tf

os.environ.setdefault("MODELSCOPE_CACHE", "/workspace/tools/modelscope-cache")
from funasr import AutoModel

WORK = Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-12_origvoice')
WAV_DIR = WORK / 'wav16k'
ASR_DIR = WORK / 'asr'
HOTWORDS = Path('/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/lexicon/hotwords.txt')

hotwords = tf.load_hotwords(HOTWORDS)
hotword_str = " ".join(w for w in hotwords if " " not in w and len(w) <= 30)[:2000]

print("Loading fsmn-vad...", flush=True)
vad = AutoModel(model="fsmn-vad", device="cpu", disable_update=True, hub="ms",
                vad_kwargs={"max_single_segment_time": 30000})
print("Loading SenseVoiceSmall...", flush=True)
asr = AutoModel(model="iic/SenseVoiceSmall", device="cpu", disable_update=True, hub="ms")

wav_files = sorted(WAV_DIR.glob("*_16k.wav"))
summary = {}

for wav_path in wav_files:
    stem = wav_path.name.replace("_16k.wav", "")
    audio, sr = sf.read(str(wav_path), dtype="float32")
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    dur_ms = int(round(len(audio) / sr * 1000))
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
        segments = [[0, dur_ms]]
    merged = []
    for s, e in segments:
        s, e = max(0, s), min(dur_ms, e)
        if e <= s:
            continue
        if merged and s - merged[-1][1] < 400 and (e - merged[-1][0]) <= 35000:
            merged[-1][1] = e
        else:
            merged.append([s, e])

    seg_records = []
    for i, (s, e) in enumerate(merged):
        clip = tf.cut_wav(audio, sr, s, e)
        if len(clip) < int(0.15 * sr):
            continue
        tmp = ASR_DIR / f"_tmp_{stem}_{i:03d}.wav"
        sf.write(str(tmp), clip, sr)
        gen_kwargs = dict(input=str(tmp), cache={}, language="zh", use_itn=True, batch_size_s=60, hotword=hotword_str)
        try:
            raw = asr.generate(**gen_kwargs)
        except TypeError:
            gen_kwargs.pop("hotword", None)
            raw = asr.generate(**gen_kwargs)
        try:
            tmp.unlink()
        except OSError:
            pass
        item = raw[0] if isinstance(raw, list) and raw else (raw or {})
        raw_text, _ = tf.extract_text_and_ts(item if isinstance(item, dict) else {"text": str(item)})
        cleaned = tf.maybe_postprocess_sensevoice(raw_text)
        lex_text, changes = tf.apply_lexicon(cleaned)
        seg_records.append({
            "i": i,
            "start_ms": s,
            "end_ms": e,
            "start_s": round(s / 1000, 3),
            "end_s": round(e / 1000, 3),
            "asr_raw_text": raw_text,
            "asr_text": cleaned,
            "lexicon_text": lex_text,
            "lexicon_changes": changes,
        })
    # Also run full-audio without VAD merge just in case, or write segments
    (ASR_DIR / f"{stem}_asr.json").write_text(json.dumps({
        "stem": stem,
        "duration_s": round(len(audio) / sr, 6),
        "segments": seg_records,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    (ASR_DIR / f"{stem}_segments.txt").write_text(
        "\n".join(f"[{r['start_s']:.3f}-{r['end_s']:.3f}] {r['asr_text']}" for r in seg_records) + "\n",
        encoding="utf-8"
    )
    full_raw = "".join(r["asr_text"] for r in seg_records)
    full_lex = "".join(r["lexicon_text"] for r in seg_records)
    (ASR_DIR / f"{stem}_full.txt").write_text(full_raw + "\n", encoding="utf-8")
    summary[stem] = {
        "duration_s": round(len(audio) / sr, 6),
        "n_segments": len(seg_records),
        "full_raw": full_raw,
        "full_lex": full_lex,
    }
    print(f"=== {stem} ({len(audio)/sr:.3f}s, {len(seg_records)} segs) ===", flush=True)
    print(full_raw, flush=True)

(ASR_DIR / "asr_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print("ALL ASR DONE", flush=True)

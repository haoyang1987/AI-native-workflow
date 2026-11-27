"""在本阶段目录内用 whisper.cpp 转写两份独立 m4a，不接收参考文本。"""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory
import time
from zoneinfo import ZoneInfo

import numpy as np
from pywhispercpp.model import Model

STAGE = Path(__file__).resolve().parents[1]
RAW = STAGE.parent / 'raw'
ZONE = ZoneInfo('Asia/Shanghai')
WEIGHTS = STAGE / '.work/local_model/ggml-large-v3-q5_0.bin'
DECODE = dict(language='zh', translate=False, n_threads=4, no_context=True,
              no_timestamps=False, print_progress=False, print_realtime=False,
              temperature=0.0, temperature_inc=0.2,
              beam_search={'beam_size': 5, 'patience': -1.0})
HARDWARE = dict(use_gpu=True, flash_attn=True)


def decode_pcm(source, seconds):
    with TemporaryDirectory(dir=STAGE / '.work') as work:
        out = Path(work) / 'decoded.wav'
        subprocess.run(['/usr/bin/afconvert', '-f', 'WAVE', '-d', 'LEI16@16000', '-c', '1',
                        str(source), str(out)], check=True)
        with out.open('rb') as f:
            header = f.read(12)
            assert header[:4] == b'RIFF' and header[8:] == b'WAVE'
            while chunk := f.read(8):
                kind, size = struct.unpack('<4sI', chunk)
                if kind == b'fmt ':
                    fmt = f.read(size)
                    tag, channels, rate, _, stride, bits = struct.unpack_from('<HHIIHH', fmt)
                    assert (channels, rate, stride, bits) == (1, 16000, 2, 16)
                    assert tag == 1 or (tag == 65534 and fmt[24:26] == b'\x01\x00')
                elif kind == b'data':
                    take = min(size, seconds*32000) if seconds else size
                    raw = f.read(take)
                    assert len(raw) == take
                    return np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768.0
                else:
                    f.seek(size, 1)
                f.seek(size % 2, 1)
    raise ValueError('WAVE 无 data 块')


def stamp():
    return datetime.now(ZONE).isoformat(timespec='seconds')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['minute', 'full'])
    args = parser.parse_args()
    limit = 60 if args.mode == 'minute' else None
    assert WEIGHTS.is_file()
    model = Model(str(WEIGHTS), params_sampling_strategy=1, context_params=HARDWARE, **DECODE)
    for k in 'AB':
        source = next(RAW.glob(f'ref_audio_{k}_*.m4a'))
        pcm = decode_pcm(source, limit)
        print(f'{stamp()} {k} 开始，{len(pcm)/16000:.3f} 秒', flush=True)
        start = stamp()
        tic = time.monotonic()
        rows = model.transcribe(pcm, extract_probability=True)
        out = {
            'source': str(source.relative_to(STAGE.parents[1])),
            'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'start': start, 'finish': stamp(), 'elapsed_s': round(time.monotonic()-tic, 3),
            'input_duration_s': len(pcm)/16000, 'language': 'zh', 'decoder': DECODE,
            'context': HARDWARE, 'sampling': 'beam_search', 'prompt': None,
            'model': WEIGHTS.name, 'engine': 'pywhispercpp 1.5.1 / whisper.cpp',
            'segments': [
                {'start': row.t0 / 100, 'end': row.t1 / 100, 'text': row.text,
                 'model_score': round(float(row.probability), 5) if np.isfinite(row.probability) else None}
                for row in rows
            ]
        }
        dest = STAGE / 'evidence' / f'{k}_whisper_{args.mode}.json'
        temp = dest.with_suffix('.tmp')
        temp.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
        temp.replace(dest)
        print(f'{stamp()} {k} 完成，{len(rows)} 段，{out["elapsed_s"]} 秒', flush=True)


if __name__ == '__main__':
    main()

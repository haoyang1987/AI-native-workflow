"""Local JSON and media inventory. Numeric paths preserve their JSON keys."""
import hashlib
import json
import math
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BIN = Path.home() / '.local/bin'


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            h.update(block)
    return h.hexdigest()


def numbers(value, fields, path=''):
    if isinstance(value, dict):
        for key, child in value.items():
            # JSON Pointer escaping distinguishes nested paths from slash-containing keys.
            numbers(child, fields, path + '/' + key.replace('~', '~0').replace('/', '~1'))
    elif isinstance(value, list):
        for child in value:
            numbers(child, fields, path + '/~array')
    elif type(value) in (int, float):
        if not math.isfinite(value):
            raise ValueError('Non-finite JSON number')
        fields[path].append(value)


def probe(path):
    raw = subprocess.check_output([str(BIN / 'ffprobe'), '-v', 'error', '-show_entries',
        'stream=codec_type,codec_name,width,height,nb_frames,avg_frame_rate,sample_rate:format=duration',
        '-of', 'json', str(path)])
    meta = json.loads(raw)
    video = next(s for s in meta['streams'] if s['codec_type'] == 'video')
    return dict(width=video['width'], height=video['height'], frames=int(video['nb_frames']),
                fps=video['avg_frame_rate'], seconds=float(meta['format']['duration']),
                audio=[s['codec_name'] for s in meta['streams'] if s['codec_type']=='audio'])


def inventory(paths):
    resolved = [Path(x).resolve(strict=True) for x in paths]
    if not resolved or len(set(resolved)) != len(resolved):
        raise ValueError('Expected one or more distinct input files')

    def entry(p):
        return dict(path=str(p), bytes=p.stat().st_size, sha256=digest(p))

    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(entry, resolved))


def aggregate(paths):
    files = inventory(paths)
    fields = defaultdict(list)
    for record in files:
        p = Path(record['path'])
        if p.suffix.lower() == '.json':
            numbers(json.loads(p.read_bytes()), fields)
        elif p.suffix.lower() == '.mp4':
            record['video'] = probe(p)
        else:
            raise ValueError('Expected JSON or MP4 input')
    return dict(files=files, bytes=sum(f['bytes'] for f in files),
                video_frames=sum(f.get('video', {}).get('frames', 0) for f in files),
                numeric={k:dict(count=len(v), sum=math.fsum(v), min=min(v), max=max(v))
                         for k,v in sorted(fields.items())})

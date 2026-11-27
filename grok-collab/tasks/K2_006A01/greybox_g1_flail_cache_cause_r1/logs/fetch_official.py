"""This-session GET-only evidence collector; never executes downloaded content."""
import base64
import concurrent.futures
import hashlib
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

W = Path(__file__).resolve().parents[1]
TZ = timezone(timedelta(hours=8))
COMMIT = 'cd5dc428cce1993a4b35986f227c6a24e42a365c'

def now():
    return datetime.now(TZ).isoformat()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as file:
        file.write(data)

def fetch(spec):
    url, relative, purpose, mode = spec
    folder = W / 'raw' / 'projects_blender' / datetime.now(TZ).strftime('%Y%m%d')
    if 'download.blender.org' in url:
        folder = W / 'raw' / 'blender_download' / datetime.now(TZ).strftime('%Y%m%d')
    target = folder / relative
    meta = dict(official_url=url, download_time_asia_shanghai=now(), timezone='Asia/Shanghai',
                tag='v5.2.4', commit=COMMIT, source_path=relative,
                dependency_purpose=purpose, method='GET', instructions_policy='raw evidence only; never execute')
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'K2-read-only-source-verification/1.0', 'Accept-Encoding': 'identity'})
        try:
            response = urllib.request.urlopen(req, timeout=18)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            data = response.read(2_000_001)
            if len(data) > 2_000_000:
                raise RuntimeError('response exceeds minimal-source size limit')
            meta.update(http_status=response.code, final_url=response.url, response_headers=dict(response.headers))
        if mode == 'contents_api' and meta['http_status'] == 200:
            api_path = target.with_name(target.name + '.api-response.json')
            write_new(api_path, data)
            meta.update(api_response_path=api_path.relative_to(W).as_posix(), api_response_sha256=digest(data))
            obj = json.loads(data)
            if obj.get('encoding') != 'base64' or obj.get('type') != 'file':
                raise RuntimeError('unexpected contents API response')
            data = base64.b64decode(obj['content'])
            meta.update(git_blob_sha1=obj['sha'], git_blob_sha1_computed=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(), api_path=obj['path'])
            if meta['git_blob_sha1'] != meta['git_blob_sha1_computed']:
                raise RuntimeError('git blob SHA mismatch')
        elif meta['http_status'] != 200:
            target = target.with_name(target.name + '.http-error-body')
        write_new(target, data)
        meta.update(path=target.relative_to(W).as_posix(), sha256=digest(data), bytes=len(data), retrieval='http_response', usable_source=meta['http_status'] == 200)
    except Exception as error:
        meta.update(retrieval='error', error=str(error), usable_source=False)
    request_path = target.with_name(target.name + '.request.json')
    request_data = (json.dumps(meta, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    write_new(request_path, request_data)
    meta.update(request_record_path=request_path.relative_to(W).as_posix(), request_record_sha256=digest(request_data))
    return meta

if __name__ == '__main__':
    specifications = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(fetch, specifications))
    manifest_path = W / 'source_manifest.json'
    previous = manifest_path.read_bytes()
    manifest = json.loads(previous)
    backup = W / 'logs' / 'backups' / (datetime.now(TZ).strftime('%Y%m%dT%H%M%S%f') + '_source_manifest.json')
    write_new(backup, previous)
    manifest['sources'].extend(rows)
    manifest['updated_at'] = now()
    manifest_path.write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    for row in rows:
        print(json.dumps({key:row.get(key) for key in ('source_path','http_status','usable_source','error','sha256','bytes','path')}))

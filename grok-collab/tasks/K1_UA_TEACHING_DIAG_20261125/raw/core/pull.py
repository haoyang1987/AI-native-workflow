"""保存两端只读 SQL 原文、精确命令、时间和响应。用法：python3 raw/core/pull.py 查询名 ..."""
import concurrent.futures, datetime, hashlib, json, os, pathlib, subprocess, sys
BASE = pathlib.Path(__file__).resolve().parent
BINS = pathlib.Path('/Users/zhaohaoyang/.local/bin')
def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def pull(job):
    name, source = job
    path = BASE / 'sql' / (name + '.sql')
    query = path.read_text()
    prefix = name + '.' + source
    stem = BASE / 'results'
    cmd = [str(BINS / 'adclaw-cli'), 'query', 'funplus-data', '--file', str(path.relative_to(pathlib.Path.cwd())), '--json'] if source == 'adclaw' else [str(BINS/'datalens'), 'sql', query, '--max-rows', '10000', '--json']
    start = now()
    try:
        res = subprocess.run(cmd, capture_output=True, timeout=360)
        (stem/(prefix+'.raw')).write_bytes(res.stdout)
        (stem/(prefix+'.err')).write_bytes(res.stderr)
        code = res.returncode
    except subprocess.TimeoutExpired as e:
        (stem/(prefix+'.raw')).write_bytes(e.stdout or b'')
        (stem/(prefix+'.err')).write_bytes(e.stderr or b'')
        code = 124
    meta = dict(start=start, end=now(), code=code, source=source, sql=str(path.relative_to(pathlib.Path.cwd())), sql_sha256=hashlib.sha256(query.encode()).hexdigest(), argv=cmd)
    (BASE/'logs'/(prefix+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
    print(name, source, code, (stem/(prefix+'.raw')).stat().st_size, flush=True)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(pull, [(name, src) for name in sys.argv[1:] for src in ('adclaw','datalens')]))

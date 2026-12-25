#!/usr/bin/env python3
"""Independent shadow check: SQLite JSON1 traversal + counted media packets."""
import argparse
import hashlib
import json
import math
import sqlite3
import subprocess
from pathlib import Path


def verify(files, report):
    if not __debug__:
        raise RuntimeError('Verification requires Python assertions enabled')
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE observations(field TEXT,value NUMERIC)')
    bytes_total = frames = 0
    entries = report['files']
    assert len(entries)==len(files)>0, 'input count'
    for file, entry in zip(files, entries):
        p = Path(file).resolve()
        assert str(p)==entry['path'] and p.stat().st_size==entry['bytes'], 'file identity/size'
        bytes_total += p.stat().st_size
        with p.open('rb') as stream:
            h=hashlib.sha256()
            for block in iter(lambda:stream.read(1048576),b''): h.update(block)
        assert h.hexdigest()==entry['sha256'], 'input digest'
        if p.suffix.lower()=='.json':
            db.execute("""WITH RECURSIVE tree AS (SELECT * FROM json_tree(?)),
                paths(id,kind,value,field) AS (
                SELECT id,type,value,'' FROM tree WHERE parent IS NULL UNION ALL
                SELECT t.id,t.type,t.value,p.field || '/' || CASE WHEN p.kind='array' THEN '~array'
                    ELSE replace(replace(t.key,'~','~0'),'/','~1') END
                FROM tree t JOIN paths p ON t.parent=p.id)
                INSERT INTO observations SELECT field,value FROM paths WHERE kind IN ('integer','real')
            """,(p.read_text(),))
        else:
            args=[str(Path.home()/'.local/bin/ffprobe'),'-v','error','-count_packets',
                  '-show_entries','stream=codec_type,codec_name,width,height,nb_read_packets,avg_frame_rate:format=duration',
                  '-of','json',str(p)]
            full=json.loads(subprocess.check_output(args))
            streams=full['streams']
            v=next(s for s in streams if s['codec_type']=='video')
            frames+=int(v['nb_read_packets'])
            assert entry['video']==dict(width=v['width'],height=v['height'],frames=int(v['nb_read_packets']),
                fps=v['avg_frame_rate'],seconds=float(full['format']['duration']),
                audio=[s['codec_name'] for s in streams if s['codec_type']=='audio']), 'media metrics'
    rows=db.execute('SELECT field,count(*),total(value),min(value),max(value) FROM observations GROUP BY field').fetchall()
    assert bytes_total==report['bytes'] and frames==report['video_frames'], 'totals'
    assert set(report['numeric'])=={r[0] for r in rows}, 'numeric keys'
    for k,n,total,lo,hi in rows:
        metric=report['numeric'][k]
        assert (metric['count'],metric['min'],metric['max'])==(n,lo,hi) and math.isclose(metric['sum'],total,rel_tol=1e-10,abs_tol=1e-10), 'JSON aggregation'
    return dict(ok=True, files=len(files), numeric_fields=len(rows), video_frames=frames,bytes=bytes_total)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('report',type=Path)
    p.add_argument('files',nargs='+')
    a=p.parse_args()
    print(json.dumps(verify(a.files,json.loads(a.report.read_bytes()))))

from pathlib import Path
import json,re
r=Path('/workspace/tasks/NETPUB_GATE_COURSE/ref_audio');idx=json.loads((r/'codex_r1/evidence/alignment_index.json').read_text())
def sec(t):
 a,b=t.split(':');return int(a)*60+float(b)
pat=re.compile(r'^\[(\d{2}:\d{2}(?:\.\d+)?)\s*[–—-]\s*(\d{2}:\d{2}(?:\.\d+)?)\]\s*(.*)$')
for k in 'AB':
 ss=idx[k]['sections'];last=-1
 for l in (r/f'TRANSCRIPT_{k}_verbatim.md').read_text().splitlines():
  m=pat.match(l)
  if not m:continue
  a,b=sec(m[1]),sec(m[2]);scores=[max(0,min(b,x['end'])-max(a,x['start'])) for x in ss]
  i=max(range(len(ss)),key=lambda j:scores[j]) if b>a else next((j for j,x in enumerate(ss) if x['start']<=a<x['end']),len(ss)-1)
  assert i>=last,(k,i,last);last=i
  # only boundary-crossing and hallucination records require semantic review
  if sum(v>0 for v in scores)>1 or '模型幻觉' in l: print(k,i,m[1],m[2],ss[i]['title'],m[3])

import re,json,sys
from html.parser import HTMLParser
VOID={'meta','br','input','img','link','hr','source','area','base','col','embed','param','track','wbr'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.err=[]; s.links=[]; s.ids=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if 'id' in a: s.ids.append(a['id'])
        if t=='a' and 'href' in a: s.links.append(a['href'])
        if t not in VOID: s.stack.append((t,s.getpos()))
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.stack or s.stack[-1][0]!=t: s.err.append((t,s.getpos(),s.stack[-1] if s.stack else None)); 
        # recover
        for k in range(len(s.stack)-1,-1,-1):
            if s.stack[k][0]==t: del s.stack[k:]; break
def check(f):
    h=open(f,encoding='utf-8').read(); p=P(); p.feed(h); p.close()
    c=lambda pat: len(re.findall(pat,h))
    i=h.index('{',h.index('const payload = ')); pl,_=json.JSONDecoder().raw_decode(h[i:])
    ext=[l for l in p.links if not l.startswith('#')]
    bad=[l for l in ext if not re.match(r'https?://',l)]
    m=re.search(r"keys=\[(.*?)\]",h); keys=re.findall(r"'([^']+)'",m.group(1))
    dup=[x for x in set(p.ids) if p.ids.count(x)>1]
    return dict(file=f.split('/')[-1],bytes=len(h.encode()),struct_errors=len(p.err),err_sample=p.err[:3],unclosed=[x[0] for x in p.stack],
      direction=c(r'class="card direction-card'),video=c(r'class="card video-card"'),research=len(re.findall(r'<article class="card(?: research-card)?"(?: id="rs-[^"]+")? ?(?:data-kind="research")?',h)) ,
      research_kind=c(r'data-kind="research"'),payload_dirs=len(pl['directions']),payload_videos=len(pl['videos']),ext_links=len(ext),non_http=bad,
      csv_keys=keys,storage_key='k2IncubationReferenceVideoMarksV1' in h,dup_ids=dup,
      ev={k:c(f'data-evidence="{k}"') for k in 'ABC'})
a=check(sys.argv[1]); b=check(sys.argv[2])
for r in (a,b): print(json.dumps(r,ensure_ascii=False))
print('csv keys superset:',set(a['csv_keys'])<=set(b['csv_keys']), 'added:',[k for k in b['csv_keys'] if k not in a['csv_keys']])

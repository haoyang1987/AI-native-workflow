import json,subprocess,os
os.environ["PATH"]=os.path.expanduser("~/.local/bin")+":"+os.environ["PATH"]
t=open('raw/urls_datalens.raw').read(); rows=json.loads(t[t.index('{'):])['rows']
urls={r['material_id']:r['url'] for r in rows}
def call(args,out):
    p=subprocess.run(["adclaw-cli","embedding"]+args+["--json"],capture_output=True,text=True,timeout=120)
    open(out,'w').write(p.stdout or p.stderr)
    try: return json.loads(p.stdout)
    except Exception: return None
for mid in ['KOA_16680A01','KOA_16680D05','KOA_16680B02','KOA_16680D06','KOA_17575G02']:
    c=call(["caption","--params",json.dumps({"source":"internal","id":mid,"biz_group":"KOA"})],f"raw/{mid}_caption.json")
    s=call(["search","--params",json.dumps({"source":"internal","video_url":urls[mid],"biz_groups":["KOA"],"limit":10,"min_score":0.35,"media_types":["video_full"]})],f"raw/{mid}_search_video_full.json")
    seg0=(c or {}).get('data',{}).get('segments',[{}])[0].get('visual','')[:200]
    s2=call(["search","--params",json.dumps({"source":"internal","query":seg0,"biz_groups":["KOA"],"limit":10,"min_score":0.35,"media_types":["video_clip"]},ensure_ascii=False)],f"raw/{mid}_search_clip_seg1.json")
    def ids(x): return [(r['material_id'],round(r['score'],3),r.get('clip_index')) for r in (x or {}).get('data',{}).get('results',[])]
    print(mid,'cap',(c or {}).get('ok'),'nseg',len((c or {}).get('data',{}).get('segments',[])),'| full',ids(s),'| clip',ids(s2))

import os,json,hashlib,time
os.environ["PATH"]=os.path.expanduser("~/.local/bin")+":/opt/homebrew/bin:/usr/local/bin:"+os.environ["PATH"]
R=os.path.dirname(os.path.abspath(__file__))
def P(*a): return os.path.join(R,*a)
FUNC=["钩子","冲突","玩法","成长","反馈","卖点","CTA","UI","节奏"]
ACT=["点击","拖拽","划线","合并","选择","建造","战斗","拯救","撤离","其他"]
WRAP=["K1中世纪原生","换皮题材","真人","UI实机"]
EMO=["紧张","爽快","好奇","愤怒","满足","平淡"]
REAL=["实机","实机加工","非实机玩法"]
CF=["危机逼近","失败","选择题","数字成长","收集","对比","无"]
CORE={"玩法","冲突","成长","反馈"}
def sha(p):
    h=hashlib.sha256(); h.update(open(p,'rb').read()); return h.hexdigest()
def log(msg):
    s=time.strftime('%Y-%m-%d %H:%M:%S')+' '+msg
    print(s,flush=True); open(P('runner.log'),'a').write(s+'\n')
def jload(p,d=None):
    try: return json.load(open(p))
    except Exception: return d
def jdump(o,p): 
    tmp=p+'.tmp'; json.dump(o,open(tmp,'w'),ensure_ascii=False,indent=1); os.replace(tmp,p)

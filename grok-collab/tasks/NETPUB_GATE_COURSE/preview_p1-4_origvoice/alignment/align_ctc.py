from pathlib import Path
import os,json,re,time
import numpy as np
import soundfile as sf
import torch
from transformers import Wav2Vec2ForCTC,Wav2Vec2FeatureExtractor
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice'); W=R/'alignment'
torch.set_num_threads(4)
P=Path((W/'ctc_model_path.txt').read_text())
vocab=json.loads((P/'vocab.json').read_text());rev={v:k for k,v in vocab.items()}
model=Wav2Vec2ForCTC.from_pretrained(P).eval()
processor=Wav2Vec2FeatureExtractor.from_pretrained(P)

def norm(t):
 t=t.replace(r'\N','').replace('2016','二零一六').replace('2007','二零零七').replace('100','一百').replace('400','四百').replace('50','五十').replace('1万','一万').replace('3','三')
 t=''.join({'0':'零','1':'一','2':'二','3':'三','4':'四','5':'五','6':'六','7':'七','8':'八','9':'九'}.get(c,c) for c in t)
 t=re.sub(r'[^\u4e00-\u9fffA-Z]','',t.upper())
 return t

def align(lp,ids):
 # Viterbi CTC forced alignment: states alternate blank / reference token
 ids=np.array(ids,dtype=np.int32); states=np.zeros(len(ids)*2+1,dtype=np.int32);states[1::2]=ids
 S=len(states);T=len(lp)
 skip=np.zeros(S,dtype=bool);skip[2:]=(states[2:]!=0)&(states[2:]!=states[:-2])
 prev=np.full(S,-1e20,dtype=np.float32);prev[0]=0
 back=np.zeros((T,S),dtype=np.uint8)
 for i in range(T):
  p1=np.concatenate(([-1e20],prev[:-1])).astype(np.float32)
  p2=np.concatenate(([-1e20,-1e20],prev[:-2])).astype(np.float32);p2[~skip]=-1e20
  choices=np.stack([prev,p1,p2]);best=np.argmax(choices,axis=0)
  prev=np.max(choices,axis=0)+lp[i,states]
  back[i]=best
 st=S-1 if prev[-1]>prev[-2] else S-2
 path=np.empty(T,dtype=np.int32)
 for i in range(T-1,-1,-1):
  path[i]=st;st-=int(back[i,st])
 out=[]
 for j,tok in enumerate(ids):
  frames=np.where(path==j*2+1)[0]
  if not len(frames):raise ValueError(('no frames',j))
  a=int(frames[0]);b=int(frames[-1]+1)
  out.append({'start':round(a*.02,3),'end':round(b*.02,3),'score':float(lp[frames,tok].mean()),'frames':len(frames)})
 return out,float(max(prev[-1],prev[-2]))

for p in range(1,5):
 t0=time.time();a,sr=sf.read(R/f'wav16k/audio_att{p}_16k.wav'); assert sr==16000
 cue=[]
 for line in (R/f'build/big72/page{p}.ass').read_text().splitlines():
  if line.startswith('Dialogue:'):
   parts=line.split(',',9);txt=re.sub(r'\{[^}]*\}','',parts[9])
   cue.append({'old_start':parts[1],'old_end':parts[2],'text':txt})
 chars=[];owners=[];unsupported=[]
 for j,c in enumerate(cue):
  nt=norm(c['text'])
  # Insert spoken disfluencies for alignment only; screen text remains unchanged
  if p==1:nt=nt.replace('随机抽取奖励','随机抽抽取奖励')
  if p==2:nt=nt.replace('特别注意','特特别注意').replace('二零零七三号','二零零七第三号')
  if p==2 and j==1:nt=nt.replace('棋牌游戏','棋牌类游戏')
  if p==3:nt=nt.replace('这种是抽水','这这种是抽水').replace('我们PPT','我们呃PPT')
  for ch in nt:
   if ch not in vocab:
    unsupported.append({'cue':j+1,'char':ch,'alias':{'佣':'用','兑':'对','蔽':'闭','馈':'溃','呃':'恶'}[ch]})
   chars.append(ch);owners.append(j)
 ids=[vocab[{'佣':'用','兑':'对','蔽':'闭','馈':'溃','呃':'恶'}.get(c,c)] for c in chars]
 (W/f'page{p}_align_text.txt').write_text(''.join(chars))
 lpfile=W/f'page{p}_ctc_logprobs.npy'
 if lpfile.exists():lp=np.load(lpfile)
 else:
  # Chunked emissions on a global 20ms frame grid, 2s context each side.
  nframes=int(np.ceil(len(a)/320)); lp=np.full((nframes,len(vocab)),-np.inf,dtype=np.float32)
  for start in range(0,len(a),16*sr):
   end=min(len(a),start+16*sr);c0=max(0,start-2*sr);c1=min(len(a),end+2*sr)
   inp=processor(a[c0:c1],sampling_rate=sr,return_tensors='pt')
   with torch.inference_mode():
    logits=model(inp.input_values).logits[0].log_softmax(-1).numpy()
   g0=start//320;g1=min(end//320,nframes);l0=(start-c0)//320;l1=l0+(g1-g0)
   have=min(len(logits)-l0,g1-g0)
   lp[g0:g0+have]=logits[l0:l0+have]
   print('EMIT',p,round(start/sr,2),round(end/sr,2),len(logits),flush=True)
  valid=np.isfinite(lp[:,0]);lp=lp[:np.where(valid)[0][-1]+1]
  # missing last one/two frames at each final boundary only
  if not np.isfinite(lp).all():
   for i in np.where(~np.isfinite(lp[:,0]))[0]:lp[i]=lp[i-1]
  np.save(lpfile,lp)
 res,score=align(lp,ids)
 # greedy acoustic transcript as independent sanity check
 greedy=lp.argmax(-1);greedytext=[];last=-1
 for x in greedy:
  if x!=last and x!=0:greedytext.append(rev[int(x)])
  last=x
 records=[]
 for ch,own,t in zip(chars,owners,res):records.append({'char':ch,'cue':own+1,**t})
 out={'page':p,'model':str(P),'method':'CTC Viterbi on acoustic log probabilities; no character-duration interpolation','frame_sec':.02,'duration_decoded':len(a)/sr,'unsupported':unsupported,'greedy_text':''.join(greedytext),'chars':records,'cues':cue,'viterbi_score':score}
 (W/f'page{p}_ctc_alignment.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print('PAGE',p,'chars',len(records),'unsupported',unsupported,'elapsed',time.time()-t0,flush=True)
 print('GREEDY',''.join(greedytext),flush=True)
 for j,c in enumerate(cue):
  group=[x for x in records if x['cue']==j+1]
  print(j+1,group[0]['start'],group[-1]['end'],c['text'],flush=True)

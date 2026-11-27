from pathlib import Path
import json,os,re,time
import soundfile as sf
os.environ['MODELSCOPE_CACHE']='/workspace/tools/modelscope-cache'
from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice');W=R/'alignment';D=W/'verification_clips';D.mkdir(exist_ok=True)
allc=json.loads((W/'corrected_cues.json').read_text())
sel={1:[1,3,9,13,17,19],2:[1,4,14,20,26,29],3:[1,7,8,12,21,24],4:[1,7,10,13,14,16]}
m=AutoModel(model='iic/SenseVoiceSmall',device='cpu',disable_update=True,hub='ms')
result=[]
for p,ids in sel.items():
 a,sr=sf.read(R/f'wav16k/audio_att{p}_16k.wav')
 for i in ids:
  c=next(x for x in allc if x['page']==p and x['cue']==i)
  s=max(0,c['start_local']-.08);e=min(len(a)/sr,c['end_local']+.06)
  f=D/f'p{p}_cue{i:02d}_{s:.3f}-{e:.3f}.wav'
  sf.write(f,a[int(s*sr):int(e*sr)],sr)
  raw=m.generate(input=str(f),cache={},language='zh',use_itn=True,batch_size_s=60)
  txt=rich_transcription_postprocess(raw[0]['text'])
  r={'page':p,'cue':i,'clip_start':s,'clip_end':e,'display_text':c['text'],'independent_asr':txt,'file':str(f),'ctc_start':c['ctc_first'],'ctc_end':c['ctc_last'],'display_start':c['start_local'],'display_end':c['end_local']}
  result.append(r)
  (W/'independent_asr_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
  print('CHECK',p,i,s,e,txt,flush=True)

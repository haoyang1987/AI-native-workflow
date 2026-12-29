from pathlib import Path
import subprocess,json,hashlib,re
import numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice');W=R/'alignment';O=R/'output';Q=W/'qa';Q.mkdir(exist_ok=True)
f=O/'网络出版物内容把关要点_前4页原声示例_字幕校时版.mp4';old=O/'网络出版物内容把关要点_前4页原声示例_大字幕.mp4'
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(f)]))
(W/'final_ffprobe.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2))
def audiohash(f):
 p=subprocess.Popen(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','data','-'],stdout=subprocess.PIPE)
 h=hashlib.sha256()
 while True:
  b=p.stdout.read(1048576)
  if not b:break
  h.update(b)
 assert p.wait()==0
 return h.hexdigest()
ah_old=audiohash(old);ah_new=audiohash(f);assert ah_old==ah_new
oldass=(O/'网络出版物内容把关要点_前4页原声示例_大字幕.ass').read_text()
newass=(O/'网络出版物内容把关要点_前4页原声示例_字幕校时版.ass').read_text()
def texts(s):return [re.sub(r'\{[^}]*\}','',x.split(',',9)[9]) for x in s.splitlines() if x.startswith('Dialogue:')]
assert texts(oldass)==texts(newass)
cues=json.loads((W/'corrected_cues.json').read_text());diff=json.loads((W/'cue_time_diff.json').read_text())
# Review exactly before/after several corrected ends, 1/page, plus long/quick lines and page cuts.
sel=[(1,9),(1,13),(1,17),(2,4),(2,20),(2,29),(3,7),(3,8),(3,21),(3,24),(4,13),(4,14),(4,16)]
frames=[]
for p,i in sel:
 c=next(x for x in cues if x['page']==p and x['cue']==i)
 for label,t in [('during',max(c['start']+.08,c['end']-.10)),('after',c['end']+.10)]:
  out=Q/f'p{p}_cue{i:02d}_{label}_{t:.3f}.jpg'
  subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-ss',str(t),'-i',str(f),'-frames:v','1','-q:v','2',str(out)],check=True)
  im=np.array(Image.open(out).convert('RGB'));bar=im[918:]
  y,x=np.where(bar.max(2)>160)
  bounds=None if len(y)==0 else [int(x.min()),int(y.min()+918),int(x.max()),int(y.max()+918)]
  frames.append({'page':p,'cue':i,'label':label,'time':t,'path':str(out),'ink_bounds':bounds})
# Page boundary frames .067 before and .067 after
for p,t in enumerate([92.733333333,221.4,319.5],1):
 for label,delta in [('before',-.067),('after',.067)]:
  out=Q/f'page{p}to{p+1}_{label}_{t+delta:.3f}.jpg'
  subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-ss',str(t+delta),'-i',str(f),'-frames:v','1','-q:v','2',str(out)],check=True)
  frames.append({'label':f'page_boundary_{p}_{label}','time':t+delta,'path':str(out)})
# contact sheet for parent; 4cols x8rows
thumbs=[]
for x in frames:
 im=Image.open(x['path']).convert('RGB').resize((480,270))
 tile=Image.new('RGB',(480,302),(25,29,40));tile.paste(im,(0,0));d=ImageDraw.Draw(tile)
 d.text((6,278),Path(x['path']).stem,fill='white')
 thumbs.append(tile)
sheet=Image.new('RGB',(1920,302*((len(thumbs)+3)//4)),(25,29,40))
for i,im in enumerate(thumbs):sheet.paste(im,((i%4)*480,(i//4)*302))
sheet.save(Q/'timing_contact_sheet.jpg',quality=90)
(W/'render_checks.json').write_text(json.dumps(frames,ensure_ascii=False,indent=2))
stats={'path':str(f),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'duration':probe['format']['duration'],'old_video_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'audio_packet_sha256_old':ah_old,'audio_packet_sha256_new':ah_new,'audio_bitstream_identical':ah_new==ah_old,'same_text_and_line_breaks':True,'cue_count':len(cues),'changed_cues':sum(d['delta_start']!=0 or d['delta_end']!=0 for d in diff),'old_premature_end_over150ms':sum(d['old_end_minus_spoken_end']<-.15 for d in diff),'max_old_premature_sec':-min(d['old_end_minus_spoken_end'] for d in diff),'rendered_frames':len(frames)}
(W/'FINAL_QA.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
print(json.dumps(stats,ensure_ascii=False,indent=2))

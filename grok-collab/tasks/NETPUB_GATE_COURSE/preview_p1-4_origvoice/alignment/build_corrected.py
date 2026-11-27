from pathlib import Path
import re,json,subprocess,hashlib,math,statistics
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice');W=R/'alignment';O=R/'output'
offsets=[0,2782/30,(2782+3860)/30,(2782+3860+2943)/30]
durations=[2782/30,3860/30,2943/30,2142/30]
oldvideo=O/'网络出版物内容把关要点_前4页原声示例_大字幕.mp4'
oldhash=hashlib.sha256(oldvideo.read_bytes()).hexdigest()
assert oldhash=='d8d4441bb0b706d78611f9b80c9897894e60317a068a439217109780d1199ad3'

def parse(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def ast(t):
 # centisecond precision, explicit carry
 x=round(t*100);h,x=divmod(x,360000);m,x=divmod(x,6000);s,cs=divmod(x,100)
 return f'{h}:{m:02d}:{s:02d}.{cs:02d}'
def srt(t):
 x=round(t*1000);h,x=divmod(x,3600000);m,x=divmod(x,60000);s,ms=divmod(x,1000)
 return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
header=(O/'网络出版物内容把关要点_前4页原声示例_大字幕.ass').read_text().split('Dialogue:')[0]
new=[];diff=[];meta=[]
for p in range(1,5):
 a=json.loads((W/f'page{p}_ctc_alignment.json').read_text());chars=a['chars'];cues=a['cues']
 # Accurate silence intervals for onset/offset acoustic checks, not text-duration guessing.
 log=subprocess.run(['ffmpeg','-hide_banner','-i',str(R/f'audio_att{p}.m4a'),'-af','silencedetect=noise=-35dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
 (W/f'page{p}_silencedetect.log').write_text(log)
 starts=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',log)]
 ends=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',log)]
 voiced=[]
 for j,c in enumerate(cues,1):
  g=[x for x in chars if x['cue']==j];s=g[0]['start'];e=g[-1]['end']
  # Boundary glyphs may be quiet; snap to adjoining measured speech onset/end only within a small acoustic neighborhood.
  prior=[x for x in ends if s-.28<=x<=s+.015]
  if c['text'].startswith('呃'):prior=[x for x in ends if s-.6<=x<=s+.015]
  if prior:s=min(s,max(prior))
  after=[x for x in starts if e-.03<=x<=e+.32]
  if after:e=max(e,min(after))
  voiced.append({'s':s,'e':e,'ctc_s':g[0]['start'],'ctc_e':g[-1]['end'],'first':g[0],'last':g[-1]})
 for j,(c,v) in enumerate(zip(cues,voiced)):
  s=max(0,v['s']-.035);nexts=voiced[j+1]['s']-.035 if j+1<len(voiced) else durations[p-1]
  gap=nexts-v['e']
  # Brief natural pauses retain cue continuously; longer pauses clear after 0.20s reading hold.
  e=nexts if 0<=gap<=.40 else min(v['e']+.20,nexts)
  e=min(e,durations[p-1]);assert e>s
  ns=round(s,2);ne=round(e,2)
  # Keep frame timing at centiseconds; no overlap on next cue.
  rec={'page':p,'cue':j+1,'start_local':ns,'end_local':ne,'start':round(offsets[p-1]+ns,3),'end':round(offsets[p-1]+ne,3),'text':c['text'], 'ctc_first':v['ctc_s'],'ctc_last':v['ctc_e'],'voice_start':v['s'],'voice_end':v['e'],'tail_hold':round(e-v['e'],3),'boundary_first_char':v['first'],'boundary_last_char':v['last']}
  new.append(rec)
  os,oe=parse(c['old_start']),parse(c['old_end'])
  diff.append({'page':p,'cue':j+1,'old_start':os,'old_end':oe,'new_start':ns,'new_end':ne,'delta_start':round(ns-os,3),'delta_end':round(ne-oe,3),'old_end_minus_spoken_end':round(oe-v['e'],3),'text':c['text']})
 meta.append({'page':p,'audio_page_pts':offsets[p-1],'video_duration':durations[p-1],'source_pcm_duration':a['duration_decoded'],'aligned_characters':len(chars),'cues':len(cues)})
(W/'corrected_cues.json').write_text(json.dumps(new,ensure_ascii=False,indent=2));(W/'cue_time_diff.json').write_text(json.dumps(diff,ensure_ascii=False,indent=2));(W/'page_timing.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
# TSV rather than a spreadsheet artifact; plain-text timing review table
lines=['page\tcue\told_start\told_end\tnew_start\tnew_end\tdelta_start\tdelta_end\ttext']
for d in diff:lines.append('\t'.join(str(d[k]) for k in ['page','cue','old_start','old_end','new_start','new_end','delta_start','delta_end','text']))
(W/'cue_time_diff.txt').write_text('\n'.join(lines))
base='网络出版物内容把关要点_前4页原声示例_字幕校时版'
(O/(base+'.ass')).write_text(header+''.join(f"Dialogue: 0,{ast(x['start'])},{ast(x['end'])},Default,,0,0,0,,{{\\pos(960,993)}}{x['text']}\n" for x in new))
(O/(base+'.srt')).write_text('\n'.join(f"{i}\n{srt(x['start'])} --> {srt(x['end'])}\n"+x['text'].replace(r'\N','\n')+'\n' for i,x in enumerate(new,1)))
print('Changed',sum(d['delta_start']!=0 or d['delta_end']!=0 for d in diff),'/',len(diff))
print('Old premature end > .15s',sum(d['old_end_minus_spoken_end']<-.15 for d in diff),'max early',min(d['old_end_minus_spoken_end'] for d in diff))
print('Start shifted >.15',sum(abs(d['delta_start'])>.15 for d in diff),'end shifted >.15',sum(abs(d['delta_end'])>.15 for d in diff))
print('Maximum start changes',sorted(diff,key=lambda d:abs(d['delta_start']),reverse=True)[:5])
# Sanity checks global monotonicity and no truncation of aligned speech.
for i,x in enumerate(new):
 assert x['end_local']>=x['ctc_last']-.011,(x['page'],x['cue'])
 if i+1<len(new):assert x['end']<=new[i+1]['start']+.011
# composite slides identical geometry/background as 72px version
for p in range(1,5):
 subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-i',str(R/f'slides_png/slide-{p}.png'),'-vf','scale=1632:918:flags=lanczos,pad=1920:1080:144:0:color=0x191D28','-frames:v','1',str(W/f'canvas{p}.png')],check=True)
ff='ffconcat version 1.0\n'
for p,d in enumerate(durations,1):ff+=f"file '{W}/canvas{p}.png'\noption framerate 30\nduration {d:.9f}\n"
ff+=f"file '{W}/canvas4.png'\noption framerate 30\n"
(W/'canvases.ffconcat').write_text(ff)
print('duration',sum(durations),'base',base)

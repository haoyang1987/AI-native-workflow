import json,subprocess
from pathlib import Path
root=Path(r'C:\Users\Administrator\koa_18149u01'); out={}
for name in ('greybox_A.mp4','greybox_B.mp4','greybox_spliced.mp4'):
 p=root/'r2_1'/'track2'/name
 q=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],capture_output=True,text=True,check=True)
 d=json.loads(q.stdout); v=next(s for s in d['streams'] if s.get('codec_type')=='video'); out[name]={'path':str(p),'bytes':p.stat().st_size,'width':v.get('width'),'height':v.get('height'),'r_frame_rate':v.get('r_frame_rate'),'avg_frame_rate':v.get('avg_frame_rate'),'nb_frames':int(v['nb_frames']) if v.get('nb_frames') else None,'duration_s':float(v.get('duration') or d['format'].get('duration')),'pix_fmt':v.get('pix_fmt'),'codec_name':v.get('codec_name'),'format_duration_s':float(d['format'].get('duration'))}
(root/'r2_1'/'qa'/'video_probe.json').write_text(json.dumps({'schema':'koa_r2_1_video_probe_v1','videos':out,'expected':{'A_frames':300,'B_frames':360,'spliced_frames':660,'fps':'30/1','resolution':'1280x720','spliced_duration_s':22.0}},indent=2)+'\n',encoding='utf-8'); print(json.dumps(out,indent=2))

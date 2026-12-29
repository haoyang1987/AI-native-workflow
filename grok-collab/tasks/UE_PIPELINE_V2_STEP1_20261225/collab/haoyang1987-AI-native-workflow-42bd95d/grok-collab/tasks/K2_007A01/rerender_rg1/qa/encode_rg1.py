import pathlib, json, hashlib, subprocess, sys
from PIL import Image, ImageChops
sys.stdout.reconfigure(encoding='utf-8')
W=pathlib.Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
SESSION='01a1cee6-5aa6-7d22-9cfb-79363352b744'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
frames=sorted((W/'out/frames').glob('*.png'))
assert [p.name for p in frames]==[f'{f:04d}.png' for f in range(1,481)]
records=[];max_rgb=0
for f,p in enumerate(frames,1):
    with Image.open(p) as im:
        assert im.size==(720,900),(p,im.size)
        im.load();r,g,b=im.convert('RGB').split()
        max_rgb=max(max_rgb,ImageChops.difference(r,g).getextrema()[1],ImageChops.difference(r,b).getextrema()[1])
    records.append({'frame':f,'time_s':(f-1)/30,'path':str(p),'sha256':sha(p)})
(W/'qa/frames_sha256.json').write_text(json.dumps({'session':SESSION,'frames':records},ensure_ascii=False,indent=2),encoding='utf-8')
(W/'qa/render_frame_integrity.json').write_text(json.dumps({'session':SESSION,'frame_count':len(frames),'frame_start':1,'frame_end':480,'resolution':[720,900],'all_images_loaded':True,'unique_sha256_count':len({r['sha256'] for r in records}),'max_render_pixel_channel_difference_8bit':max_rgb},ensure_ascii=False,indent=2),encoding='utf-8')
film=W/'out/K2_007A01_rg1_S01-S04.mp4'
assert not film.exists()
cmd=['ffmpeg','-v','warning','-n','-framerate','30','-start_number','1','-i',str(W/'out/frames/%04d.png'),'-map','0:v:0','-frames:v','480','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-an','-sn','-dn','-movflags','+faststart',str(film)]
with (W/'qa/encode_stderr.log').open('wb') as log:
    result=subprocess.run(cmd,stdout=subprocess.DEVNULL,stderr=log)
assert result.returncode==0,result.returncode
probe=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(film)],capture_output=True,check=True)
data=json.loads(probe.stdout)
(W/'qa/media_probe.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
(W/'qa/encode_record.json').write_text(json.dumps({'session':SESSION,'argv':cmd,'returncode':result.returncode,'film_sha256':sha(film),'input_frames_manifest':str(W/'qa/frames_sha256.json')},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'frames':len(frames),'max_rgb_difference':max_rgb,'film':str(film),'sha256':sha(film),'streams':[{k:v for k,v in stream.items() if k in ['codec_name','codec_type','width','height','avg_frame_rate','nb_frames','duration']} for stream in data['streams']]},ensure_ascii=False))

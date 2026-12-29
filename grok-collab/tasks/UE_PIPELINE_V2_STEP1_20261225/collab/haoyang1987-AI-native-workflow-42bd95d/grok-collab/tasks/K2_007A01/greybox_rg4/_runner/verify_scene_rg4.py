"""Independent RG4 semantic gate. Invoked by validate_rg4.ps1 with the run root."""
import csv, hashlib, json, subprocess, sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from PIL import Image

W=Path(sys.argv[1]); Q=W/'qa'
def read(p): return json.loads(Path(p).read_text('utf-8-sig'))
def q(n): return read(Q/n)
def sha(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def eq(a,b,label):
    if a!=b: raise ValueError(f'{label}: {str(a)[:150]} != {str(b)[:150]}')
def need(test,label):
    if not test: raise ValueError(label)
def rows(n):
    with (Q/n).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def picture(p):
    with Image.open(p) as im:
        im.load()
        need(max(b-a for a,b in im.convert('RGB').getextrema())>0,str(p))
locks=read(W/'INPUT_LOCKS_RG4.json'); ex=read(W/'EXIT_RG4.json')
for when in ('before','after'):
    a=q('input_locks_'+when+'.json'); b=q('base_sha_'+when+'.json')
    for k,v in locks.items(): eq(a[k]['sha256'],v['sha256'],k)
    for k in ('assembled','modules','reference'):
        eq(b[k]['sha256'],locks[k]['sha256'],k);eq(ex['base_sha_'+when][k],locks[k]['sha256'],k)
src=q('src_copy_sha_before.json')
eq(src[0]['copy_sha256'],locks['work_rg3']['sha256'],'RG3 source')
for row in src:
    eq(row['source_sha256'],row['copy_sha256'],row['path']);eq(sha(row['source']),row['copy_sha256'],row['source'])
    if row!=src[0]: eq(sha(row['path']),row['source_sha256'],row['path'])
eq(q('frozen_baseline.json'),q('frozen_current.json'),'frozen RG3 animation, pre-26s and handoff')
movie=W/'out/K2_007A01_v0_rg4_S07-S10.mp4'
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(movie)]))
eq(probe['streams'],q('ffprobe.json')['streams'],'ffprobe reproducibility');eq(len(probe['streams']),1,'stream count')
st=probe['streams'][0]
for k,v in dict(codec_name='h264',pix_fmt='yuv420p',width=720,height=900,nb_frames='745',start_pts=0).items(): eq(st[k],v,k)
eq(Fraction(st['avg_frame_rate']),30,'fps');eq(Fraction(st['r_frame_rate']),30,'fps')
eq(st['duration_ts']*Fraction(st['time_base']),Fraction(745,30),'stream duration')
frames=list(range(781,1526))
cam=q('camera_vs_l4.json'); cp=read(locks['l4_r3_camera_plan.json']['path']); c=cam['frames']
eq([r['frame'] for r in c],frames,'camera frames');eq([r['frame'] for a,r in zip(c,c[1:]) if a['object']!=r['object']],[1455],'camera cuts')
need(all(x['type']=='PERSP' for x in c),'perspective')
for p in cp['follow_path']+[shot[k] for shot in cp['shots'] for k in ('start','end','still')]:
    for k in ('object','type','location','rotation_euler_rad','lens_mm'): eq(c[p['frame']-781][k],p[k],'camera '+k)
sp=read(locks['l4_r3_squad_timeline_26-end.json']['path']); sq=q('squad_vs_l4.json')
eq([r['frame'] for r in sq['frames']],frames,'squad frames')
for r in sq['frames']:
    alive={m['object'] for m in sp['initial_members']}
    for e in sp['events']:
        if r['frame']>=e['ring_frame']: alive.difference_update(e['layout_members'])
    eq(set(r['members']),alive,'squad');eq(r['count'],len(alive),'count')
for e in sp['events']:
    for n in e['layout_members']:
        obs=next(r for r in sq['events'] if r['member']==n)
        eq((obs['ring_loss'],obs['down_visible']),(e['ring_frame'],e['down_frame']),n)
bp=read(locks['l4_r3_boss_cta_plan.json']['path']);boss=q('boss_cta_vs_l4.json')
eq([g['interval_s'] for g in boss['groups']],[g['interval_s'] for g in bp['actions']['groups']],'boss action times')
need(all(g['observed'] for g in boss['groups']) and all(boss[k]['observed'] for k in ('healing','last_impact','defeat','rider','logo','badges')),'boss/CTA')
for row,plan in zip(boss['healing']['samples'],bp['healing']['hp_readings'],strict=True):
    eq((row['frame'],int(row['text'])),(round(plan['time_s']*30)+1,plan['value']),'HP')
grey=q('grey_materials.json');eq((grey['image_texture_count'],grey['colored_material_count']),(0,0),'grey')
coll=rows('K2_007A01_rg4_collision_per_frame.csv'); cs=q('K2_007A01_rg4_collision_summary.json')
eq([int(r['frame']) for r in coll],frames,'BVH coverage')
need(all(int(r['hits'])==int(r['horde_wall_hits'])==0 and float(r['min_clearance_m'])>0 for r in coll),'per-frame clearance')
eq((cs['hits'],cs['horde_wall_hits'],cs['frames_checked']),(0,0,745),'BVH totals')
eq(min(float(r['min_clearance_m']) for r in coll),cs['minimum']['clearance_m'],'closest')
z=np.load(Q/'horde_instances.npz'); pos=z['xyz']; scales=z['scale']; firing=z['firing']; active=np.isfinite(pos[:,:,0]); ids=z['ids']; N=len(ids)
eq(list(z['frames']),frames,'instance frames'); eq(len(set(ids)),N,'stable IDs');eq(pos.shape,(745,N,3),'instance positions')
eq([int(r['horde_instances']) for r in coll],active.sum(axis=1).tolist(),'BVH instance coverage')
need(active[0].all() and not (active[1:] & ~active[:-1]).any(),'identity continuity')
per=rows('horde_per_frame.csv');eq([int(r['frame']) for r in per],frames,'horde frame totals')
eq([int(r['alive']) for r in per],active.sum(axis=1).tolist(),'visible counts')
rs=q('horde_rear_advance_stats.json'); ev=q('horde_front_elim_events.json'); hit_ids=set()
for e in ev['events']:
    i=e['id']; t=e['gone_frame']-781; shot=e['fire_frame']-781
    impact=e['hit_frame']-781
    need(0<=shot<=impact<t<745 and active[t-1,i] and not active[t,i] and firing[shot,e['shooter']-1],f'instance {i}: shot / disappearance')
    need(i not in hit_ids,'duplicate elimination'); hit_ids.add(i)
    need(scales[impact+1,i,2]<scales[impact,i,2] and scales[t-1,i,2]<scales[impact,i,2],f'instance {i}: collapse after hit')
eq(hit_ids,set(np.where(active[0] & ~active[-1])[0]),'all eliminated IDs');need(bool(hit_ids),'empty elimination data')
dx=np.diff(pos[:674,:,0],axis=0); ongoing=active[:673]&active[1:674]
rear=np.array(rs['rear_ids'],dtype=int)
need(rear.size>0 and active[:674,rear].all() and (dx[:,rear]>0).all(),'continuous rear advance')
need((dx[ongoing]>0).all(),'survivors retreated or stalled in combat')
eq(rs['combat_intervals'],673,'combat intervals')
gr=[]; toward=[]; reporters=rows('horde_per_object.csv')
eq([int(r['id']) for r in reporters],list(range(N)),'per-object CSV coverage')
for r in reporters:
    i=int(r['id']);t=int(r['frame_last_present'])-781
    need(active[t,i] and (t==744 or not active[t+1,i]),'per-object last frame')
    eq(float(r['x_at_last_m']),float(pos[t,i,0]),'per-object last position')
heroes=z['heroes']
for t in range(673):
    group=[int(n.split('_')[3])-1 for n in sq['frames'][t]['members']] or gr[-1]
    gr.append(group);a=pos[t,rear,:2];b=pos[t+1,rear,:2];delta=heroes[t,group,:2].mean(0)-a
    toward.append(np.sum((b-a)*delta,axis=1)/np.linalg.norm(delta,axis=1))
need(np.min(toward)>0,'rear movement projected toward actual hero positions')
eq(float(np.min(toward)),rs['rear_toward_heroes']['min_projected_m'],'minimum hero-directed advance')
for e in ev['visual_examples']:
    i=e['id'];t=e['gone_frame']-781
    need(i in hit_ids,'example identity');need(e['front_retreat_m']>0,'local front retreat')
    near=np.abs(pos[t-1,:,1]-pos[t-1,i,1])<=e['lane_halfwidth_m']
    front_before=np.nanmax(pos[t-1,near,0]);front_after=np.nanmax(pos[t,near,0])
    need(front_before>front_after and abs(front_before-pos[t-1,i,0])<0.0001,'example not a removed front leader')
need(bool(ev['visual_examples']) and bool(rs['visual_tracks']),'missing visual examples')
manifest=q('comparison_sources.json')
eq(manifest['sources']['RG4']['sha256'],sha(movie),'causal picture movie')
eq(manifest['sources']['RG3']['sha256'],locks['film_rg3']['sha256'],'comparison baseline')
eq(manifest['rear_tracks'],rs['visual_tracks'],'tracked plot identities')
for track in rs['visual_tracks']:
    i=track['id'];start,end=[f-781 for f in track['frames']]
    eq(track['advance_m'],float(pos[end,i,0]-pos[start,i,0]),'tracked visible distance')
for name,sig in manifest['sheets'].items():eq(sha(W/name),sig,name)
for lab,offset in [('RG4',781),('RG3',781),('reference',1)]:
    rec=manifest['sources'][lab]; fr=sorted(int(f) for f in rec['decoded_rgb24'])
    filt='select='+'+'.join('eq(n\\,%d)'%(f-offset) for f in fr)
    cmd=['ffmpeg','-v','error','-i',rec['path'],'-map','0:v:0','-an','-vf',filt,'-fps_mode','vfr','-pix_fmt','rgb24','-f','framehash','-hash','sha256','-']
    lines=subprocess.check_output(cmd).decode().splitlines()
    hashes=[line.split(',')[-1].strip() for line in lines if line.strip() and not line.startswith('#')]
    eq(hashes,[rec['decoded_rgb24'][str(f)] for f in fr],'decoded source pixels '+lab)
for name in ('front_elim_visual.png','rear_advance_visual.png','keyframe_contact.png'): picture(Q/name)
for name in ('S07','S08','S09','S10','overview'): picture(W/f'out/K2_007A01_rg4_top_{name}.png')
for r in q('camera_comparison.json')['shots']: picture(W/r['comparison'])
eq([r['shot'] for r in q('camera_comparison.json')['shots']],['S07','S08','S09','S10'],'shot comparisons')
pb=q('g5_playback.json')
need(all(pb[k] is True for k in ('performed','visible','muted','no_skip')) and pb['player']=='ffplay' and pb['speed']==1 and pb['decoded_frames']==745 and pb['wall_clock_sec']>=745/30,'visible playback')
eq(pb['film_sha256'],sha(movie),'playback film');need(len(pb['screenshots'])>=2,'playback screenshots')
for r in pb['screenshots']: need(r['visible'],str(r));picture(r['path'])
review=q('greybox_review.json')
for k in ('silent_playback','small_screen','keyframe_contact','front_elimination','rear_advance'): eq(review[k]['result'],'PASS',k)
eq(review['film_sha256'],sha(movie),'review film')
print('RG4 semantic checks passed')

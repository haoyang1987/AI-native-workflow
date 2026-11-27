"""Independent semantic checks, shared by the pre-encode gate and EXIT validation."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path
import numpy as np

W = Path(sys.argv[1]).resolve()
Q = W / 'qa'
final = sys.argv[2] == 'final'
def read(p):
    return Path(p).read_text(encoding='utf-8-sig')
def load(p):
    return json.loads(read(p))
def q(name):
    return load(Q / name)
def sha(p):
    with Path(p).open('rb') as fp:
        return hashlib.file_digest(fp, 'sha256').hexdigest()
def rows(p):
    with p.open(encoding='utf-8-sig', newline='') as fp:
        return list(csv.DictReader(fp))
def equal_frames(r):
    assert [int(v['frame']) for v in r] == list(range(781,1526))

locks=load(W/'INPUT_LOCKS_RG5.json')
r4=Path(locks['work_rg4']['path']).parents[1]
for when in (['before','after'] if final else ['before']):
    rec=q('input_locks_'+when+'.json')
    assert {k for k in locks if k!='note'}=={r['key'] for r in rec}
    for r in rec:
        assert r['sha256']==sha(r['path'])==locks[r['key']]['sha256']
    base=q('base_sha_'+when+'.json')
    assert all(base[k]==locks[k]['sha256'] for k in ('assembled','modules','reference'))
copies=q('src_copy_sha_before.json')
assert copies[0]['copy_sha256']==locks['work_rg4']['sha256']
assert all(c['source_sha256']==c['copy_sha256']==sha(c['source']) for c in copies)
assert all(sha(c['copy'])==c['source_sha256'] for c in copies[1:])
for name in ('camera_vs_l4','squad_vs_l4','boss_cta_vs_l4'):
    assert q(name+'.json')==load(r4/'qa'/(name+'.json')), name
cam=q('camera_vs_l4.json')
equal_frames(cam['frames'])
assert cam['cuts']==[1455] and cam['handoff_location_delta']==[0]*3
assert all(x['type']=='PERSP' for x in cam['frames'])
squad=q('squad_vs_l4.json')['frames']
equal_frames(squad)
assert list(dict.fromkeys(r['count'] for r in squad))==[7,5,2,0]
assert q('frozen_current.json')==q('frozen_baseline.json')
mat=q('grey_materials.json')
assert mat['image_texture_count']==mat['colored_material_count']==0
coll=q('K2_007A01_rg5_collision_summary.json')
cr=rows(Q/'K2_007A01_rg5_collision_per_frame.csv')
equal_frames(cr)
assert coll['frames_checked']==745 and coll['hits']==coll['horde_wall_hits']==0
assert all(int(r['hits'])==int(r['horde_wall_hits'])==0 and float(r['min_clearance_m'])>0 for r in cr)
old=np.load(r4/'qa/horde_instances.npz')
new=np.load(Q/'horde_instances.npz')
p=new['xyz']; p0=old['xyz']; visible=np.isfinite(p[:,:,0])
scale=new['scale']; firing=new['firing']
assert p.shape==p0.shape and np.array_equal(p[0],p0[0])
assert np.array_equal(visible,np.isfinite(p0[:,:,0]))
assert np.array_equal(scale,old['scale'],equal_nan=True)
assert np.array_equal(new['heroes'],old['heroes']) and np.array_equal(new['camera'],old['camera'])
assert np.array_equal(firing,old['firing'])
assert all(int(r['horde_instances'])==n for r,n in zip(cr,visible.sum(axis=1)))
h=new['heroes']; planes=[]
for k,r in enumerate(squad):
    if r['members']:
        group=[int(n.split('_')[3])-1 for n in r['members']]
        last=h[k,group,0].min()
    planes.append(last)
over=p[:,:,0]-np.array(planes)[:,None]
assert np.nanmax(over)<=0
fr=rows(Q/'horde_per_frame.csv')
equal_frames(fr)
ob=rows(Q/'horde_per_object.csv')
assert len(ob)==p.shape[1] and {int(r['id']) for r in ob}==set(range(p.shape[1]))
assert all(int(r['overtakes'])==0 for r in ob+fr)
stats=q('horde_no_overtake_stats.json')
assert stats['frames']==745 and stats['violations']==0 and stats['object_frames']==int(visible.sum())
assert abs(stats['min_gap_m']+np.nanmax(over))<1e-5
dx=np.diff(p[:674,:,0],axis=0)
survivors=visible[673]
assert np.nanmin(dx)>=0 and np.min(dx[:,survivors])>0
rear=q('horde_rear_advance_stats.json')
assert rear['combat_intervals']==673 and rear['rear_toward_heroes']['zero_or_reverse']==0 and rear['visual_tracks']
elim=q('horde_front_elim_events.json')
assert len(elim['events'])==p.shape[1]-int(survivors.sum())
for e in elim['events']:
    i=e['id'];t=e['gone_frame']-781;u=e['fire_frame']-781
    assert firing[u,e['shooter']-1] and visible[t-1,i] and not visible[t,i]
    assert scale[t-1,i,2]<0.15*scale[u,i,2]
assert any(e['front_retreat_m']>0 and e['direct_trace'] for e in elim['visual_examples'])
enc=q('horde_encircle_review.json')
assert enc['result']=='PASS' and len(enc['shots'])==4 and enc['visual_observations']
for r in enc['samples']:
    assert all(r[n]>=0 and r[n+'_nearest_m']>0 for n in ('front','left','right'))
assert {r['shot'] for r in enc['samples']}=={'S07','S08','S09','S10'}
assert enc['samples']==q('encircle_measured.json')['samples']
assert stats['body_vs_standing_mean']['object_frames']==0
for f in (1051,1261,1454):
    r=next(s for s in enc['samples'] if s['frame']==f)
    assert all(r[n+'_nearest_m']<r['rg4'][n+'_nearest_m'] for n in ('front','left','right'))
for path in enc['evidence']:
    assert (W/path).stat().st_size>0
if final:
    ex=load(W/'EXIT_RG5.json')
    paths={Path(e['path']).resolve() for e in ex['evidence']}
    assert all((W/f).resolve() in paths for f in enc['evidence'])
    film=W/'out/K2_007A01_v0_rg5_S07-S10.mp4'
    report=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',film]))
    assert report==q('ffprobe.json') and len(report['streams'])==1
    v=report['streams'][0]
    assert (v['codec_name'],v['pix_fmt'],v['width'],v['height'],v['nb_frames'])==('h264','yuv420p',720,900,'745')
    assert v['r_frame_rate']==v['avg_frame_rate']=='30/1' and float(v['start_time'])==0
    from fractions import Fraction
    assert int(v['duration_ts'])*Fraction(v['time_base'])==Fraction(745,30)
    pb=q('g5_playback.json')
    assert pb['visible'] and pb['muted'] and pb['performed'] and pb['no_skip']
    assert pb['wall_clock_sec']>=745/30 and pb['speed']==1 and pb['decoded_frames']==745 and pb['film_sha256']==sha(film)
    assert pb['player']=='ffplay' and all(s['visible'] and Path(s['path']).resolve() in paths for s in pb['screenshots']) and len(pb['screenshots'])>=2
    review=q('greybox_review.json')
    assert all(review[k]['result']=='PASS' and review[k]['observation'] for k in ('silent_playback','small_screen','keyframe_contact'))
    assert all((W/'out'/('K2_007A01_rg5_top_'+n+'.png')).resolve() in paths for n in ('S07','S08','S09','S10','overview'))
print('PASS', 'final' if final else 'pre-encode')

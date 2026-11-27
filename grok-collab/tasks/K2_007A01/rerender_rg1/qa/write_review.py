import json,pathlib,csv,hashlib,sys
sys.stdout.reconfigure(encoding='utf-8')
W=pathlib.Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
def read(p):return json.loads((W/p).read_text(encoding='utf-8'))
def ref(p):
    q=W/p
    return {'path':str(q),'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
col=read('qa/K2_007A01_rg1_collision_summary.json');cam=read('qa/camera_vs_l3.json')
sq=read('qa/squad_vs_l3.json');pb=read('qa/g5_playback.json');mat=read('qa/material_checks.json');probe=read('qa/media_probe.json')
assert col['frames_checked']==480 and col['hits']==col['horde_wall_hits']==0
assert cam['max_location_delta_m']<1e-5 and cam['max_rotation_delta_deg']<1e-4 and cam['max_lens_delta_mm']<1e-5
assert sq['match'] and sq['max_count_this_segment']==4
assert pb['silent_playback']['performed'] and pb['wall_clock_sec']>=16 and pb['dropped_frames_reported']==0
assert mat['image_texture_nodes']==mat['non_grayscale_materials']==0
assert len(probe['streams'])==1 and probe['streams'][0]['codec_name']=='h264'
with (W/'qa/K2_007A01_rg1_collision_per_frame.csv').open(encoding='utf-8',newline='') as f:rows={int(r['frame']):r for r in csv.DictReader(f)}
table=[]
for f in [1,20,21,61,121,181,241,301,361,410,411,480]:
    table.append({'frame':f,'time_s':(f-1)/30,'evaluated_squad_count':int(rows[f]['squad_count']),'image':ref(f'out/frames/{f:04d}.png'),
                  'visual_note':'门板占位锚点短暂遮住部分队员，人数以求值对象核验并结合相邻帧判断。' if f in [20,410] else '小队和道路方向可辨；保持真实实渲画面。'})
record={
 'session':'01a1cee6-5aa6-7d22-9cfb-79363352b744','stage':'RG1','hard_checks_passed':True,'visual_review_completed':True,
 'review_scope':'主任务查看四个分镜预览、小屏图、同期并排抽样和G5首尾截图；协作审阅逐张检查四个最终并排图、五张俯视图和关键帧联系表。完整可见实时回放通过独立ffplay脚本真实执行，非把静帧或解码当成回放。',
 'silent':{'audio_streams':0,'live_playback':ref('qa/g5_playback.json'),'performed':True,'wall_clock_sec':pb['wall_clock_sec'],'muted':True,'speed':1.0,'skipping':False,'dropped_frames_reported':0},
 'small_screen':{'image':ref('qa/small_screen.png'),'cell_resolution':[360,450],'reviewed':True,'findings':['道路方向、两侧护栏、小队人数和密集尸潮前沿可辨。','远处实例成为密集细点，不能据此逐个辨认或宣称屏内数量。','门、武器文字偏淡，只按L2占位锚点使用。']},
 'keyframe_contact_sheet':ref('qa/contact_sheet.png'),'keyframe_contact_table':table,
 'camera_vs_l3':ref('qa/camera_vs_l3.json'),'squad_vs_l3':ref('qa/squad_vs_l3.json'),
 'material_checks':mat,
 'horde':{'movement_evidence':ref('qa/horde_motion_samples.json'),'findings':['全宽尸潮持续抵近小队，前沿有凹凸和零散前出个体。','远处未再读出规则行列；独立位置、朝向及步幅相位使分布错开。','C18没有可复用走路动作；实际使用位移与轻微起伏，近端缩小回收并从远端重新进入。'],'total_instances':4441,'minimum_horizontal_span_ratio':col['min_horde_width_ratio'],'horizontal_span_definition':'实例最外侧横向跨度除以道路宽度，不等同于道路不透明像素占比。','closest_squad_capsule_gap_m_range':col['closest_squad_horde_gap_m_range']},
 'facts':['最终影片是720×900、30fps、480帧、16.000秒的无音轨H.264。','逐帧碰撞命中和尸潮实体命中均为0；最低净空数是保守证明下界。','路外高块状街区轮廓已去除，左侧仍有少量低矮路缘线条。','第20和410帧的非实体门板锚点短暂遮挡部分队员。'],
 'hypotheses':['尸潮200–380是参考数量假设，不代表本轮4,441个实例的屏内可见数。','31.8mm、45度、离道路8.8m是可行单目反推解，不宣称原片真实相机内参。'],
 'unverified':['Jarvis及后续人工QC尚未进行。','S03略远、S06略近是L3留存软注；S06不在本轮，未重新验证。'],
 'shot_comparisons':[ref(f'out/compare/K2_007A01_rg1_S0{i}_sidebyside.png') for i in range(1,5)]
}
(W/'qa/greybox_review.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'review_written':True,'keyframes':len(table),'silent_playback_performed':True},ensure_ascii=False))

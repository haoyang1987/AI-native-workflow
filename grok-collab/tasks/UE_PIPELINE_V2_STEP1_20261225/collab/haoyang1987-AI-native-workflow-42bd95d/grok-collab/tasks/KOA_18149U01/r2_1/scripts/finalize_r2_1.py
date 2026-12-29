import csv,json,math
from pathlib import Path
root=Path(r'C:\Users\Administrator\koa_18149u01'); qa=root/'r2_1'/'qa'; logs=root/'r2_1'/'logs'
rows=list(csv.DictReader((qa/'collision_frame_report.csv').open(encoding='utf-8')))
fields=['segment','frame','time_s','hits','min_clearance_m','tight','floor_penetrations','min_clearance_actor','min_clearance_obstacle']
with (qa/'r2_1_collision_check_track2.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
 for r in rows: w.writerow({k:r[k] for k in fields})
paths=json.loads((qa/'paths.json').read_text(encoding='utf-8'))['paths']
segments={}; total_hits=total_tight=total_floor=0; disp={}
for seg in ('A','B'):
 sr=[r for r in rows if r['segment']==seg]; m=min(sr,key=lambda r:float(r['min_clearance_m']))
 hits=sum(int(r['hits']) for r in sr); tight=sum(int(r['tight']) for r in sr); floor=sum(int(r['floor_penetrations']) for r in sr)
 total_hits+=hits;total_tight+=tight;total_floor+=floor
 segments[seg]={'frames':len(sr),'total_hits':hits,'tight_frames':tight,'floor_penetrations':floor,'min_clearance_m':float(m['min_clearance_m']),'min_clearance_actor':m['min_clearance_actor'],'min_clearance_obstacle':m['min_clearance_obstacle'],'min_clearance_frame':int(m['frame'])}
 pts=paths[f'track2_{seg}']['hero']; length=sum(math.hypot(b[1]-a[1],b[2]-a[2]) for a,b in zip(pts,pts[1:])); straight=math.hypot(pts[-1][1]-pts[0][1],pts[-1][2]-pts[0][2]); disp[seg]={'cumulative_horizontal_path_m':length,'first_last_straight_m':straight,'first_point_world':[pts[0][1],pts[0][2],0.1],'last_point_world':[pts[-1][1],pts[-1][2],0.1],'meets_8m':length>=8.0}
summary={'schema':'koa_r2_1_collision_summary_v1','track':'track2','segments':segments,'total_hits':total_hits,'tight_frames':total_tight,'floor_penetrations':total_floor,'displacement':disp,'hard_gate_pass':(total_hits==0 and total_tight==0 and total_floor==0 and all(v['meets_8m'] for v in disp.values()))}
(qa/'r2_1_collision_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
lines=[]
for seg,d in disp.items(): lines.append(f'{seg}: cumulative_horizontal_path_m={d["cumulative_horizontal_path_m"]:.6f} first_last_straight_m={d["first_last_straight_m"]:.6f} meets_8m={int(d["meets_8m"])}')
(logs/'hero_displacement.log').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2,ensure_ascii=False))

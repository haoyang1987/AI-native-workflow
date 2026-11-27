# 在已复制的 r2 out/ 上做 r3 修正：补 seg_idx、覆盖创意偏移、按看片改关键段、消除重叠。不回写 p2r2run。
import os,glob,csv,copy
from collections import defaultdict
from common import *

log_rows=[]
def note(m,kind,msg):
    log_rows.append(dict(material_id=m,kind=kind,detail=msg)); log(f'fix {m} {kind}: {msg}')

# load segs
files={}
segs={}
for f in sorted(glob.glob(P('out','seg_*.json'))):
    data=jload(f,[])
    files[f]=data
    for o in data:
        segs[o['material_id']]=o

# 1) backfill missing seg_idx 1..n in time order (r2 b05 漏字段)
for m,o in segs.items():
    ss=o['segments']
    ss.sort(key=lambda s:(float(s['start_s']),float(s.get('end_s') or 0)))
    filled=0
    for i,s in enumerate(ss,1):
        if s.get('seg_idx') in (None,''):
            s['seg_idx']=i; filled+=1
        else:
            try: s['seg_idx']=int(s['seg_idx'])
            except Exception: s['seg_idx']=i; filled+=1
    # re-number if not 1..n after fill
    if [s['seg_idx'] for s in ss]!=list(range(1,len(ss)+1)):
        for i,s in enumerate(ss,1): s['seg_idx']=i
        filled+=1
    if filled: note(m,'seg_idx',f'补齐或重排为 1..{len(ss)}')

# 2) 偏移校准：跟随段按 (新offset-旧offset) 平移
BG=jload(P('fh','basegroups.json'),{'follow':{}})
# r2 实际用过的偏移（创意未覆盖前）
OLD={'KOA_16680B02':2.0,'KOA_16680D06':3.5,'KOA_13022Z02':16.0}
for m,new in [(k,BG['follow'][k]['offset_s']) for k in OLD if k in BG.get('follow',{})]:
    old=OLD[m]; delta=new-old
    if abs(delta)<1e-9: continue
    ss=segs[m]['segments']; shifted=0
    # 只平移 inherit=沿用基准 的段；若平移后与「新增切分」重叠，新增段让路或并入
    inh=[s for s in ss if s.get('inherit')=='沿用基准']
    neu=[s for s in ss if s.get('inherit')!='沿用基准']
    for s in inh:
        s['start_s']=round(float(s['start_s'])+delta,3)
        s['end_s']=round(float(s['end_s'])+delta,3)
        shifted+=1
        s['note']=(s.get('note') or '')+f'；r3偏移校准 {old}→{new}'
    # 若新增段落在平移后的继承区间内，视为旧偏移造成的接缝，删掉被覆盖的接缝段（如 Z02 14.5–16.0）
    kept=[]
    for s in neu:
        a,b=float(s['start_s']),float(s['end_s'])
        covered=any(float(t['start_s'])-1e-6<=a and b<=float(t['end_s'])+0.6 for t in inh)
        if covered and s.get('inherit')=='新增切分':
            note(m,'offset_drop_seam',f'删除被校准后继承段覆盖的新增接缝 {a}-{b}')
            continue
        kept.append(s)
    segs[m]['segments']=sorted(kept+inh,key=lambda s:(float(s['start_s']),float(s['end_s'])))
    for i,s in enumerate(segs[m]['segments'],1): s['seg_idx']=i
    note(m,'offset',f'继承段平移 {old}→{new}（Δ{delta:+}），移动{shifted}段')

def set_seg(s,**kw):
    s.update(kw); return s

def rnum(o):
    o['segments'].sort(key=lambda s:(float(s['start_s']),float(s['end_s'])))
    for i,s in enumerate(o['segments'],1): s['seg_idx']=i

# 3) 15758D08：保留前 4 段（0–21.5，创意确认对）；21.5 后按看片重切，不再套 A01
D08=segs['KOA_15758D08']
head=[s for s in D08['segments'] if float(s['end_s'])<=21.5+1e-6]
# keep only up to 21.5
head=[s for s in D08['segments'] if float(s['start_s'])<21.5-1e-6]
for s in head:
    if float(s['end_s'])>21.5: s['end_s']=21.5
# creative replacement after 21.5
tmpl=copy.deepcopy(head[-1]) if head else D08['segments'][0]
def newseg(start,end,summary,cause,action,result,func,sub,cf,real,note_):
    s=copy.deepcopy(tmpl)
    s.update(dict(start_s=start,end_s=end,summary=summary,cause=cause,action=action,result=result,
        result_basis='画面',func_label=func,func_label_2='',sub_action=sub,sub_action_other='',
        sub_emotion=s.get('sub_emotion') or '紧张',sub_realplay=real,conflict_feedback=cf,
        inherit='新增切分',edit_op='拆分',edit_reason='r3按创意看片重切，不再沿用A01',
        ts_estimated='否',complete='是',incomplete_reason='',repeat_group='',repeat_count=1,
        note=note_,finger_guide='否',first_frame_text='否'))
    return s
tail=[
    newseg(21.5,28.5,'红方两翼包抄交战','硬切到新战场','红方两翼包抄并交战','双方持续交战，箭头为系统UI自动出现','冲突','战斗','危机逼近','伪实机','r3看片：21.5–28.5应并为一段；箭头不是划线'),
    newseg(28.5,31.0,'2D大地图英雄行军','切到战略地图','2D大地图上英雄行军','英雄LEONIDAS沿地图行军','节奏','其他','无','2D动画','r3看片：28.5起是2D大地图，不是划线'),
    newseg(31.0,44.0,'蓝军推进并包抄全歼红方','沿箭头推进','蓝军沿箭头推进并包抄','约38s包抄后全歼红方','冲突','战斗','危机逼近','伪实机','r3看片：箭头为UI特效，全片无手势划线'),
    newseg(44.0,54.0,'新敌军包抄后蓝方箭雨反杀','新敌军包抄','新敌军包抄击退蓝军后蓝方箭雨反杀','48.5s起蓝方箭雨反杀并击退敌军','冲突','战斗','危机逼近','伪实机','r3看片：44–54 一段，48.5s起箭雨反杀'),
    newseg(54.0,57.0,'2D大地图XERXES行军','切回战略地图','2D大地图上英雄行军','英雄XERXES沿地图行军','节奏','其他','无','2D动画','r3看片：54–57是2D大地图，画面没有「防线截断」'),
]
D08['segments']=head+tail; rnum(D08)
note('KOA_15758D08','watch','保留0–21.5四段；21.5后按看片改为5段，去掉沿用A01的错位段')

# 4) 14881B03：恢复 P2 九段边界，按看片改写 8.2s 后动作
B03=segs['KOA_14881B03']
# use current first segment text as style; rebuild 9 segs from P2 times + creative descriptions
def b03seg(start,end,summary,cause,action,result,func,sub,cf,inh,edit,reason,note_):
    s=copy.deepcopy(B03['segments'][0])
    s.update(dict(start_s=start,end_s=end,summary=summary,cause=cause,action=action,result=result,
        result_basis='画面',func_label=func,func_label_2='',sub_action=sub,sub_action_other='',
        inherit=inh,edit_op=edit,edit_reason=reason,ts_estimated='否',complete='是',
        incomplete_reason='',repeat_group='',repeat_count=1,note=note_,first_frame_text='否'))
    return s
B03['segments']=[
    b03seg(0.0,1.5,'点击后蓝军过桥','战前集结','点击下令','蓝军开始过桥','玩法','点击','无','沿用基准','保留','P2边界经看片确认','r3恢复P2九段'),
    b03seg(1.5,3.8,'两支蓝军逼近城门','过桥后分兵','蓝军分路逼近城门','两支蓝军逼近城门','冲突','战斗','危机逼近','沿用基准','保留','P2边界经看片确认','r3恢复P2九段；不写划线（未见手势）'),
    b03seg(3.8,8.2,'与守军交战','兵临城下','蓝军与守军交战','敌军受击、数量下降','冲突','战斗','危机逼近','沿用基准','保留','P2边界经看片确认','r3恢复P2九段'),
    b03seg(8.2,13.5,'召唤弩炮攻击城墙','需要攻城火力','点选召唤弩炮并开火','弩炮射出火焰巨矛，城墙爆炸且敌军减少','玩法','选择','数字成长','沿用基准','拆分','看片：8.2–13.5弩炮','r3看片：画面是火焰巨矛，没有能量束'),
    b03seg(13.5,18.2,'召唤投石机','需要更强攻城','点选召唤投石机并轰击','投石机投入作战','玩法','选择','数字成长','沿用基准','拆分','看片：13.5–18.5投石机','r3看片：投石机在13.5已出现'),
    b03seg(18.2,23.5,'援军抵达','持续攻城','援军加入进攻','援军抵达并压制残余敌军','反馈','战斗','危机逼近','沿用基准','拆分','看片：18.5–23援军','r3看片：此段是援军，不是能量束'),
    b03seg(23.5,30.2,'外墙碎裂并核心爆炸','攻势扩大','持续轰击城防','外墙碎裂、核心爆炸','冲突','战斗','危机逼近','沿用基准','保留','看片：外墙碎裂→核心爆炸','r3看片：不是「再召唤投石机」'),
    b03seg(30.2,37.5,'33s再召唤一次后敌军全灭','残敌未清','约33s再次召唤并轰击','敌军全灭','反馈','战斗','危机逼近','沿用基准','保留','看片：33s再召唤一次','r3看片：投石机早在13.5已出现过'),
    b03seg(37.5,41.0,'结算与战损','战斗结束','查看结算界面','结算界面显示双方战损','CTA','其他','无','新增切分','保留','片尾结算','r3恢复P2九段'),
]
# sub_action 其他 for last needs sub_action_other
B03['segments'][-1]['sub_action']='其他'; B03['segments'][-1]['sub_action_other']='结算'
B03['segments'][1]['sub_action']='战斗'
rnum(B03)
note('KOA_14881B03','watch','恢复P2的9段边界；8.2后按弩炮/投石机/援军拆开，去掉能量束误写')

# 5) 14799B04 #3 #5 实机录屏 → 伪实机
for s in segs['KOA_14799B04']['segments']:
    if s['seg_idx'] in (3,5) or (abs(float(s['start_s'])-8.0)<0.05) or (abs(float(s['start_s'])-22.2)<0.05):
        if s.get('sub_realplay')=='实机录屏':
            s['sub_realplay']='伪实机'
            s['note']=(s.get('note') or '')+'；r3看片：无交互UI、电影化摇臂，不得标实机录屏'
            note('KOA_14799B04','R4',f"#{s['seg_idx']} 实机录屏→伪实机")
rnum(segs['KOA_14799B04'])

# 6) 14849G01 合并 #7#8，同构计 7
G=segs['KOA_14849G01']
ss=G['segments']
# identify last two
ss.sort(key=lambda s:float(s['start_s']))
if len(ss)>=8:
    a,b=ss[-2],ss[-1]
    a['end_s']=b['end_s']
    a['action']='展示同一只Rex Draugr的赤膊与重甲两形态'
    a['result']='同一只怪物完成形态切换展示'
    a['summary']='同一只怪物两种形态'
    a['edit_op']='合并'; a['edit_reason']='r3看片：#7赤膊与#8重甲是同一只'
    a['note']=(a.get('note') or '')+'；r3：同构组计7，不是8'
    a['repeat_count']=7
    ss=ss[:-1]
    # if they were in a repeat group, set all units to 7
    groups=[s for s in ss if s.get('repeat_group')]
    # treat first 7 remaining creature units
    # assign repeat_group R1 to the 7 units if they look like a sequence
    units=ss  # 7 items after merge if originally 8 units
    if len(units)==7:
        for s in units:
            s['repeat_group']='R1'; s['repeat_count']=7
    G['segments']=units; rnum(G)
    note('KOA_14849G01','R2','合并同一只怪物的两种形态，repeat_count=7')

# 7) 15512G33 重叠：#9 end → 17.5
for s in segs['KOA_15512G33']['segments']:
    if abs(float(s['start_s'])-15.5)<0.05 and float(s['end_s'])>17.5:
        s['end_s']=17.5; s['note']=(s.get('note') or '')+'；r3：消除与下一段 17.5–20 的重叠'
        note('KOA_15512G33','overlap','#9 end_s 15.5–18.5 改为 15.5–17.5')
rnum(segs['KOA_15512G33'])

# 8) 已知 R1 误写
# 14304D10: 对齐 A01 已看对的 6 段，保留可能的片尾 CTA
A01=segs['KOA_14304A01']['segments']
D10=segs['KOA_14304D10']
cta=[s for s in D10['segments'] if s.get('func_label')=='CTA' or float(s['start_s'])>=32.9]
new=[]
for s in A01:
    t=copy.deepcopy(s)
    t['inherit']='沿用基准'
    t['note']=(t.get('note') or '')+'；r3：D10与A01同底片，只加羊皮纸滤镜和新旁白；描述改从A01，不采信旁白（倍增门/增益环）'
    new.append(t)
for s in cta:
    s=copy.deepcopy(s); s['inherit']='新增切分'; new.append(s)
D10['segments']=new; rnum(D10)
note('KOA_14304D10','R1','段描述改从已看对的A01对齐，去掉倍增门/增益环')

# 16680D06 #8 X10
for s in segs['KOA_16680D06']['segments']:
    if 'X10' in (s.get('action') or '')+ (s.get('result') or '') or (abs(float(s['start_s'])-19.0)<0.05 and abs(float(s['end_s'])-25.0)<0.05):
        s['result']='待看片：字幕称X10大幅增长，看片确认人数没有大幅增长'
        s['result_basis']='待看片'
        s['action']='方阵穿过标有X10的区域并冲向红军'
        s['note']=(s.get('note') or '')+'；r3看片/trial5：不得把X10字幕写成画面人数大幅增长'
        note('KOA_16680D06','R1','#8 人数大幅增长改为待看片')
rnum(segs['KOA_16680D06'])

# 13022A01 #5 不是划线
for s in segs['KOA_13022A01']['segments']:
    if abs(float(s['start_s'])-26.5)<0.05:
        s['action']='点选剑指令后红方正面冲锋'
        s['result']='红方部队按指令发起冲锋'
        s['sub_action']='选择'
        s['note']=(s.get('note') or '')+'；r3看片：不是手势划线，是点剑指令后正面冲锋（P2已指出）'
        note('KOA_13022A01','C','#5 划线改为点剑指令后正面冲锋')
rnum(segs['KOA_13022A01'])
# Z02 对应段（校准后应在 41.0–48.0 一带）不要写成与 A01 矛盾的「划线」或错误盾墙；按看片该段应对齐 A01 修正后的动作
for s in segs['KOA_13022Z02']['segments']:
    a,b=float(s['start_s']),float(s['end_s'])
    if 40.0<=a<=43.0 and 46.0<=b<=50.0:
        s['action']='点选剑指令后红方正面冲锋'
        s['result']='红方部队按指令发起冲锋'
        s['sub_action']='选择'
        s['note']=(s.get('note') or '')+'；r3：偏移改14.5后与A01对应段对齐，不再写与A01矛盾的「盾墙挡骑兵」/划线'
        note('KOA_13022Z02','offset+C',f'#{s.get("seg_idx")} {a}-{b} 与A01修正后的冲锋段对齐')
rnum(segs['KOA_13022Z02'])

# 14878D05 #8 不是雪地开城门
for s in segs['KOA_14878D05']['segments']:
    if abs(float(s['start_s'])-34.5)<0.05:
        s['action']='引导城外方阵直接冲锋'
        s['result']='红蓝方阵在草地上碰撞'
        s['note']=(s.get('note') or '')+'；r3看片：是草地不是雪地，没有开城门'
        note('KOA_14878D05','C','#8 雪地开城门改为草地城外方阵冲锋')
rnum(segs['KOA_14878D05'])
# 14878D06 #1
for s in segs['KOA_14878D06']['segments']:
    if abs(float(s['start_s'])-0.0)<0.05:
        s['action']='拖拽生成农田'
        s['result']='农田在指定位置生成'
        s['note']=(s.get('note') or '')+'；r3看片：是拖拽生成农田，没有拖入资源区，也没有要塞扩大'
        note('KOA_14878D06','C','#1 改为拖拽生成农田')
rnum(segs['KOA_14878D06'])

# 9) 其余重叠：前一段 end_s 收到后一段 start_s
for m,o in segs.items():
    ss=sorted(o['segments'],key=lambda s:(float(s['start_s']),float(s['end_s'])))
    for i in range(len(ss)-1):
        if float(ss[i]['end_s'])>float(ss[i+1]['start_s'])+1e-6:
            old=ss[i]['end_s']
            ss[i]['end_s']=ss[i+1]['start_s']
            ss[i]['note']=(ss[i].get('note') or '')+f'；r3：消除重叠，end {old}→{ss[i]["end_s"]}'
            note(m,'overlap',f'#{ss[i].get("seg_idx")} end {old}→{ss[i]["end_s"]}')
    o['segments']=ss; rnum(o)

# write back out json
for f,data in files.items():
    jdump(data,f)
# log
cols=['material_id','kind','detail']
import csv as _csv
os.makedirs(P('p2r3out'),exist_ok=True)
w=_csv.DictWriter(open(P('p2r3out','r3_fix_log.csv'),'w',newline='',encoding='utf-8'),fieldnames=cols)
w.writeheader(); w.writerows(log_rows)
log(f'apply_fixes {len(log_rows)} 条')

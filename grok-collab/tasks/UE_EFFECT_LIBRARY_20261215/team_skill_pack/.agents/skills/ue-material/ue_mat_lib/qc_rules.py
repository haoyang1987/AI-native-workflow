"""Evaluate normalized per-frame measurements. Unknown evidence never passes.

从 UE 流程自动检查工具的判定模块原样抽离：判定逻辑未改，只把问题清单从固定文件改为内置副本（可用外部清单覆盖）。
"""
import re
import statistics as st


UNKNOWN='数据不足'


# 问题清单（脚本检查项）内置副本，来源：UE 素材历史问题清单 2026-12-25 首版。
# 只收录「怎么查」含“脚本”的条目和 Q03；Q13、Q17、Q25–Q27 只由 AI 看片判断，不在这里。
# 可用 --questions 指定外部问题清单 Markdown 覆盖，便于清单更新后不改代码。
BUILTIN_QUESTIONS = {
    'Q01': ('敌我双方同步前后移动', '未中弹敌人倒退帧 0；我方不随敌方一起倒退'),
    'Q02': ('敌人站桩不动', '每段在原片 ±20% 内'),
    'Q03': ('前慢后快，推进不匀', '同 Q02'),
    'Q04': ('我方兵力偏薄', '≥ 原片 80%'),
    'Q05': ('敌群中间和两侧速度不一样', '各区差 ≤ 20%'),
    'Q06': ('我方扎堆，把敌群割开', 'AI 看片不报割裂'),
    'Q07': ('我方停步射击，和敌群不在一个节奏', '停步射击 0（规格卡另定除外）'),
    'Q08': ('冲锋时开火空窗', '冲锋段 0 空窗帧，其他段 ≤ 1 秒'),
    'Q09': ('没开火也在播攻击动作', '0 次'),
    'Q10': ('门后人数和倍数对不上', '0 误差'),
    'Q11': ('空气墙：敌人停在门外不冲', '前沿无连续 1 秒以上停滞'),
    'Q12': ('罚站：我方不打也不回防', '有兵时无开火 ≤ 1 秒'),
    'Q14': ('枪口火光连成一片白带', '不报'),
    'Q15': ('主体进了手机安全区被挡', '不进规格卡写的安全区'),
    'Q16': ('主角和地面同色，看不出主角', 'AI 看片 2 秒内认出主角'),
    'Q18': ('结尾停留太短', '≥ 规格卡写的秒数'),
    'Q19': ('小怪没被打中就消失，或自己缩小退场', '0 次'),
    'Q20': ('开火者手里没枪，特效不从枪口出', '0 次'),
    'Q21': ('乱改全局比例、三轴不等比拉伸', '0 次'),
    'Q22': ('用引擎基础几何体拼建筑', '0 个'),
    'Q23': ('整批染色、混外来低模包', '0 个'),
    'Q24': ('藏掉大半原地图、用 2D 后期补画', '2D 后期 0；原图对象按规格卡保留'),
}

_QUESTIONS_FILE = None


def set_questions_file(path):
    global _QUESTIONS_FILE
    _QUESTIONS_FILE = path


def questions():
    if not _QUESTIONS_FILE:
        return dict(BUILTIN_QUESTIONS)
    rows = {}
    with open(_QUESTIONS_FILE, encoding='utf-8-sig') as h:
        for line in h.read().splitlines():
            if line.startswith('| Q'):
                k, title, _, check, default = map(str.strip, line.strip('|').split('|'))
                if '脚本' in check or k == 'Q03':
                    rows[k] = (title, default)
    if not rows:
        raise ValueError('问题清单里没有找到脚本检查项：' + str(_QUESTIONS_FILE))
    return rows


def longest(flags):
    first=top=count=0
    for i,b in enumerate(flags):
        count=count+1 if b else 0
        if count>top:
            first,top=i-count+1,count
    return (first,top)


def gap_text(flags,offset=0):
    start,n=longest(flags)
    return f'{n} 帧 F{start+offset}–{start+offset+n-1}' if n else '0 帧'


def measure(d):
    titles=questions()
    out={q:dict(id=q,title=t,threshold=cut,status=UNKNOWN,evidence='',missing=d.get('error','无可用输入'))
         for q,(t,cut) in titles.items()}
    def setq(n,failed,evidence,missing=''):
        out[f'Q{n:02}'].update(status=UNKNOWN if failed is None else 'FAIL' if failed else 'PASS',
                              evidence=evidence,missing=missing if failed is None else '')

    spec=d.get('spec',{})
    ai=d.get('ai',{})
    frames=d.get('frames',[])
    fps=d.get('fps')
    assets=d.get('assets',{})
    seg=d.get('segments',[])
    if frames and (len(frames)!=d.get('n') or any(x.get('f')!=i for i,x in enumerate(frames)) or not fps or fps<=0):
        frames=[]
        for item in out.values():
            item['missing']='帧数、帧号或 fps 不完整'
    def has(*cols):
        return bool(frames) and all(all(x.get(k)!=None for k in cols) for x in frames)
    def sumcol(c):
        return sum(x[c] for x in frames)
    def nums(c):
        return [x['f'] for x in frames if x[c]>0]
    full=f'F0–{len(frames)-1}'
    end=spec.get('combat_end',0)
    combat=frames[:end] if 0<end<=len(frames) else []

    if has('red_back','blue_back'):
        red=nums('red_back')
        blue=nums('blue_back')
        both=sorted(set(red)&set(blue))
        same=[x['f'] for x in frames if x.get('red_speed') and x.get('blue_speed') and
              min(abs(x['red_speed']),abs(x['blue_speed']))>.005 and x['blue_speed']*x['red_speed']<0]
        s=f'{full} 未中弹红怪倒退 {len(red)} 帧（{sumcol("red_back")} 人帧），蓝兵倒退 {len(blue)} 帧。双方各有倒退者 {len(both)} 帧'
        if same:
            s+=f'，世界 Y 中位位移同向 {len(same)} 帧，如 F{same[0]}'
        if red:
            s+=f'，首个红怪倒退 F{red[0]}'
        # Opponents face opposite ways. Blue falling back alongside advancing
        # red is visible in the signed medians even with zero red retreats.
        following=[i for i in same if frames[i]['blue_speed']<0]
        if following:
            s+=f'，其中蓝退红进 {len(following)} 帧，首次 F{following[0]}'
        incomplete=any(frames[i].get('blue_speed') is None or frames[i].get('red_speed') is None for i in blue)
        setq(1,True if red or following else None if incomplete else False,s,'有蓝兵倒退但缺少同帧敌我速度')
    else:
        setq(1,None,'','逐帧未中弹红怪和蓝兵倒退计数')

    def block(r):
        return f'F{r["start"]}–{r["end"]-1}'
    def summary(rows,missing,limit=3):
        if not rows:
            return None,'',missing
        bad=[s for s,m in rows if m]
        msg=f'{len(bad)}/{len(rows)} 段越界。'+'，'.join((bad or [x for x,_ in rows])[:limit])
        known=bool(bad) or len(rows)==len(seg)
        return (bool(bad) if known else None,msg,missing)
    speeds,allies,lanes=[],[],[]
    for r in seg:
        if r.get('start') is None or r.get('end') is None or r['start']>=r['end']:
            continue
        if r.get('dy') is not None and r.get('ref_dy') is not None and r.get('dy_samples',1)>0:
            raw,ref=r['dy'],r['ref_dy']
            diff=(raw-ref)/abs(ref) if ref else None
            pct=f'（{diff:+.1%}）' if diff!=None else ''
            speeds.append((f'{block(r)} {raw:.3f}/{ref:.3f}{pct}',abs(raw-ref)>abs(ref)*spec.get('speed_tolerance',.2)+1e-10))
        if r.get('visible') is not None and r.get('ref_visible') is not None:
            actual,ref=r['visible'],r['ref_visible']
            pct=f'（{actual/ref:.1%}）' if ref>0 else ''
            allies.append((f'{block(r)} {actual:.2f}/{ref:.2f}{pct}',actual<spec.get('min_allies',.8)*ref))
        xyz=r.get('lanes',[])
        if len(xyz)==3 and None not in xyz and r.get('lane_samples',1)>0:
            high=max(abs(x) for x in xyz)
            diff=(max(xyz)-min(xyz))/high if high else 0
            lanes.append((f'{block(r)} 左中右 '+ '/'.join(f'{x:.2f}' for x in xyz)+f' 差 {diff:.1%}',diff>spec.get('max_lane_range',.2)))
    for i in (2,3):
        setq(i,*summary(speeds,'缺同时间轴、同分辨率的红群和原片纵向光流，不能用 cm/帧与 px/帧比'))
    setq(4,*summary(allies,'缺同口径可见人数或原片基准，场上实体数不等于可见人数'))
    setq(5,*summary(lanes,'缺同一时段左中右三组光流'))
    setq(6,None,'','缺横向分布或 AI 割裂判断')
    if has('blue'):
        widths=[x for x in frames if x.get('spread_cm')!=None and x.get('left_pct')!=None and x['blue']>=2]
        if widths:
            most=max(widths,key=lambda x:x['blue'])
            setq(6,ai.get('split'),f'F{most["f"]} 活兵峰值 {most["blue"]}，横向跨度 {most["spread_cm"]:.0f} cm，左路占 {most["left_pct"]:.1f}%',
                 '缺 AI 割裂判断，横向分布只作线索')
    if has('fire','stopped','no_pair') and sumcol('fire'):
        hits=nums('stopped')
        failed=len(hits)>0 and not spec.get('allow_stopped_fire',False)
        msg=f'{full} 停步 {sumcol("stopped")}/{sumcol("fire")} 枪'
        if has('red_fire','stopped_red'):
            msg+=f'，其中对怪 {sumcol("stopped_red")}/{sumcol("red_fire")} 枪'
        if hits:
            msg+=f'，首次 F{hits[0]}'
        if sumcol('no_pair'):
            msg+=f'。另 {sumcol("no_pair")} 枪无前帧'
        for label,key in [('蓝','blue_speed'),('红','red_speed')]:
            vals=[x[key] for x in combat if x.get(key) is not None and x.get('red_fire')]
            if vals:
                msg+=f'，{label} {st.fmean(vals):.2f} cm/帧'
        setq(7,failed if failed or not sumcol('no_pair') else None,msg,'有开枪者缺相邻坐标')
    else:
        setq(7,None,'','缺逐枪及相邻位置')
    waves=spec.get('waves')
    if has('fire') and combat and waves is not None and all(0<=a<b<=len(combat) for a,b in waves):
        bad=False
        details=[]
        rest=[x['fire']==0 for x in combat]
        for a,b in waves:
            gap=rest[a:b]
            bad|=any(gap)
            details.append(f'F{a}–{b-1} 空 {sum(gap)}/{b-a} 帧，最长 '+gap_text(gap,a))
            if has('red_fire'):
                g=[x['red_fire']==0 for x in combat[a:b]]
                details[-1]+=f'；仅看对怪空 {sum(g)} 帧，最长 '+gap_text(g,a)
            rest[a:b]=[False]*(b-a)
        details.append('非冲锋最长 '+gap_text(rest))
        setq(8,bad or longest(rest)[1]>fps,'。'.join(details))
    else:
        setq(8,None,'','缺战斗截止帧、冲锋区间或逐帧开火')
    if has('empty_attack'):
        bad=nums('empty_attack')
        setq(9,bool(bad),f'{full} 空播 {sumcol("empty_attack")} 人帧'+(f'，首次 F{bad[0]}' if bad else ''))
    else:
        setq(9,None,'','缺同一角色逐帧动作与开火联查')
    gates=d.get('gates')
    if gates and all(all(g.get(key) is not None for key in ('gate','entered','actual','frame')) for g in gates):
        issues=[]
        for g in gates:
            exp=g['gate']*g['entered']
            if (g['actual']<exp if g.get('upper_bound') else exp!=g['actual']) or g.get('unique',g['actual'])!=g['actual']:
                bound='上界' if g.get('upper_bound') else '实际'
                issues.append(f'F{g["frame"]} ×{g["gate"]} 过门 {g["entered"]}，应 {exp}，{bound} {g["actual"]}')
        errors=d.get('gate_balance_errors',0)
        issue=bool(issues or errors)
        if not issue and any(g.get('upper_bound') for g in gates):
            setq(10,None,'仅有上界','需各门实发 ID')
        else:
            setq(10,issue,'，'.join(issues[:3]) if issues else
                 f'F{gates[0]["frame"]}–{gates[-1]["frame"]} 共 {len(gates)} 笔，实发 {sum(g["actual"] for g in gates)}，倍数差错 0，存活对账异常 {errors if "gate_balance_errors" in d else "未测"}')
    else:
        setq(10,None,'','缺过门、倍率或实际产出')
    if combat and all(x.get('front_cm')!=None for x in combat):
        still=[False]+[abs(y['front_cm']-x['front_cm'])<=.005 for x,y in zip(combat,combat[1:])]
        setq(11,longest(still)[1]>=fps,f'F0–{end-1} 中路前沿连续静止最长 '+gap_text(still))
    else:
        setq(11,None,'','缺战斗区间或连续敌群前沿')
    if combat and has('blue','fire'):
        wait=[x['blue']>0 and x['fire']==0 for x in combat]
        setq(12,longest(wait)[1]>fps,f'F0–{end-1} 全场有兵无枪最长 '+gap_text(wait))
    else:
        setq(12,None,'','缺战斗区间、活兵或开火')
    light=[(x['white_span_px'],x['f']) for x in frames if x.get('white_span_px')!=None]
    if light:
        w,i=max(light)
        msg=f'近枪口近白连通域最大宽 {w}px，F{i}'
        if d.get('name') in ('final_v1','final_v2'):
            ref=431 if d['name']=='final_v1' else 291
            if len(frames)>ref and frames[ref].get('white_span_px') is not None:
                msg+=f'。历史对照 F{ref} 宽 {frames[ref]["white_span_px"]}px'
        setq(14,ai.get('white_band'),msg, '缺 AI 白带判断，清单未定义亮度硬阈值')
    else:
        setq(14,None,'','缺枪口附近亮度及 AI 白带判断')
    visible=[x for x in frames if x.get('truck_visible')]
    if visible and spec.get('safe') and has('truck_visible'):
        lo,hi=spec['safe']
        complete=all(x.get('top')!=None and x.get('bottom')!=None for x in visible)
        if complete:
            low=min(visible,key=lambda x:x['top'])
            high=max(visible,key=lambda x:x['bottom'])
            setq(15,low['top']<lo or high['bottom']>hi,
                 f'安全范围 y={lo}–{hi}，最上 F{low["f"]} y={low["top"]:.2f}，最下 F{high["f"]} y={high["bottom"]:.2f}')
        else:
            bad=[x for x in visible if x.get('root_y')!=None and not lo<=x['root_y']<=hi]
            setq(15,True if bad else None,(f'根点 F{bad[0]["f"]} y={bad[0]["root_y"]:.2f} 越界，共 {len(bad)} 帧，安全范围 {lo}–{hi}' if bad else ''),'缺完整主体上下边界')
    else:
        setq(15,None,'','缺投影或安全范围')
    contrast=[x['delta_luma'] for x in frames if x.get('delta_luma') is not None and x['f']<2*fps]
    if contrast:
        setq(16,ai['recognition_s']>2 if ai.get('recognition_s')!=None else None,
            f'前两秒 {len(contrast)} 帧，车身与两侧亮度差均值 {st.fmean(contrast):.2f}/255','缺 AI 识别时刻，亮度只作线索')
    else:
        setq(16,None,'','缺亮度差和 AI 识别时刻')
    if d.get('tail_frames')!=None and fps and d.get('n'):
        hold=d['tail_frames']/fps
        cut=spec.get('min_hold_s')
        setq(18,hold<cut if cut!=None else None,
             f'F{d["n"]-d["tail_frames"]}–{d["n"]-1} 结算 {hold:.2f} 秒'+(f'，要求 ≥{cut} 秒' if cut!=None else ''),'无规格卡或同版 BRIEF 最短停留值')
    else:
        setq(18,None,'','缺结尾帧或停留要求')
    exits=[d.get('unhit'),d.get('shrink_exits')]
    setq(19,True if any(exits) else None if None in exits else False,
         '未中弹消失 '+str(exits[0] if exits[0]!=None else '未知')+'，缩小退场 '+str(exits[1] if exits[1]!=None else '未知'),'缺逐帧退场缩放曲线或命中记录')
    if has('bad_gun','muzzle_cm','fire') and sumcol('fire') and spec.get('max_muzzle_cm')!=None:
        top=max(frames,key=lambda x:x['muzzle_cm'])
        limit=spec['max_muzzle_cm']
        setq(20,bool(sumcol('bad_gun') or top['muzzle_cm']>=limit),
         f'{sumcol("fire")} 枪，枪或挂点缺 {sumcol("bad_gun")}，枪口或手腕最大误差 F{top["f"]} {top["muzzle_cm"]:.4f} cm，容差 <{limit} cm')
    else:
        setq(20,None,'','缺逐枪武器、挂点、枪口距离或容差')

    def no_violation(n,errors,known,metric,need):
        setq(n,True if errors else False if known else None,metric,need)
    scales=assets.get('scales',[])
    unequal=sum(len(s)!=3 or max(s)-min(s)>1e-5 for s in scales)+assets.get('sample_unequal',0)
    baseline=spec.get('global_scale')
    global_ok=assets.get('global_scale')!=None and baseline!=None
    no_violation(21,unequal or (global_ok and abs(assets['global_scale']-baseline)>1e-5),
             bool(scales) and global_ok,
             f'抽查 {assets.get("sampled_scales",len(scales))} 个缩放，不等比 {unequal}，全局 {assets.get("global_scale","未知")}/{baseline if baseline!=None else "无基准"}',
             '缺全局比例基准及实测值或全量模型缩放')
    buildings=assets.get('building_meshes')
    basic=[m for m in buildings or [] if '/engine/basicshapes/' in m.lower()]
    no_violation(22,basic,buildings is not None,
          (f'建筑 {len(buildings)}，基础体 {len(basic)} '+str(basic[:1])) if buildings is not None else '无完整建筑路径清单',
          '缺建筑、工事用途与实际网格路径')
    paths=assets.get('material_paths')
    def flagged(items):
        return [s for s in items if re.search(r'polygon|lowpolystyle',s,re.I)]
    observed=flagged(assets.get('sample_paths',[]))
    unapproved=[m for m in flagged(paths or []) if m not in spec.get('original_paths',[])]
    tint=assets.get('batch_tint_count')
    known_origin='original_paths' in spec
    no_violation(23,bool(tint or (unapproved and known_origin)),bool(paths) and known_origin and tint!=None,
        (f'未批准路径 {len(unapproved)}，批量染色 {tint}' if paths and known_origin else
        f'材质样本中 Polygon/LowpolyStyle 路径 {len(observed)}，是否为原图自带未核定' if assets.get('sample_paths') else '无完整材质清单'),
        '缺原图路径对照、实际材质全集或整批染色记录')
    actual=assets.get('retained_objects')
    required=spec.get('min_retained')
    post=assets.get('post_2d_count')
    known=actual!=None and required!=None
    no_violation(24,post or (known and actual<required),known and post!=None,
       '原图保留 '+str(actual if actual!=None else '未知')+'，后期补画 '+str(post if post!=None else '未知'),
       '缺原图保留约定、最终可见数或后期操作记录')
    if 'error' in d:
        for row in out.values():
            row.update(status=UNKNOWN,missing=d['error'])
    return list(out.values())

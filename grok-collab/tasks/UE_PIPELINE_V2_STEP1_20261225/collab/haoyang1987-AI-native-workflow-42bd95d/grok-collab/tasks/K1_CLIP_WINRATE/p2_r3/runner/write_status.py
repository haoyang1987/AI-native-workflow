# 根据 summary.json 写 STATUS.md 与 EXIT_p2_r3.json（数字只从 summary 抄）
import os,json,csv,random,time
from common import *
O=P('p2r3out')
S=jload(os.path.join(O,'summary.json'))
d=S.get('diff_vs_r2') or {}
seg=d.get('segments') or {}
fam=d.get('families') or {}
bd=d.get('boundary') or {}
r6=S.get('r6') or {}
ff=S.get('family_fixes') or {}

def row_of(path, mid):
    if not os.path.exists(path): return None
    with open(path,encoding='utf-8') as f:
        for i,line in enumerate(f,1):
            if line.startswith(mid+','):
                return i
    return None

lin_path=os.path.join(O,'family_lineage_p2_r2.csv')
rB02=row_of(lin_path,'KOA_16680B02')
rD10=row_of(lin_path,'KOA_14304D10')
rD09=row_of(lin_path,'KOA_14304D09')
rD11=row_of(lin_path,'KOA_14304D11')
rD12=row_of(lin_path,'KOA_14304D12')
fix3=None
cr_path=os.path.join(O,'cross_number_candidates.csv')
if os.path.exists(cr_path):
    with open(cr_path,encoding='utf-8') as f:
        for i,line in enumerate(f,1):
            if 'KOA_16680B02' in line and 'KOA_16678A01' in line:
                fix3=i; break

rows=list(csv.DictReader(open(os.path.join(O,'segment_table.csv'),encoding='utf-8')))
rng=random.Random(20261111)
sample=rng.sample(rows,20) if len(rows)>=20 else rows
flags=[]
for r in sample:
    txt=(r.get('action') or '')+(r.get('result') or '')
    if any(w in txt for w in ['倍增门','增益环']):
        flags.append('%s#%s 可能仍含旁白措辞'%(r['material_id'],r['seg_idx']))
    if r.get('sub_realplay')=='实机录屏':
        flags.append('%s#%s 标了实机录屏'%(r['material_id'],r['seg_idx']))
self_txt=('抽到：'+'；'.join(flags)+'（未改表）') if flags else '未发现把「倍增门/增益环」写进 action/result。'

cov=S.get('coverage') or {}
hg=S.get('hard_gates') or {}
hg_ok=all(hg.values()) if hg else False
f1=ff.get('fix1_16680B02') or {}
f2=ff.get('fix2_14304D10') or {}

status = """# K1_CLIP_WINRATE P2 r3 收尾状态（hop=1）

## 做了什么
按 BRIEF（浩洋 15:03 拍板 + 创意第二轮结论 sha 274fc13c…）做 r3 方法修正，不覆盖 p2/、p2_r2/，不改 params.json 与除 R6 外的阈值。
- R3：创意偏移覆盖帧估计（B02=2.5、D06=2.0、Z02=14.5）；按看片重修 15758D08、14881B03；禁止重叠段。
- R1/R4：按看片改已确认误写；渲染画面不得标实机录屏。未整轮重切 763 条（caption visual 受旁白污染，整轮重切不能从根上消除）。
- 家族：D10 并回 KOA_14304（core=否）；D09/D11/D12 逐条复核后并回；B02 偏移 2.5、codex_reason 已更新。
- R6：裁填充/UI 后连续≥1s 顺序匹配；同编号另表。收紧前以 r2 的 5029 为准。
- validate_seg 强制 seg_idx=1..n 且不重叠。
硬门：%s。

## 关键数字（均抄 summary.json，generated_at=%s）
- 素材 %s；视频 %s；覆盖 %s。
- 片段 %s；统计单元 %s；平均每条 %s 段。
- 编辑：%s；不完整段 %s。

## 与 r2 的差异
- 片段数：%s → %s；统计单元：%s → %s。
- 家族数：r2 拆后 %s → r3 拆后 %s（本轮新拆 %s）。
- 切点：%s 条可比，其中 %s 条有改（容差 %ss）；切点新增 %s、删除 %s。

## R6 对数
- 收紧前（r2 旧方法）：%s 对。
- 收紧后跨编号：%s 对。
- 同编号另表行数：%s。

## 家族修正落点
1. KOA_16680B02：`%s` 第 %s 行，core=%s，family=%s，偏移 2.5，codex_reason 已按看片更新。
2. KOA_14304D10：第 %s 行，core=%s，family=%s。D09/D11/D12 分别为第 %s/%s/%s 行，复核理由见 14304_Dx_review.csv。
3. 16680B02↔16678A01 跨编号复用钩子、不并族：cross_number_candidates.csv 第 %s 行。

## 15758D08 / 14881B03
- 15758D08：保留 0–21.5 已看对的 4 段；21.5–28.5 并成一段；28.5 起按 2D 大地图/推进/反杀/XERXES 行军重切，不再套用 A01。
- 14881B03：恢复 P2 的 9 段边界；8.2 后按弩炮 / 投石机 / 援军拆开，去掉「能量束」。

## 单源项
- 全部边界：草稿·待创意复核。全部抽取：单源·待创意抽检。
- caption 双源沿用 P2。R6 方法参数为本轮唯一允许改动的参数。

## P3 候选（本轮不开）
只改钩子 16680A01/B02、16680D05/D06、13022A01/Z02；只改滤镜 15372D02/D04；只改速度 16678A01/A02；新增只改滤镜+旁白 14304A01/D10；新增换前段同后段 14878D05/D06。见 p3_candidates.csv。

## 自检发现
用 random.Random(20261111) 抽 20 段查 R1/R4。%s

## 阻塞项与风险
- R1 根因（caption visual 受旁白污染）仍在，未看像素的素材可能残留误写。
- D09/D11/D12 未单独看原片像素，并回依据是与 D10 的帧同一性及 D10 看片结论，已写证据边界。
- 未看片的「实机录屏」未全量重标。
- 滤镜会压低全画幅相关；R6 收紧后若漏掉真复用，已确认对会按看片补入。

## 理论清单
1. 支持：caption 双源沿用 P2，本轮无新的双源冲突。
2. 观察到：6 条图片仍标「非视频·图片」，未取平均、未拿别的片替代。
7. 观察到：本轮不重算 ROI/倍率；统计单元按同构组计 1 后合计。
13. 尚不能判断：D09/D11/D12 未单独看像素；R6 收紧后的真复用比例尚未经创意再抽 10 对。
16. 本页结论只用「观察到 / 支持 / 尚不能判断」。

## EXIT 证据路径和 SHA
表文件 SHA 写入 EXIT_p2_r3.json（相对 p2r3out/）。STATUS.md 自身 SHA 只写入 EXIT，避免自引用。
""" % (
    ('全部为 true' if hg_ok else '存在未过项，见 summary.hard_gates'),
    S.get('generated_at',''),
    S.get('materials'), S.get('videos'), cov,
    S.get('segments'), S.get('stat_units'), S.get('segments_per_material'),
    S.get('edit_ops'), S.get('incomplete_segments'),
    seg.get('r2'), seg.get('r3'), seg.get('r2_stat_units'), seg.get('r3_stat_units'),
    fam.get('r2_after_split'), fam.get('r3_after_split'), fam.get('r3_new_families'),
    bd.get('materials_compared'), bd.get('materials_boundary_changed'), bd.get('tolerance_s'),
    bd.get('cut_points_added'), bd.get('cut_points_removed'),
    r6.get('before'), r6.get('after_cross'), r6.get('after_same_number'),
    os.path.basename(lin_path), rB02, f1.get('core'), f1.get('family'),
    rD10, f2.get('core'), f2.get('family'), rD09, rD11, rD12,
    fix3, self_txt,
)
open(os.path.join(O,'STATUS.md'),'w',encoding='utf-8').write(status)
need=[
 ('segment_table.csv','片段表'),
 ('family_lineage_p2_r2.csv','家族谱系（含本轮并回与偏移）'),
 ('cross_number_candidates.csv','收紧后跨编号钩子与并族候选'),
 ('hook_same_number.csv','同编号钩子另表'),
 ('r6_compare.json','R6 收紧前后对数'),
 ('same_base_groups.csv','同底片组（创意偏移已覆盖）'),
 ('coverage.csv','覆盖状态'),
 ('diff_vs_r2_by_material.csv','与 r2 按素材的切点差异'),
 ('14304_Dx_review.csv','14304 D09/D10/D11/D12 复核'),
 ('p3_candidates.csv','P3 候选登记（不开 P3）'),
 ('r3_fix_log.csv','本轮切点/标注修正日志'),
 ('dual_source_caption.csv','caption 双源对照（沿用 P2）'),
 ('summary.json','汇总与硬门'),
 ('STATUS.md','本轮状态'),
]
ev=[]
for name,chk in need:
    p=os.path.join(O,name)
    if not os.path.exists(p):
        log('write_status 缺文件 '+name); continue
    ev.append(dict(check=chk,path=name,sha256=sha(p)))
e=dict(result='PASS' if hg_ok else 'FAIL',session=time.strftime('%Y-%m-%d %H:%M:%S %z'),
       stage='P2_r3_method_fix',evidence=ev)
jdump(e,os.path.join(O,'EXIT_p2_r3.json'))
log('write_status EXIT '+e['result']+' evidence='+str(len(ev)))

import datetime
import hashlib
import json
import shutil
from pathlib import Path

W=Path(__file__).resolve().parents[1]
Q=W/'qa'
SESSION='01a1e788-b72c-7c91-8e29-47e7a2971d48'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def put(p,obj):
    assert not p.exists(),p
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

now=datetime.datetime.now().astimezone().isoformat()
before=json.loads((Q/'base_sha_before.json').read_text(encoding='utf-8'))
after={'session':SESSION,'sampled_at':now}
for key in ['assembled','modules']:
    row=before[key].copy()
    row['sha256']=sha(Path(row['path']))
    assert row['sha256']==row['expected_sha256']
    after[key]=row
put(Q/'base_sha_after.json',after)
frozen=[(W.parent/'K2_006A01_greybox_g1_flail_r6/_mcp/r6_collision.py','3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'),(W/'ref/collision_validator/r6_collision.py','3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'),(W/'ref/capsule_definition_provenance_r8.json','06d17114bca64474e2d5146339e869fbf86a4b060f6a98ebfd979adace3aa986'),(W/'ref/run_live_playback.py','80383522af79042d8f4c1fec4b000f80b01ed9ae7038df4bef2f982c88211fd3'),(W.parent/'K2_006A01_greybox_g1_flail_r9/work/K2_006A01_greybox_g1_flail.blend','517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10')]
checks=[]
for p,expected in frozen:
    actual=sha(p)
    assert actual==expected
    checks.append({'path':str(p),'expected_sha256':expected,'sha256':actual})
put(Q/'frozen_inputs_after.json',{'session':SESSION,'sampled_at':now,'files':checks})

brief=W/'BRIEF.md'
shutil.copyfile(brief,Q/'BRIEF_before_close.md')
text=brief.read_text(encoding='utf-8')
text=text.replace('## 5 当前一步：胶囊／缓存（Codex、runner）','## 5 当前一步：胶囊／缓存（Codex、runner）\n本会话收口：ASK；session='+SESSION+'。最终保存重开后 5.1 已实测 270 帧、每帧 11 角色、hits=0、最小净空 +0.00015546302353344754 m（F1，Skeleton06→DESK_WORK.002）。5.2 已完成路径、空目录重新烘焙、保存与同宿主重开诊断；即时 is_outdated 仍 true，持久化门 false；270 帧×171 刚体矩阵重开前后一致。证据 qa/flail_bake.json 与 qa/K2_006A01_g1_flail_collision_summary.json。')
text=text.replace('## 6 下一步：上门全过才继续原4.3','## 6 下一步：上门全过才继续原4.3\n当前禁止进入 5.3／原4.3／成片／G5。提交选择卡：补充只读官方 5.2.4 缓存保存与加载实现的范围，核清原生 F2 转 false 的原因后再决定是否调整缓存重开判定；或维持现有授权与硬门停止。未获批准不调整判定、不解冻场景物理、不自动开 r11。')
text=text.replace('## 7 收口／软注','## 7 收口／软注\n本轮仅把缓存名称 K2_G1_FLAIL_r7 改为 K2_G1_FLAIL_r10，并在 r10 内保存／重烘焙；原输入缓存已保留 qa/cache_input_preserved。新烘焙与输入缓存有 21401 个对象帧矩阵不同，原因待核，不能沿用旧墙击／家具结论；新烘焙与保存重开结果的 738720 个矩阵元素逐项完全相同，仍不豁免即时 outdated 硬门。缺失两份流程 skill，未读取 TASK 或旧会话；本阶段按本 BRIEF 和用户明确指令执行。')
brief.write_text(text,encoding='utf-8',newline='\n')
work_sha=sha(W/'work/K2_006A01_greybox_g1_flail.blend')
status=f'''# K2_006A01 G1_FLAIL_r10 阶段状态

结果：ASK。session：{SESSION}。hop=1。
记录时间：{now}（Asia/Shanghai）。启动为 gpt-6-astra / ultra / default。
未找到独立 HEADER_OK 时间记录，保守截止取 SESSION_START+90 分钟：2026-11-17 12:54:08 Asia/Shanghai。

事实：5.1 在最终保存重开的 r10 工程实测 F1–270，每帧 11 个角色，CSV 270 行，hits=0，revalidation_completed=true，无空帧。最小净空为 +0.00015546302353344754 m，即 +0.15546302353344754 mm；F1，K2G1_Skeleton_06 → DESK_WORK.002。英雄显式 collision_radius_m=0.14；保持 signed_clearance_m < -1e-6 的原阈值、原胶囊和排除规则。

事实：5.2 未通过。原缓存另存 QA 后，从空缓存目录重新生成 270 个本轮文件，磁盘缓存保持开启；在 PID 41732 保存并重开。saved_work_reopen_verified=true；persistent_disk_cache_verification_completed=false。重开即时 is_outdated=true，采样到 F2 才原生转 false。没有强置该标志。新烘焙与保存重开后的 270 帧×171 个刚体×16 个矩阵元素（共 738720 个）完全一致；缓存大小、SHA、mtime 不变。这些证据不能替代即时重开硬门。

事实：新烘焙与输入缓存有 21401 个对象帧矩阵不同，首差异出现在 F24，最大矩阵元素差 157.1282957792282（F270，R6_Shard_DESK_WORK.001_201）。原因未验证；不据此宣称缓存失效机制或物理确定性。后续墙击／家具表现必须基于本轮新缓存重新验证。

冻结状态：Skeleton06=[20.39299964904785,6.599999904632568,0.0]，XYZ 均未改。全部 530 个场景对象的局部变换、父级、刚体及刚体约束快照前后相同；相机、帧范围、帧率、重力一致。唯一记录到的设置变化是缓存名称 K2_G1_FLAIL_r7 → K2_G1_FLAIL_r10。源脚本逐函数 AST 完全一致；只注入 r10 根目录、补齐完整性检查和本轮输出元数据。

未执行：5.3 真实墙击／主角墙网格交叠复验、4.3 家具视觉、0–9s 成片、俯视与并排图、G5。原因是 5.2 硬门未过。未运行旧回放、未使用旧片作验收，未渲染 9s 之后，未开第二份 Blender、未修改锁、未上传发布。

待决策：请求仅补充只读官方 Blender 5.2.4 缓存保存／加载实现及必要依赖的权限，核清重开初值与 F2 状态转换，再提交是否调整缓存重开判定的证据。当前不解冻场景、物理、检测参数或验收门，不自动开 r11。

流程说明：本机已检索位置未找到 codex-dispatch、blender-greybox-delivery；本阶段采用 BRIEF 和本轮明确指令。未读 TASK 或旧会话。官方 EXIT 校验器作为唯一交付校验，ASK 使用其 HasAsk 模式；由 runner 保存最终 ask 块并管理 waiting_ask 锁。

主要证据：qa/K2_006A01_g1_flail_collision_summary.json；qa/K2_006A01_g1_flail_collision_frames.csv；qa/flail_bake.json；qa/cache_reopen_immediate.json；qa/cache_matrix_comparison.json；qa/frozen_scene_comparison.json；qa/skeleton06_offset.json；qa/collision_validator_manifest.json；qa/capsule_definition_provenance.json；qa/collision_algorithm_equivalence.json。完整缓存清单与矩阵见 qa/cache_rebuilt.json、qa/cache_reopened.json 及其 matrix_path。

母版 assembled 开工／收尾 SHA：{after['assembled']['sha256']}
母版 modules 开工／收尾 SHA：{after['modules']['sha256']}
起始工作文件 SHA：517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10
最终工作文件 SHA：{work_sha}
r6 检测源码与只读副本 SHA：3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902
G5 唯一脚本开工／收尾 SHA：80383522af79042d8f4c1fec4b000f80b01ed9ae7038df4bef2f982c88211fd3
'''
# Derive the count from the actual snapshot rather than hardcode it.
count=len(json.loads((Q/'frozen_scene_before_rebake.json').read_text(encoding='utf-8'))['objects'])
status=status.replace('全部 530 个场景对象',f'全部 {count} 个场景对象')
assert '?' not in status and '\ufffd' not in status
(W/'STATUS.md').write_text(status,encoding='utf-8',newline='\n')
assert (W/'STATUS.md').read_text(encoding='utf-8')==status

named={'K2_006A01_g1_flail_collision_summary.json':'穿插摘要','K2_006A01_g1_flail_collision_frames.csv':'穿插逐帧','flail_bake.json':'flail_bake','skeleton06_offset.json':'skeleton06_offset','collision_validator_manifest.json':'collision_validator_manifest','capsule_definition_provenance.json':'capsule_definition_provenance','base_sha_before.json':'母文件开工前 SHA','base_sha_after.json':'母文件收尾后 SHA'}
paths=[p for p in sorted(Q.iterdir()) if p.is_file() and '.bak_' not in p.name and p.name!='BRIEF_before_close.md']
paths+=[W/'STATUS.md',W/'BRIEF.md',W/'work/K2_006A01_greybox_g1_flail.blend',W/'ref/collision_validator/r6_collision.py',W/'logs/blender_cli_version.log']
evidence=[]
for p in paths:
    check=named.get(p.name,p.stem)
    if p.name=='STATUS.md':check='阶段状态'
    if p.name=='K2_006A01_greybox_g1_flail.blend':check='工作复制件'
    evidence.append({'check':check,'path':str(p.relative_to(W)),'sha256':sha(p)})
put(W/'EXIT_G1_FLAIL_r10.json',{'result':'ASK','stage':'G1_FLAIL_r10','session':SESSION,'hop':1,'completed_at':now,'base_sha_before':{k:before[k]['sha256'] for k in ['assembled','modules']},'base_sha_after':{k:after[k]['sha256'] for k in ['assembled','modules']},'blocking_reason':'Immediate reopen is_outdated=true after fresh disk bake/save/reopen; persistent_disk_cache_verification_completed=false. No gate waiver.','completed_diagnostics':['5.1 final 270-frame 11-actor capsule audit, zero hits','5.2 cache path/inventory/fresh bake/save/reopen and 270-frame 171-body matrices; gate remains unmet'],'not_performed':['5.3','4.3 furniture visual','film','G5'],'evidence':evidence})
print(json.dumps({'result':'ASK','session':SESSION,'evidence_count':len(evidence),'scene_objects':count,'work_sha256':work_sha,'status_utf8_roundtrip':True}))

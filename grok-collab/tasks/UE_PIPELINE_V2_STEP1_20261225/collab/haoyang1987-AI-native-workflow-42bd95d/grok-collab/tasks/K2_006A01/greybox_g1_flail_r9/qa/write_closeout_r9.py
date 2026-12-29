import json
import hashlib
import os
from datetime import datetime
from pathlib import Path

W = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9')
M = Path(r'C:\Users\Administrator\k2_scn01\v3e_r9_build')
SESSION = '01a1e482-a9be-7673-9cde-66997152ab18'
assert os.environ['CODEX_SESSION_ID'] == SESSION
def sha(path):
    return hashlib.file_digest(Path(path).open('rb'), 'sha256').hexdigest()
def write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')

frozen = [
    (M/'K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
    (M/'K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
    (W/'ref/1614_3588154883786494088.mp4','42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'),
    (W/'ref/K2_006A01_g1_flail_r2_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
    (W/'ref/K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'),
    (W/'ref/run_live_playback.py','ac49dc6f8e6fa50dccde1c8b9dd589f86b8cd06866d14c17a01d23563419b489'),
    (W/'_rules/AGENTS.md','d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'),
    (W/'_rules/K2.md','6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'),
]
records=[{'path':str(p),'expected_sha256':expected,'sha256':sha(p)} for p,expected in frozen]
assert all(r['sha256']==r['expected_sha256'] for r in records)
before=json.loads((W/'qa/base_sha_before.json').read_text(encoding='utf-8'))
after={'session':SESSION,'stage':'G1_FLAIL_r9','checked_at':datetime.now().astimezone().isoformat(),
       'assembled':records[0],'modules':records[1],'reference_and_rule_locks':records[2:],'matched':True}
write(W/'qa/base_sha_after.json',after)
work_sha=sha(W/'work/K2_006A01_greybox_g1_flail.blend')
assert work_sha=='517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10'
ask={'ask':[{'id':'K2_006A01-G1_FLAIL_r9-01','title':'是否补充原胶囊检测定义的只读来源',
    'facts':'已完成批准站位、重烘焙保存重开及墙接触复验。当前工程缺原胶囊轴端点、骷髅/幸存者半径与检测算法，不能证明原口径 hits=0。证据：qa/K2_006A01_g1_flail_collision_summary.json；另 qa/flail_bake.json 保留重开时 is_outdated=true 的未结项。',
    'options':[
      '仅解冻原检测定义的读取范围：由 runner 将原冻结检测脚本及必要依赖复制至 r9/ref/collision_validator 并记录 SHA，授权只读审查并仅在 r9 工程运行检测；不运行旧回放、不改任何冻结参数。随后在新会话继续胶囊实测与缓存状态诊断。',
      '由派活方提供原检测算法及完整冻结参数（各角色胶囊半径、轴端点、坐标空间和障碍集合规则）到 r9，来源核清后新会话复验；保持所有场景冻结项。',
      '保留当前 r9 ASK 与诊断工程，停止后续制作。'],
    'recommend':0,'after':'新会话按 BRIEF'}]}

status=f'''# K2_006A01 G1_FLAIL_r9 阶段状态

结果：ASK；阶段：G1_FLAIL_r9；hop=1。
本会话真实 session：{SESSION}。
更新时间：{datetime.now().astimezone().isoformat()}。

已核起始工作副本 SHA256：e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68。
当前工作副本：work\\K2_006A01_greybox_g1_flail.blend。
当前工作副本 SHA256：{work_sha}。

唯一场景改动：K2G1_Skeleton_06 的 X 从 20.400 改为批准值 20.393 m；Y/Z 未变。其实际 float32 值和对象状态差异见 qa/skeleton06_offset.json 与 qa/flail_bake.json。无新代理、无缩代理、无阈值更改、无豁免，无链长、路线、墙位、球尺寸或物理参数更改。

Blender CLI 与 MCP 均已实核为 5.2.4 LTS；使用已在本轮打开的单一宿主，未启动另一份 Blender。模型与会话标识已核当前 runner HEADER。未读 TASK 或旧会话，未续旧会话；未改 RUNNING.lock。

已完成重新烘焙 270 帧、保存及同宿主重开。手部绑定为 GP_HeroRig/Wrist_R，handle 为运动学，12 个链节及球仍为动态刚体；无球位置关键帧；270 帧与 30fps 未变。

4.1 实测：F104 / 3.4333s 可见球对墙前表面净空 +0.00086212158203125 m；F105 / 3.4667s 对 WALL_BREACH_3M_INST_000 本体有 6 对三角面相交，支撑点净空 -0.00051116943359375 m；F106 / 3.5s 才释放。未恢复固定时刻自动碎。证据 qa/wall_impact.json。

主角网格扫描 F1–F270；授权墙未碎的 F1–F105 中，相交帧数 0（BVH 三角面与主角顶点包含检查）。证据 qa/hero_wall_mesh_overlap.json。Skeleton_06 Body/Head 对 DESK_WORK.002 的补充三角面检查为 0 帧相交，此项不替代胶囊门。

4.2 未通过验证：hits=null，revalidation_completed=false。当前工程仅保存英雄 collision_radius_m=0.14，未找到原胶囊轴端点、骷髅/幸存者半径及原检测算法；不得按可见网格尺寸推导新代理后宣称通过。270 行逐帧 CSV 中胶囊结果留空并标记 blocker，未伪写 0。

缓存持久化未结：本轮 270 个磁盘缓存文件存在，重开后 8 个采样帧、每帧 118 个动态刚体的矩阵与重烘焙基线完全一致。针对性再烘焙后立即保存，保存前 is_outdated=false，重开时 is_outdated=true。该状态原因未证实；saved_work_reopen_verified=true，但 persistent_disk_cache_verification_completed=false。见 qa/cache_immediate_save_probe.json、qa/disk_cache_manifest.json、qa/flail_bake.json。不把抽样复现等同于完整缓存有效性通过。

4.3、家具落地视觉、全片渲染、俯视图、并排图、G5 均未启动。无本轮验收成片，不使用 r8 成片充数。相机仍为 PERSP 斜俯视跟拍；qa/camera_vs_ref.json 明确视觉对照未完成。未上传、未发布、未使用 Seedance，未自动启动 r10。

最小待决策：仅补充原冻结胶囊检测定义的只读来源；不请求解冻或更改场景物理、站位、路线、阈值。选项与后续限制记录在 EXIT 的 unresolved_ask；最终 ask 块由 runner 另存 ASK_G1_FLAIL_r9.json。恢复需新会话按 BRIEF，不 resume 本会话；hop 应按派活规则递增。

母版开工前与收尾后 SHA 一致；参考、规则和唯一 G5 脚本锁均核对一致。旧轮文件锁由官方 validate_exit.ps1 检查，结论以 EXIT_G1_FLAIL_r9.validation.json 为准。

未通过完整交付的阻塞项数量：2（原胶囊检测定义缺失、重开缓存过期标志未解释）。不写 PASS。官方校验使用本轮原脚本及 -HasAsk 执行，不修改校验器。runner finally 再校验为预期行为。
'''
(W/'STATUS.md').write_text(status,encoding='utf-8')
back=(W/'STATUS.md').read_text(encoding='utf-8')
assert '?' not in back and SESSION in back and '结果：ASK' in back

brief=(W/'BRIEF.md').read_text(encoding='utf-8')
prefix=brief.split('## 6. 当前 / 下一步')[0]
new_tail=f'''## 6. 当前 / 下一步
本轮 session={SESSION} 已写入唯一批准站位 X=20.393，Y/Z 未改，完成 270 帧重烘焙、保存重开和 4.1 复验（F105 可见墙本体接触、F106 释放）；主角对未碎墙相交 0 帧。
当前为 ASK，4.2 原胶囊检测定义在允许读取范围内缺失，hits=null、revalidation_completed=false；补充实际网格 0 相交不能替代胶囊门。请求仅补充原冻结检测定义的只读来源，不解冻任何场景参数。缓存另有重开后 is_outdated=true 未结，详见 qa/flail_bake.json 与 qa/cache_immediate_save_probe.json；persistent_disk_cache_verification_completed=false，saved_work_reopen_verified=true。
4.3、全片渲染和 G5 未启动。下一步由 runner 保存 ASK 并交派活方；决策后新会话按本 BRIEF 继续 r9，不 resume 旧会话，不自动开 r10，hop 按规则递增。
当前已保存工作副本 SHA256={work_sha}；当前副本不可误当成原始 r8 输入 SHA。
## 7. 软注
本轮只读两个已找到流程文件：C:\\Users\\Administrator\\skills_adoption_20261030\\in\\our_skills\\codex-dispatch.md、blender-greybox-delivery.md，均为 2026-10-30 草稿 v0；冲突以本轮 r9 明确规则为准。不渲 9s 后；不改 Codex 配置。现场与诊断保留在 r9，完整结果见 STATUS.md 和 EXIT_G1_FLAIL_r9.json。
'''
(W/'BRIEF.md').write_text(prefix+new_tail,encoding='utf-8')

evidence_items=[
 ('flail_setup','qa/flail_setup.json'),('flail_bake','qa/flail_bake.json'),
 ('wall_impact','qa/wall_impact.json'),('穿插摘要','qa/K2_006A01_g1_flail_collision_summary.json'),
 ('穿插逐帧','qa/K2_006A01_g1_flail_collision_frames.csv'),('hero_wall_mesh_overlap','qa/hero_wall_mesh_overlap.json'),
 ('skeleton06_offset','qa/skeleton06_offset.json'),('camera_vs_ref','qa/camera_vs_ref.json'),
 ('工作复制件','work/K2_006A01_greybox_g1_flail.blend'),('母文件开工前 SHA','qa/base_sha_before.json'),
 ('母文件收尾后 SHA','qa/base_sha_after.json'),('阶段状态','STATUS.md'),
 ('本轮缓存清单','qa/disk_cache_manifest.json'),('缓存立即保存重开诊断','qa/cache_immediate_save_probe.json'),
 ('初次重开缓存诊断','qa/cache_reopen_probe.json'),('对象初始定义','qa/scene_definition_before.json'),
 ('重开比对基线','qa/reopen_baseline.json'),('几何诊断脚本','qa/revalidate_geometry_r9.py'),
 ('Blender版本','qa/blender_version.json')]
evidence=[{'check':check,'path':relative.replace('/','\\'),'sha256':sha(W/relative)} for check,relative in evidence_items]
base={'assembled':records[0]['sha256'],'modules':records[1]['sha256']}
result={'result':'ASK','session':SESSION,'stage':'G1_FLAIL_r9','hop':1,
        'base_sha_before':{'assembled':before['assembled']['sha256'],'modules':before['modules']['sha256']},
        'base_sha_after':base,'evidence':evidence,'unresolved_ask':ask,
        'blockers':['original_capsule_definition_unavailable','disk_cache_outdated_flag_after_reopen_unresolved'],
        'not_performed':['4.3 furniture visual verification','full film render','top and side-by-side images','G5 playback'],
        'work_sha256':work_sha,'created_at':datetime.now().astimezone().isoformat()}
exit_file=W/'EXIT_G1_FLAIL_r9.json'
assert not exit_file.exists(), 'Do not overwrite an existing EXIT without backup'
write(exit_file,result)
assert not exit_file.read_bytes().startswith(b'\xef\xbb\xbf')
print(json.dumps({'result':'ASK','session':SESSION,'work_sha256':work_sha,'evidence_count':len(evidence),'status_utf8_reread_ok':True},ensure_ascii=False))

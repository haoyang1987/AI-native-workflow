# BRIEF · K2_006A01 灰模 G1 链球修订 r9（L7 0–9s）
- 2026-11-16（Asia/Shanghai）；hop=1；派活：素材制作；执行：公司 PC BJQJPC-0853；档位 gpt-6-astra ultra/default（priority 禁开）
- 工程 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9`（禁覆盖旧轮）。流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。禁续 r8 01a1e415-9c29-73c0-868e-607b72f2ad3e，亦禁续 r2–r7 旧会话。不得另起第二份。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼不得自开。不自动开 r10。**
- 截止：自 HEADER_OK 起约 1.5 小时，到期不续；HEADER_OK 后回 Jarvis 设一次性截止。
## 0. 为何重开与目标
浩洋 2026-11-16 21:06 Grok 选择卡批准：仅将 K2G1_Skeleton_06 站位 X 从 20.400 改为 20.393 m（退开 7 mm）；其余冻结项不动；开新会话复验后继续 4.3。r8 核收 ASK，不是 PASS，不得改口。可继承 r8 已保存的 4.1 墙真实接触修复与缓存/手柄修复（非整轮通过）。拷新 r9 W 后只允许这一处已批站位改动，再复验穿插并做家具碎裂视觉；试算余量不得当作已写入场景的结果。
## 1. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁改 r8 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\work\K2_006A01_greybox_g1_flail.blend`=e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68。连缓存拷到 `W\work\K2_006A01_greybox_g1_flail.blend`，核 SHA 后再改。r1–r8 与 G1_PHYS 只读，勿重绑。
- 对照（禁覆盖）：r8 ASK EXIT ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94、validation 946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314、ASK 09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399；r7 FAIL EXIT 036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce；r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671
- 规则：拷 box 当前 `/workspace/tasks/_rules/AGENTS.md` 到 `W\_rules\AGENTS.md`，复制后须与当时正本 SHA 一致。本轮核验=d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96；落笔若正本又变须重核。`W\_rules\K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505
## 2. Blender 5.2.4 与宿主（硬）
沿用已核官方便携版 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\`；包 sha256=`bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`。已核 5.2.4 则不必重下。写 `qa\blender_version.json`。不符立即 FAIL，不得改文件或渲染。现装 5.2.1 禁用，不换版本。先起全新 MCP（127.0.0.1:9876），宿主须为上述 5.2.4 `blender.exe --background --factory-startup`，日志进 `W\logs`。不得关持久化检查或磁盘缓存，不得回退 5.2.1。再遇 ACCESS_VIOLATION 或 WinError 10054：立即停并写 FAIL + 日志。
## 3. 冻结与禁改
母版只读；开工前与收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。成片相机保持 r2 / G1_PHYS 斜俯视透视跟拍，禁止改回 ORTHO。禁 ImageTexture；不上传、不发布（C14）。不改 CONFIG 与 G1 / G1_PHYS / G2_PHYS / G3_PHYS / r1–r8 树及其 EXIT/mp4。缓存与手部修复须保留（hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false，ball_location_keyframes=false）。禁止改链长、主角既定路线、授权墙位置、球尺寸或物理数值。禁止还原旧 F106 自动碎裂。本轮唯一解冻：K2G1_Skeleton_06 站位 X 20.400→20.393 m；不得改该对象 Y/Z，不得改其他对象，不得改成 20.390 或其他未批值。回放脚本冻结 sha256=ac49dc6f8e6fa50dccde1c8b9dd589f86b8cd06866d14c17a01d23563419b489（仅 W 路径 r8→r9，其余字节与计时阈值不变），禁改。
## 4. 本轮工作（硬）
### 4.1 保留并复验墙真实接触
r8 已记录：约 3 mm 正净空来自隐藏墙碎片代理（可见墙前表面 Y=7.0，代理约 Y=7.006）；可见铁球网格 F104 仍约 0.86 mm 正间隙，F105 / 3.4667s 与墙三角面相交（支撑点净空约 -0.51 mm），下一帧 F106 / 3.5s 释放，没有恢复固定时刻自动碎。本轮在站位改动并重烘焙后须复验：实际触碰后才碎。不得回退自动碎，不得改墙位/球尺寸/物理值/margin。全片视觉仍待验。写 `qa\wall_impact.json`。
### 4.2 只改已批站位并复验胶囊
当前场景仍 hits=23（K2G1_Skeleton_06→DESK_WORK.002，F1–F23，最深约 -4.72 mm）。原口径：英雄半径 0.14 m，阈值 -1e-6；不得新造代理、改阈值、缩代理或豁免。试算（未写入）：X 退 7 mm 后 hits=0、最小余量 0.00015546302353344754 m。拷贝后仅把该骷髅站位 X 改为 20.393 m，然后做 270 帧实测，hits 必须为 0；试算不得当 PASS。若仍有命中，写 ASK，不得自行改成 10 mm 或其他值。主角网格对未碎授权墙须保持 0 帧相交并留证。已碎家具退出静态固体；动态碎块与链球不进胶囊 BVH。写 collision_summary、逐帧 CSV、`qa\hero_wall_mesh_overlap.json`、`qa\skeleton06_offset.json`（改前/改后坐标）。
### 4.3 家具碎裂视觉
记录仍同 r8：五件确实接触且下一帧释放（DESK_WORK.002 F23/F24、DESK_WORK.001 F32/F33、CHAIR_OFFICE.003 F47/F48、DESK_EXEC.001 F67/F68、CHAIR_OFFICE.004 F238/F239），但 visual_verification_completed=false、all_fragments_landed_verified=false。所见：CHAIR_OFFICE.004 末帧多块悬空；DESK_EXEC.001 碎块飞出支撑，且砸前桌体在成片下沿裁切；DESK_WORK.002 有碎块停在高处。仅在 4.2 实测 hits=0 后开始。须修浮空、飞出支撑与桌体裁切，完成真实命中碎裂、刚体落地与全片视觉证据；砸前完整，禁隐藏或缩小消失。不得改冻结物理数值或扩布局；冻结条件内无法修则 ASK。只打碎铁球实际碰到的家具，不含角色，不另砸未授权墙。写 `qa\furniture_break.json`，两项视觉标志须为 true。
## 5. 其余硬门（EXIT 机器门）
手柄运动学 + Bullet 链节/球，禁球位置关键帧及以关键帧替代物理。最终修改后须重新烘焙、保存并重开；`qa\flail_bake.json` 两项持久化标志均须为 true；禁删门或伪造 true。G5 门不删。
规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。链球硬门同 r2。穿插=0（hits=0；null 不是 0）。俯视 top_S01/S02/S03 与 top_overview；并排 S0n_sidebyside，两边须斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
G5 同 r2 与 `blender-greybox-delivery`：禁 `-autoexit`；`end.png` 须为真 PNG；媒体钟到 9.0s，首截后再过约 9s 墙钟。`qa\g5_playback.json` 须含 performed、墙钟、argv/command，以本轮冻结脚本自身 SHA 为准。缺 G5 不得 PASS。STATUS 简体中文 UTF-8。EXIT：`W\EXIT_G1_FLAIL_r9.json`={result,session,stage:"G1_FLAIL_r9",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}。UTF-8 无 BOM，覆写前先备份；不符即 FAIL。
## 6. 当前 / 下一步
本轮 session=01a1e482-a9be-7673-9cde-66997152ab18 已写入唯一批准站位 X=20.393，Y/Z 未改，完成 270 帧重烘焙、保存重开和 4.1 复验（F105 可见墙本体接触、F106 释放）；主角对未碎墙相交 0 帧。
当前为 ASK，4.2 原胶囊检测定义在允许读取范围内缺失，hits=null、revalidation_completed=false；补充实际网格 0 相交不能替代胶囊门。请求仅补充原冻结检测定义的只读来源，不解冻任何场景参数。缓存另有重开后 is_outdated=true 未结，详见 qa/flail_bake.json 与 qa/cache_immediate_save_probe.json；persistent_disk_cache_verification_completed=false，saved_work_reopen_verified=true。
4.3、全片渲染和 G5 未启动。下一步由 runner 保存 ASK 并交派活方；决策后新会话按本 BRIEF 继续 r9，不 resume 旧会话，不自动开 r10，hop 按规则递增。
当前已保存工作副本 SHA256=517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10；当前副本不可误当成原始 r8 输入 SHA。
## 7. 软注
本轮只读两个已找到流程文件：C:\Users\Administrator\skills_adoption_20261030\in\our_skills\codex-dispatch.md、blender-greybox-delivery.md，均为 2026-10-30 草稿 v0；冲突以本轮 r9 明确规则为准。不渲 9s 后；不改 Codex 配置。现场与诊断保留在 r9，完整结果见 STATUS.md 和 EXIT_G1_FLAIL_r9.json。

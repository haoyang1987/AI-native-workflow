# K2_006A01 G1_FLAIL_r9 阶段状态

结果：ASK；阶段：G1_FLAIL_r9；hop=1。
本会话真实 session：01a1e482-a9be-7673-9cde-66997152ab18。
更新时间：2026-11-16T21:29:24.404444+08:00。

已核起始工作副本 SHA256：e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68。
当前工作副本：work\K2_006A01_greybox_g1_flail.blend。
当前工作副本 SHA256：517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10。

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

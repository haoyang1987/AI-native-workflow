# K2_006A01 G1_FLAIL_r4 阶段状态

结果：FAIL。启用磁盘缓存时宿主崩溃，按停止条件立即结束 Blender 操作；未重开宿主，未继续渲染。

- session：01a1dd77-909c-7e80-86d5-d4fd4776feae
- stage：G1_FLAIL_r4；hop=1。
- 会话起点：2026-11-15T12:29:11.6904962+08:00；记录时间：2026-11-15T12:46:22+08:00（Asia/Shanghai）。
- 工作目录：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4

事实：宿主 33848 在设置 `point_cache.use_disk_cache = True` 时发生 `EXCEPTION_ACCESS_VIOLATION (0xc0000005)`，客户端收到 `WinError 10054`。本次崩溃调用栈为 `ptcache_filepath → BKE_ptcache_id_clear → BKE_ptcache_toggle_disk_cache → rna_Cache_toggle_disk_cache`。故障位于磁盘缓存切换，保存语句尚未执行；更深层根因未核验。证据为 `qa/host_failure.json`、`logs/host_crash_r4.txt` 及原 MCP 日志。

磁盘工作件仍是开工 r2 副本，SHA256：`d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2`。本轮改动没有保存进工作件，不能交付为 r4 成品。未使用 r3 工作件，也未新开第二份 Blender。

已完成的局部工作及边界：

- 开工工作件 SHA 匹配；母版与指定 r2/r3/r1/G1_PHYS 文件、参考片及 G5 脚本开工和收尾 SHA 均匹配，具体见 `qa/base_sha_before.json`、`qa/base_sha_after.json`、`qa/frozen_inputs_before.json`、`qa/frozen_inputs_after.json`。
- 崩溃前内存场景中，手柄父级改为 `GP_HeroRig/R4_Hand_R`，原角色右手网格通过真实变形骨骼抡动；握持高度 0.85–1.09 米，开场 0.97 米；270 帧最大手骨附着误差约 0.00000676 米。链节和球未加位置关键帧，链长、13 个 Bullet 约束、3kg 球质量及原路线、相机动画保持。保留 `work/r4_hand_setup.py` 与 `qa/flail_setup.json`。
- 仅手部修改的初轮解算在 F105 接触授权墙；`qa/hand_f001.png`、`hand_f024.png`、`hand_f060.png`、`hand_f106.png` 已实际查看，握持从手部读出。这些图片早于家具碎裂设置，不能冒充最终全片。
- 原家具网格已在内存中切成碎块；动态探针实际触发 7 件：DESK_WORK.001 F13、MONITOR_DESK.002 F23、CHAIR_OFFICE.002 F26、CHAIR_OFFICE.003 F44、DESK_WORK.002 F48、DESK_EXEC.001 F66、CHAIR_OFFICE.004 F239。未接触家具保持完整显示。该轮墙首次接触为 F101（3.333秒）；固定事件时间轴复烘焙及视觉验收尚未执行，不作最终命中与碎裂 PASS。证据见 `qa/furniture_break.json`、`qa/contact_release_trajectory.json`。
- 实际操作只发生在 r4 树和本任务已起 MCP；没有更改 CONFIG、保护目录、RUNNING.lock、官方 G5 脚本，没有上传、发布、Seedance、G2/G3 甩击或 0–40s 拼接。

未完成的硬门：磁盘缓存烘焙及持久化、保存重开验证、家具碎裂视觉验收、逐帧穿插检查、最终俯视及并排图、9秒270帧成片、G5 实时静音回放。穿插摘要 `hits=null`、CSV 仅表头表示未运行，不能解释为零穿插；G5 performed=false，本会话未启动 ffplay。缺失 PNG 和视频不制造占位证据。

后续交接：本阶段按故障条件停止，由 runner 执行既有完成通知。须以新的明确阶段安排先处理 Blender 5.2.1 刚体磁盘缓存切换崩溃，再考虑从已核 r2 副本重新执行；本会话不重启、不续旧会话。本轮保留脚本、参考提帧、原始探针和故障日志供审阅。

官方校验：将执行 `_runner/validate_exit.ps1`，预期因未完成硬门保持 FAIL；以 `EXIT_G1_FLAIL_r4.validation.json` 为最终机器校验输出。runner finally 再次覆写该校验文件属于既定流程。

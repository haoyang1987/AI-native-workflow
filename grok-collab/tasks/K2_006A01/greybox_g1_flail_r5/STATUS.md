# K2_006A01 G1_FLAIL_r5 阶段状态

结果：FAIL。session：01a1ddee-e34e-7273-bcce-13f4c35cb4dc。hop=1。记录时间：2026-11-15T14:47:11.842525+08:00（Asia/Shanghai）。

本轮核实命令行与现有 MCP 宿主均为官方便携版 Blender 5.2.4 LTS，bpy.app.version=[5,2,4]，宿主 PID 47672。安装包本次复核 SHA256：bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c。宿主打开本 r5 工作副本；起始 SHA256 与指定 r2 起点一致。

14:43:59 在成功执行 bpy.ops.ptcache.free_bake()、确认 is_baked=false 后，尝试 point_cache.use_disk_cache=True。MCP 返回 WinError 10054；本次宿主日志及原生崩溃报告确认 EXCEPTION_ACCESS_VIOLATION (0xc0000005)。原生栈包含 ptcache_filepath、BKE_ptcache_id_clear、BKE_ptcache_toggle_disk_cache、rna_Cache_toggle_disk_cache。单次收尾检查未发现 PID 47672 存活。按本轮要求立即停机，未重开或另开 Blender，未回退 5.2.1，未关闭持久化验收要求。

尚未完成两项修订。只读检查确认 R2_GripShaft 仍父接 K2G1_Hero 身体碰撞代理；F001 手柄中心高度约 1.412 m，链端 R2_FlailHandle 高约 1.720 m。12 个链节和单球的原 Bullet 约束尚未修改，球没有位置关键帧。本轮没有改动线、链长、相机、CONFIG 或授权墙时序。qa/baseline_F001.png 仅为起始状态预览，不是修订验收图。

未保存工作文件，未完成本轮 bake、磁盘持久化或重开验证；未做家具接触检测、碎裂或逐帧穿插检查；家具 hits 与穿插 hits 均记 null，不能解释为 0。没有渲染全片，没有成片、俯视叠加图或三组并排图，没有执行 G5 实时回放，没有启动 ffplay，因而无本轮 ffplay 待回收。官方回放脚本未改，SHA256 仍为 8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3。未造截图、CSV 或 PASS。

工作副本收尾 SHA256：d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2，与起始文件完全一致。母版 assembled：9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules：17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399，开工前后均等于冻结值。r1 至 r4 指定保护文件收尾核验全部匹配：True，详见 qa/protected_files_after.json。所有本轮写入仅在 r5 树；RUNNING.lock 未编辑或删除，旧轮 EXIT 与成片未覆盖。

失败证据：qa/host_failure.json；qa/cache_persistence_attempt.json；logs/mcp_host_20261115_143932.log；logs/mcp_host_20261115_143932.log.err；logs/blender_5.2.4_r5_access_violation.crash.txt。缺失交付项逐项写入 EXIT_G1_FLAIL_r5.json 的 evidence，缺失文件 SHA 为 null。

待处理：交派活 runner / Jarvis 核收本轮 FAIL；更新版本未排除本次磁盘缓存切换崩溃。根因尚未确认，不能仅凭栈回溯认定已修复方案。本会话不再尝试 Blender 修复或后续渲染，不续任何旧会话，不进入下游。

官方校验器：本轮 EXIT 写出后按指定 SessionStart 执行 _runner/validate_exit.ps1；最终机器结论以 EXIT_G1_FLAIL_r5.validation.json 为准。runner finally 再执行同一校验器属于既定流程。

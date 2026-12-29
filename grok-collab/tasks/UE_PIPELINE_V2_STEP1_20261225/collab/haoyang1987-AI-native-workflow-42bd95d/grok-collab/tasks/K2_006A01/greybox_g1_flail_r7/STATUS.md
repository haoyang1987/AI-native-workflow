# G1_FLAIL_r7 阶段状态

结果：FAIL。该片仅作为本轮失败诊断交付，不进入下游；不自动开 r8。

session：01a1e3a6-8014-73d2-b193-fc23f65291c8
阶段：G1_FLAIL_r7；hop=1；执行机：公司 PC BJQJPC-0853。
HEADER_OK：2026-11-16 17:19:21 Asia/Shanghai。模型与档位来自本轮 runner：gpt-6-astra / ultra / default。

本轮最终保留：取消旧 F106 墙体自动碎裂；家具按最终物理轨迹真实几何接触后的下一帧释放。五件接触/释放分别为 DESK_WORK.002 F23/F24、DESK_WORK.001 F32/F33、CHAIR_OFFICE.003 F47/F48、DESK_EXEC.001 F67/F68、CHAIR_OFFICE.004 F238/F239。未改链长、主角路线、墙位置、球尺寸、冻结物理数值和 CONFIG。诊断性的碎块网格裁剪及碰撞生命周期替代试验已撤回；最终网格与物理数值比对见 qa/frozen_invariants.json。

失败项（4 项）：
1. 墙：最终最小几何净空 0.0029997634887695135 m，F115 / 3.8s。没有把 3 mm 正净空改判为表面相交；未取得本轮要求的真实表面接触证据，墙保持完整，trigger_frame=null。
2. 原胶囊穿插口径未复验：当前工程不存在明确胶囊代理、Text 或原半径/端点/阈值定义。hits=null，未缩代理、未加豁免、未改阈值。270 行 CSV 明确标 unverified，不能认作 hits=0。
3. 补充实际网格审计确认主角与未碎授权墙在 F131–F153 共 23 帧相交。该 23 帧是新测主角→墙问题，不是旧 Skeleton_06→DESK_WORK.002 的 23 帧。见 qa/hero_wall_mesh_overlap.json。
4. 家具：碎块飞离支撑范围或末帧悬空，且部分砸前桌体被画面裁切。visual_verification_completed=false，all_fragments_landed_verified=false。全片联系表和五件事件图已检查，未伪造落地通过。

已完成验证：
- 官方 Blender 5.2.4，同一 MCP 宿主；无 EXCEPTION_ACCESS_VIOLATION 或 WinError 10054。
- 最终重新烘焙并保存，在同宿主重开；270 个缓存文件 SHA 相符，8 个帧样本矩阵一致。persistent_disk_cache_verification_completed=true；saved_work_reopen_verified=true。
- hand_attachment=true；grip_parent=GP_HeroRig/Wrist_R；shot_length_changed=false；ball_location_keyframes=false。
- 斜俯视透视跟拍保留，三张并排图两侧均为斜俯视。无 ImageTexture。
- 全片 9.0s / 270 帧 / 30fps / 800×1000 / H.264 High / 无音轨；4 张俯视图、3 张并排图、全片联系表已输出。
- G5 第二次执行冻结脚本成功：17:43:49.917103–17:43:59.088791 Asia/Shanghai，截图间隔 9.171688 秒，媒体钟到 9.31 秒，270 帧、零丢帧，静音 1.0×，ffplay 正常退出。首次因缺少证据目录失败，记录保留于 qa/g5_first_attempt_failure.json；脚本未修改，未覆写失败记录。
- 母版、r1–r6 指定文件及 G1_PHYS 的 15 项受保护 SHA 全部一致；RUNNING.lock 未删除或编辑。

成片：out/K2_006A01_g1_flail_L7.mp4
SHA256：03b2c9edc7b7e36ae43975f221abe16e1c07356ca52d13a7b370e4f965380931
最终工作副本：work/K2_006A01_greybox_g1_flail.blend
SHA256：78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab
母版 assembled：9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
母版 modules：17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399

待补资料：原胶囊检查脚本和冻结定义；如后续必须调整冻结几何或物理值，先由浩洋批准。当前阶段到此收尾，不发起新阶段、不上传、不发布。官方 EXIT 校验报告由 _runner/validate_exit.ps1 生成；runner finally 再执行并覆盖 validation 属预期行为。

# G1_FLAIL 阶段状态

结果：FAIL，未达到本阶段成品交付条件。
session：01a1d58c-2245-7892-9d0c-7973c65159f5
stage：G1_FLAIL；hop：1。
记录时间：2026-11-13T23:41:34.044206+08:00（Asia/Shanghai）。

## 事实与影响

本轮只处理指定工作树。工作副本开工 SHA 与冻结值一致，实时 MCP 确认打开本副本。起始场景为 1–270 帧、30fps、800×1000、BLENDER_EEVEE，K2G1_Camera 为 PERSP 斜俯视，50mm。起始材质中 ImageTexture 节点数量为 0。

原链球由三个分离的小球链节和父级旋转驱动，没有链球刚体约束。原 S02 完整墙在 F105 前显示，F106 显示碎块，碎块在 F109 转为动态刚体。以上是本轮直接读取的输入状态，不是新方案通过证据。

调用 work/build_flail.py 时，Blender 宿主发生 EXCEPTION_ACCESS_VIOLATION，MCP 返回 WinError 10054。日志中的宿主 PID 为 38808。断开后仅执行一次进程诊断，未发现 blender.exe；没有轮询。错误发生于首轮设置调用，推断与释放原刚体缓存有关，准确的原生崩溃行尚未确定。

没有保存 blend 修改，磁盘副本仍与起始 SHA 完全一致。未另开 Blender，未杀其他进程，未动 RUNNING.lock。未修改母版、旧 G1/G2/G3、STITCH、其他项目、CONFIG 或用户配置。未上传、发布、调用 Seedance 或渲染 9 秒之后。

## 验收结果

- 链球设置：FAIL。连续链节、球体尺寸、固定链长、Bullet 驱动和目标命中均未完成验证；qa/flail_setup.json 明确 setup_applied=false。
- 链球烘焙：FAIL。baked=false，重放误差未测；不能沿用原碎墙烘焙冒充本轮链球。
- 逐帧穿插：未执行。hits=null，不能声明 hits=0；无逐帧 CSV。
- 新成片：未生成，未执行 ffprobe 成片核验。
- 俯视图、并排图、小屏及联系表：未生成或未执行。
- G5：FAIL。没有新成片，未启动 ffplay，silent_playback.performed=false，无首尾截图；未用抽帧冒充实时回放。本会话未创建需要回收的 ffplay。
- 母版前后 SHA：一致，见 qa/base_sha_before.json 与 qa/base_sha_after.json。
- 本轮技术失败计数：1 次宿主崩溃；验收未完成项按 EXIT 和官方 validation 列示。

## 完整 SHA

母版 assembled：9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
母版 modules：17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
工作副本起始及收尾：3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23
参考片：42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671
G1_PHYS 对照片：80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823
G5 原脚本前后：cae685f74a1a965a6912957cd1880d737dce6b4423962c23895263cc5feb098f

## 已留下的材料与下一步

错误证据：qa/host_failure.json；logs/mcp_host_20261113_233451.log；logs/mcp_host_20261113_233451.log.err。
准备脚本：work/build_flail.py，仅为未通过执行的草稿，不是可直接运行的修复交付物。
参考抽帧：qa/reference_F103.png，仅用于查看输入参考，不是本轮成片或 G5 证据。
未完成清单：out/K2_006A01_g1_flail_L7.mp4; qa/K2_006A01_g1_flail_collision_frames.csv; out/K2_006A01_g1_flail_top_S01.png; out/K2_006A01_g1_flail_top_S02.png; out/K2_006A01_g1_flail_top_S03.png; out/K2_006A01_g1_flail_top_overview.png; out/compare/K2_006A01_g1_flail_S01_sidebyside.png; out/compare/K2_006A01_g1_flail_S02_sidebyside.png; out/compare/K2_006A01_g1_flail_S03_sidebyside.png; qa/g5_playback/start.png; qa/g5_playback/end.png。

本阶段以 FAIL 收尾，随后运行既有 _runner/validate_exit.ps1；不修改或另写替代校验器，不进入下游。若另行安排新会话，应先处理预启动宿主在释放原刚体缓存时的崩溃，再从仍未变更的工作副本继续；本会话不恢复旧会话，不自启新的 Blender。

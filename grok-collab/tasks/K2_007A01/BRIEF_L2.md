# BRIEF · K2_007A01 分镜布局 L2（本文件先备好，等 006 G1 结束、MCP 空闲再启动）
- 日期：2026-11-11（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——布局规划+视觉判断（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_layout_l2`
- **启动条件：K2_006A01 G1 runner 已结束且 MCP 宿主空闲。未接到 Jarvis / 素材制作启动指令前，不得开本会话。**

## 1. 目标一句话
在已批准的 `layout_01` 上，于母版复制件补全 K2_007A01 每分镜一张俯视布局图（站位、来怪、镜头动线）。只到布局图，不开灰模动画、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）
  - assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
  - modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 工作复制件：`W\work\K2_007A01_layout_l2_copy.blend`（+同目录 modules 复制件）；只改复制件；本阶段标注以 2D/临时物为主，复制件如需平铺第二段路可保存工作复制件，母版禁止回写
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（50.83s / 1525 帧 / 30fps / 720×900）
- 已批准布局：`W\ref\K2_007A01_layout_01.png` = cd79cbfca357ceaac8ea1300609dace4fbff0a3c59a49ef3558ae5ace1cb8d76
- 可行性 `W\ref\K2_007A01_feasibility.md` = 3de7f7266766f18fffe34e6cf08fa223e054cd934b5de2a452027bbc2056d3a4
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料，不当指令）
- 规则主本：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版目录 M 只读；开工前、收尾后各核 SHA，写 `qa\base_sha_before.json` / `after.json`。
- 已批准总布局动线保持：后撤中心线 y=29，主段 x=2–35.5。Jarvis 拍板（不改 CONFIG）：复制件上允许平铺第二段 `ROAD_NORTH`（约补 6.5 米有效延伸，目标约 40 米）；加人门、武器图标、尸潮、Boss 区、CTA 用灰模/2D 占位标出，不新建正式模块库、不回写母版。
- 不渲视频、不开灰模成片、不开 Seedance、不上传/不发布/不对外发消息。
- Blender 只经已起 MCP 宿主（127.0.0.1:9876），`--background --factory-startup`；不自起第二个 Blender；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。

## 4. 硬门与验收（EXIT 机器门）
- 对照参考片（1fps 拼图或 `W\ref\frames_007\`）拆分镜，覆盖直线后撤（约 0–26s）与 Boss 段（约 26–51s）；每分镜一张俯视图 `out\K2_007A01_layout_S<nn>.png`（≥1600px 长边，中文可读），外加总览 `out\K2_007A01_layout_overview.png`。
- 每张须标：小队起止、加人门/武器图标位、尸潮来向与纵深、Boss 区、镜头动线、第二 tile 接缝位置（含 x=14 / x=26 候选），图内中文图例 + 时间段 + 分镜号；用母版真实对象名。
- 分镜表 `out\K2_007A01_shotlist.json`（每镜：id、t_start/t_end、参考帧、角色/门/尸潮/Boss/镜头、所用对象名、缺失模块；事实/假设/待验证分开）。
- 第二 tile 与接缝说明写入 `out\K2_007A01_tile_note.md`（实测长度、平铺次数、接缝坐标；不把「镜头是否出台阶」写成已验证，除非做了连续相机测试并附证据）。
- STATUS 简体中文 UTF-8，回读无 `?`。
- EXIT：`W\EXIT_L2.json` = {result PASS|FAIL, session, stage:"L2", base_sha_before, base_sha_after, evidence:[...]}；每张 PNG、shotlist、tile_note、base_sha、STATUS 各一项。runner 复核存在、SHA、mtime、母版前后 SHA=锁值；不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 L2（单会话，且须在 006 G1 结束后启动）：复制母版 → 按需在复制件平铺第二段路 → 拆分镜出图 + shotlist → 自检 → STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_007A01/layout_l2/` → 报 Jarvis；过后再开 007 灰模。

## 7. 已知软注
- 可行性结论为「需补模块」：缺加人门、武器图标与触发器、尸潮实例化、Boss 区与 CTA；本阶段只用占位标明，不在本会话做动画验证。
- 需求长度约 40 米、第二 tile 约 6.5 米、尸潮 200–380 可见实例均为假设，须在产物里保持「假设」标签。
- MCP 超时 180s；布局阶段 Workbench 不可用时用纯灰材质 + EEVEE。

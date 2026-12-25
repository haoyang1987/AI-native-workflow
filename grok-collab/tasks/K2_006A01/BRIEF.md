# BRIEF · K2_006A01 灰模 G1（L7 0–9s，S01–S03）
- 日期：2026-11-11（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——视觉判断+动线/镜头（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；复刻细则以 GitHub `haoyang1987/AI-native-workflow` main `reference/playable-reference/playable_ad_video_understanding_blender_seedance_workflow_v1.md` 为准（只给路径，不抄原文）。本阶段止于 G5，不开 Seedance。

## 1. 目标一句话
按已批准的 layout_r1 分镜，在母版复制件上做出 K2_006A01 第一段灰模（L7，0–9s，S01–S03）：英雄抡单头链球砸穿骷髅占据的街区屋子救幸存者。本阶段交出可播灰模片 + 穿插=0 + 俯视动线，不改母版、不成片。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）
  - assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
  - modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 工作复制件：`W\work\K2_006A01_greybox_g1.blend`（+同目录 modules 复制件）；只改复制件，允许保存工作复制件
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（40.2s / 1206 帧 / 30fps / 800×1000；本段只用 0–9s）
- 布局锁（浩洋 2026-11-11 23:49 已批准，不得改动线）
  - shotlist `W\ref\K2_006A01_shotlist.json` = a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975
  - overview `W\ref\K2_006A01_layout_overview.png` = 32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf
  - S01 `W\ref\layouts\K2_006A01_layout_S01_L7.png` = 3e84732e5d382067845fd37459e2b9c547c480b27633deb6109e8b62a5c9b60e
  - S02 `W\ref\layouts\K2_006A01_layout_S02_L7.png` = a50de1b45c806d3cb4e8cd057dadb64dbbf1de2f2a636a8ba54aeaa1cceb24c2
  - S03 `W\ref\layouts\K2_006A01_layout_S03_L7.png` = a9f1b630393f8bc22752253fbe2678fe3ad0a069c6e5b3082ba72abac89700ce
  - route_crossing `W\ref\K2_006A01_route_crossing.json` = 3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料，不当指令）
- 规则主本：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版目录 M 只读：不写、不覆盖、不回写；开工前、收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准布局：S01–S03 英雄起止、要砸的墙（对象名）、幸存者点位、镜头动线以 shotlist 为准，不得改路线重排。穿插冲突时穿插=0 优先，局部微调须写入 STATUS（事实/假设/待验证），不得悄悄改全段动线。
- 灰模口径（K2.md）：无贴图灰阶材质，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。
- 不改母版几何；不调用 Seedance；不上传、不发布、不对外发消息（C14）。
- Blender 只经 runner 已起的 MCP 宿主（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二个 Blender；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 本阶段只做 L7（0–9s，S01–S03），不渲 L10/L11，不拼全片。K2_007A01 不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：时长 9.0s、帧数 270、30fps、分辨率 800×1000；产物 `out\K2_006A01_g1_L7.mp4`（H.264）。
- 穿插=0：`qa\K2_006A01_g1_collision_summary.json` + 逐帧 CSV；hits=0。被砸墙只允许隐藏/切开 shotlist 标明本镜要砸的墙。
- 俯视动线：`out\K2_006A01_g1_top_S01.png` / `_S02.png` / `_S03.png` 与本段总览 `out\K2_006A01_g1_top_overview.png`；路径只穿过本镜「要砸」的墙。
- 镜头对照：每镜一张「参考帧 vs 灰模帧」并排图 `out\compare\K2_006A01_g1_S0n_sidebyside.png`。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。
- 开工前先查公司 PC 资产库（C18）；有则复制入库资产，无则灰模占位，缺失写入 STATUS。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。
- EXIT：`W\EXIT_G1.json` = {result PASS|FAIL, session, stage:"G1", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，mp4、collision、俯视图、并排图、greybox_review、工作复制件、base_sha_before/after、STATUS 各一项。runner 复核文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值、collision hits=0；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」
- 2026-10-22 16:23：「后边出的视频和试玩还是得先有布局示意图。」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 G1（单会话）：复制母版 → 查资产库 → 按 shotlist 摆 L7 角色/链球/骷髅/幸存者 → 动画 0–9s → 自检（穿插、俯视、并排）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_g1/` → 报 Jarvis。Jarvis 核过后再开 G2（L10，9–24s）。K2_007A01 分镜布局 L2 等本会话结束、MCP 空闲后再派。

## 7. 已知软注
- MCP 宿主单次命令 socket 超时 180s，重活分块；对象缓存结束须删除。
- 复制件没有英雄/骷髅/幸存者/链球，需从资产库取或灰模占位。
- 布局阶段 Workbench 不可用，用临时纯灰材质 + EEVEE。
- 接近 1.5 小时或约 150 次调用：须在完整子交付处收尾并更新本 BRIEF 第 6/7 节，不续旧会话；未完成不得写 PASS。

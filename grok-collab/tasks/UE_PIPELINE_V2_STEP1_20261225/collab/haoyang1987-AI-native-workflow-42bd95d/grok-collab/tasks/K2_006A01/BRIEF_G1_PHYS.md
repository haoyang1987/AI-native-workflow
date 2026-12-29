# BRIEF · K2_006A01 灰模 G1 镜头+物理修订（L7 0–9s，S01–S03）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——镜头与物理均需视觉判断（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock。若 007 G1 已占 MCP，等其收口再开，不要双开。007 尚未上锁则可先开本阶段（浩洋正在看 006）。STITCH 已作废，不要再拼旧三段。**

## 1. 目标一句话
浩洋 2026-11-12 09:28 定：「006要做出物理碰撞的效果，视角与参考保持一致。」在已核 G1 复制件上重做 0–9s 成片：成片相机改为与参考片一致的斜俯视透视跟拍（禁止再出正下方 ORTHO 成片），S02 砸墙改为可见刚体碎裂，而不是隐藏墙体。不改母版、不改已批动线、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改旧 G1 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\K2_006A01_greybox_g1.blend` = c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3。拷到 `W\work\K2_006A01_greybox_g1_phys.blend`（含 `work\assets\C18\`），拷后先核 SHA=c3f165ef… 再改，只改本目录。
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（本段只用 0–9s）
- 已核旧成片（只对照，禁止覆盖）：`K2_006A01_g1_L7.mp4` = 045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7；EXIT_G1.json = cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399
- 布局锁（动线仍冻，成片相机不再用 shotlist 的正下方 ORTHO）：shotlist = a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975；overview = 32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf；S01 = 3e84732e5d382067845fd37459e2b9c547c480b27633deb6109e8b62a5c9b60e；S02 = a50de1b45c806d3cb4e8cd057dadb64dbbf1de2f2a636a8ba54aeaa1cceb24c2；S03 = a9f1b630393f8bc22752253fbe2678fe3ad0a069c6e5b3082ba72abac89700ce；route_crossing = 3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96
  上述文件放入 `W\ref\` 与 `W\ref\layouts\`，文件名与 layout_r1 相同。
- 规则：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读；开工前、收尾后各核 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准动线不得改：S01 hero [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。穿插=0 优先，局部微调写入 STATUS。
- 灰模口径：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。不调用 Seedance；不上传、不发布（C14）。
- 不改、不覆盖旧 G1/G2/G3 工程树及其 EXIT/STATUS/mp4；不拼 0–40s；不渲 9s 之后。
- Blender 只经已起 MCP（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二份；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 007 不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：9.0s、270 帧、30fps、800×1000；产物 `out\K2_006A01_g1_phys_L7.mp4`（H.264，无音轨）。
- **成片相机（硬）：** 必须与参考片同一类视角——斜俯视透视跟拍。禁止把成片渲成正下方 ORTHO。布局 shotlist 的 ORTHO 只用于俯视验收图，不得作为成片相机。按参考帧对齐：俯仰/方位、英雄在画面中的位置与体量、镜头随英雄移动；残余偏差写入 STATUS，不得把「俯视规划相机」写成已对齐。
- **物理碰撞（硬）：** 参考 3–5s 有撞墙和碎片外溅。S02 三个可砸对象 `WALL_BREACH_3M_INST_000`、`WALL_BREACH_DEBRIS_INST_000`、`BREACH_FRAME_INST_000` 在砸前须是完整墙段（不得直接用现成缺口），命中后用刚体碎块崩开并落地，肉眼可见，禁止只隐藏/切开而不出碎块。链球命中要有可见反馈；本段时间窗外不得砸其他对象。先查 C18，有可复用破碎件则用，无则灰色碎块占位并写入 STATUS。
- 穿插=0：`qa\K2_006A01_g1_phys_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙不再列入静态固体；动态碎块不计入胶囊固体 BVH，但仍与地面/未砸墙做刚体碰撞。
- 俯视验收（正俯视，与成片相机分开）：`out\K2_006A01_g1_phys_top_S01.png` / `_S02.png` / `_S03.png` 与 `out\K2_006A01_g1_phys_top_overview.png`。
- 镜头对照：每镜一张「参考帧 vs 新成片帧」`out\compare\K2_006A01_g1_phys_S0n_sidebyside.png`，两边须同为斜俯视，不得再出现「参考斜俯、灰模正俯」。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）；另写 `qa\camera_vs_ref.json`（每镜成片相机类型、关键参数、与参考的差异）。
- STATUS 简体中文 UTF-8，回读无 `?`；session 写真实会话 id，不要 unknown。
- EXIT：`W\EXIT_G1_PHYS.json` = {result PASS|FAIL, session, stage:"G1_PHYS", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，须含 mp4、collision、俯视图、并排图、greybox_review、camera_vs_ref、工作复制件、base_sha_before/after、STATUS 各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写 EXIT 前先备份；复核存在、SHA、mtime、母版前后 SHA=锁值、旧 G1 锁值未变、collision hits=0、mp4 为 9.0s±0.08 / 270 帧 / 30fps / 800×1000、成片相机不是正下方 ORTHO（以 camera_vs_ref 为准）；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-12 09:28：「006要做出物理碰撞的效果，视角与参考保持一致」
- 2026-11-12 09:24：「006 拼成 0–40 秒全片，保留 9 秒和 24 秒两处切镜」；「006 先不开 Seedance，我再看看灰模」（拼片改到本轮 G1–G3 都通过后再做；Seedance 仍不开）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 G1_PHYS（单会话）：拷旧 G1 复制件并核 SHA → 按参考重配成片相机 → S02 完整墙段+刚体破碎 → 动画 0–9s → 自检（穿插、俯视、并排、相机类型）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_g1_phys/`（勿写入 greybox_g1/、greybox_g2/、greybox_g3/）→ 报 Jarvis。通过后再开 G2、G3 同口径修订。不开 Seedance，不拼旧片。

## 7. 已知软注
- 旧 G1 并排图已证实成片为正下方 ORTHO，与参考斜俯视不一致；本阶段必须改掉。
- 碎块数量以「命中可读、崩开落地」为准，不必做成片级粒子。骷髅被击飞可做简化刚体，写入 STATUS。
- MCP 超时 180s，重活分块；Workbench 不可用时用纯灰 + EEVEE。近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。

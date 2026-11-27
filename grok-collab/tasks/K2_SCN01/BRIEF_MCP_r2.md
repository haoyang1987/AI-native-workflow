# BRIEF · K2_SCN01 Blender MCP 扩面 r2（草稿，未派）
- 日期：2026-11-13（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）
- 工程目录（建议，启动前由 Jarvis 确认）：W=`C:\Users\Administrator\k2_scn01\mcp_pilot_r2`（新目录）。禁止写入 `mcp_pilot_r1`、`v3e_r9_build`、走廊旧树。
- **本文件为草稿，未接到 Jarvis 启动指令不得开会话。** 启动条件：006 G2_PHYS、007 下一步（L4 及若已开的后续）、KOA_18149U01 r3 布局均已收口，且 MCP（127.0.0.1:9876）空闲；无第二份 Blender。扩面排在上述生产任务之后。不杀其他任务进程。不改母版、不开 Seedance。

## 1. 目标一句话
浩洋 2026-11-13 16:41（Grok 选择卡）定：「Blender MCP 扩面」。在 r1c 已 PASS 的基础上，把试点从「走廊短走通上对比 MCP 与原脚本」扩到可复用的标准门禁，并在下一批模块/任务上按同一套方式验证。本轮仍只在复制件上操作，不回写母版。

## 2. 已有事实（r1c，不编）
来源：`/workspace/tasks/K2_SCN01/mcp_pilot_r1_STATUS_r1c.md`、`mcp_pilot_r1/BRIEF.md`、本卡 TASK.md。
- 试点范围只有两件事：①逐帧穿插检查（300 帧，胶囊 r=0.35m、h=1.7m）；②俯视动线图。再与原脚本（promote collision audit / walkthrough_R 俯视 path overlay）对比。
- 结论：CHAIN_DONE，SELFCHECK_MCP=PASS（10/10）；MCP 与原脚本 hits 均为 0，`hits_equal=true`，`max_abs_delta_min_clearance_m=0.0`；动线 verdict=CONSISTENT，300 帧 `max_abs_delta_m=0.0`，俯视 plan / path_overlay / route 三张 PNG 像素完全一致（changed_pixel_count=0）；路径 (26.6, 12.0)→(35.0, 12.0)，约 8.40m。
- 稳定性：`failures=0 timeouts=0 cancellations=0 reconnects=0 host_restarts=0`；19 次 MCP 调用均 ok；只绑 127.0.0.1:9876。
- 母版 assembled 未变 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；复制件未 save。
- 选型（r1 已定，本轮不重选）：mcp-for-blender 2.2.6；后台宿主 `_mcp\mcp_bg_host.py`（上游不支持 `--background`，r1 已用 shim）。
- 已绕过、本轮不得回退的问题：①JSON 超命令行长度（Windows CreateProcess os error 206）→ 分块 MCP 写临时 JSON 再本地组装；②Material.use_nodes 弃用警告被 PowerShell 截断 → 已去掉弃用访问；③单次 MCP 命令 socket 超时 180s，逐帧须分块（≤50 帧/次）。
- 试点之后的生产使用（事实，见 006 / 007 各 BRIEF）：公司 PC 上 006、007 的灰模和布局已经经同一 MCP 宿主（127.0.0.1:9876）跑过，包括穿插检查和成片。因此「扩面」不是「开始让 006/007 用 MCP」（已经在用），而是把 r1c 那套对比过的检查做成可复用标准，并扩到尚未用这套标准门禁验证过的模块/任务。
- 浩洋原话本身没有写出扩到哪几个模块、做到哪一步。下面 §3 是 Jarvis 根据已有事实给的建议范围；与原话不完全重合的部分标「建议」，找不到的写「待补」。

## 3. 建议的扩面范围（建议，待 Jarvis 在派活前确认或浩洋另说）
下一批只做这些，做完即收，不顺手下一项：

**A. 把 r1c 的 MCP 穿插+俯视对比收成可复用脚本（建议）**
- 在新目录把 r1c 已验证的调用方式（分块 ≤50 帧、临时 JSON、127.0.0.1:9876、禁 save_mainfile、禁改全局 config.toml）整理成可被其他任务 EXIT 引用的检查脚本，不改 `mcp_pilot_r1` 旧树。
- 验证：用 r1c 同一段走廊走通（同一 300 帧、同一复制件起点）回归一次，SELFCHECK 仍须 10/10，hits 与 r1c 记录一致（r1c MCP collision_summary = 20dda29b5f6a03adf3935977fc959643bbb6e96af63494ed649807c4757f5672，compare = 0db838f203ccbca692311c919db54369720dd339e5c9ba8a226d6af663d3ecad）。不一致则 FAIL，不得把「差不多」写成 PASS。
- 是否写入 skill `blender-greybox-delivery` 正文：待补（本轮 BRIEF 不改 skill，除非 Jarvis 另批）。

**B. 换一段已经过门的生产切片做交叉验证（建议）**
- 候选（均已核 PASS，只读，不重渲、不改工作副本）：
  1. K2_006A01 G1_PHYS 0–9s / 270 帧（成片 80e3d7ee…，工作副本 3ad2ac9b…，已有 collision_summary d3354f83…）——含刚体碎块，比 r1c 的静态走通更接近生产。
  2. K2_007A01 RG2 16–26s / 300 帧（成片 0ee24379…，工作副本 f5b286bb…，collision_summary 1109a064…，含尸潮 horde_wall_hits）。
- 建议本轮只选 **其中一段**（优先 G1_PHYS，因为刚体碎块是 r1c 没测过的；若 006 G2_PHYS 当时仍占着同一份工作副本，改选 RG2）。验证方式：MCP 按 r1c 同口径重跑穿插（胶囊参数与该任务原 EXIT 一致，不得擅自改 r=0.35/h=1.7 去套另一套），与该任务已核 CSV 对比 hits 与逐帧差值；出对比 JSON + 俯视叠加。hits 不一致先查口径（碎块是否计入固体——G1_PHYS 规定动态碎块不计入胶囊固体 BVH），口径差写入 STATUS，不得改已核 EXIT。
- 不把交叉验证失败直接写成「原 EXIT 作废」。

**C. 不在本轮扩的（明确不做，除非浩洋或 Jarvis 另说）**
- 不扩到 Seedance、不改母版模块库、不把 MCP 接到公司 PC 以外的机器（r1 只在 BJQJPC-0853 跑通，其他机是否已装：待补）。
- 不把布局出图、成片渲染、G5 回放改成「必须走 MCP」——这些 006/007 已在用 MCP 做渲染，但 r1c 只对比了穿插和俯视，渲染一致性未经 r1c 那种 MCP-vs-脚本对照，本轮不做渲染对照（待补：是否需要）。
- 不并行第二份 Blender。不重跑 r1b（两次均 FAIL，已跳过）。

**D. 待补（文件里找不到，不编）**
- 浩洋「扩面」是否指定了具体模块名单或条数。
- MCP 宿主是否要写成公司 PC 常驻标准服务，还是继续按任务由 runner 拉起。
- 走廊以外的 SCN01 模块（警局、仓库、诊所、街道）是否要各做一条 300 帧走通。
- 与 blender-greybox-delivery skill 的正式合并时间。

## 4. 冻结与禁止
- 母版与 r1c 目录只读；只在 `W\work\` 复制件上操作；复制件默认不 save_mainfile（与 r1 相同）。若交叉验证必须读 006/007 工作副本，只读打开，不写回。
- Blender 只经 127.0.0.1:9876；`--background --factory-startup`；不开 GUI；不开外网端口。
- 不开 Seedance；不发布/上传；不强杀进程；禁 priority；不 sleep/轮询；不改 `~/.codex/config.toml`。
- MCP 调用失败不得用脚本结果或旧 r1c 数字冒充本轮 MCP 结果。

## 5. 交付与验收
- `SELFCHECK_MCP_r2.txt` / `.json`（OVERALL=PASS|FAIL）；`qa\compare_r2_vs_r1c.json`（A 项回归）；`qa\compare_r2_vs_prod.json`（B 项交叉，若执行）；稳定性 `qa\mcp_stability.json`；母版前后 SHA；STATUS.md 简体中文 UTF-8，事实/建议/待补分开写。
- EXIT：`W\EXIT_MCP_r2.json` = {result, session, stage:"MCP_r2", base_sha_before, base_sha_after, evidence:[…]}。A 项回归失败不得写 PASS。合法 JSON 一次写成。runner 覆写前先备份。
- 收口：证据拷回 box `/workspace/tasks/K2_SCN01/mcp_pilot_r2/` → 报 Jarvis。不直接发卡浩洋（Jarvis 核后再定是否给浩洋看扩面结果）。

## 6. 浩洋原话（仍生效）
- 2026-11-13 16:41（Grok 选择卡）：「Blender MCP 扩面」
- 2026-11-02 13:43 批 MCP 试点（周报 ai_weekly_20261102 第 2 项；原文待补完整句子，以当时 TASK / BRIEF 记载为准）
- 2026-11-01 17:58：「走廊 r1 过并升母版」（母版锁值来源，本轮不改）

## 7. 软注
- r1c 的 AABB 中线投影曾记 solid_crossings=1（SITE_PERIMETER_WALL），compare 判为围墙 AABB 记账效应，与胶囊 hits=0 分离；本轮延续「以胶囊 hits 为硬门，AABB 记账写入 STATUS」 ，不得把该项重新打成穿墙 FAIL。
- 若派活时 006 G2_PHYS 工作副本已在改，B 项不要选正在改的目录。

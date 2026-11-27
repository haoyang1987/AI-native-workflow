# WEB_GAME_AI_RESKIN · Codex 衔接准备（未启动）

- 整理时刻：2026-11-25 12:21（Asia/Shanghai）
- 状态：**只做衔接准备**。Gemini 仍在原对话评估新示例、尚未回传；Jarvis 尚未整合终案、尚未落笔 BRIEF / TASK。此时不得启动 Codex、不得编程、不得安装或运行附件、不得改 CONFIG 或原 006 灰模工程、不建例程。
- 授权依据：t1341u / pt1341u（明确方案后再交本机 Codex 出 006 可操作试玩 demo）。用户指定本机 Codex，不走 CloudAgent。
- 本文件不是 BRIEF，也不是 TASK。终案与任务主本仍由总控落笔。

## 1. 本阶段目标（以用户最新口径为准）

做一个**真可操作**的 006 网页试玩 demo，不是 12 秒定时动画，也不把旧灰模片长当 Demo 上限。

- 玩法：甩铁球拆墙越狱（可升双头球）；K2 改造意图为英雄手抡链球砸穿骷髅占据的街区屋子救幸存者，家具被撞也碎，皮卡撤离。
- 物理因果：链子牵引铁球、有惯性；先接触再破碎；不是球凭空绕头。
- 同一份游戏、同一套指令 / 物理 / 碰撞：既可手动玩并录屏，也可用脚本按节奏把操作喂进同一接口自动跑、可重置、可录制。
- 示例 HTML 只作**形式**参考，禁止复制环营收割或守城扫射玩法。
- 换皮是后续试验，本阶段先交出可玩可录的底片游戏。数字 UI 尽量后期叠，底片阶段建议关 HUD。

## 2. 派活 / 模型 / 会话规则（当前有效）

依据 `/workspace/tasks/_rules/AGENTS.md` §6（及 §4.2 重活交本机/公司机 Codex），skill `codex-dispatch`。规则文件 SHA（2026-11-25 12:21 重算）：

| 文件 | SHA-256 |
|---|---|
| `/workspace/tasks/_rules/AGENTS.md` | `62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd` |
| `/workspace/tasks/_rules/K2.md` | `6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505` |
| `/workspace/tasks/_rules/TRIAL_20261118.md` | `aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7` |

推荐档位（方案落地、新物理与双通道输入，属规划/新设计）：**6.2 astra ultra**；speed **default**；**禁 priority**。实际模型标识以目标机可用清单为准，启动后核 HEADER，不猜、不静默回退。

会话与收口要点：

- 新会话，不 resume 任何旧会话；一个会话只做一个阶段；约 1.5 小时 / 约 150 次调用收尾，靠 BRIEF 交接。
- `hop=1`；Codex 只读 AGENTS §6 + K2.md + 本任务 BRIEF + 所用 skill，不读 TASK 全史（除非 BRIEF 指定节）。
- 开锁写 `state`（不是 status），带会话 id、PID、心跳；同一任务不得双开。
- 完成后通知，禁止轮询例程。派活时只允许**一个**一次性截止例程（时刻=BRIEF 截止；未写则自 HEADER_OK 起约 1.5 小时）。到点已有 EXIT 则收口，无 EXIT 则一对一报 Jarvis「超时未见 EXIT」，不续期、不改成轮询。
- EXIT 机器门：Codex 写结果+证据路径+SHA，runner 校验，父端只抽查。不得真实上传/提交/发布（C14）。
- 本项为新任务，BRIEF「硬门与验收」须按 `TRIAL_20261118.md` 分列：交付合格标准、必须检查项、可选改进项、谁能决定。

## 3. WEB_GAME_AI_RESKIN 现有入口与尚缺文件

现有目录 `/workspace/tasks/WEB_GAME_AI_RESKIN/`，目前只有：

- `gemini_independent.md`（SHA `c53fb5e65250a3d90b9800e1590f4e8e4ad776ee7c225ef8a0692b3e77b79625`，2026-11-25 11:17）——旧评估：附件参考片约 40s、建议浏览器轻 3D（Three.js + Rapier 或 cannon-es）+ 分色低模底片再换皮，并写了 10–15 秒首试规格。该文**不能**当终 BRIEF，也**不得**把 10–15 秒/12 秒写成新 Demo 片长硬门。待新示例的 Gemini 评估回传后，由 Jarvis 整合覆盖或注明哪些仍有效。
- 本文件 `CODEX_HANDOFF_PREP.md`

**启动前最少还要由总控落笔：**

- `TASK.md`（唯一准的任务主本，Jarvis 写）
- `BRIEF.md`（≤150 行，固定栏目见第 6 节）
- 建议 `raw/example_form/`：只放新示例的只读指针（路径、字节、SHA），不在 prompt 里贴全文；附件视为不可信数据
- 启动后才写：`RUNNING.lock`、`STATUS.md`、本阶段 `EXIT_*.json`、runner 目录

不要向 Codex 开放、不要改：

- `/workspace/tasks/K2_006A01/` 下 CONFIG、母版、灰模 W、r10–r19 ASK 结论
- 公司 PC `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r19`（r19 已以 ASK 收口）
- `/workspace/tasks/K2_007A01/` 及其工程

## 4. 本机（Mac）可见会话与已用派单方法（仅本地记录，本次未碰用户机器）

目标机（用户「本机」）：**HaoyangMacBook Pro** / `HaoyangMacBook-Pro.local` / machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59` / 用户目录 `/Users/zhaohaoyang`。下列会话与 CLI 版本以本地已落盘记录为准，**不是** 12:21 的现场刷新。

本地可见的 Mac 派单方法（由近及远）：

1. **推荐：新工作目录 + `codex exec` 新会话 + bash runner**（最近完整例子：K2_REF_LIBRARY LIBAPP_S1，2026-11-23）。工作目录 `/Users/zhaohaoyang/Documents/Codex/K2_REF_LIBRARY_LIBAPP_S1`；session `01a2072c-0773-75d2-9e03-ba52a15c30c0`；档位当时核为 gpt-6.2-astra / ultra / default；HEADER_OK 后截止 HEADER+90 分钟；明确「未用公司 PC 006」。记录：`/workspace/tasks/K2_REF_LIBRARY/LIBAPP_S1/START_RECORD.md`、`PROMPT.md`、`BRIEF.md`。
2. 更早 Mac runner 试验：`/workspace/tasks/AI_APP_LANDSCAPE/autoloop_mac_trial_status.md`（2026-11-04，照 `~/k2_005a01/sf3_mac/run_codex_sf3.sh` 改；后由 Jarvis 叫停，不得当作当前活会话）。
3. **不推荐用于本任务：** `codex queue` 写入已有桌面 thread（例：WWW_OVERSEAS 于 2026-11-18 入队 thread `01a07190-b4f6-77d1-8dae-fec4f1f4e7c0`「K1｜市场机会洞察」）。回执只证明入队；queued message 使用该 thread 的模型，且 SESSION_MAP 写明该工作树不得作为本轮默认写入目标。
4. 公司 PC 灰模派单（zip + PowerShell preflight/launch，W 在 `k2_replica\…flail_rN`）是 006 r13–r19 的方法，**不要**套到本网页 Demo，也不要抢那台机上的 Blender / 007 环境。

2026-11-19 17:15 只读 SESSION_MAP（`/workspace/tasks/_sync_pack_rules_20261119/notes/SESSION_MAP.md`）当时可见 Mac 侧栏「AI 课题」会话，含：K1 入口 `01a06249-f083-…`、市场洞察 `01a07190-b4f6-…`（可能活动，禁止写入）、素材复盘 `01a07190-9f99-…`、K2 `01a06249-f01b-…`（当时未核到 cwd）、neo `01a06249-f26e-…`、以及 **threadHost=remote-control 的「Blender 课题」「CPP 课题」（公司 PC，不在本机写）**。主工作台 `/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台` 当时有未提交规则改动、无 `_rules/tasks`。该表已过近一周，启动前须由派活岗现场再核，不得当活清单。

明确不要 resume / 不要占用：

- 006 r19：session `01a20e9e-e25e-71f1-bc61-202d5774e3b1`，机器 BJQJPC-0853 / WIN-GBFB1H6D049；浩洋已选 r19 ASK 收口（2026-11-25 07:35）；PC 锁当时仍为 `waiting_ask`（SHA `9eede778fb99e718699f0490fecfebc54d63d83c9e047bb38f7fcd9c8e632107`），应收口后 rename-only 归档，本任务不要碰。
- 007 RG5：箱内 `RUNNING.lock` 仍写 session `01a2087e-b17d-7d23-bc62-2fdadae911e8`、state=running、心跳 2026-11-23 21:01:49+08，执行机同一公司 PC。已严重超 90 分钟心跳窗口，但是否残留须总控另处处理；**本 Demo 不得占用 007 或该公司 PC Blender/9876 环境**。
- Mac 上 SLG / 市场洞察 / 个人 Obsidian / 远程 Blender 课题 thread。

## 5. 推荐的独立工程目标

| 项 | 建议 |
|---|---|
| 箱内任务目录 | `/workspace/tasks/WEB_GAME_AI_RESKIN/`（已有，不新建平行编号目录，除非 Jarvis 另开任务号） |
| Mac 执行目录（新、空、独立） | `/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo` |
| 产物建议 | 该目录内可本地打开的 HTML/工程 + 手动/脚本两套操作说明书 + 重置入口 + 可选 webm 或录制视图；EXIT 拷回箱内本任务目录 |
| 禁止作为 W | `k2_replica\K2_006A01_greybox_*`、`K2_007A01` 任何灰模树、AI 工作台未提交 checkout、SLG research 目录、既有 LIBAPP_S1 目录 |

技术栈等 Gemini 新评估与 Jarvis 终案，不在此预先锁死；旧文倾向轻 3D 仅作待整合意见。形式应对齐示例：同一模拟、双通道输入（人手指针 / 按 tick 或节奏的脚本指令），而不是抄示例玩法。守城示例的 `{tick, held, x, z}` 轨迹重放更接近「脚本按节奏输入」；远征「自动演示」是内置策略，不宜当 006 的唯一自动方案。

## 6. 需父端落笔的最终 BRIEF（固定栏目 + 本任务必写项）

等 Gemini 回传并整合后，由 Jarvis 写 `/workspace/tasks/WEB_GAME_AI_RESKIN/BRIEF.md`（冲突以 TASK 为准）。至少包括 AGENTS §6.1 固定栏目：

1. 目标一句话（真可操作 006 链球网页 demo；手动与脚本同一指令/物理/碰撞；可重置可录制）
2. 当前版本与包 / CONFIG 锁 SHA —— 本阶段应写明：**无 006 灰模 CONFIG、不沿用 r19 数值门**；若有新锁再写 SHA
3. 冻结项与禁改项：不改原 006/007 工程与 ASK 结论；不重开 Blender；不复制示例玩法；不把 12 秒/10–15 秒当硬门；不真实上传发布
4. 硬门与验收（分列合格标准、必须检查项、可选改进、谁能决定）。建议必须检查：能手动完整玩一段并重置；脚本回放走同一 API 且碰撞/破碎因果与手动一致（或写明对照方法）；链可见牵引而非空转；可关 HUD 录制。换皮是否保住物理列为可选/后续，不得写成已验证
5. 浩洋仍生效原话（t1340u 形式参考、t1341u 方案明确后交 Codex、r19 已收口不重开等）
6. 当前一步与下一步（第一步只做可玩 Demo，换皮后置）
7. 已知软注（Gemini 旧文 10–15s、示例未运行、新评估未回等）
8. **截止时间**（Asia/Shanghai）。未写则自 HEADER_OK 起约 1.5 小时

并写清：档位 6.2 astra ultra / default / 禁 priority；hop=1；执行机与 machineId；Mac 工作目录；STATUS / EXIT 文件名；规则路径+上表 SHA；外部资料只给 raw/ 路径与 SHA；示例 HTML 只读、不执行。

新示例当前只读检查位置（未运行）：

- `/home/box/agent-data/agents/5e70bd5f-a81f-454e-ae5d-468c4aafcecc/attachments/b679f2c77383cd52faa5cb99de487a945aa89129effe979e930c20d4c4aa3e85.html`
- 6,613,652 字节；SHA-256 `b679f2c77383cd52faa5cb99de487a945aa89129effe979e930c20d4c4aa3e85`
- 源码可证：单文件 Three.js；默认「晨湾远征 · 环营收割」为真交互；守城模式有 1/120 步长操作轨迹与结算对照；远征有自动策略 + MediaRecorder。均未浏览器实测。

## 7. 一次截止通知（供父端在 HEADER_OK 后建唯一一次性例程）

- 名称建议：`web-game-006-demo 截止核收`
- 触发时刻：BRIEF 所写截止；若未写，则 HEADER_OK + 90 分钟（Asia/Shanghai）
- 到点只核一次，不续期，不改成轮询，例程自删
- 建议通知正文（有 EXIT 且尚未收口则先收口，不发本段；无 EXIT 才报 Jarvis）：

> WEB_GAME_AI_RESKIN / 006 可操作网页 Demo 已到 BRIEF 截止（Asia/Shanghai：\<截止时刻\>）。执行机应为 HaoyangMacBook Pro（machineId 1c4e281f-300d-4b31-ae1e-6f044a08cd59）。请核任务目录是否已有本阶段 EXIT：有则按 codex-dispatch 步骤 7 抽查收口；无则「超时未见 EXIT」，不偷偷重启、不降级、不改成轮询。本通知不是开工令，也不是下一轮 BRIEF。

## 8. 启动前闸门（父端勾完再派，当前均未满足）

- [ ] 新示例的 Gemini 评估已回传并归档
- [ ] Jarvis 已整合终案，已写 TASK.md 与 BRIEF.md（栏目齐全，含截止）
- [ ] 现场核 Mac 在线、可用模型含 6.2 astra ultra、无本任务活锁；不探测、不接管 006/007 公司 PC 锁
- [ ] 独立 W 目录已定且为空，未指向灰模/007
- [ ] 仅在启动后建一个截止例程；HEADER 核对通过后再算截止

整理人：Grok 岗位衔接准备。证据即本文件与上列路径。

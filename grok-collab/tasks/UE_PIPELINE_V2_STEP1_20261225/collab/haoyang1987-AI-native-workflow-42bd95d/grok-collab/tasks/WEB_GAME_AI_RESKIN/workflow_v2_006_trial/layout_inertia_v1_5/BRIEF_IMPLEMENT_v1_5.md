# 006 布局与操作 v1.5 · 实现 BRIEF

- 日期：2026-11-30（Asia/Shanghai）
- 阶段：IMPLEMENT_v1_5_LAYOUT_INERTIA（hop=1，新会话）
- 批准：浩洋 18:14 在 Jarvis 私聊原文（父端已用 ReadTranscript 核见，Jarvis 会话 position 7555，speakerId `cu:480160861`，不是只凭转述）。DECISIONS 记为 t1627u。

## 目标一句话

以 v1.4 正式包为底座，按已冻 v1.5 增补把场景改到靠近 006 原片布局（不是上一版），并把操作改成只保留单摇杆移动、铁球靠走位惯性甩起；官方 EXIT=PASS 后交 Jarvis 转浩洋。本轮先出包，不做桌面实拖。

## 浩洋最新原话（必须按原句执行）

场景要靠近视频的布局，不是上一版的，还有就是操作规则上，只需要单摇杆移动就好，不需要单独操作铁球，铁球是靠移动的物理惯性模拟甩起来的。

转圈验收原话仍生效：身体跟着动，不能只有铁链在甩。须在只用单摇杆走位时成立。

仍有效：不要因为不影响效果的细节问题就终止流程；正式包一出来就交实拖，不要只交截图或短录屏就停。

## 当前版本与包 / CONFIG 锁 SHA

- 技术说明增补 v1.5：`layout_inertia_v1_5/TECH_PLAN_v1_5.md` SHA256 `c5dbcff4fae1b74fcfa508f553e7e2d6adff3c08f5bb31b0f6b71476840b4f51`（4019）
- 已批契约增补：`layout_inertia_v1_5/CONFIG_V1_5_ADDENDUM.json` SHA256 `ece794e6efa2d9dd16f1d7de1c4243c65a9d549eb49a1c3b42f74a4ff670080a`（2075）
- 行动表与空间表补表：`layout_inertia_v1_5/LEVEL_PLAN_v1_5.md` SHA256 `325e23329ea0bd7e75216a98cce176b5a637a514e5b021b6718a0c1274b5e38f`（1908）
- 拍板：`layout_inertia_v1_5/DECISIONS_v1_5.md` SHA256 `4630e12e26109a96eb236144f378f3d18d8e31eaa71a9fbbd54381c4a279b96e`（1598）
- 用词：`layout_inertia_v1_5/WORDING.md` SHA256 `6738499bc619e3f2147094da0c6c6a5abcdd12265bc78944c10e37aeb1f3f8b8`（379）
- 当前冻结登记（只读，不改写）：`workflow_v2_006_trial/FREEZE_TECH_PLAN.md` SHA256 `573f620538c3f3c2e7a5eebd3c30de3f6f74cf5f63fbe45fb86c389838f7125a`（6064）。上一版备份 `FREEZE_TECH_PLAN.md.bak_v1.4` SHA256 `0a6ecf11347b47f58814760e21db9888ebfe5c2bba123f4380a094c7e1d5ff40`（8372），不要改写。
- v1.4 增补（正文不改）：`expand_combat_v1_4/TECH_PLAN_v1_4.md` SHA256 `3181138b0826c65d7285e591491f32584b971b95636d7e067e6b36f5f9d3f555`（5866）；`CONFIG_V1_4_ADDENDUM.json` SHA256 `2bbcbb0228fe169ea2101705b1431ed5828916d9a430deffa72e889c12d6aab5`（2938）；`LEVEL_PLAN.md` SHA256 `fc92ae043801fedf319ff4a99bec68e2d6deae3e1ac476195a49b151c477f11e`（8036）；`DECISIONS_v1_4.md` SHA256 `daf889e5ab228bb7846c6bfc336f86f139ec0d49ddab9fb143c0ed25fa31355d`（1659）。
- v1.2 正文 `TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285）；v1.3 增补 `TECH_PLAN_v1_3.md` SHA256 `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201）；已冻 CONFIG 快照 SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`（2476）。以上旧正文字节一律不改。
- 改写起点只读原件：`006_v1.4_expand_combat_playable.zip` SHA256 `ae67c3ac354a4bfab2addd6ac59a5ef0cbf9f6852886e6572d3c6a0bac5b305f`（11163607）。不得覆盖。对照包 `69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5`（11160974）与 EFFECT_3 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`（6339129）也不得覆盖，且 EFFECT_3 不得再当布局或构图样板。不要用 Mac 另包 `351a1a2d…`。
- 布局主对标原片 `/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4` SHA256 `42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671`（5935383），以及抽帧目录 `workflow_v2_006_trial/refs/effect_goals_v1_3_frames/orig/`，尤其 `orig_t00p00_open.png`、`orig_t07p00_inside_breached_room.png`、`orig_t35p00_later_art_layout.png`。公司原片不得上传外部 AI；实现只使用已抽帧和本机只读核对，不要把视频字节发送到模型会话。

## 冻结项与禁改项

- 不改已冻 CONFIG 快照字节；v1.4 战斗与经济数值只按原增补保留，不得默改。v1.5 只覆盖布局对标与操作输入。
- 不改：半径 0.34/0.425/0.51 m、每档质量 2.80 kg、链长 2.16 m、门净宽 3.00 m、墙顶 2.40 m、梁下净高 2.30 m、砸墙/打怪双门 4 m/s 与 1.15 Ns、升棚 8/12 普通砖、容量 8/12/16、升球 10/12。墙上不挂血条。待救者不受击。不改成双球。
- 已批分档与掉落不得改：8 段初档可破掉普通砖 24；`B-front`/`B-back` 要 2 档、`C-front`/`C-back` 要 3 档，掉高级砖 12。小怪 30 血，伤害 10/15/30，Boss 90 血掉 12 币，全图金币 48。救出 C 房须先清掉该房小怪和 Boss。墙段 ID、房间角色和档位映射保持不变。循环仍是 1 个开敞基地 + 纵向 3 间房。
- 本轮已解冻：`TECH_PLAN.md` 第 3 节既有实例坐标，以及 v1.4 的 `C-boss` 脚点 (0.00, −17.20)。必须按原片重摆；`C-boss` 仍在 C 房、面朝破口，不得与原骷髅、待救者、桌柱重叠。重摆后必须在 STATUS 或独立坐标表交回新坐标，不得把旧坐标继续写成已冻准绳。
- 本轮已解冻并必须移除：独立 `swing` 位，「按住驱动握把绕当前面向挥动」，以及任何单独甩球输入（按住空格、按住场景、第二根摇杆、甩球按钮）。新输入载荷精确为 `{x,z}`。试玩摇杆随手指触点浮现，不固定位置。WASD 或方向键只映射为同一套移动，不能变成第二种甩球操作。松开摇杆后，球链继续接受惯性与接触，不得在松手时被强制收回或冻结。
- 「握把发力甩开」不再作为单独操作门。改看走位惯性能否把球甩开，并仍有份量。
- 不要整份搬晨湾 `schema.mjs` / `march/runtime.mjs`。
- 禁止 resume：`01a22bd1-1015-7532-bd12-dd38c69d390f`、`01a22b44-58d2-7952-9a11-827d963aff60`、`01a22590`、`01a224bc`、`01a2216d`、`01a22165`、`01a221c5`、`01a21d0f`、`01a21db6`、`01a21fac`、`01a21e20`、`01a220d8`、`01a21bbb`、`01a22267` 及更早禁名单。必须全新会话，不得 resume v1.4 或对照版会话。
- 不要踩 `006_expand_combat_v1_4`、`006_editor_compare`、EFFECT_3 核验目录、007 目录；不要用家里电脑做实现；不要改共享 TASK.md / 规则层；不要自建例程；不要解锁、关屏保或轮询；不要把过程发给浩洋；一律不得删除任何文件。公司原片/模型/内部工程不得默认上传外部 AI。
- 必须改门、改半径/质量/链长或改已批数值才能保住砸墙或打怪则停住交回，不得自行改这些项。发现技术说明有错则停止实现、交回修订，禁止静默回退、禁止默改已批数值。

## 硬门与验收

- 交付合格：工作目录写出可运行正式包（建议 `006_v1.5_layout_inertia_playable.zip`，新 SHA，不覆盖 v1.4/对照包/EFFECT_3 原件）、`STATUS_IMPLEMENT_v1_5.md`、`HEADER_IMPLEMENT_v1_5.json`、`EXIT_IMPLEMENT_v1_5.json`，以及重摆后的新坐标表。EXIT 须含 result、session、stage、evidence（对象列表，路径+全长 SHA）。Windows 与 Mac 都能解压启动（保留 Unix 属性，含 `start.command` 与 `start.cmd`）。
- 必须检查：HEADER 实核 model=`gpt-6.2-sol`、effort=`max`、tier=`default`、priority 未开、sandbox 为 workspace-write + elevated、新会话非 resume；底座与契约文件 SHA 与上表一致；布局按原片抽帧重摆，不对标 EFFECT_3；输入只剩 `{x,z}`，包内与试玩界面不再出现单独甩球控件；只用单摇杆或等价 WASD 走位就能把球甩起并有份量，松手后不强制收回；转圈用语为「身体跟着动，不能只有铁链在甩」，且在只用单摇杆走位时成立，不得写成完整链弧或绕身一周才算过；转圈不得挤进左侧长凳（若长凳随布局移动，相对新位置仍成立）；STATUS 用词「左侧长凳」，禁止「长决」「甥」；v1.4 墙分档、伤害、Boss、救援、升棚升球规则仍成立；3 档大球仍须能过 3.00 m 门洞。
- 可选改进：广告体积、9:16 录屏等次要，不挡交包。
- 谁能决定：本轮官方 EXIT=PASS 只表示能生成（及本机/工作副本能打开的证据若有）。能生成 ≠ 能跑 ≠ 桌面手拖 ≠ 效果定稿。桌面实拖等 Jarvis 另派，不得因屏保或桌面核验尚未可跑而整条停住，也不得把 CDP 探针写成手拖 RAN。交包由 Jarvis 发给浩洋。不影响效果的细节不得停流程。

## 当前一步与下一步

- 当前一步：在公司 PC 工作目录 `C:\Users\Administrator\Documents\Codex\2026-11-30\006_layout_inertia_v1_5` 用 v1.4 正式包只读拷贝开工，按本 BRIEF 与 v1.5 契约实现并出包，写 HEADER / STATUS / EXIT 与新坐标表。
- 下一步：官方 EXIT=PASS 且 runner 校验通过后，父端抽查并交 Jarvis 转浩洋。桌面实拖另等派发。

## 已知软注

- 对照包公司 PC r1 与 v1.4 包的桌面实拖都还在等 Jarvis 另派，与本实现出包分开，不要去重开那些核验。
- 本 token 在公司 PC 上可能无法 SendInput（ACCESS_DENIED / 5）；本轮不要求桌面手拖。
- 用词核对：甩=U+7529，凳=U+51F3。禁止「长决」「甥」。

## 截止时间

自 HEADER_OK 起 90 分钟（Asia/Shanghai）。未写死钟点。FAIL/ASK 不自动重开。本岗与本会话都不得自建截止例程或周期性看守。

## 机位、会话与只读材料

- 执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。官方 Codex：现场 WindowsApps `codex.exe`，不要用 `AppData\Local\OpenAI\Codex\bin`。`--ignore-user-config`，`-s workspace-write`，`-c windows.sandbox="elevated"`，`-m gpt-6.2-sol`，`-c model_reasoning_effort="max"`，`-c service_tier="default"`。禁 priority、danger-full-access、bypass、`--resume`。不要改全局 config.toml。
- 只读本 BRIEF、工作目录内 v1.5 与 v1.4 契约与 WORDING、冻结登记及其所列 v1.2/v1.3 正文与 CONFIG 快照、v1.4 正式包只读拷贝、原片抽帧（尤其 t00/t07/t35），以及需要时的 AGENTS §6 与项目规则。不要读 TASK 历史来改已冻口径。不要把原片视频字节发送到模型会话。
- 新锁只写新文件（建议 `RUNNING_IMPLEMENT_v1_5.lock`），收口只写 `state=exited`，不删锁、不改写历史锁（包括 v1.4 已退出的锁）。

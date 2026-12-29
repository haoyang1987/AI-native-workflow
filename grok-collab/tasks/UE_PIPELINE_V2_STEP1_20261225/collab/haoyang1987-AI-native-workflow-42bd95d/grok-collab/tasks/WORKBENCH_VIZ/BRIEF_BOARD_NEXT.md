# BRIEF · 指挥台下一版（三机槽位 + 收紧异常 + L2 审视台）
> 写于 2026-11-26 17:30 Asia/Shanghai｜Web前端开发岗，再交公司 PC Codex 执行（2026-11-26 18:04 改派）｜依据：Gemini 4 Neon 2026-11-25 修正方向（已定，不必再论证）+ 异常口径核证 2026-11-26｜现网 https://board.haoyang-lab.org ｜**本轮不部署**
>
> 执行段已由派活方（AI 应用专家）于 2026-11-26 18:04 Asia/Shanghai 改写。Jarvis 已批准改派公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。家里 PC（WIN-20261115RFX / `087ab802-…`）两趟 Codex（Store 0.171 与桌面 0.169）均因 unified exec CryptUnprotectData 2148073483 无法执行，禁止再在家里 PC 重试。拟议工作目录：`C:\Users\Administrator\codex-runs\board_next`（沿用公司 PC 既有惯例；只读预核时确认路径空闲，不要占用 `C:\Users\Administrator\codex-runs\006_gameplay_v04_scale` 或其它 006 工作区）。档位：精确 slug `gpt-6.2-astra`，reasoning max，service_tier default，禁 priority；不放宽 sandbox（保持 workspace-write），不回退 `gpt-6-astra` / 6.1。hop 仍记 1。锁：`/workspace/tasks/WORKBENCH_VIZ/RUNNING_BOARD_NEXT.lock`（不要复用 `RUNNING_AI_BOARD_S3.lock`，不碰 ECHO 及相关现网刷新锁，不改写 `/workspace/tasks/WEB_GAME_AI_RESKIN/RUNNING_V04.lock` 或 Mac VERIFY 锁）。产物回收到 box：`/workspace/tasks/WORKBENCH_VIZ/out_board_next/`。开跑条件：只读预核通过（6.2 清单 + Python/Git/Node），且 006 v0.4（会话 `01a21738-2150-7820-a0f6-b8f0ae06db6e`，HEADER_OK 17:38:07，截止 19:08:07 Asia/Shanghai）EXIT 与对照图已交回或到点核收后，再 HEADER_OK 写锁开跑。不要碰 v0.4 工作区，不要占用其桌面 Chrome。截止时间：HEADER_OK 起 90 分钟（Asia/Shanghai）。本轮不部署。

## 口径
- 一人只读指挥台，只回答三问：谁在跑、等拍板/待验收、哪里异常。不派活、不填报、不做编排器。
- 首页：3 台执行机槽位（公司 PC BJQJPC-0853 / 家里电脑 Haoyang / Mac）+ 严格真异常 + 待你出场。库存任务列表撤出首页。
- 二层：单趟真实事件轨迹 + 产物审视台。不做扣子式节点亮灯回放，不为画图造埋点（零额外观测税）。
- 异常口径先收紧再改界面。审计结论（硬门来源）：`/workspace/tasks/WORKBENCH_VIZ/anomaly_audit_20261126.md`（sha256 `ccdccfb9485e7cbf75be3b8fec2cfc4f5174480523f322fbaeacbf14566744f8`）。
- 对话选择卡是拍板入口，网页不设平行操作（无选择按钮、无派活/重跑/试运行）。
- 机器门通过只能标「待验收」（蓝/琥珀），不能直接变绿。只有任务卡写明用户验收通过 / 已交付 / 目标达成后才允许绿/已完成。
- 现网 refresh.sh 每 10 分钟、有变才部署。本轮**保持该周期**，不改现网 cron，不新增执行侧事件埋点。页面须标明 `generated_at`（Asia/Shanghai）和心跳距今，让人判断新鲜度。
- 上线必须先给浩洋看过。本轮只出本地/out 预览与自测，**不部署**、不改现网 `s2/`、不改 `refresh.sh` / Access / wrangler。

## 底座（只读参考，禁止写回这些路径）
- 现网生成器：`/workspace/side-tools/ai-board/s2/gen_board.py` sha256 `4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81`（schema_version=3）。
- 现网前端：`/workspace/side-tools/ai-board/s2/index.html` sha256 `8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031`（单文件，fetch 同目录 `data.json`；已用 `__BOARD_PREVIEW__` 可注入预览）。
- 现网渲染：`/workspace/side-tools/ai-board/s2/render_cards.py` sha256 `b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e`。每卡 `decision.card_link` 必须仍是 `tasks/<ID>/TASK.md`，供其改写成 `TASK.html`。
- 现网刷新：`/workspace/side-tools/ai-board/refresh.sh` sha256 `d0140074f0069375b22f3efb563a71fd33beff107c951e4608748a6ec865e79a`（本轮不改）。
- 历史 schema 说明（v1，已过时，只作渊源）：`/workspace/tasks/AI_BOARD/DATA_SCHEMA.md`。以现网 s2 生成器实际输出的 schema 3 为准，本轮在其上做向后兼容增量。
- S3 BRIEF 栏目习惯参考：`/workspace/tasks/AI_BOARD/BRIEF_AI_BOARD_S3.md`。
- Gemini 原文：`/workspace/tasks/WORKBENCH_VIZ/gemini_review_20261125/GEMINI_ANALYSIS_RAW.md` sha256 `41c12688847e8030a1f55b97c6e2d4d9ef9e04311fe46c6cb3743f1d1033988b`。
- 实现史（只读，勿改）：`/workspace/tasks/AI_BOARD/TASK.md`。`WORKBENCH_VIZ/TASK.md` 是 owner 卡，本轮也不改。
- 在现有栈上改：复制 s2 生成器与 index.html 到本轮工作区/out，在副本上改。不要另起框架、不要新仓库、不要新 Worker。

## 本阶段（一会话）
在隔离目录完成 A–E，全部写入 `out_board_next/`（及执行机上的对应 out）。禁止向 `/workspace/side-tools/ai-board/`（含 `s2/`、`public/`、`build/`、`refresh.sh`、`wrangler.jsonc`）写任何文件。

**A `out_board_next/gen_board.py`**：以 s2 生成器为底扩字段、收紧异常口径与分类顺序；`schema_version=4`；保留 schema 3 全部既有键（含 `tasks[]` 旧字段、`alerts[]`、`state_counts`、`pipeline_*`、`decision.card_link`）。推不出的字段一律 `null`，前端显示「未写」或「无」，不编。对写入 `data.json` 的摘录继续走（并扩大到 `runs[].fields`）路径/URL/token 脱敏，不要把本机路径、workdir、machineId、凭据写进可展示字段。

**B 反例自测**：见下方硬门。必须用**夹具目录** + `--now 2026-11-26T17:00:00+08:00` 复现 17:00 口径，禁止拿现网正在变的 `/workspace/tasks` 或 `public/data.json` 当 17:00 金样（17:00 快照已被后续刷新覆盖）。

**C `out_board_next/index.html`**：只读 `data.json`，前端不解析 `TASK.md`。首页三块 + 二层分栏 + 次级「课题档案」。沿用现网深色视觉语言做结构演进，不要炫技，不要画布/连线/思考流动效。不强制 ui-ux-pro-max 等设计 Skill。

**D `out_board_next/DATA_SCHEMA.md`**：写清 v4 增量与旧字段保留规则。

**E 本地预览**：在临时目录跑生成器，再跑只读的现网 `render_cards.py`，用静态服务器打开 `index.html`（可继续用 `__BOARD_PREVIEW__`）。截首页（含空异常态与有运行中槽位态）和至少一张 L2。不部署。

## 异常口径硬门（必须写进生成器，不得只在前端把红灯藏掉）
现网 `classify_task` 只要存在 reasons 就返回「异常」，且优先于「运行中」——这是 17:00「运行中=0」的直接原因，必须改。

1. **`card_stale` 不进首页异常。** 不要仅因 `TASK.md` 满 5 天就进 `home` 红灯或把 `state4` 打成「异常」。暂停 / 已交付 / 等拍板 / 卡片已写明排队或须浩洋开口再恢复的，最多在二层或课题档案里作过期提示（`scope=archive`）。若仍计算陈旧天数，应用相关活动时间（TASK / 最新 STATUS / EXIT / 活锁心跳的较新者），不能只看 TASK.md；刷新与写卡的数秒竞态不得在首页强调。
2. **`status_exit_conflict` 只比较同一会话或同一阶段的 STATUS 与 EXIT。** 禁止用启动收据、旧 FAIL 旗、已取代结果去对后续结论。抽词须避开「失败面板」「非核验完成」「旧 FAIL 旗未改」等转述/业务名词；不要把启动收据里的「完成」抽成 DONE。优先认标题下的结果 / 当前一步 / verdict 字段。已被后续成功 STATUS 取代的 `*.FAIL_*.flag` 不得再当「最新 EXIT」。有活的、心跳未过期的 `running` 锁时，旧 EXIT 不得单独把整卡打成异常。
3. **`session_mismatch`：新会话对更早 EXIT 不报异常。** 仅当当前 running 锁的 session 与一份**不早于该锁启动**的 EXIT 不一致时才可报。有新鲜心跳（≤90 分钟）的 running 锁时，`state4` 必须先是「运行中」，旧冲突不得抢占。mismatch 不得进入首页红灯。
4. **`heartbeat_timeout`：** running 锁心跳>90 分钟仍可探测。若同会话已有更晚官方 EXIT PASS/DONE，或 TASK 已记录核收通过，则降为「锁未清理」卫生项（`scope=hygiene`），不进首页红灯，也不得把该机槽位显示为正在跑。真异常（`scope=home`）仅限：锁仍称 running、心跳已死、且没有被接受的同会话收口、也未被标明放弃/等核收。
5. **满载未到换机门槛（6 轮或 60 分钟）只黄、不算异常**（已有 11-05 口径，保持）。有 `capacity_first_at` 时，满 6 轮或满 60 分钟才红；无该字段时只按满 6 轮变红。黄灯任务仍算「运行中」，可在槽位上出现重试角标。
6. **以 17:00 快照为反例自测（夹具，见下节）：**
   - `WEB_GAME_AI_RESKIN` 不得再被打成异常，必须计入运行中，并占用 Mac 槽位。
   - `K2_007A01` 残留锁不得上首页红灯，也不得占用公司 PC 槽位为「正在跑」。
   - 13 条 `card_stale` 不得上首页红灯（清单见反例节）。

首页「严格真异常」只挂需要立刻干预或将导致本轮失败的硬阻断（例如：无收口的真心跳死亡、已达换机门槛仍未起来的满载、同一会话/阶段且非转述的 STATUS↔EXIT 真冲突、最新有效 EXIT FAIL 且尚无更新结果）。17:00 口径下首页真异常清单应为空，不要把当时 19 条原样搬上首页。

## 界面要求
沿用现网单页 `index.html` + hash 路由，不新开前端工程。

### 首页（一屏内看完三块，不铺库存）
- **三机槽（固定 3 个，不可增减）：** 显示名按「公司 PC BJQJPC-0853 / 家里电脑 Haoyang / Mac」。空闲极简显示「空闲」；在跑才亮课题编号、当前真实阶段（有锁 stage / 证据阶段则用，禁止用预设流水线模板硬猜一排空步骤）、已跑时长或距截止（锁里有 `deadline` 才显示截止，没有就只显示已跑/心跳，不编 ETA）、满载重试（仅在重试时出现）、健康脉搏。
  - 主机映射（锁字段 `host` / `machine` / `exec_machine`，大小写不敏感，任一命中即入槽）：
    - 公司 PC：`BJQJPC-0853`，或 `WIN-GBFB1H6D049`
    - 家里电脑：`haoyang-home-pc`（以及明确等于该槽显示名的 host）
    - Mac：`haoyang-mac`
  - 同一槽多任务：只亮心跳最新的一条，旁注「另有 N 个」，均可点入 L2。
  - 无法映射的 host：不新开第 4 槽；槽区下用一行弱提示「未识别主机：…」，任务仍可进 L2。
  - 卫生项残留锁（已有同会话收口或卡已标明核收/放弃）不得点亮为「正在跑」。
- **严格真异常列表：** 只渲染 `scope=home` 且 `level=red`。可空。空时不要一整屏红，也不要说「系统正常」之类空话；改为弱化展示最近 24 小时已收口（任务卡已写交付/验收通过，不是仅机器门通过）最多 3 条。无则留一句「当前没有需要立刻处理的异常」。
- **待你出场，分两列，均无操作按钮：**
  - 待拍板：课题号 + 一句话决策点（用已有 `decision.one_line` / `pending_decisions`，推不出写「未写」）。
  - 待验收：机器门已通过、任务卡尚未记用户验收/已交付的事项，入口指向 L2 产物窗。
- **首页明确不展示：** 库存总表、按项目分组的进度墙、暂停项列表、流水线节点条、已完成总账、外部情报。全量课题只进顶栏次级入口「课题档案（只读）」，默认不占首页。
- 页头保留数据截至时间（Asia/Shanghai）和「只读，不派活、不写回」。页脚不要堆本机绝对路径。

### 二层（由首页条目或深链点入）
稳定深链：`#/t/<TASK_ID>`（页面初次加载也必须能进对应 L2）。通知通道接入不在本轮，但深链必须可用。
- 顶栏折叠：收起只显一句话目标与版本；展开只读显示生成器已抽出的约束/下一步（仍不在前端解析 TASK.md），并提供已渲染的任务卡 `TASK.html` 链接。
- **左（约 30%）：本趟真实事件轨迹。** 只渲染本来就有的产物时间线：锁开工/换机/满载重试、STATUS、EXIT、机器门校验文件。没发生的步骤不画空框。机器门通过用蓝/琥珀「待验收」，禁止在过门时点绿。不为前端增加执行侧 JSONL/埋点。
- **右（约 70%）：产物审视。** 独立稿、截图、机器门证据、可试玩/成片入口。没有的标「无」，不编、不造外链。预览构建可将已存在的小体积产物（图、html、短视频说明文件）拷到 `build/artifacts/<ID>/`，前端只用相对 URL；拷不了或没有可公开副本的标「无」。不搬终端 stdout 流水账。
- **L2 不做：** 编排画布、节点连线编辑、拍板/派活/重跑按钮、多趟 BI 对比、跨任务拓扑。最多可附一条折叠的「上一趟失败原因」（有证据才写）。

### 课题档案
次级页 `#/archive`：只读清单（含暂停、已交付、过期提示）。不是首页。

## schema 增量（v4，向后兼容）
- 保留 v3 全部顶层键与 `tasks[]` 旧字段。新增只追加，不改名不删。前端以 v4 为准，读到缺字段时降级，不崩。
- 顶层新增建议：
  - `machines[]`：`id`（`company-pc`|`home-pc`|`mac`）、`display_name`、`occupancy`（空闲则 `null`）、`extras[]`
  - `home_alerts[]`：首页真异常（可 `[]`）
  - `hygiene_alerts[]`：锁未清理等卫生项
  - `recent_closed[]`：近 24 小时已交付/已验收，最多 3 条
  - 或在旧 `alerts[]` 上追加 `scope`=`home`|`hygiene`|`archive`；首页不得用未过滤的旧 `alerts[]` 渲染红灯。`card_stale` 不得 `scope=home`。
- `tasks[]` 追加建议：`events[]`、`artifacts[]`（`kind`、`label`、相对 URL 或 `null`、没有时的 `missing="无"`）、`waiting_kind`（`decision`|`review`|`null`）、`machine_slot`。`state4` 取值仍用现有中文枚举；分类顺序必须满足口径第 3、4、6 条。
- `decision.card_link` 继续为 `tasks/<ID>/TASK.md`。不要输出顶层 `taskboard`。
- 时间一律 ISO8601 带 `+08:00`。

## 反例自测（写入 `out_board_next/selftest_counterexamples.log`，id 唯一，`pass`/`passed` 为 true）
用夹具目录构造，`--now=2026-11-26T17:00:00+08:00`。17:00 三条是硬门，缺一则本轮 FAIL。

**17:00 反例（任务 id 必须用真名）：**
1. `WEB_GAME_AI_RESKIN`：`RUNNING.lock` 为 `state=running`，session 新，`machine`/`host=haoyang-mac`，心跳约 2 分钟；STATUS 为新会话「启动收据（入队，非核验完成）」；目录里「最新」EXIT 是更早会话、更早一天的 MODIFY `FAIL`。期望：`state4=运行中`；无 `status_exit_conflict` / `session_mismatch` 进入 `home_alerts`；`state_counts.运行中>=1`；Mac 槽位占用该任务。
2. `K2_007A01`：box 镜像锁仍 `state=running`，心跳已 2 天，`host=WIN-GBFB1H6D049` 且可带 `exec_machine=BJQJPC-0853`；同会话有更晚官方 EXIT PASS/DONE，TASK 已记录核收通过。期望：不进 `home_alerts`；`state4≠异常`（不得因残留锁或「失败面板」误抽词而上红）；公司 PC 槽位不显示为正在跑；允许 `hygiene`「锁未清理」。
3. 下列 13 条 `card_stale` 均不进 `home_alerts`，也不得只靠 stale 把 `state4` 打成「异常」：`AI_APP_LANDSCAPE`（等拍板）、`AI_BOARD`（等拍板）、`INC_B_VID01`（暂停，须浩洋开口再恢复）、`K1_CLIP_WINRATE`（等拍板）、`K2_001A01`（暂停）、`K2_002P01`（暂停；另：旧满载 FAIL 旗早于成功 STATUS，不得报 `status_exit_conflict` 为首页红灯）、`K2_003P01`（暂停）、`K2_004P01`（暂停）、`K2_005A01`（暂停）、`K2_SCN01`（卡片写明排队）、`KOA_18149U01`（卡片写明排队）、`NETPUB_GATE_COURSE`（等拍板，且当天已有新 EXIT，不得因 TASK.md 未改报首页过期红灯）、`WWW_OVERSEAS_CREATIVE`（已交付或待验收皆可，但 `card_stale` 不得上首页红灯）。夹具状态行按审计附录类别书写即可，不必复制生产全文。

**必须同时覆盖的合成反例：**
4. 无收口的 running 锁心跳>90 分钟 → 仍是首页真异常（`heartbeat_timeout` / `scope=home`）。证明收紧没有把真死锁藏掉。
5. 满载 2 轮、未到 6 轮且无满 60 分钟 → 黄、`state4=运行中`，不进 `home_alerts`。
6. 满载已达 6 轮或 `capacity_first_at` 起满 60 分钟且仍 running → 可进首页红灯。
7. 同一会话/阶段 STATUS 与 EXIT 真相反（非转述、非启动收据）→ 仍可报 `status_exit_conflict`。
8. `waiting_ask` 超时不计心跳残留，归待拍板。
9. 卡片同时写「待验收」与「不预称完成」时，不得因出现「完成」二字判「已完成」；应进待验收（不是首页红灯）。
10. 保留并可修正期望的 S3 旧门：缺 EXIT、多把 `RUNNING_*` 都进 `runs[]`、无顶层 `taskboard`、`card_link` 格式非法、render 后缺 `TASK.html`。被新口径改正的旧期望必须改测试而不是放宽口径。

生成器跑完夹具后，再用前端可检测的方式确认：首页异常列表不出现上述 13 条 stale、不出现 `K2_007A01` 红灯、`WEB_GAME_AI_RESKIN` 出现在运行中/Mac 槽。

## 硬门（验收；若走 runner 则由其重算 SHA）
- 产出至少：`gen_board.py`、`index.html`、`DATA_SCHEMA.md`、`data.json`（夹具生成样例）、`selftest_counterexamples.log`、STATUS、EXIT、首页与 L2 预览截图。
- EXIT 首行 `BOARD_NEXT PASS` 或 `BOARD_NEXT FAIL`，其后 `evidence=<相对路径> sha256=<64位>`。禁写 runner 自己的 EXIT/锁/zip（冒写则 FAIL）。
- 自测全过；`schema_version=4`；无顶层 `taskboard`；每卡 `card_link` 合规；在临时目录只读跑现网 `render_cards.py` 后每卡存在 `tasks/<ID>/TASK.html`。
- 页面无派活/拍板/重跑按钮；机器门通过在 UI 上不是绿色已完成。
- 输出文本与页面可见字符不含本机绝对路径、凭据、token。
- **不部署**，不改现网文件，不 push。

## 禁止
- 部署到 board.haoyang-lab.org；改现网 `s2/gen_board.py`、`s2/index.html`、`refresh.sh`、Access、wrangler、`public/`。
- 改规则层（`AGENTS.md`、skills、`_rules`）以及 `AI_BOARD/TASK.md`、`WORKBENCH_VIZ/TASK.md`。
- 为画图增加执行埋点、唤醒大模型写播报文案、另起编排器/新框架/新域名。
- 网页内选择按钮或任何写回。
- 把库存列表或流水线节点条放回首页。
- 扩大收录范围到「无 TASK.md 的目录」（现网生成器只收有 `TASK.md` 的课题，本轮保持）。
- 改 10 分钟刷新周期或在执行机上新写事件总线。

## 本轮不擅自决定的缺口（有则停在书面，不写进默认政策）
下列事项**不要在实现里自作主张扩面**；需要浩洋拍板后再改 BRIEF：
1. 是否把没有 `TASK.md`、但有锁/EXIT 的目录（审计曾记录过覆盖缺口）收入指挥台。本轮保持「有 TASK.md 才入列」。
2. 是否把 L2 深链写入完成通知、超时告警或早 10 点简报。本轮只保证深链可用，不改发送通道、不发消息。
3. 是否把 refresh 加密到 1 分钟级，或要求执行链路写轻量事件文件。本轮保持现网 10 分钟刷新，并遵守零额外观测税。

其余口径（含「待验收」与「不预称完成」不得判已完成、残留锁降卫生项、三机映射）按本 BRIEF 执行，无需再等选择卡。

## 当前 / 下一步 / 软注
- 当前：执行段已填，已派 Web前端开发在家里 PC 起 Codex；本文件不代替上锁，未部署。
- 下一步：夹具自测与本地预览 EXIT → 核验（含 17:00 三条反例）→ 浩洋看过再议部署。部署仍走现有 refresh 通道，由核验方合入，不由本轮 Codex 上线。
- 软注：现网首页其实已不渲染 `card_stale` 卡片，但生成器仍把冲突/会话误报打成 `state4=异常`，并把库存进度墙放在首页；只改 CSS/过滤不够，必须改分类与信息结构。`runs[].fields` 现网可能带 workdir 等本机路径，本轮副本必须脱敏。

# 工作台 S2 规格 v2（只读指挥台）｜v1 2026-11-04 23:30 → v2 23:20 北京时间（按 Jarvis 定案修订）
> **v2 改动摘要**：①卡头加 `taskboard:`、`等拍板自:` 两个字段，旧卡不补，缺了显示「—」；②分组映射硬编码，卡头 `组:` 优先；新增「学习」组；③新锁统一用 `state` 键，读取兼容 status/state，认不出的值归「未知」且不进异常；④会话链接先显示短 ID + 复制；⑤等拍板区加「飞书已推」标记。验收 7 条不变。

## 0. 结论
1. S2 是**只读**看板，只回答三问：谁在跑 / 哪些等浩洋拍板 / 哪里异常。没有派活入口、编辑、写回。数据源有两路，都在 box 本地：`/workspace/tasks`（主）和 `/workspace/tasks/_feeds/taskboard.json`（辅；浩洋 11-04 23:15 定 Mac 导出先不建，S2 内这一路固定显示「未接入」）。
2. 状态统一为 4 态：**异常 > 等你拍板 > 运行中 > 已完成**（再加一个「暂停」，折叠显示）。判定以 RUNNING.lock、EXIT、TASK.md 的事实为准，taskboard 7 态只作补充。字段缺失时一律兜底，**不丢卡**。
3. （v2）历史卡实测：锁字段很不统一（心跳只有 13/32 份锁有），EXIT FAIL 主要是两类：满载 36 轮和硬门。**等拍板时长现在算不出**，因为没有成对的「发卡/拍板」时间戳。S2 先用卡片 mtime 近似，同时要求今后卡里加 `等拍板自:` 字段。

## 1. 历史卡校准（只读扫描，有证据）
| 项 | 实测 |
|---|---|
| 任务卡 | 13 张目录，TASK.md 13/13；字段覆盖：下一步 13、负责人 12、浩洋原话 11、状态 10、编号/项目/当前版本 各 8、创建 2、`taskboard:` 0 |
| 状态写法 | 自由文本，例如「S1r2 待派 Codex…」「v3.7 创意静音过；待…」「已暂停（浩洋叫停）」；还有 4 张卡没有「状态：」行 |
| 版本链 | 两套混用：阶段 `S0…S5/S1a/S1r2/S2b`，版本 `v0.1.x/v2.6b/v03.5/v3c`；常见写法是用 `out_<版本>/` 目录和 `.bak_<版本>_<结果>_<时间>` 后缀留档 |
| RUNNING.lock（含 .bak，共 32 份） | key=value 文本；有 heartbeat 13、session 22、status 14、state 5、hop 4、codex_pid 12；8 份是空的或只有 task 一项 |
| 锁状态取值 | status=RUNNING 7、FINISHED_PASS 3、FINISHED_FAIL 3、STOPPED_NOSKILL 1；state=running 2、finished、FINISHED_PASS、DELIVERED、AWAITING_HAOYANG_PLAYTEST 各 1。大小写和 status/state 两种键名并存 |
| EXIT | 首行写法有 4 种：`S3 PASS`、`PASS <id> codex_exit=…`、`EXIT PASS dist_sha=…`、`EXIT FAIL <类> …`，另有 `EXIT DONE gaps=…`。路径也不固定，可能在卡根目录、`out_*/`、`_pull_*/`、`layout_*/`，或带 `.tmp`/`.bak` 后缀 |
| FAIL 原因（按 EXIT 首行去重） | BLOCKED_capacity_36（满载）3 次（K2_002 v3.7、K2_003 v0.2.9、INC_B 布局）；hard_gate 3 次（K2_003 v0.2.8/v0.2.9/v0.2.10）；gate:status_missing 1 次（AI_BOARD S1）。卡正文里还有门禁 FAIL：创意静音 FAIL（K2_002、INC_B）、SELFCHECK/接缝 FAIL（灰模） |
| 等拍板时长 | **算不出**：「待浩洋…」相关表述有 20 余处，但多数没有起始时间，拍板时间散落在「浩洋原话」里，无法和起点成对匹配 |

## 2. 数据源与读取
- A 路：`/workspace/tasks/*/`，读 TASK.md、STATUS*、BRIEF*、RUNNING.lock（只读当前文件，`.bak` 只用来拼版本链）、EXIT*（递归，排除 `.tmp`，`.bak` 只算历史）。直接在现有 `gen_board.py` 上扩展，产出 data.json `schema_version=2`（只追加字段）。
- B 路：S2 固定显示「未接入」，不读任何 taskboard 数据；导出脚本不在 S2 范围（浩洋 11-04 23:15 定）。将来若批再另开阶段，届时按 `_feeds/taskboard.json` + `exported_at` 超 30 分钟标过期设计。
- 关联：卡头 `taskboard: AI-xx` 对 tasks.identifier。没有关联的议题单独成行，标「仅 taskboard」。

## 3. 统一数据模型（tasks[] 追加字段）
| 字段 | 来源 / 兜底 |
|---|---|
| id, group | 目录名；group 以卡头 `组:` 为准，没有则查下方映射表，还推不出就归「未分组」（不丢卡） |
| state4 | 见 §4；必有 |
| version_current / version_chain[] | 「当前版本：」行；没有就取最新 EXIT/out_ 目录名；都没有为 null，显示「未写」 |
| next_step, owner | 「下一步」第 1 条 / 「负责人：」；缺失为 null |
| run{pid, session, host, hop, heartbeat_at, heartbeat_src, age_min} | lock；heartbeat 缺失时用 lock 的 mtime，并标 `heartbeat_src=mtime` |
| exit_latest{verdict PASS/FAIL/DONE, reason_class, file, at} | 最新的非 .tmp、非 .bak EXIT；reason_class 为 capacity / hard_gate / status_missing / creative / other |
| taskboard_id | 卡头 `taskboard:`；没有则显示「—」 |
| decision{since, since_src, one_line, card_link, session_short, feishu_pushed} | since 优先取卡头 `等拍板自:`（`since_src=field`），没有就用 STATUS/EXIT 的 mtime 近似（`since_src=mtime`，页面标「≈」）；feishu_pushed：卡里有飞书 message_id 行（`飞书 message_id: om_…` 或含 `om_` 的行）时为 true，没有为 false |
| tb{identifier, status, lease_phase, last_event_at} | B 路；为 null 时显示「未接入」 |
| run.state_raw / state_norm | lock 里 `state`，没有就读 `status`；归一为 running/finished_pass/finished_fail/stopped/awaiting/delivered，不写死取值表，用关键词匹配，认不出的归「未知」（只展示，不进异常） |
| stuck_role | 异常时卡在哪个岗位：lock 的 owner/stage 或「负责人」 |

**分组映射表（v2 硬编码，卡头 `组:` 优先）**：K1_CLIP_WINRATE→K1；K2_001A01、K2_002P01、K2_003P01、K2_004P01、K2_005A01、K2_SCN01、KOA_18149U01→K2；INC_B_VID01→孵化；AI_BOARD、AI_APP_LANDSCAPE、SLG_INTEL→AI应用；ECHO_MERGE→学习。NEO、发行提效暂无卡，空组不显示。组序：K1/K2/NEO/孵化/发行提效/AI应用/学习（「学习」是个人组，和公司组分开，排最后）。

## 4. 状态判定（自上而下，命中即停）
1. **异常**：lock 的 state_norm=running 且 age_min>90；或最新 EXIT 是 FAIL 且之后没有新 lock 或新版本；或 lock 有 `capacity_retries≥1` 且仍在跑（标「满载重试」）；或 tb.status=blocked、lease_phase=uncertain；或 lock 与 EXIT 的 session 对不上。
2. **等你拍板**：最新 EXIT 是 PASS/DONE 且卡没有关单（「状态」不含 已交付/完成/已暂停）；或 lock state 含 AWAITING_HAOYANG；或「状态」含 待浩洋/等浩洋；或 tb.status=in_review。
3. **运行中**：lock 的 state_norm=running 且 age_min≤90；或 tb.status=in_progress 或 lease=running 且事件时间新鲜。
4. **已完成**：「状态」含 已交付/完成，或 state=DELIVERED，或 tb.status=done。
5. **暂停**（折叠）：「状态」含 暂停/叫停，或 tb.status 为 backlog/todo/canceled。都没命中的归「其他进行中」，**不丢**。
- taskboard 7 态合并：in_progress→运行中；in_review→等你拍板；blocked→异常；done→已完成；backlog/todo→暂停（待派）；canceled→隐藏。两路冲突时取更严重的那个。
- state_norm=未知 的锁不参与异常或运行中判定，卡片按其余规则落位，锁上标「未知状态」。
- 阈值 90 分钟沿用 DATA_SCHEMA 的 residual 口径。

## 5. 页面结构（三区，一屏）
- ① 顶部「等你拍板」：每张卡一行，含一句结论（STATUS 或 EXIT 摘要 ≤40 字）、已等时长（来自 mtime 的标「≈」）、卡链接、会话短 ID + 复制、「飞书已推」标记（有 message_id 才显示）。
- ② 「异常」：类型标签（心跳超时 / 满载重试 / EXIT FAIL / 会话不符），注明卡了多久、卡在哪个岗位、证据文件。
- ③ 「进度」：按 7 组分组（含「学习」），每卡只显示当前版本、下一步、负责人、四态色点，不铺历史（版本链点开再看）。
- 页脚：A/B 两路各自的数据截至时间（北京时间）。

## 6. 刷新与链接
- 沿用 refresh.sh：每 10 分钟生成，有变化才部署。B 路 S2 内不刷新。
- 卡链接：指向 GitHub 同步仓库（`_sync_github.sh`）里的 TASK.md 路径，**待验证**同步频率。会话链接：lock 里的 `session` 是 Codex 会话 UUID，**定案：先显示短 ID（前 8 位）+ 复制按钮**，可点 URL 以后再接；taskboard 议题用本机 URL 时含令牌，**禁止**放进页面。

## 7. 验收（必 FAIL 反例，任一判错即不过）
1. lock status=RUNNING、心跳 91 分钟前 → 必须进「异常/心跳超时」，进「运行中」即 FAIL。
2. EXIT 首行 PASS、卡「状态」未写已交付 → 必须进「等你拍板」。
3. 没有 `taskboard:` 字段、没有「状态：」行的卡（现有 4 张）→ 必须出现在页面上（归「其他进行中」），丢失即 FAIL。
4. lock 没有 heartbeat 字段 → 用 mtime 判定，并显示「心跳来源=mtime」；报错或空白即 FAIL。
5. `EXIT_*.flag.tmp` 是 FAIL、正式 EXIT 不存在 → 不得当作最新 EXIT。
6. `_feeds/taskboard.json` 不存在 → B 路显示「未接入」，A 路照常渲染；整页报错即 FAIL。
7. 页面源码里出现 taskboard 令牌 URL、账号或个人绝对路径 → FAIL。

## 8. 不做
派活或重跑按钮、任何编辑或拖拽改状态、写回 TASK.md、锁或 taskboard、调用 taskboard 的写接口、在页面里暴露 cloudflared 入口。

## 9. 开工前必核（继承 plan 末尾）
- 对照 dashi-taskboard v1.1.22 源码和个人版 patches，核全接口路由与 phase 取值；没核全之前，B 路映射不落代码。
- 心跳规则不改；codex-dispatch 新开的锁必须带 heartbeat；旧锁用 mtime 兜底。
- Mac 导出定时任务、taskboard cloudflared 入口：浩洋 11-04 23:15 定先不建、不动，不在 S2 范围。

**已定（Jarvis 11-04，由 Jarvis 落笔）**
- 卡头新增 `taskboard:`、`等拍板自:`（写进模板和 AGENTS.md）；旧卡不补历史，缺了显示「—」。
- 分组按上方映射表；卡头 `组:` 优先。
- 新开的锁状态键统一用 `state`，只约束新锁；**codex-dispatch 要同步这一条（Jarvis 落笔）**；S2 读取兼容 status/state。
- 会话链接先用短 ID + 复制。
- 等拍板区加「飞书已推」标记，读卡里的 message_id 行。

## 10. 风险
锁和 EXIT 写法多样，解析容易漏，要按 §1 的样本做回归。mtime 兜底会把「手动改过的旧锁」误判成新鲜。等拍板时长只是近似，可能误导优先级。B 路过期时可能出现两路矛盾。

## 11. 事实 / 假设 / 待验证
- 事实：§1 全部数字（下方命令可复现）；gen_board.py、refresh.sh 已在 `/workspace/side-tools/ai-board/`。
- 假设：90 分钟阈值适用于所有 runner；「状态」关键词能够区分关单。
- 事实（v2 补）：现有 13 张 TASK.md 里没有飞书 message_id 行（`grep message_id|om_` 无命中），所以上线初期「飞书已推」标记会全部不显示，属于预期。
- 待验证：会话可点链接（以后再接）；飞书 message_id 行的固定写法（建议 `飞书 message_id: om_xxx`，由 Jarvis 定模板）；GitHub 卡链接的时效；taskboard phase 全枚举；等拍板起点字段能否落地。

## 证据
- `find /workspace/tasks -name 'RUNNING.lock*'` 之后逐键 grep：heartbeat 13/32、session 22/32、status 14/32、state 5/32、hop 4/32；空或只有 task 一项的 8 份。
- `grep -hoE '^(status|state)=' …|uniq -c` 得到 §1 的锁状态取值。
- `find -name 'EXIT*'` 后看首行：见 §1 的 FAIL 原因；例如 `EXIT FAIL BLOCKED all capacity 36 rounds 2026-11-04T15:50`（K2_003）、`FAIL ai_board_s1 gate:status_missing`（AI_BOARD）。
- 用 python 扫 TASK.md 关键字覆盖：结果为 `{'下一步':13,'负责人':12,'浩洋原话':11,'状态':10,'编号':8,'项目':8,'当前版本':8,…}`。

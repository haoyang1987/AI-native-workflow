# 指挥台数据契约 v4

生成器读取任务根下直接子目录的 TASK.md 和既有锁、STATUS、EXIT、校验文件。输出为同目录静态页面消费的 data.json。时间统一为带 +08:00 的 ISO 8601。标量缺证据时用 null，集合缺证据时用空数组。界面显示“未写”或“无”。下表给出与 v3 消费者的接口关系。

## 顶层与兼容

| 字段 | 语义 |
| --- | --- |
| schema_version、generated_at、source_root | 版本为 4。generated_at 是生成时刻。source_root 保留键，值为逻辑根 tasks。 |
| stage_order、status_columns、counts、state_counts | 沿用 v3 分组与中文状态枚举。新鲜运行可与必须干预的独立红灯同时存在。 |
| group_order、group_counts、pipeline_steps、pipeline_counts | 保留 v3 分组、推断步骤及计数，供旧消费者读取。 |
| tasks、alerts | 全量卡与全量提示。每条提示都带 task_id、type、text、evidence_file、age_min、stuck_role、scope、level。 |
| machines | 固定 company-pc、home-pc、mac 三项，含 display_name、occupancy、extras。空槽的 occupancy 为 null。 |
| unmapped_runs | 有活动证据、缺少已知主机映射的运行项，结构与 occupancy 相同。 |
| home_alerts、hygiene_alerts | 前者是 alerts 中 scope=home 且 level=red 的子集。后者收集 scope=hygiene。 |
| recent_closed | 零至三条 {task_id, at}，按可核对的卡片收口时间倒序，范围为生成前 24 小时。 |

顶层不输出 taskboard。tasks[].taskboard_id 与 tb 均保留。stage_order、pipeline_step 是兼容字段，页面轨迹只读 events。

### 任务卡保留字段

| v3 字段 | v4 取值 |
| --- | --- |
| id、project、group、owner、version、version_current、version_chain、next_step、status_text、stage | 保留类型。来自卡片或既有文件的文本先脱敏。 |
| status_column、state4、needs_haoyang、pending_decisions | state4 仍取运行中、等你拍板、异常、已完成、暂停、其他进行中。待拍板与待验收沿用“等你拍板”这一旧枚举，由 waiting_kind 细分。 |
| updated_at、stale_days、task_md_path | stale_days 用 TASK、有效 STATUS／EXIT 与活动锁心跳等相关证据的最近时间计算。task_md_path 改用相对卡片路径。 |
| run、runs、lock | runs 保留任务顶层每把有效 RUNNING*.lock。run 为主记录，lock 兼容旧摘要。心跳缺字段沿用锁 mtime，并在 heartbeat_src 标来源。 |
| exit_latest、exit_flags、latest_status | exit_latest 展示最近有效的官方 EXIT，含 verdict、reason_class、file、at 等。无法识别的 EXIT 使用兼容值 UNKNOWN。exit_flags 保留历史来源名。latest_status 保留 file、mtime、excerpt。 |
| decision、alerts、stuck_role、taskboard_id、tb | decision 保留 since、since_src、one_line、card_link、session_short、feishu_pushed。每个生成态 card_link 必须精确对应 tasks/<ID>/TASK.md。 |
| pipeline_step、dwell_min、next_actor | 保留旧流水线口径与“未知”枚举。 |

run／runs 保留 lock_file、file、fields、state_raw、state_norm、phase、pid、session、host、hop、heartbeat_at、heartbeat_src、age_min、started_at、capacity_*、is_primary 等旧字段，追加 stage、deadline、machine_slot、occupies。fields 只公开状态、时间、阶段、会话、主机和重试等允许的输入键。工作目录、机器私有标识和鉴权字段在此处省略。摘录、决策文案与文本产物再过滤本地绝对路径、外链及凭据。引用的证据文件名使用任务根内相对路径。

## 运行与异常

| 输入证据 | 分类与显示 |
| --- | --- |
| running 锁，心跳不超过 90 分钟，仍有当前运行 | 优先计运行中。锁有 started_at 时可显示已跑时长，有 deadline 才显示距截止。每条槽占用还带 task_id、host、stage、heartbeat_at、heartbeat_age_min 与满载记录。 |
| 心跳超过 90 分钟 | 缺少收口时为 heartbeat_timeout，home/red。更晚的同会话官方 PASS／DONE，或卡中对应的核收、暂停、放弃、等机核收记录，使锁转入 hygiene，释放槽位。 |
| 满载 | capacity_retries 达 6，或明确的 capacity_first_at 已过 60 分钟，产生 capacity_retry 红灯。缺首次满载时间只看轮数。门槛前为黄色 capacity_retrying。 |
| 同趟结论相反 | 同会话或有可核对的同阶段标识才比较。不同会话、互相矛盾的阶段不配对。显式 verdict、结果、当前一步优先；启动收据、历史转述、业务面板名不参与判定。PASS 与 DONE 同向。 |
| 更早会话、旧重试旗 | 运行中的新会话按自己的证据归类。后续成功 STATUS 取代的带时间戳 FAIL 旗只保留历史来源。锁启动后另一会话的 EXIT 可产生 hygiene/session_mismatch。 |
| 有效 EXIT FAIL、缺 EXIT | 本趟有效 FAIL 尚无收口时为 exit_fail。当前步骤明确要求 EXIT 且本趟确实缺件时保留 missing_exit。 |
| waiting_ask、卡片久未活动 | waiting_ask 归待拍板。五天以上无相关活动可产生 archive/card_stale，供 L2 和档案查看。 |

主机匹配 host、machine、exec_machine，忽略大小写。公司槽识别 BJQJPC-0853 和 WIN-GBFB1H6D049，家里槽识别 haoyang-home-pc 与家里电脑 Haoyang，Mac 槽识别 haoyang-mac。每槽按心跳时间倒序，同一任务去重。主项写入 occupancy，其余写入 extras，可分别进入 L2。

## 审阅与收口

| tasks[] 增量 | 内容 |
| --- | --- |
| waiting_kind | decision、review 或 null。机器门 PASS／DONE 或卡片待验收对应 review。历史收口后另有明确决策时展示当前决策。 |
| machine_slot、current_stage | 主运行的槽 ID 与锁或证据写明的阶段。槽位未知可为 null。 |
| goal、constraints、next_step | 折叠栏消费的一句话目标、约束与下一步。next_step 沿用旧键。 |
| events | 每项含 kind、at、label、detail、file、verdict。按时间展示本趟已有的开工、换机、重试、STATUS、官方 EXIT 与机器门证据。仅有重试次数时事件时间可为 null。 |
| artifacts | kind 为 draft、screenshot、gate、playable。另有 label、url、missing。能提供副本时 url 位于 artifacts/<ID>/ 下，缺件时 url=null、missing=无。 |
| closed_at | 卡片写明验收通过、已交付或目标达成，并有可解析的收口时间时填写。缺时间的任务不能进入近 24 小时收口列表。 |

机器门事件保留其原始判定，前端对 PASS／DONE 使用蓝色“待验收”。绿色“已完成”需要卡片中的用户验收、已交付或目标达成证据。“待验收，本卡不预称完成”归入待验收。

可发布的轻量产物取自本趟证据或卡片明确提到的本地文件。文本生成脱敏副本，机器门只摘取来源名、阶段、判定、时间。单文件 HTML 需要自包含。生成器不构造外链，不复制终端输出，缺少可用副本的类别显示“无”。

## 读取与复核

以静态服务器打开 index.html，首页读取同目录 data.json。直接打开 #/t/<ID> 进入当前课题。#/t/<ID>?view=artifacts 聚焦产物窗。#/archive 提供全量目录。生成态数据保留 .md 卡链；参考渲染器在构建副本中改写为 .html。随样例提供的 tasks/<ID>/TASK.html 可直接阅读。

自测命令以一个全新的夹具目录为输入准备范围。命令在该目录下创建带 TASK.md 的快照与合成反例，再通过相同的生成入口检查结果。示例在工作根执行。

~~~text
python out/gen_board.py --selftest --fixture-dir work/recheck --out-dir work/checks --now 2026-11-26T17:00:00+08:00
python out/gen_board.py --root work/recheck/snapshot/tasks --out-dir work/sample --now 2026-11-26T17:00:00+08:00
~~~

交付的 selftest_counterexamples.log 为 UTF-8 JSON；每个 cases[].id 唯一，passed 是布尔值。测试按快照、合成反例、渲染与浏览器分开取证。预览使用快照时钟，平时页面中的心跳和截止提示随阅读时刻更新。

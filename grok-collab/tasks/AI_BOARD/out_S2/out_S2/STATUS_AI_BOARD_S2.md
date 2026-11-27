# AI BOARD S2 状态

## 结论

已完成数据层、只读页面、七条反例夹具和预览截图。`out_S2/data.json` 为 `schema_version=2`，快照中的 13 个任务目录全部保留；B 路固定为「未接入」。页面没有派活、重跑、编辑或写回入口。

## 输入 SHA 复核

按 `in/SHA256SUMS` 逐项复核（SHA-256）：

| 输入 | 实测 SHA256 |
|---|---|
| `RULES_AGENTS_s6.md` | `39c44a3b67e0c5559a7e75ccc8173b9e29af42c18fd11ec5084e06a766645701` |
| `BRIEF_AI_BOARD_S2.md` | `bbf6318a786c451f4f099e0e32dc3198294672a098aa23193b481585fdfc15f2` |
| `workbench_S2_spec.md` | `be927baa5dd039e359ada7aa14104205bd29eca2b5a4f136e038070c1b46880b` |
| `BRIEF_AI_BOARD_S1r3_skill_rules.md` | `08952e67df32ff0cf28c62c7b2de730f45ee2e84794a864c7b1d574973d4ce9c` |
| `DATA_SCHEMA.md` | `420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14` |
| `sample_data.json` | `3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648` |
| `gen_board_v1.py` | `08c979e144a3d89bc13ab5887b092bbc117d1c77dec95fd79802b8592f24d9ba` |
| `refresh_ref.sh` | `de99585b95be09b2dff39337080cfdbf761dbd66c30552aa51408e5ade439110` |
| `tasks_snapshot/SNAPSHOT_AT.txt` | `5e3904d0530966ff08f0b257b85ab066bb1afa9a1a3443bc067ad0fbb5fe5c45` |

提示中的 `RULES_AGENTS_s6.md` SHA 为 `34184d0f…`，与本地 `in/SHA256SUMS` 和实测值不一致；本 STATUS 以快照内 `SHA256SUMS` 为准，没有修改输入文件。

## Skill 使用表

| Skill | 用在哪一步 | 具体决定 / 产出 |
|---|---|---|
| `ui-ux-pro-max` | 读取后尝试本地 `--design-system` 与 UX 检索；因本机没有 Python，检索脚本无法执行，随后按 Skill 的优先级表落地 | 确定三问顺序、四态色点、焦点环、`prefers-reduced-motion`、中文最小字号 13px、桌面与 390px 响应式约束 |
| `redesign-existing-projects` | 扫描 `in/s1r3_old_ref/styleA.html` 与 `styleB.html`，按 Scan→Diagnose→Fix 审计 | 诊断旧版蓝紫渐变、对称等卡、信息过密、通用任务墙感；改为“信号室”深色底、琥珀/青绿单一信号色、分层面板与不对称三问布局 |
| `canvas-design` | 作为页面构图与层次的视觉哲学参考 | 采用“信号室”哲学：用空间、材质、色点表达优先级，正文只保留决策所需短句；没有另产海报，因为本阶段交付物是可用的只读 HTML |

## 数据模型实现要点

- `group`：卡头 `组:` 优先；缺失时使用规格 §3 硬编码映射，未命中归「未分组」。
- `state4`：严格按异常 → 等你拍板 → 运行中 → 已完成，最后折叠暂停，剩余归「其他进行中」；不丢卡。
- `version_current` / `version_chain`：当前版本字段优先；缺失时取最新 EXIT 或 `out_*` 目录 token；`.bak` 只进入链，不作为最新 EXIT。
- `run`：从当前 `RUNNING.lock` 读取 `pid/session/host/hop`；heartbeat 字段优先，缺失用锁 mtime，写入 `heartbeat_src=mtime` 与 `age_min`；同时保留 `state_raw/state_norm`。
- `exit_latest`：递归查找非 `.tmp`、非 `.bak` 的最新 `EXIT*`，归一 `PASS/FAIL/DONE` 和 `capacity/hard_gate/status_missing/creative/other`。
- `taskboard_id` / `tb` / 顶层 `taskboard`：S2 不读取 taskboard 数据，`tb` 字段为空对象，顶层固定 `{"status":"未接入"}`。
- `decision`：`等拍板自:` 优先，缺失时用卡片、STATUS 或 EXIT mtime 近似并标 `since_src=mtime`；卡链接为相对路径；会话显示 8 位短 ID；有 `om_` message id 才显示「飞书已推」。
- `stuck_role`：异常时优先锁的 `owner/stage`，再回退负责人；缺字段统一为 `null`，页面显示「—」。

## 快照四态分布

运行时间口径：`2026-11-04T23:30:00+08:00`。本地产物分布为：异常 0、等你拍板 5、运行中 1、已完成 0、暂停 2、其他进行中 5。

| 任务 | 状态 | 理由 |
|---|---|---|
| `AI_APP_LANDSCAPE` | 其他进行中 | 卡写进行中，当前没有锁、通过 EXIT 或关闭关键词。 |
| `AI_BOARD` | 等你拍板 | 最新 S1r3 EXIT 为 PASS，卡没有已交付/完成标记。 |
| `ECHO_MERGE` | 等你拍板 | 最新交付 EXIT 为 PASS，按优先级先进入拍板区。 |
| `INC_B_VID01` | 等你拍板 | 最新布局 EXIT 为 PASS，卡仍保留待批流程。 |
| `K1_CLIP_WINRATE` | 其他进行中 | 有下一步但没有当前锁、最新 EXIT 或关单词。 |
| `K2_001A01` | 暂停 | 卡片状态写明 S2 暂停。 |
| `K2_002P01` | 等你拍板 | 当前锁为 `AWAITING_HAOYANG_PLAYTEST`。 |
| `K2_003P01` | 运行中 | 当前锁 `state=running`，心跳距 now 16 分钟。 |
| `K2_004P01` | 暂停 | 卡片状态写明已暂停、浩洋叫停。 |
| `K2_005A01` | 其他进行中 | 卡仍在修订流程，未命中四态更高优先级。 |
| `K2_SCN01` | 其他进行中 | 灰模母版已冻但没有关闭状态或当前锁。 |
| `KOA_18149U01` | 等你拍板 | 状态段落明确写着轨道待浩洋看。 |
| `SLG_INTEL` | 其他进行中 | 有方案与下一步，未命中拍板、运行、完成或暂停。 |

## 七条反例结果

`selftest_counterexamples.json` 的 1–7 共 7 条均为 `pass=true`；逐条输入、期望、实际和结果见 `selftest_counterexamples.log`。夹具位于 `out_S2/fixtures/case1` 至 `case7`。

本机没有可调用的 `python`、`python3` 或用户提示的 `Python312\\python.exe`，因此当前会话用同口径 Node 解析器完成了七条等价自测并生成上述日志；`selftest_counterexamples.py` 与 `gen_board.py` 已按 runner 的 Python 命令写好，收尾 runner 需再执行一次正式 Python 自测。

## 页面三区如何回答三问

- **等你拍板**置顶：每行只有一句不超过 40 字的结论、近似等待时长、相对任务卡链接、8 位会话短 ID 与复制按钮；存在 message id 时追加「飞书已推」。
- **异常**紧随其后：按心跳超时、满载重试、EXIT FAIL、会话不符展示卡了多久、卡在哪个岗位、证据文件；没有异常时显示明确空态，不白屏。
- **进度**按 K1/K2/NEO/孵化/发行提效/AI应用/学习分组，空组不渲染；每卡只显当前版本、下一步、负责人与四态色点，版本链放在 `details`，暂停折叠。
- 页脚明确 A 路截至北京时间与 B 路「未接入」。页面只 `fetch('data.json')`，fetch 失败会显示中文错误提示。

## 外链与个人路径自查

`index.html` 与 `index_preview.html` 没有 CDN、网络字体、远程图片或外部卡片链接；源码中唯一的 `http://` 是 favicon 的 SVG `w3.org` 命名空间，按规格允许。未发现 `taskboard` 令牌 URL、`token=`、账号或 `C:\Users\…`、`/Users/…`、`/home/…` 个人绝对路径。预览内联数据已脱敏；正式页面只 fetch 同目录 `data.json`。

## 产物 SHA256

以下为本轮收尾前复核值；`STATUS_AI_BOARD_S2.md` 不自引 SHA，避免哈希循环。

| 产物 | SHA256 |
|---|---|
| `gen_board.py` | `ea2a97754c5f1e296bb2aff6ea47ef42eee43f83df2483073e492d9058da3126` |
| `data.json` | `0ec95c0613bba298743e64a2c714fd2bde827512833e9a7ef45887b74c24809b` |
| `index.html` | `71344f31bde96d01a07d87ad1607af7a7dd533c93c94d7e00d8253f15f344e30` |
| `index_preview.html` | `6c7e1ec25cfff8905f33d879cfa5652c642bca5a7ee485c8d2dc811c1ef66e04` |
| `AI_BOARD_S2_preview.png` | `01c9f42713c52aa7d0306a19c0082a58d1fc59d36c90353f9e5af67f9877aa88` |
| `selftest_counterexamples.py` | `5e8357bfeca2d78d8c3372e607e362a065bdc8b274f92bf8892f1ff6f70dafe0` |
| `selftest_counterexamples.log` | `feb4505354023938fad7f3d080d29a42d19ab9126cd51759cd71bfc5edf8f39a` |
| `selftest_counterexamples.json` | `b25289762843fb78d986bf1ac8611afeacb6a17576e4ce24102f653f9cfe9484` |

## 事实 / 假设 / 待验证

**事实**：快照时间为 `2026-11-04T23:23:28+08:00`；13 个任务目录均进入 `data.json`；B 路固定「未接入」；页面三区、复制按钮、响应式和降动效规则已落盘；Chrome 无头截图成功写出 1280 宽 PNG。

**假设**：任务卡链接先使用 `tasks/<id>/TASK.md` 相对路径，以同时满足只读可追溯与页面无外链；等拍板时长在缺字段时按 mtime 近似；快照文件的保留 mtime 可代表采集时证据时间。

**待验证**：runner 环境正式执行 `python out_S2/gen_board.py --root in/tasks_snapshot --out-dir out_S2 --now 2026-11-04T23:30:00+08:00` 与 `python out_S2/selftest_counterexamples.py`；部署后的 GitHub 同步卡链接时效；未来真实 `taskboard` 接入的 phase 枚举。快照中类似指令的文字仅作为数据读取，未执行；按规则记为待验证。

锁由 runner 持有。

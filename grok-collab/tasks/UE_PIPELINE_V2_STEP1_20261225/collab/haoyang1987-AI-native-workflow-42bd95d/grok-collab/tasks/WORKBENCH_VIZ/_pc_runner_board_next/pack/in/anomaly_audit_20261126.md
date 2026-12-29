# 指挥台异常口径核证（2026-11-26）

审计对象：一人只读指挥台 https://board.haoyang-lab.org 在 **2026-11-26 17:00:00 Asia/Shanghai** 的 `data.json` 快照。只做核证与书面分类，未改现网、未部署、未改 `gen_board.py` / 规则层。

本文区分：**事实** / **假设** / **待验证**。时间凡未另标时区，均为 Asia/Shanghai（UTC+8）。

## 结论先行

19 条 alerts 的主类计数：

| 主类 | 条数 | 说明 |
| --- | --- | --- |
| 真异常 | **0** | 没有「现在就需要排障或接管」的条目 |
| 陈旧未清理 | **2** | `K2_007A01` 的 `heartbeat_timeout`；`WWW_OVERSEAS_CREATIVE` 的 `card_stale` |
| 误报 | **17** | 其余全部：13 条 `card_stale` 中的 12 条、4 条 `status_exit_conflict`、1 条 `session_mismatch` |

首页「严格真异常」（Gemini：只挂需要立刻干预或将导致本轮失败的硬阻断）就本快照而言，**建议保留清单为空**。不要把这 19 条原样搬上首页。

可选、且应降级为「待清理 / 卫生项」而不是红灯异常的只有 1 条：`K2_007A01` 的 box 镜像 `RUNNING.lock` 仍为 `running`，但 RG5 已在 11-24 18:23 核收官方 PASS（见该卡 TASK.md）。不建议作为首页真异常。

运行中被漏计：快照 `state_counts.运行中=0`，但 `WEB_GAME_AI_RESKIN` 当时锁为 `running`、心跳 2026-11-26 16:57:40、age 约 2 分钟、host `haoyang-mac`。它被两条误报（`status_exit_conflict` + `session_mismatch`）优先打成「异常」，所以指挥台看不到正在跑的任务。这是事实，不是假设。

`AI_BOARD`「TASK.md 已 21 天未更新」的原因：`file_time()` 用的是 `st_mtime`，没有读错成 birth/ctime，也没有解析标题里的「16:54」。17:00 刷新在 **17:00:04** 写完 `data.json`，`TASK.md` 的 owner 变更节虽然标题写 16:54，但落盘 `st_mtime` 是 **17:00:05.230656**，晚于生成约 1.2 秒，生成器读到的仍是更新前的 mtime（快照 `updated_at=2026-11-05T14:24:49+08:00`，`stale_days=21`）。随后 17:10 刷新已使该卡 `stale_days=0`、不再报 `card_stale`（旁证，不是本审计的主快照）。

## 快照与生成器（事实）

- 审计主快照：当时的 `/workspace/side-tools/ai-board/public/data.json`，`generated_at=2026-11-26T17:00:00+08:00`，21 张卡，alerts 19 条，`sha256=ee0e8b14716c2c80c4cd2ed02cf0bc83c8d9326e4324ae182c437d7d5d57f03b`，当时文件 mtime `2026-11-26T17:00:04.062634+08:00`。`source_root=/workspace/tasks`。
- 同内容的 `build/data.json` mtime 为 `2026-11-26T17:00:04.014632+08:00`。cron 于 17:00:00 启动 `refresh.sh`，17:00:14 部署完成（`logs/refresh.log` / `logs/cron.log`）。
- **注意**：本报告撰写时（约 17:10 之后）现网 `public/data.json` 已被 17:10 刷新覆盖（`generated_at=2026-11-26T17:10:00+08:00`，22 张卡，alerts 18 条，`WORKBENCH_VIZ` 入列，`AI_BOARD` 的 `card_stale` 消失）。以下逐条仍以 17:00 快照为准。
- 生成器：`/workspace/side-tools/ai-board/s2/gen_board.py`，与 `AI_BOARD/s3_merge/src/gen_board.py` 同 `sha256=4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81`。
- 关键口径（代码事实）：
  - `file_time()` = `datetime.fromtimestamp(path.stat().st_mtime, TZ)`，TZ=UTC+8。
  - `CARD_STALE_DAYS=5`；`card_age_days` 只看 `TASK.md` 的 `st_mtime`，**不看** STATUS/EXIT/锁，也**不排除**暂停 / 已交付 / 等拍板。
  - `STALE_MIN=90`；`heartbeat_timeout` 仅当主键锁 `state_norm==running` 且心跳超过 90 分钟。
  - `status_verdict` 取 STATUS 前 24 行中最后一次匹配 `PASS|FAIL|DONE|通过|失败|未通过|完成` 的词；`status_exit_conflict` 拿「全目录 mtime 最新的 STATUS*.md」对「全目录 mtime 最新的 EXIT*」，不要求同一会话或同一阶段。
  - `session_mismatch`：主键锁的 session 与最新 EXIT 的 session 都存在且不等即报，不区分「新会话对旧 EXIT」。
  - `classify_task` 只要有上述 reasons 就返回「异常」，优先于「运行中」。满载未到换机门槛只黄、不算异常（本快照无此类）。

快照 `state_counts`：异常 4、等你拍板 7、运行中 0、已完成 1、暂停 4、其他进行中 5。被打成「异常」的 4 张卡是 `ECHO_MERGE`、`K2_002P01`、`K2_007A01`、`WEB_GAME_AI_RESKIN`，全部由冲突 / 心跳 / 会话规则触发，其中 3 张的冲突为误报，1 张心跳为陈旧锁。

## 逐条判定

每条只给一个主类。次要原因单列。证据时间为核证时读到的 `st_mtime`（Asia/Shanghai）。除特别说明外，这些文件在 17:00 之后未被改写。

### 1. AI_APP_LANDSCAPE / card_stale → 误报

- 原文：`TASK.md 已 7 天未更新`
- 证据：`AI_APP_LANDSCAPE/TASK.md` mtime `2026-11-18T21:24:10+08:00` sha256=`4e353a9457764549dc90e9c4dc64c8079cbd7593eb3b7c36a3a8ec6b833a41aa`（12808 字节）；锁 `RUNNING.lock` 已是 `FINISHED_PASS`，hb `2026-11-10T19:49:46+08:00` sha256=`40badbe1ec1c331d805a902e4d8890ab73a78bd9b0a8720731dcc117e989ead3`；最新 EXIT `evidence/dispatch_card/EXIT_dispatch_card.flag` 为 PASS。
- 理由：快照状态是「等你拍板」。卡片写明报告已交付，后续两项等浩洋决定。5 天未改 TASK.md 被标异常，属于规则误伤，不是要排障的故障。

### 2. AI_BOARD / card_stale → 误报

- 原文：`TASK.md 已 21 天未更新`
- 证据（快照时）：`stale_days=21`，`updated_at=2026-11-05T14:24:49+08:00`，`age_min=30240`。生成器读 `TASK.md` 的 `st_mtime`。
- 证据（核证时，写于生成之后）：`AI_BOARD/TASK.md` mtime `2026-11-26T17:00:05.230656+08:00` sha256=`51cb3de4d38851e1b030ebc15754e79e13a686af3d6f4c96870ae7f44a2d184f`（12316 字节），正文有「2026-11-26 16:54 Asia/Shanghai · 浩洋澄清「工作台」并改 owner」。birth 仍为 `2026-11-04T23:31:56+08:00`（inode 创建时间，`file_time` 不用它）。
- 刷新时序（事实）：cron 17:00:00 启动 → `build/data.json` 17:00:04.014 → `public/data.json` 17:00:04.062 → TASK.md 落盘 17:00:05.230656。标题 16:54 是事件时间，不是 `st_mtime`。
- 理由：主因是「刚更新的卡仍报过期」——刷新早于这次写入，不是 `file_time()` 用错时钟。次要：即便按 11-05 的旧 mtime，该卡也是 S3 已 `finished_pass`、被状态机写成「等你拍板」，5 天规则仍会误报。17:10 刷新后该条已消失，可作旁证。

### 3. ECHO_MERGE / status_exit_conflict → 误报

- 原文：`STATUS 与 EXIT 结论冲突`
- 证据：最新 STATUS `ECHO_MERGE/out_comic_scene_style_deploy/STATUS_COMIC_SCENE_STYLE_DEPLOY.md` mtime `2026-11-15T12:52:27+08:00` sha256=`2cd286dfd07e05601764ccbb1cde00ecba245d7abf789ea8f66ccb6ede1801fe`，`status_verdict=FAIL`；最新 EXIT `.../EXIT_COMIC_SCENE_STYLE_DEPLOY.json` 同时刻 sha256=`a11194eab0933b0a9822edc87cb8bc1bc155a0e6ff7e5cf91395cba576df847e`，json `status=PASS`。TASK.md（mtime `2026-11-24T18:51:00+08:00` sha256=`30a54d15f32cd1752f88e03d273cbd9242aa201ab1ba9205d69d630ace1a7e54`）写明「已独立核收 PASS 并上线」。
- 理由：STATUS 第 4 行是「部署完成，自检通过。官方是否 PASS 等 Jarvis 独立核收」。`status_verdict` 在前 24 行里最后一次命中的是第 14 行「r1 官方 FAIL 旗未改、未改口」（在转述旧旗，不是本阶段结论）。这是抽词错误，不是真实的 STATUS/EXIT 冲突。该卡因此被打成「异常」。

### 4. INC_B_VID01 / card_stale → 误报

- 原文：`TASK.md 已 13 天未更新`
- 证据：`INC_B_VID01/TASK.md` mtime `2026-11-13T16:42:26+08:00` sha256=`e0c0799aabe2b37c2000a898cca84693a8b1c1026f06d82fe8960ac3d34abd18`。状态行：「已暂停（浩洋 2026-11-13 16:42 … Inc-B 先停掉）」；无活锁；EXIT 为历史 PASS。
- 理由：暂停卡因 5 天未改 TASK.md 被标异常。恢复须浩洋开口，不是当前故障。

### 5. K1_CLIP_WINRATE / card_stale → 误报

- 原文：`TASK.md 已 13 天未更新`
- 证据：`K1_CLIP_WINRATE/TASK.md` mtime `2026-11-13T16:40:42+08:00` sha256=`813cc40c8240ec9949efaa84ef71139ea766b14a7b67949d23eb7a8065394524`。状态：等浩洋定 P3 之后的下一步；最新 EXIT `p3/r2_asof/EXIT_p3_r2.json` mtime `2026-11-11T18:14:16+08:00` sha256=`11ff67768cfc3f4e048bd8c148343e9858632c9c46d97b907ee66011966db7f7` 为 PASS。
- 理由：等拍板卡，工作已做到头等决定，不是要排障的异常。

### 6. K2_001A01 / card_stale → 误报

- 原文：`TASK.md 已 21 天未更新`
- 证据：`K2_001A01/TASK.md` mtime `2026-11-05T12:16:33+08:00` sha256=`3352b744778eb9f300cb70111a5e66633a45a7e22d4b016c8164dc83daf1eaec`。状态含「S2 暂停」；无锁、无 STATUS/EXIT。
- 理由：暂停卡 + 5 天规则。卡自 10-20 后无新进展，是搁置课题，不是首页硬异常。

### 7. K2_002P01 / status_exit_conflict → 误报

- 原文：`STATUS 与 EXIT 结论冲突`
- 证据：`K2_002P01/STATUS_v3_7.md` mtime `2026-11-02T08:42:37+08:00` sha256=`cf9845b52b948ab0d6308fd1d21b0977f44dedd181394d91b9f815ac2b424919`，`status_verdict=DONE`（「改包、构建、自测与截图已完成」，并给出包 SHA `690CDDE9…`）；目录下唯一 EXIT 是更早的 `runner_k2002_v37/EXIT_k2002_v37_build.FAIL_20261102_034930.flag` mtime `2026-11-02T08:24:21+08:00` sha256=`e69bf3d9d385c1f38fe22c496cb20bd2ec357ab349b685443bd8c866e0494eb8`，正文 `EXIT FAIL BLOCKED all capacity 36 rounds 2026-11-02T03:49:30…`。锁 `RUNNING.lock` 已是 `AWAITING_HAOYANG_PLAYTEST`（mtime `2026-11-04T05:48:18+08:00` sha256=`e31e0a5962291a2fc3697dc6f1c1bd8318387571c4bdc3c53baba2f6a5b88e41`）。TASK.md（mtime `2026-11-13T16:50:09+08:00` sha256=`f3f487ea63ca1630056b88a0a4dc4e4e2213ac47cd44993cbb201ce0990e7134`）写明 11-13 16:41 已暂停。
- 理由：生成器拿「满载失败的旧旗」对「18 分钟后写就的成功 STATUS」。成功构建之后没有另写 EXIT 文件（目录里确实只有这一份 EXIT，是事实）。主类是误报（抽错对比对象）。次要：旧 FAIL 旗和等待实拖锁在暂停后未清理，属陈旧未清理。

### 8. K2_002P01 / card_stale → 误报

- 原文：`TASK.md 已 13 天未更新`
- 证据：同上 TASK.md，11-13 暂停后未再改。
- 理由：暂停卡 + 5 天规则。与第 7 条一起把已暂停课题打成「异常」。

### 9. K2_003P01 / card_stale → 误报

- 原文：`TASK.md 已 20 天未更新`
- 证据：`K2_003P01/TASK.md` mtime `2026-11-06T11:16:09+08:00` sha256=`764ec690be23ff61b7b9c8f8f3e93b86c4bcb6026160e9400b74ea1f288e5129`。状态行：「K2B 已暂停（浩洋 2026-11-06 11:15 … 这个也先停了吧。）」；锁 `FINISHED_PASS`。
- 理由：先是暂停卡被 5 天规则标异常。次要（状态机，不是本条主因）：`classify_task` 在检查「暂停」之前先匹配状态文案里的「实拖」，「停止催实拖」把该卡错分成「等你拍板」。

### 10. K2_004P01 / card_stale → 误报

- 原文：`TASK.md 已 21 天未更新`
- 证据：`K2_004P01/TASK.md` mtime `2026-11-05T12:16:33+08:00` sha256=`5f89400fa325fc98e028225b1989a98127f329a8eeb60ce6ad4a7d81b26f10a2`。状态：「已暂停（2026-10-20 21:43 浩洋叫停…）」。
- 理由：暂停卡 + 5 天规则。

### 11. K2_005A01 / card_stale → 误报

- 原文：`TASK.md 已 21 天未更新`
- 证据：`K2_005A01/TASK.md` mtime `2026-11-05T12:16:33+08:00` sha256=`93684106d7d774f8135e525b9299d7059ffacd78c45895a57062e311f92df2d4`。状态：「已暂停（2026-10-29 23:09 … 这条停了吧…）」。
- 理由：暂停卡 + 5 天规则。

### 12. K2_007A01 / heartbeat_timeout → 陈旧未清理

- 原文：`心跳已 2 天，超过 90 分钟`
- 证据：`K2_007A01/RUNNING.lock` mtime `2026-11-23T21:02:44+08:00` sha256=`4ce523284ecbf70a8f5c56f678531bcb0d74cc1dbdce227c94c8d98d1b5882b9`。字段：`state=running`，`heartbeat=2026-11-23T21:01:49+08:00`（快照 age_min=4078，`4078//1440=2` 天），`session=01a2087e-b17d-7d23-bc62-2fdadae911e8`，`host=WIN-GBFB1H6D049`，`runner_pid=53472`，`codex_pid=35612`。这是 box 镜像锁。
- 同期结论文件：`greybox_rg5/EXIT_RG5.json`（核证时 mtime `2026-11-24T18:26:00+08:00`，内容 `result=PASS`，`completed_at=2026-11-23T21:20:13+08:00`，同一 session，failures=0）sha256=`6cbcc89b7557b4093545e3095f645c3f7416b4bdd0be0b73cb60c4ad815f54ea`；`EXIT_RG5.validation.json` 同时刻，`verdict=PASS`，`validated_at=2026-11-23T21:21:15+08:00` sha256=`d8ab34f2081c31edc2d977cf382899420b817a16feac939084607077b3561caa`。
- TASK.md（mtime `2026-11-25T01:27:49+08:00` sha256=`8c73c20bb6ea985b41a3d05fe8db5ff7c544067df2e601594a91f2b9389dd993`）：11-23 22:38 截止时公司 PC 离线，当时未见官方 EXIT、因无法确认进程已死而未清锁；11-24 18:23 已只读回收官方 RG5 PASS，「昨日离线仅延迟核收」，并写明「旧 box 镜像锁……不在本记录中删锁」。下一步是等 006 释放环境后再决定 RG6，不擅自重启。
- 理由：规则本身正确识别了「running 锁心跳已死」。但该趟已核收 PASS，锁是交付后未清理的镜像，不是现在要接管的活故障。故主类为陈旧未清理，不应作为首页真异常。次要：11-23 截止当时的处理是合理留锁；11-24 核收后仍未清，才变成卫生债。

### 13. K2_007A01 / status_exit_conflict → 误报

- 原文：`STATUS 与 EXIT 结论冲突`
- 证据：`K2_007A01/greybox_rg5/STATUS.md` mtime `2026-11-24T18:26:00+08:00` sha256=`deaaa6c3bb2687a725c387837beaef0a74484f26d64c803725d5b9423bd8c713`。第 3 行：「RG5 制作与 G5 自检通过，failures=0。」`status_verdict=FAIL` 来自第 22 行「S10 **失败面板**遮挡中央区域」（产品画面里的失败结算面板，不是测试失败）。EXIT 为 PASS（见上条）。
- 理由：抽词把场景描述当成判定，与真实 EXIT/STATUS 结论相反。不是真冲突。

### 14. K2_SCN01 / card_stale → 误报

- 原文：`TASK.md 已 13 天未更新`
- 证据：`K2_SCN01/TASK.md` mtime `2026-11-13T16:50:19+08:00` sha256=`ed890734a0e82fd207313751a5a152db0afd977d3aa3352c4d69fd5ff4316e25`。状态：浩洋 11-13 已批「Blender MCP 扩面」，`BRIEF_MCP_r2.md` 已落未派，明确排在 006 G2_PHYS / 007 下一步 / 18149 r3 布局之后。无活锁。快照状态「其他进行中」。
- 理由：这是已排期、主动推迟的课题，不是突发卡死。5 天只看 TASK.md，把排队中的卡标成异常。不够成「现在要排障」。

### 15. KOA_18149U01 / card_stale → 误报

- 原文：`TASK.md 已 13 天未更新`
- 证据：`KOA_18149U01/TASK.md` mtime `2026-11-13T16:43:23+08:00` sha256=`692215382d0ca0deb4be95fc529e38d49a895c4c782310ea4b2eebcf6466f6b4`。快照 `updated_at=2026-11-13T16:48:28+08:00` 来自同目录 `BRIEF_r3_layout.md`（mtime 正好是这个时刻），不改变 `card_age_days`（只看 TASK.md）。浩洋 11-13 16:43 已批按新母版出 r3 布局，排在 006/007 之后，未派。
- 理由：与 K2_SCN01 相同，是排队中的已批未开工，不是首页硬异常。

### 16. NETPUB_GATE_COURSE / card_stale → 误报

- 原文：`TASK.md 已 6 天未更新`
- 证据：`NETPUB_GATE_COURSE/TASK.md` mtime `2026-11-20T10:56:01+08:00` sha256=`8f9a7a0480ab1a68d6a1f684801bd1a7b152cda700e4c14079611034ffe7d97a`，状态「全稿 v0.2 已交，待浩洋审阅」。但最新 STATUS/EXIT 是当天早上的 `preview_full_origvoice/STATUS.md` 与 `EXIT_full.json`，mtime `2026-11-26T09:11:10+08:00`，EXIT sha256=`28acd29402e3d1ee324a73ebc8fe1be77ddbcad05839ff8493caf26c7a4f6d05` 为 PASS，STATUS sha256=`a8bbfffb4f914947ce33f695559d292530c4130e3c3b755e8cfa91681adff106`。快照 `updated_at=2026-11-26T09:32:01+08:00`，`stale_days` 仍为 6。
- 理由：等拍板卡；而且当天已有新 STATUS/EXIT，只是没改 TASK.md。典型误报。

### 17. WEB_GAME_AI_RESKIN / status_exit_conflict → 误报

- 原文：`STATUS 与 EXIT 结论冲突`
- 证据：最新 STATUS `WEB_GAME_AI_RESKIN/gameplay_v03/execution_verify_mac/STATUS_VERIFY_MAC_START.md` mtime `2026-11-26T16:58:20+08:00` sha256=`b5d33f8ea555d39d344513f56e5f655878aa8fa2ec479a5141675e8dcec38d39`。标题与首句写明「启动收据（入队，**非核验完成**）」。`status_verdict=DONE` 只因前 24 行里出现了「完成」。最新 EXIT 却是前一日的 `gameplay_v03/execution/EXIT_MODIFY_PC.json` mtime `2026-11-25T19:42:22+08:00` sha256=`9d6b619e8d661f71119ab8457b2b22f26c32988b413ef7f9062afbb3d729dfe9`，`result=FAIL`，session `01a21281-d565-7a30-9b68-c65aeff9f961`，阶段 MODIFY。
- 理由：用「新会话的启动收据」去对「旧会话的失败 EXIT」，再把「非核验完成」抽成 DONE。不是真冲突。

### 18. WEB_GAME_AI_RESKIN / session_mismatch → 误报

- 原文：`RUNNING 锁与最新 EXIT 会话不符`
- 证据：`WEB_GAME_AI_RESKIN/RUNNING.lock` mtime `2026-11-26T16:58:20+08:00` sha256=`0684645828122821bb268000a0b1a8d33d7c2d23a33fe6217dcebfd8101505a6`。`state=running`，`stage=VERIFY_MAC`，`session=01a21712-3dba-7711-8144-63918b931be0`，`pid=41881`，`heartbeat=2026-11-26T16:57:40+08:00`（快照 age 2 分钟），`machine=haoyang-mac`。STATUS 启动收据写明这是新会话，不是 resume，也不是 `01a21281`。最新 EXIT 会话正是旧的 `01a21281…`。
- 理由：这就是「新会话对旧 EXIT」的误报。它和上条一起把一张活着的 running 卡打成「异常」，导致快照「运行中=0」。
- 待验证：本审计未登录用户电脑核 pid 41881 在 17:00 之后是否仍存活。锁心跳在核证时仍停在 16:57:40（17:10 快照同样如此），但 90 分钟门槛未到，不能据此说已经死锁。

### 19. WWW_OVERSEAS_CREATIVE / card_stale → 陈旧未清理

- 原文：`TASK.md 已 7 天未更新`
- 证据：`WWW_OVERSEAS_CREATIVE/TASK.md` mtime `2026-11-18T22:52:10+08:00` sha256=`281f069e715ca9704c24db8b1b5ef5834191d7441770019fb866181091c0472d`。快照 `state4=已完成`、`status_column=已交付`。最新 EXIT `S0/EXIT_S0.json` mtime `2026-11-18T22:02:54+08:00` sha256=`973fd4f64020ac6e35d3d0512a29407e431fe912a904e5e68f42ac21c78fc9ce`，json `result=success`，生成器判 `UNKNOWN`（`success` 不是 PASS/FAIL/DONE 词）。
- 理由：已交付/已完成卡的过期提醒不应作为首页异常，归入陈旧未清理（卡片仍挂在课题列表即可）。次要、待验证：状态行是「S0 待验收……本卡不预称完成」，`classify_task` 可能因为文中出现「完成」二字才写成「已完成」。若本意仍是待验收，则本条也可以视为等拍板卡上的 `card_stale` 误报；无论哪种，都不该上首页红灯。

## 口径建议（只改口径，不改代码）

### card_stale

应变窄，或干脆退出「异常」列。

- 不要仅因 `TASK.md` 满 5 天就进首页异常。暂停、已交付、等拍板、以及卡片已写明「排在某某之后 / 须浩洋开口再恢复」的，应降级为课题档案里的搁置/过期提示，或完全不报。
- 若仍要保留「卡片陈旧」信号，应用「相关活动时间」而不是只看 TASK.md：至少纳入最新 STATUS / EXIT / 活锁心跳。`NETPUB_GATE_COURSE` 当天已有新 EXIT，只因 TASK.md 停在 11-20 就被报 6 天，是反例。
- 刷新与写卡可能撞上 10 分钟 cron。即使要报过期，也应避免把「生成瞬间尚未落盘的更新」写成 21 天；这不是改 `file_time()` 的定义问题，而是生成与展示需要能容忍数秒级竞态，或在下一轮自然消失（17:10 已消失）而不在首页强调。

### status_exit_conflict

必须收紧，否则会持续把已交付或正在跑的卡打成异常。

- 只比较**同一会话或同一阶段**的 STATUS 与 EXIT；禁止拿启动收据、旧满载旗、已取代的 r1 FAIL 旗去对后续 PASS。
- `status_verdict` 不要取前 24 行最后一个 `FAIL|失败|完成` 词。优先认标题下的「结果 / 当前一步 / verdict」字段；并排除明显的转述（「旧 FAIL 旗未改」「非核验完成」）和业务名词（「失败面板」）。`DONE` 与启动收据里的「完成」不应等同于通过。
- 最新 EXIT 的选取应跳过已被后续成功 STATUS 取代的 `*.FAIL_*.flag`，或要求 EXIT 不早于所比较的 STATUS（本快照 K2_002P01 的 FAIL 早于 STATUS 18 分钟）。
- 有活的、心跳未过期的 `running` 锁时，旧 EXIT 不应单独把整卡打成异常。

### heartbeat_timeout

规则「running 锁心跳超过 90 分钟」作为探测器是对的，但进首页前要再过滤。

- 若同一 session 已有更晚的官方 EXIT PASS/DONE，或 TASK.md 已记录核收通过，则降为「锁未清理」，不要红灯。本快照的 `K2_007A01` 是标准例。
- 若卡片已暂停 / 已交付，或锁已是 `waiting_ask` / `finished_*`，不应再按 running 残留报超时（当前对非 running 已不会报，需避免把未改 state 的镜像锁一直当活故障）。
- 真异常应限于：锁仍声称 running、心跳已死、**且**没有被接受的同会话收口、也尚未被任务卡标明「等机上线再核 / 已放弃」。

### session_mismatch

必须把「新会话对旧 EXIT」排除在异常之外。本快照 `WEB_GAME_AI_RESKIN` 是反例：新 VERIFY_MAC 会话对昨日 MODIFY FAIL，活任务被从「运行中」挤走。

- 建议仅在「当前 running 锁的 session 与一份**不早于该锁启动**的 EXIT 不一致」时报警；或锁心跳新鲜且 EXIT 属于更早会话时视为正常迭代，不报。
- 有新鲜 running 锁时，分类应先给「运行中」，mismatch 顶多做黄灯/附注，不能抢占 state4。

### 与「运行中=0」相关的分类顺序

`classify_task` 只要存在 reasons 就返回「异常」。在收紧上述规则之前，即使规则误报，也会把活任务从机器槽位里抹掉。首页要回答「谁在跑」，应让「心跳未过期的 running 锁」优先于跨会话的旧冲突。

## 漏检与覆盖面（非 19 条之内，但影响「谁在跑」）

- **事实**：17:00 快照 21 张卡里，唯一心跳新鲜的 running 锁是 `WEB_GAME_AI_RESKIN`，被误报成异常，故「运行中=0」。
- **事实**：`/workspace/tasks/K1_UA_LEADER_YEAR_COMPARE_20261126/` 有 `RUNNING.lock`（`state=completed`，heartbeat `2026-11-26T10:37:40+08:00`，session `01a21562-8341-7cf0-8304-65d9a8044f99`）和 `EXIT_s1.json`（`result=PASS`），但没有 `TASK.md`，生成器不收录。这不是漏掉的「运行中」任务（锁已 completed），而是指挥台覆盖缺口：当天已收口的课题不在 21 张卡里。
- **事实**：`WORKBENCH_VIZ/TASK.md` mtime 也是 `2026-11-26T17:00:05+08:00`（与 AI_BOARD 同一秒写入），17:00 快照未入列，17:10 快照已入列。不是异常漏报。
- 其他顶层 `RUNNING*.lock`（`AI_APP_LANDSCAPE`、`AI_BOARD`、`ECHO_MERGE` 多把、`K2_003P01` 等）状态均为 finished / FINISHED / unknown(FINISHED)，不是活 running。

## 未决项

1. 未在用户电脑上核 `WEB_GAME_AI_RESKIN` 的 pid 41881 / 41946 于 17:00 之后是否仍在跑。锁心跳核证时仍为 16:57:40，17:10 快照亦然；可能是收据写入后心跳未再回写到 box 镜像，不能据此判死锁。
2. 未在公司 PC（`WIN-GBFB1H6D049` / BJQJPC-0853）上核 `K2_007A01` 现场锁是否还在。box 镜像仍在；TASK.md 11-24 写明当时不在该步删锁。不影响「首页不要把它当红灯」的建议。
3. `WWW_OVERSEAS_CREATIVE` 的「已完成」是否被「不预称完成」里的「完成」二字误判，待产品口径确认。两种理解都不支持首页红灯。
4. `K1_UA_LEADER_YEAR_COMPARE_20261126` 无 TASK.md、不进指挥台，是否要补卡，超出本审计，仅记录覆盖缺口。
5. Gemini 另外两项待验证（两周内因不知道哪台机器在忙而必须问总控的次数；现有锁与机器门能否在阶段切换时写轻量事件）本次未做。
6. 本报告不追踪 17:10 之后现网是否还会变；若要以 17:10 快照做对照：alerts 减为 18（少了 AI_BOARD 的 card_stale），`运行中` 仍为 0，`WEB_GAME_AI_RESKIN` 两条误报仍在。

## 附录：17:00 快照 19 条对照表

| # | task_id | 类型 | 快照原文 | 主类 |
| --- | --- | --- | --- | --- |
| 1 | AI_APP_LANDSCAPE | card_stale | TASK.md 已 7 天未更新 | 误报 |
| 2 | AI_BOARD | card_stale | TASK.md 已 21 天未更新 | 误报 |
| 3 | ECHO_MERGE | status_exit_conflict | STATUS 与 EXIT 结论冲突 | 误报 |
| 4 | INC_B_VID01 | card_stale | TASK.md 已 13 天未更新 | 误报 |
| 5 | K1_CLIP_WINRATE | card_stale | TASK.md 已 13 天未更新 | 误报 |
| 6 | K2_001A01 | card_stale | TASK.md 已 21 天未更新 | 误报 |
| 7 | K2_002P01 | status_exit_conflict | STATUS 与 EXIT 结论冲突 | 误报 |
| 8 | K2_002P01 | card_stale | TASK.md 已 13 天未更新 | 误报 |
| 9 | K2_003P01 | card_stale | TASK.md 已 20 天未更新 | 误报 |
| 10 | K2_004P01 | card_stale | TASK.md 已 21 天未更新 | 误报 |
| 11 | K2_005A01 | card_stale | TASK.md 已 21 天未更新 | 误报 |
| 12 | K2_007A01 | heartbeat_timeout | 心跳已 2 天，超过 90 分钟 | 陈旧未清理 |
| 13 | K2_007A01 | status_exit_conflict | STATUS 与 EXIT 结论冲突 | 误报 |
| 14 | K2_SCN01 | card_stale | TASK.md 已 13 天未更新 | 误报 |
| 15 | KOA_18149U01 | card_stale | TASK.md 已 13 天未更新 | 误报 |
| 16 | NETPUB_GATE_COURSE | card_stale | TASK.md 已 6 天未更新 | 误报 |
| 17 | WEB_GAME_AI_RESKIN | status_exit_conflict | STATUS 与 EXIT 结论冲突 | 误报 |
| 18 | WEB_GAME_AI_RESKIN | session_mismatch | RUNNING 锁与最新 EXIT 会话不符 | 误报 |
| 19 | WWW_OVERSEAS_CREATIVE | card_stale | TASK.md 已 7 天未更新 | 陈旧未清理 |

# 指挥台可视化（工作台）

> 浩洋所说「工作台」即本卡：看整个 AI 工作流状况的一人指挥台。与试玩广告、006、可玩方案无关。

- 现网：https://board.haoyang-lab.org
- 实现史：`/workspace/tasks/AI_BOARD/TASK.md`（S3 已上线）
- Owner：AI 应用专家（2026-11-26 16:54 起专职持续推进）
- 实现：按需调度 Web前端开发

## 当前进度
2026-11-25 Gemini 4 Neon（高/超级详尽，未降档）已评完。会话 https://gemini.google.com/app/3f6467987504ca00 ；原文 `gemini_review_20261125/GEMINI_ANALYSIS_RAW.md`。

修正方向（作为继续推进的工作方案，不再空等选择卡）：
- 首页：3 台机器槽位 + 严格真异常 + 待你出场；库存撤出首页；不做编排器
- 二层：单趟轨迹 + 产物审视台，不做扣子式节点亮灯回放
- 先拆清现有约 20 条「异常」是陈旧未清理还是误报，再改界面

待办：异常口径拆清 → 按修正方向做下一版 → 需要拍板时交 Jarvis 出卡；大方案飞书 bot 私聊如未发则补发。

## 2026-11-26 17:18 Asia/Shanghai · 异常口径已拆清
- 报告：`anomaly_audit_20261126.md`，sha256 `ccdccfb9485e7cbf75be3b8fec2cfc4f5174480523f322fbaeacbf14566744f8`。未改现网、未部署。
- 17:00 快照结论：21 卡 / 19 条 alerts；真异常 0，陈旧未清理 2（K2_007A01 残留 running 锁、WWW_OVERSEAS_CREATIVE 已交付卡过期），误报 17。首页严格真异常建议为空。
- 要点：WEB_GAME_AI_RESKIN 当时锁为 running（haoyang-mac，心跳约 2 分钟），被「新会话对旧 EXIT」的冲突/会话不符打成异常，导致运行中=0。
- 建议口径：card_stale 退出首页红灯；STATUS/EXIT 只比同一会话或阶段；新会话对旧 EXIT 不报 mismatch；有新鲜心跳的 running 锁优先为运行中；已核收 PASS 的残留锁降为卫生项。
- 下一步：AI 应用专家写下一版 BRIEF 并调度 Web前端开发；上线仍等浩洋看过。飞书补发正文已起草，等浩洋点头后再发。
## 2026-11-26 18:02 Asia/Shanghai · 家里 PC 执行失败，改派公司 PC 排队
- 父端已抽查：`BRIEF_BOARD_NEXT.md` SHA256 `4358162cfd3b969617010a353271e9c129bf7185b53b938ddc5f5f42429d22ca` 一致；`out_board_next/logs/` 中 r1/r2 日志均见 unified exec `CryptUnprotectData failed: 2148073483`。未发现 `RUNNING_BOARD_NEXT.lock`。未部署。
- r1：家里 PC WIN-20261115RFX / `087ab802-b470-4619-a432-169f1d9776e8`，Store CLI 0.171.0-alpha.13.2，会话 `01a21744-571f-7271-81fc-0c76f6fcb0c1`，17:51:24–17:54:45，gpt-6.2-astra / max / default，`-s workspace-write`。
- r2：同机桌面端 0.169.0-alpha.11.1，会话 `01a2174b-43f1-7f33-b21d-19d732df0ca0`，HEADER 18:01:47。powershell/cmd 探测文件均写不出。两边 stdout 均有 WebSocket 超时后回退 HTTPS。
- Jarvis 批准改派公司 PC BJQJPC-0853，同档、禁 priority、不放宽 sandbox、不回退型号、本轮不部署；hop 仍记 1。现在只允许只读预核（6.2 清单与 Python/Git/Node），先不写锁、不开跑。
- 须等公司 PC 上 006 v0.4（会话 `01a21738-2150-7820-a0f6-b8f0ae06db6e`，截止 19:08:07 北京时间）EXIT/对照交回或到点核收后再 HEADER_OK 写锁开跑。不得碰 v0.4 工作区，不得占用其桌面 Chrome，不得改写 `RUNNING_V04.lock` 或 Mac VERIFY 锁。不要再在家里 PC 重试本任务。
- 家里 PC Codex 执行层（重装后凭证解密失败）由 Jarvis 转告浩洋；owner 本轮不必再扰他。

## 2026-11-27 11:13 Asia/Shanghai · 父端补记：公司 PC BOARD_NEXT 官方 FAIL，未上线
- 盒上已有公司 PC 产物：`out_board_next/company_pc/EXIT` 首行 `BOARD_NEXT FAIL`（sha256 `2df34eec2e59b9bc3f433834af1ce0f5bf47b8956e5e1bc748f7c1177d0e48a6`；STATUS.md `5bec9f070ee94ceae733eb022a056dc2e2183f7eb8e795a66e9ca3ae72649273`；runner STATUS `661f9c864a4c8dcc65afb28ba20909b2407486f9957151d0f5f766b2aa0352c5`），`STATUS.md` 写明 2026-11-26 19:46:24 封存；runner `STATUS_runner.md` 记录 RESULT=FAIL WHY=CODEX_EXIT_FAIL，会话 `01a21797-0ec4-73a0-86a4-cde27355f0a7`。
- 结论（据官方 STATUS，本轮已读原文）：生成器、data.json 与 17:00 夹具硬门/合成反例已写出；无头 Edge 预览因 GPU 子进程退出（exit_code=-1073741790）未取得 DOM 或 PNG，浏览器验收未完成。声明未部署、未改现网。盒上 `RUNNING_BOARD_NEXT.lock` 仍在，心跳停在 19:28:37，已过截止，视为残留，不在本步清理。
- 此前未写入本卡，也未当作上线或通过。不自动重开，不重开 GPU 排查。

## 2026-11-27 11:27 Asia/Shanghai · 残留锁已清，批准盒上本地预览（仍不上线）
- 浩洋 t1510u 要求继续推进后，owner 交回换路方案。Jarvis 已批准：在盒上打开已生成的 `out_board_next/company_pc/index.html` 做预览核验并截图，再把硬门证据+本地页+截图整理成评审包交回；三个原定缺口本轮仍不动。不上线、不改现网、不重开 GPU 排查。飞书补发仍等浩洋点头。
- 父端抽查：盒上已无活的 `RUNNING_BOARD_NEXT.lock`。归档 `out_board_next/company_pc/RUNNING_BOARD_NEXT.lock.cleared-20261127` sha256 `48cd3e0488a0eba5370f55e8347ab22c801aef3ab6e113c0f23d86460cc56b50`，与同目录 `RUNNING_BOARD_NEXT.lock.snapshot` 一致。记录 `LOCK_CLEARED_20261127.md` sha256 `f51d2a9c0091fbde470d6a3973f5ea76efa1a4b0ed7866580cf5406ce7b9fbc3`。EXIT 首行仍为 `BOARD_NEXT FAIL`，sha256 `2df34eec2e59b9bc3f433834af1ce0f5bf47b8956e5e1bc748f7c1177d0e48a6`。owner 声明未再登录公司 PC 复检 PID。

## 2026-11-27 11:34 Asia/Shanghai · 盒上预览评审包已核并交浩洋（仍不上线）
- 路径：`out_board_next/review_pack_20261127/`。父端复核 `SHA256SUMS.txt` 全部通过；索引 `index.html` sha256 `d85ab56640dbdcc96819d505224050553c9c7bc8b0bf973d5ca873649e3f3631`；`../company_pc/` 原件哈希与清单一致，未改字节。EXIT 仍为 `BOARD_NEXT FAIL`。
- 预览为 11-26 17:00 夹具：首页真异常 0；三机槽 1/3，Mac 占用 `WEB_GAME_AI_RESKIN` / `VERIFY_MAC`；`K2_007A01` 卫生黄灯未进首页红灯。相对时间按浏览墙钟显示「已跑 18 小时 / 心跳 18 小时前」，夹具 `heartbeat_age_min=2`（`heartbeat_at` 16:57:40）。已把评审包和这一处显示问题交浩洋定，未上线、未改现网。飞书补发仍等点头。

## 2026-11-27 11:37 Asia/Shanghai · 浩洋已定：相对时间按数据快照算
- 选择：先改，按数据快照算，不要用打开页面的钟。Jarvis 已交 AI 应用专家改这一处，改完交回预览；仍不上线、不改现网。三个原定缺口和飞书补发仍不动。

## 2026-11-27 11:45 Asia/Shanghai · 相对时间补丁已复核并交浩洋（仍不上线）
- 评审包 `out_board_next/review_pack_20261127_clock/`，父端复核 SHA256SUMS 全部通过；索引 sha256 `0dd48c4a7ad974852514407a1800a29ebda3df513d6830efc783aec5452aeae4`。
- 补丁页 `clock_fix_20261127/index.html` sha256 `b0799390c27b77390a824c4e2d4a8c8678906db0168b16f204ef6702ab4837a3`：`timeSince` 改用 `generated_at`（`snapshotNow()`），`Date.now()` 为 0。封存原件 `company_pc/index.html` 仍为 `0471ef6e5ded78b59945a6d0c5415fbdadf44242f1d6ecb542977cbab00844b2`。
- DOM 探针与截图一致：Mac 槽「已跑 24 分钟 / 心跳 2 分钟前」，页眉仍为 2026-11-26 17:00:00，正文不再出现「18 小时」。已交浩洋看，未上线、未改现网。三个缺口和飞书补发仍不动。


## 2026-11-27 14:16 Asia/Shanghai · 浩洋已点头上线
- t1518u 原话「上线吧」（回复为何还不上线）。
- 已交 AI 应用专家：用当前真实数据换现网 https://board.haoyang-lab.org，不得把 11-26 17:00 验收快照挂出去；相对时间沿用已通过补丁（按 `generated_at` 快照算，不用打开页面的钟）。三个原定缺口本轮仍不动（无 TASK.md 目录收录、通知通道、事件总线）。飞书方案补发仍未点头，不要发。不要用家里电脑跑 Codex，不要重开 GPU 排查。
- 上线后须把现网复核证据交回 Jarvis（入口、版本/部署记录、真实数据下的首页截图和相对时间抽查），再告诉浩洋。尚未部署。


## 2026-11-27 14:33 Asia/Shanghai · 浩洋已点头，下一版已换现网（父端已核）
- 现网：https://board.haoyang-lab.org ，Version ID `472d5842-8740-4fb7-9a12-d8a7b56618f4`（wrangler 日志 Current Version ID 一致）。部署时刻 14:33:18。Access 仍在（未登录访问现网 302）。
- 证据包 `/workspace/tasks/WORKBENCH_VIZ/out_board_next/deploy_live_20261127/`，`SHA256SUMS.txt` 父端全部通过；索引 `index.html` sha256 `3f67584534ec0c820aafc25cd727679764469f4aba7e9b051bc5141b2edce811`。
- 已部署 `data.json` sha256 `7a848cd1719b1880743bd2ad84909c51aadbdbb5a79a2a8e9b41e94bfbe8ae72`，`generated_at=2026-11-27T14:32:31+08:00`，schema_version=4，22 张卡。不是夹具 `f6f87ba01d7e6ebe63fbdebd318fb20096e3c72f02ddab92707714b8292d9f6f`。
- 已部署 `index.html` sha256 `b0799390c27b77390a824c4e2d4a8c8678906db0168b16f204ef6702ab4837a3`（与 clock_fix 同品）：`Date.now()` 为 0，`snapshotNow` 在。本趟三机槽 occupancy 为空，首页无「已跑/心跳」节点，与数据一致。
- 生成器用 `out_board_next/company_pc/gen_board.py` sha256 `c67afcd8fb7ce824fc6c04c722061709811de3d022461b327683bd6555a78178`（与证据包记载一致）。`/workspace/side-tools/ai-board/gen_board.py` 当前是另一份 `08c979e144a3d89bc13ab5887b092bbc117d1c77dec95fd79802b8592f24d9ba`，未当作本趟生成器核验对象。
- 首页红灯 WORKBENCH_VIZ「最新有效 EXIT 为 FAIL」指向换版前 `out_board_next/company_pc/EXIT`，不是本趟部署失败。三个原定缺口未动，飞书未发。已转告浩洋。

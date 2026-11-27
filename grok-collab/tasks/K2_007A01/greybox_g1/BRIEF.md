# BRIEF · K2_007A01 灰模 G1_r2（只补 G5 实时静音回放）
- 日期：2026-11-12（北京时间）；hop=2；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.1-sol，reasoning effort=max，speed=default（priority 禁开）——规则清楚的补门，不做视觉判断或重渲（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1`（沿用 G1 树，不开新目录）
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段仍止于 G5，不开 Seedance，不开 G2。
- **启动条件（必须同时满足，否则禁止启动）：① Jarvis 已下令开本 BRIEF；② K2_006A01 G1_PHYS 已官方收口，公司 PC 桌面空闲；③ 不启 Blender、不占 MCP（127.0.0.1:9876）、不双开 Blender。006 若仍在跑或仍占桌面，本 BRIEF 不得启动。**

## 1. 目标一句话
G1 官方 FAIL，原因只有 `g5_silent_playback_unverified`。本轮只补完整实时静音回放，不重渲、不改 blend、不改成片。通过后再报 Jarvis；不能补完则如实 FAIL，不得改口 PASS，不得 Fin-only。

## 2. 已核事实（2026-11-12 10:25 Asia/Shanghai，Jarvis 在 box 重算）
- 官方结论仍是 FAIL，不能宣称完成。EXIT_G1.json 磁盘 sha256=`3353fe01f8be46e555d61e325c536e98092e201321ba0a54cdb38dcc840b37ef`（合法 JSON，CRLF，无 BOM），result=FAIL，session=`01a1cd63-aa7c-7803-829b-23ebe248bf1a`，reason=`g5_silent_playback_unverified`，runner_fail_reasons=`["codex result=FAIL"]`。
- EXIT 证据 17/17 SHA 与路径在 box `/workspace/tasks/K2_007A01/greybox_g1/` 全部对齐；该目录共 43 个文件。STATUS sha256=`aa3e0b3f65d8059f984eb61528f9135e658fbc4add8bee10820bdc6ea84f9de6`。校验记录 `EXIT_G1.validation.json` sha256=`4f7574d075ae14e9aa0d12da16d98aa329aa284edadf86a73630009edcd044e7`，verdict=FAIL，fails=`["codex result=FAIL"]`。
- 成片 `out\K2_007A01_g1_S01-S04.mp4` sha256=`182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b`：H.264 High、16.000s、480 帧、30fps、720×900、无音轨（仅 1 条视频流）。此片冻结，禁止覆盖。
- 碰撞 `qa\K2_007A01_g1_collision_summary.json` sha256=`7d03ab02bce589248c87bb21b21230b7fea68d09f78b62cf0301fa5e80d584b8`：hits=0，480 帧，最小净空 0.06055852505895824 m（第 144 帧，`K2_G1_尸潮_017` → `R9_PERSON_SCALE_INST_01`）。本轮不得重跑碰撞、不得改这份文件。
- 工作副本 `work\K2_007A01_greybox_g1.blend` sha256=`9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92`：冻结，禁止改、禁止另存覆盖。
- 母版只读未变：assembled=`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`；modules=`17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`。L2 源工作复制件仍为 `8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2`；L2 EXIT=`b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5`。禁止改 `layout_l2/` 与母版。
- G5 已做且保持：小屏检查、关键帧联系表（17 张静帧）、全片技术解码。未完成的只有完整实时播放器回放。上次失败原因：Chrome 控制宿主不可用；文件资源管理器辅助功能/GetCursorPos 拒绝访问 0x80070005。全片解码和静帧不得再写成实时回放通过。

## 3. 冻结项与禁改项
- 不启 Blender，不连 MCP，不渲染，不改动画/镜头/资产/材质。
- 禁止改动或覆盖：成片 mp4、工作副本 blend、碰撞汇总与逐帧 CSV、俯视图、并排图、L2 目录、母版。开工前先重算上述冻结 SHA，任一不符立即停并报 Jarvis。
- 旧 EXIT_G1.json / STATUS.md / qa\greybox_review.json 先备份再写新文件（bak 文件名带时间戳）；禁止无备份覆写；禁止把旧 FAIL 改口成 PASS。
- 不把尸潮阵形、小屏偏暗、武器锚点偏小等软注扩成重渲范围。这些只可在 STATUS 继续列为观察/待验证。
- 16s 仍是会话分段不是已批跳切。不开 G2，不拼全片，不调用 Seedance，不上传、不发布、不对外发消息。
- 不杀 2026-11-09 遗留进程，不杀 006 进程。

## 4. 本轮只做的硬门
- 对冻结成片做一次完整实时静音回放：墙钟时长 ≥ 16.0s（不得倍速、跳转或只解码），播放时静音，必须用可见播放器窗口实际播完，而不是 ffprobe/逐帧解码/静帧抽查代替。
- 播放器优先：本机已有的 MPC-HC / VLC / ffplay / 影片应用。Chrome 或 UI 自动化若再次不可用，改用上述本地播放器，不要为回放再开 Blender。
- 证据必须同时具备，并写入 `qa\g5_playback_r2.json` 与更新后的 `qa\greybox_review.json`：
  - 播放器名称与命令；静音已开；开始/结束的本地墙钟时间（Asia/Shanghai）及墙钟时长；
  - 起播与结束各一张窗口截图（能看见播放器进度和系统时钟，或等价时间戳证据）；
  - `silent_playback.performed=true` 仅在上述实时回放确实完成后才能写；否则保持 false 并写 FAIL。
- 小屏与关键帧联系表沿用已核文件，不必重做；`greybox_review.json` 可更新静音回放字段，但不得删改已核的小屏/关键帧结论，也不得把旧解码结果改写成实时回放通过。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 写本轮真实会话 id，不要写 unknown，也不要沿用 `01a1cd63-aa7c-7803-829b-23ebe248bf1a` 冒充本轮。
- EXIT：`W\EXIT_G1_r2.json` = {result PASS|FAIL, session, stage:"G1_r2", orig_session:"01a1cd63-aa7c-7803-829b-23ebe248bf1a", orig_exit_sha256:"3353fe01f8be46e555d61e325c536e98092e201321ba0a54cdb38dcc840b37ef", reason, base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}。evidence 至少含：冻结成片（SHA 必须仍是 182246d2…）、冻结工作副本（必须仍是 9d1bff57…）、冻结碰撞汇总、更新后的 greybox_review、g5_playback_r2.json、起播截图、结束截图、STATUS、base_sha_before/after。用合法 JSON 一次写成（UTF-8 无 BOM），禁止在 JSON 后再追加字面量。runner 校验须在覆写任何 EXIT 前先备份；复核文件存在、SHA 一致、mtime 晚于本会话开始、母版/L2/成片/blend/碰撞 SHA 仍等于冻结值；实时回放证据不齐或墙钟不足 16s → 改写 FAIL。
- 回放环境再次被拒（宿主不可用、拒绝访问等）时：停、写 FAIL、把错误原文写入 STATUS 与 g5_playback_r2.json，报 Jarvis，不要编造回放记录，不要改口 PASS，不要 Fin-only。

## 5. 浩洋最新原话（仍生效）
- 2026-11-12 09:24（Grok 选择卡）：「007 按现版 L2 布局开灰模」
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 6. 当前一步 / 下一步
- 当前：本轮会话 `01a1cdb0-ed28-7ce3-a1af-302a55bfdf1d` 已完成可见 ffplay 的完整实时静音回放；起止截图墙钟 16.187995s，播放前后六个冻结 SHA 一致。`qa/g5_playback_r2.json` 已记录原始证据及本轮首次超时失败；官方校验器已返回 VALIDATION PASS；STATUS 与本轮 EXIT 已按该结论收口。
- 下一步：以 `EXIT_G1_r2.json` 与 `EXIT_G1_r2.validation.json` 为本轮结论；由 Jarvis 接收和决定后续回传。旧 G1 FAIL 原件与时间戳备份保留。本会话止于 G5，不开 G2、不调用 Seedance、不上传、不对外发消息。

## 7. 已知软注（本轮不修）
- 尸潮为窄队列，与参考宽密阵形有差距；小屏主体偏暗、人形与武器锚点较弱；x=14/x=26 与「镜头是否出台阶」、门/武器触发时序仍待验证。
- 接近 1.5 小时须在完整子交付处收尾；未完成不得写 PASS；回放证据不齐禁 Fin-only。

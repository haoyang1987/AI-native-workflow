你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 S2「可体验扩库」四条并列；档位 gpt-6-astra / reasoning max / default，未开 priority/fast；**新会话，不 resume**）。全程简体中文（C19）。

工作目录：`C:\Users\Admin\Documents\Codex\echo_merge\`（Git Bash 为 `/c/Users/Admin/Documents/Codex/echo_merge/`）。

1. 先读（**只读这些，不读 TASK 历史全文**）：
   - `inputs/_rules/AGENTS.md` 仅 §6
   - `inputs/_rules/codex-dispatch.SKILL.md`
   - `BRIEF_ECHO_MERGE_S2.md`（本阶段唯一 BRIEF）
   - `STATUS_ECHO_MERGE_S1.md`（S1b 结论）
   - 需要选材时再读 `RESEARCH_math_logic_oss_20261103.md`
   大文件只读需要的部分。

2. 底座（已核，勿推倒重写整站）：
   - `dist/ECHO_MERGE_S1_v0.1.html` SHA256 `c682a4b45f17cd835b66ce167e03c53306c0c1e38ce16965ac7fa0897c4a310e`
   - `dist/site/build.sha256` 内容 `012b649f07bec0562a32a72e97dd5dae5024ae1df4eecb90543b3dff2c4a7c5a`
   在 S1b 可开单文件上扩功能；可继续维护 `dist/site/` 与单文件导出；**不部署、不推远程、不建账号**。

3. runner 已做：preflight 核 SHA、写了 `RUNNING.lock`（**不要改或删**）；旧 EXIT 已改名 prev_。

4. 本会话**只做 S2 四条并列**（与 BRIEF 一致）：
   1) **扩词库**：eng-echo / 合法考研词表并进 schema v2；kaoyan + mba 两册都有可练词；再做 1–2 个场景页（可复用 v3 模板换场景/词）。气泡展示：**英文 + 音标 + 中文（可带词性）**；点击气泡用浏览器 `speechSynthesis` 发音。参考图：工程内 `refs/xhs_comic_vocab_ref_unit31.png`（对应 box `/workspace/echo/refs/xhs_comic_vocab_ref_unit31.png`）。
   2) **扩题库**：数学、逻辑各 ≥20 题可完整体验一轮；来源仅公版/CC/已授权/原创；MBA sample 与 schema 不一致的迁到 v2。不够用原创模拟题顶上；STATUS 写明 source+license。**禁止爬商业真题/盗版试卷。**
   3) **气泡发音**：如上，**禁外链音频 CDN**（及一切运行时外链资源）。
   4) **中译英打句**（独立模块，入口可放「练习」）：中文提示（可配图）→ 用户打英文 → 对错反馈 + 尽量简单成分/语法提示；点读可用 speechSynthesis。先做 1 个小课包 **≥20 句**；可参考 Earthworm/句乐部开源思路自建，**禁止扒商业课包原文**。答对/答错写入 ts-fsrs 复习（句子卡 kind 自定，schema 兼容 v2）。

5. 产物与自证（文件名写死，与 runner gate=s2 一致）：
   - 单文件：`dist/ECHO_MERGE_S2_v0.1.html`（本地可开、无外链）
   - 竖屏截图至少各 1 张：
     - `shots/s2_01_vocab_scene.png`（词库场景气泡，须见英+音标+中文）
     - `shots/s2_02_math.png`（数学题）
     - `shots/s2_03_logic.png`（逻辑题）
     - `shots/s2_04_cn2en.png`（中译英打句）
     - `shots/s2_05_progress_review.png`（进度/复习）
   - `SHA256SUMS.txt`（覆盖本阶段产物与关键源）
   - 再跑 `node --test`（须过）
   - **不得改 `inputs/**`**（runner 会核 INPUTS_SHA256SUMS）
   - 长活（截图脚本等）交给脚本一次跑完，你不在会话里 sleep/轮询；跑完必须逐张看图核对（禁假 PASS）

6. 收尾必须：
   - `EXIT_ECHO_MERGE_S2.flag`：首行 `S2 PASS` 或 `S2 FAIL`；其后每行 `门名=PASS|FAIL 证据路径`（词库、数学≥20、逻辑≥20、发音无外链、中译英≥20、截图、单测、SHA）。全过才写 `S2 PASS`。
   - 新建 `STATUS_ECHO_MERGE_S2.md`（中文 UTF-8；词量/题量/句数清单；每题/句包 source+license；已知问题按事实/假设/待验证分开）
   - 更新 `BRIEF_ECHO_MERGE_S2.md`「当前一步 / 下一步 / 软注」三栏

7. 环境：可用本机 node / Playwright（仅本机缓存）；不引入运行时 CDN/外链。单会话约 ≤1.5h 内收尾；未完成写 `S2 FAIL`（PART 口径）+ STATUS + BRIEF 后退出。

8. 禁止：改 `inputs/**`；改无关仓库；部署/commit/push/上传/发布/发消息（C14）；开 S3；打断其他机器 FunPlus/K2 任务。

你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 S3「精读阅读理解最小样张」；档位 gpt-6-astra / reasoning max / default，未开 priority/fast；**新会话，不 resume**）。全程简体中文（C19）。

工作目录：`C:\Users\Admin\Documents\Codex\echo_merge\`（Git Bash 为 `/c/Users/Admin/Documents/Codex/echo_merge/`）。

1. 先读（**只读这些，不读 TASK 历史全文**）：
   - `inputs/_rules/AGENTS.md` 仅 §6
   - `inputs/_rules/codex-dispatch.SKILL.md`
   - `BRIEF_ECHO_MERGE_S3.md`（本阶段唯一 BRIEF）
   - `STATUS_ECHO_MERGE_S2.md`（S2 结论；只读需要的部分）
   大文件只读需要的部分。

2. 底座（已核，勿推倒重写整站；在 S2 单文件上扩精读模块）：
   - `dist/ECHO_MERGE_S2_v0.1.html` SHA256 `06047e5cd63266590547bc04e599e4a38c556d3771c0df56f9eb2ff6465762fb`
   - `dist/site/build.sha256` 内容 `89069ca73056af2d25c4aef8e3590ad92d3b784f094e7612f399c59b9492dda1`
   - S2 session：`01a1a345-0533-7c31-9207-e56b99b67eed`
   可继续维护 `dist/site/` 与单文件导出；**不部署、不推远程、不建账号**。

3. runner 已做：preflight 核 SHA、写了 `RUNNING.lock`（**不要改或删**）；旧 EXIT 已改名 prev_。

4. 本会话**只做 S3 精读阅读理解最小样张**（与 BRIEF 一致）：
   1) **精读模块**（独立入口，不替换漫画词卡/题库/中译英）：
      - ≥1 篇英文短文或演讲节选（公版 / CC 含 NC / 明确个人非商用 / 原创改写）
      - 侧栏考点：词 / 语法 / 可套用句式；可点读 `speechSynthesis`；**禁外链 CDN** 及一切运行时外链
      - 文后理解题（选择题即可）
      - 重点词/句写入 ts-fsrs（kind 自定，schema 兼容 v2）
   2) **STATUS** 写清每篇 `source` + `license`；schema 字段填实。
   3) 竖屏截图 + 单测过 + 外链 0。

5. 产物与自证（文件名写死，与 runner gate=s3 一致）：
   - 单文件：`dist/ECHO_MERGE_S3_v0.1.html`（本地可开、无外链）
   - 竖屏截图至少各 1 张（可按实现微调但 STATUS 写齐）：
     - `shots/s3_01_passage.png`（开篇全文）
     - `shots/s3_02_sidebar.png`（侧栏词/语法/句式展开）
     - `shots/s3_03_questions.png`（文后理解题）
     - `shots/s3_04_progress.png`（进度/复习相关）
   - `SHA256SUMS.txt`（覆盖本阶段产物与关键源）
   - 再跑 `node --test`（须过）
   - **不得改 `inputs/**`**（runner 会核 INPUTS_SHA256SUMS）
   - 长活（截图脚本等）交给脚本一次跑完，你不在会话里 sleep/轮询；跑完必须逐张看图核对（禁假 PASS）
   - 出证/截图若另开子会话可用 sol max；本会话改站保持 gpt-6-astra max

6. 收尾必须：
   - `EXIT_ECHO_MERGE_S3.flag`：首行 `S3 PASS` 或 `S3 FAIL`；其后每行 `门名=PASS|FAIL 证据路径`（精读篇数、侧栏、理解题、ts-fsrs、发音无外链、截图、单测、SHA）。全过才写 `S3 PASS`。
   - 新建 `STATUS_ECHO_MERGE_S3.md`（中文 UTF-8；篇数/题量清单；每篇 source+license；已知问题按事实/假设/待验证分开）
   - 更新 `BRIEF_ECHO_MERGE_S3.md`「当前一步 / 下一步 / 软注」三栏

7. 环境：可用本机 node / Playwright（仅本机缓存）；不引入运行时 CDN/外链。单会话约 ≤1.5h 内收尾；未完成写 `S3 FAIL`（PART 口径）+ STATUS + BRIEF 后退出。缺授权材料 → 用公版/原创改写顶上，不停工等浩洋。

8. 禁止：改 `inputs/**`；改无关仓库；部署/commit/push/上传/发布/发消息（C14）；开 S4；打断其他机器 FunPlus/K2/K2B 任务。

你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 S1b 自检出证；档位 gpt-6.1-sol / reasoning max / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：C:\\Users\\Admin\\Documents\\Codex\\echo_merge\\（Git Bash 下 /c/Users/Admin/Documents/Codex/echo_merge/）

1. 先读（只读这些，不读 TASK 历史）：`inputs/_rules/AGENTS.md` 的 §6、`inputs/_rules/codex-dispatch.SKILL.md`、`BRIEF_ECHO_MERGE_S1.md`、`CODEX_TASK_ECHO_MERGE_S1.md` §4–§6、`STATUS_ECHO_MERGE_S1.md`（S1a 结论）。大文件只读需要的部分。
2. 本会话**只做 S1b**：任务书 §4 B1–B6。S1a 已 PASS（A1–A6、node --test 11/11）；在现有骨架上构建与自检出证，勿推倒重写核心模块除非构建必需。
3. runner 已做：preflight 核 SHA、写了 `RUNNING.lock`（**不要改或删**）；旧 EXIT 已改名 prev_。
4. 必做：
   - B1 `scripts/build.mjs` → `dist/site/`（含 sw.js）+ `dist/ECHO_MERGE_S1_v0.1.html`（单文件内联；jpg→data URI；不注册 SW）；build SHA 写入设置页。
   - B2 离线：sw.js 缓存名带 build SHA；install 预缓存完整清单；activate 删旧；fetch 缓存优先、导航离线回落 index.html；manifest 补本地图标。
   - B3 `scripts/scan_links.mjs`：扫 dist 文本，`http(s)://` 仅白名单（如 `http://www.w3.org/2000/svg`）。
   - B4 `scripts/shots.mjs`（Playwright Chromium，390×844，deviceScaleFactor 3，isMobile:true）：对单文件 file:// 截 `shots/01_today.png 02_english_scene.png 03_quiz.png 04_review.png 05_progress.png`；03 答一题前后抓存储 JSON 与复习/进度数字 → `shots/delta.json`（前后必须不同）。**长活交给脚本一次跑完**，你不在会话里 sleep/轮询；跑完后必须逐张看图核对页名与内容（禁假 PASS）。
   - B5 `scripts/offline_check.mjs`：http.server 起 dist/site → 首载 → setOffline → 刷新今天/英语/复习仍可用 → `shots/offline.json`。
   - B6 再跑 `node --test`；`SHA256SUMS.txt`（dist/shots/schema/content/src/scripts/tests）；写 STATUS + EXIT。
5. 收尾必须：
   - `EXIT_ECHO_MERGE_S1.flag`：首行 `S1b PASS|S1b FAIL`，其后每行 `门名=PASS|FAIL 证据路径`（B1–B6、单测、外链、截图×5、delta、离线、SHA）。全过才写 S1b PASS。
   - 更新 `STATUS_ECHO_MERGE_S1.md`（中文 UTF-8，补齐 S1a 写「S1b 补」的栏；含 delta 摘要与审查栏素材）。
   - 更新 BRIEF「当前一步/下一步/已知软注」（≤8KB）。
6. 环境：node v24.16.0；codex-cli 0.163.0。S1b 允许安装 Playwright Chromium（仅本机缓存）；不引入运行时 CDN/外链。缺浏览器先 `npx playwright install chromium`。
7. 禁止：改 `inputs/**`；部署、账号、扩词库、商业真题；commit/push/上传/发布/发消息（C14）。单会话约 1.5h 内收尾；未完写 `S1b FAIL` 或 PART 口径的 FAIL + STATUS + BRIEF 后退出。
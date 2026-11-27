# BRIEF · ECHO_MERGE S5d A2 r3（只收窄 gate + 重跑，不重做产品）
> 2026-11-12 02:40 Asia/Shanghai｜Jarvis 拍：A2 r2 runner EXIT 为 FAIL，GATE_FULL=FAIL，**不开 Fin-only，也不把本轮改口为 PASS**。立刻开 r3：收窄扫描范围、改掉 STATUS 里会被正则误伤的否定措辞，在公司 PC 重跑官方 gate。
> 原 A2 口径：`BRIEF_S5d_TOPICS_DEPLOY.md` sha256=`cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123`；r2 增量 `BRIEF_S5d_A2_r2.md` sha256=`dc5f309eb3203fe3dcef2c952393e9f7ffafcce09f7b93128ba30e2449195496`。本文件只写 r3。
> 负责人：Web前端开发 → 公司 PC（BJQJPC-0853）。档位 gpt-6.1-sol max，priority 不开。硬超时 45 分钟；这是 gate 收口，应远短于此时限，约 25 分钟必须开始收尾。不部署、不开块 B。不向浩洋或英语学习群发。

## 已核事实（勿再探、勿重做产品）
- runner EXIT FAIL（以此为准）：`/workspace/tasks/ECHO_MERGE/out_S5d/EXIT_runner_echo_S5d_A2_r2.flag` sha256=`63b30627a1dc45afac80a10ee381a8a4b051169cb2b4b166a53f33a4b57d7a8f`；`GATE_WHY=s3_header_in_site_STATUS_ECHO_MERGE_S5d_A1.md,s5d_dictation.html,s5d_spell.html deploy_string_out_S5d/STATUS_ECHO_MERGE_S5d_A2.md`；`GATE_FULL=FAIL`；codex_exit=1（02:18:10 硬超时，但 EXIT/STATUS 已于 02:17:15 写出）。session `01a1cbab-b740-7350-9336-88f591be1077`。
- Codex EXIT `out_S5d/EXIT_S5d_A2.json` sha256=`6ab12f113183d61416e9115d2419d0fb2c76513a75f89957d47654c2a9452b8b`、STATUS `out_S5d/STATUS_ECHO_MERGE_S5d_A2.md` sha256=`dbb72c8502b5ae038ce7e315dc772e4a47368ee988e3515d8e844c71c46d8b15` 均自报 PASS，**不作数**。
- r2 zip `out_S5d/box_sync_echo_S5d_A2_r2.zip` sha256=`6ec5fa3cac5996c88679d38c2e58ee69e17f69905edd99388802378de3099d09`（与 runner 末行一致）。A1 zip 仍 `186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76`；r1 残包仍 `1b62accf254f643660b8fb328805f0a3b516fedaffe44f69fb640bc2bc9a945a`。均不得覆盖。
- gate 日志 `out_S5d/runner_a2_r2/logs/gate_full_echo_S5d_A2_r2.log` sha256=`920d5592e0b1f8c039d4f2f02d90cb28021d57f0f07b77b6e5d80a904b77a921`，与 runner evidence 一致。
- 箱上重算：EXIT 18 项证据 13 项对齐、0 项不一致；5 项 work 树文件只在公司 PC，本轮不要重做。
- 四张 A2 截图已核且目视页头为「ECHO MERGE / 轻量复习工作台」、无 S3：desktop `7189c1a24dcc56bbcca8495372ad791c748fa2a3c892158aa5a05428d664d77d` 1440×900；phone `c7b63c2527052b01bc7fc5a3054e736213a25fb927ce7fe0e6809c59e5b328a8` 390×844；topic_list `3982a68991beaaf4ce0d57623c5ca907ce2755b238a53490fae8688402aa0b29` 390×844（教育学习 652 词）；wordcard `ac8844901125c272862b55ab1284da28fdf14c9e15cc3fcc79b73f6c8b69221b` 390×844（radiate，naturalWidth=596）。四张 A2 HTML 0 处「ECHO MERGE · S3」或「进度 · S3」。capture.json 各页 bodyHasS3=false，title 为「Echo Merge · 复习工作台」（按 BRIEF 保持）。runtime 五项全 true。npm 22/25，3 项旧 fixture gap。
- A1 冻结件未被覆盖，必须保持：EXIT_A1 `c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62`；STATUS_A1 `7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c`；s5d_spell.png `81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728`；s5d_dictation.png `adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb`；s5d_spell.html `bc898c261eca8e019c7517f5f2ad275863f623baf8b1bd6fab765094263f4593`；s5d_dictation.html `df76b2f8d62367780ee443772691c335f0fb846af42c55eb7adf785d51f11968`。两份 A1 HTML 页头仍是「ECHO MERGE · S3」，是 A1 已记录、留给 A2 改**产品页**的事实，不是 r2 产品回退。

## Jarvis 对两个命中的判定（不是放行本轮）
1. `s3_header_in_site` 扫了整个 `out_S5d`，打到 BRIEF 要求留在同目录的 A1 冻结件：STATUS_A1 原文引用「ECHO MERGE · S3」，以及 A1 作答快照 s5d_dictation.html / s5d_spell.html。这是扫描范围过宽，不是 A2 产品页头未改。
2. `deploy_string` 命中 STATUS 第 50 行「…未 git push…」。现用 `DEPLOY_RE` 含 `git\s+push`，把否定句当成部署命令。不是真实部署。

因此：不 Fin-only、不改口 PASS、不放宽数值阈值。开 r3 只修正扫描范围与措辞，用机器门重跑。

## 本轮只做这些
工程目录沿用 `C:\Users\Administrator\echo_s5d_a2_r2`。不要新开一棵、不要重解 zip、不要重建 dist、不要重出 4 张图、不要改 app.mjs / styles.css / render.mjs / 词库 / webp / 映射。
1. 先把 r2 FAIL 的 `EXIT_S5d_A2.json`、`STATUS_ECHO_MERGE_S5d_A2.md`、runner flag、gate 日志另名备份（如 `bak_a2_r2_fail_*`）。不要覆盖 A1，不要覆盖 r2 zip。
2. 改 gate（可改现用 `gate_s5d_a2_r2.py`，或另存 `gate_s5d_a2_r3.py`，以实际跑的那份为准）：
   - `s3_header_in_site` 扫描 `out_S5d` 时按**确切文件名**排除：`STATUS_ECHO_MERGE_S5d_A1.md`、`EXIT_S5d_A1.json`、`EXIT_runner_echo_S5d_A1.flag`、`s5d_dictation.html`、`s5d_spell.html`。**仍必须**扫描四张 A2 HTML、`dist/site`、`src/app`；单文件 `s3_header_in_<A2 html>` 检查不变。不得把整个 `out_S5d` 或整个 `src/` 移出扫描。
   - `deploy_string`：同一分句或紧邻的否定语境（未 / 不 / 没有 / 禁止 / 勿 / 未调用 / 未做）不判 FAIL；肯定命令（「请运行 wrangler deploy」、脚本里的 `wrangler deploy` / `git push`）仍判。selftest 必须补两条并过：STATUS 写「未 git push」应通过；「请运行 wrangler deploy」仍失败。原有 selftest 不得删、不得放宽。
3. STATUS 第 50 行改成不含字面 `git push` 或 `wrangler deploy` 的否定句（例如「本轮未做任何发布或远程推送，未做块 B」）。只改这一处。更新 EXIT 里 STATUS 的 sha256；其余证据路径与 SHA 与 r2 产物一致。新 EXIT 仍用 `EXIT_S5d_A2.json`（先备份再写）。机器门通过前 STATUS 首行不要写「结论：PASS」充数。
4. 公司 PC 先跑 gate selftest 必须 PASS，再跑 full（Chrome 测量必须在公司 PC）。对未改证据允许沿用 r2 已核 SHA，避免把未动文件打成 stale；若用 start=0 须在 STATUS 写明。
5. 若排除 A1 与否定句之后，gate 仍打到 A2 产品文件或 dist/app 源码，立刻停、报 Jarvis，不要擅自改产品或放宽规则。
6. 同机 K2_006A01 灰模 G2 可能占用 MCP 127.0.0.1:9876。Echo 不需要 Blender。禁止抢 MCP，禁止杀 G2 / Blender / 其 runner。可并行。
7. 锁仍用 `RUNNING_S5d.lock`（可对 bak 后重开），同一时刻只开一份 Echo Codex。session 必须写真实 id，不要写 unknown。

## 验收（EXIT 机器门）
- 新 runner EXIT（建议 `EXIT_runner_echo_S5d_A2_r3.flag`）与 `out_S5d/EXIT_S5d_A2.json`、`STATUS_ECHO_MERGE_S5d_A2.md`。GATE_FULL 必须由公司 PC 官方 gate 写出 PASS，才算过。
- EXIT 须含：4 张 A2 截图路径+全长 SHA（与已核值一致）、标题已无「S3」页头/眉题、`<title>` 仍是「Echo Merge · 复习工作台」、每主题有词数、提交前藏漫画口径未改、npm 不新增失败、PC `Get-Date`、evidence 每项 path+全长 sha256、本轮 gate 脚本与 selftest/full 日志的 path+sha256。
- 不放宽任何数值阈值。不部署，不动 wrangler / Cloudflare / Access / DNS，不开块 B，不 git push。
- 一次报 Jarvis：runner flag、EXIT、STATUS、gate 脚本、gate 日志的路径+磁盘 sha256。经 Jarvis 核 A1∧A2 都 Fin PASS 之后才开块 B。

## 禁止
- 不把 r2 改口为 PASS，不 Fin-only。不重建 dist、不重出截图、不改主题页签 UI、不改 A1 行为与交卷前藏漫画、不改词库/webp/映射。不放宽 gate 数值，不把整个 out_S5d 或整个 src 移出 S3 扫描。不开 priority；不向英语学习群或浩洋发中间过程。

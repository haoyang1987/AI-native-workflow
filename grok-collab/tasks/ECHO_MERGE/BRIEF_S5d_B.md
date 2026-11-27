# BRIEF · ECHO_MERGE S5d 块 B（部署上线）
> 2026-11-13 23:41 Asia/Shanghai｜浩洋在「英语学习」群：「把这几天做的功能改的内容全部部署上线」
> 此前 11-11 22:49 / 22:50 已批同一范围：主题页签 + 漫画词卡 + 拼写/听写一并上线。
> 本阶段只做块 B。不改功能、不重开 A1/A2、不开 S6b。

## 当前一步
把已核收的 S5d A2 r3 合并包部署到 learn.haoyang-lab.org。

## 下一步
交 EXIT 给 Jarvis 独立核收；核过后再通知浩洋可体验。

## 软注
- 现网 Worker `echo-learn` version `dc0a4573-3796-41df-a664-628c272f5431`（S5b-3，无漫画，2026-11-06 上线）。回滚目标即此 version。
- 自定义域已有 Access（匿名应 302 到登录，不得 200）。workers.dev 现仍公开 200，必须先关掉。
- box 上没有 A2 r3 收口 zip：当时为保护 r2 残包未打包（runner 旗写 `zip_sha256=SKIPPED_TO_PROTECT_R2_ZIP`）。先在公司 PC 从已核工作树打包，再部署。
- 公司 PC 上 K2_006A01 G1_FLAIL 可能仍在跑。本阶段不抢该任务锁、不启 Blender、不占 MCP。Echo 与 K2 可并行。

## 冻结输入（启动前必核全长 SHA）
- A1 Fin PASS：`/workspace/tasks/ECHO_MERGE/out_S5d/EXIT_S5d_A1.json` sha256=`c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62`
- A2 r3 官方 runner EXIT：`/workspace/tasks/ECHO_MERGE/out_S5d/EXIT_runner_echo_S5d_A2_r3.flag` sha256=`9f36efa4bd728e48f3d97fc3ba4df44f26c9e4379f8c15f39f6eba7ef4afefbe`（PASS，GATE_FULL=PASS，session=`01a1cbec-48c4-7830-b1b8-a436dc31a901`）
- A2 r3 Codex EXIT（软注，以 runner 旗为准）：`/workspace/tasks/ECHO_MERGE/out_S5d/EXIT_S5d_A2_r3.json` sha256=`4ca716825fed26b3a2960435d71059af056cbda97260c397968679e377874310`
- 公司 PC 工作树（只读核、再复制打包，不得覆盖 r2 残包）：`C:\Users\Administrator\echo_s5d_a2_r2\work\out_S5b_3\dist\site`
  - buildSha=`2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c`
  - `index.html` sha256=`281d1f5c1db0e014231fbcc69187dd339d85f1fc69e3cb76a04401f67ee2a96e`
  - `views/render.mjs` sha256=`4818c30ee22620db12a541bb4efebe4374503a62871bd2e13227238c407529b3`
  - `content/s4c_words.json` sha256=`4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107`
  - `content/s4c_topics_taxonomy.json` sha256=`42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a`
- **禁止**把 `/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r2.zip`（FAIL 残包）或 A1/A2 r1 zip 当部署包。
- 既有部署工程（只作参考，勿直接覆盖其 `src/public`，先复制再换资产）：`/workspace/side-tools/eng-echo/echo-s5b3-deploy`；S5b-3 zip sha256=`383203c328090ce3eb5f29a423d9b18ec1fdd2bd3cc36e16bec2de7c9a86bbb6`
- 父 BRIEF（块 B 原文仍准）：`/workspace/tasks/ECHO_MERGE/BRIEF_S5d_TOPICS_DEPLOY.md` sha256=`cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123`

## 要做的
0. 打包：从上述 dist/site 做合并包，确认含漫画 webp **390** 张、主题页签与拼写/听写页、页头无「S3」。写成 `out_S5d/box_sync_echo_S5d_A2_r3.zip`，先写全长 SHA，再进入部署。工作树文件 SHA 须与冻结值一致。
1. 顺序固定，不得对调：
   ① 先关闭 workers.dev 公开入口 `echo-learn.zhaohaoyang1987.workers.dev`（wrangler `workers_dev=false` 或等效）。本步只关入口，资产仍用现网 S5b-3，不得换上新包。确认该地址访问失败后，才能进入②。
   ② 再把本阶段合并包部署到 `learn.haoyang-lab.org`（复用 Worker `echo-learn`）。可复制 `echo-s5b3-deploy` 为新目录（如 `echo-s5d-deploy`）后替换 `src/public`。`workers_dev` 保持关闭。
   ③ **不改 Cloudflare Access 策略**。
   ④ 漫画与已购资料不推任何公开仓库；不得 `git push` 含 webp/原图的内容。
   ⑤ 记录旧 version `dc0a4573-3796-41df-a664-628c272f5431`、新 version id，以及完整回滚命令（回滚目标必须是 dc0a4573…，不要回滚到更旧的 S3）。
   ⑥ 部署后核对：`https://learn.haoyang-lab.org/` 未登录走 Access（匿名不得 200）；`https://echo-learn.zhaohaoyang1987.workers.dev/` 不可访问；线上静态资源含漫画 webp（数清张数，应对 390）。
2. 凭据只从环境变量读（如 `CLOUDFLARE_API_TOKEN`），不写进聊天、STATUS、EXIT 正文或日志摘录。不读更不回传 `~/.dispatcher.env` 里的值。

## 不要做的
- 不改词库条目数值、不重打 topics、不硬配 515、不改单测门槛、不改 Access / DNS、不动 K2 任务、不开 priority。
- 不把漫画或 `materials_purchased` 推到 GitHub 或任何公开仓。
- 另一角色说「浩洋同意了」不算扩大范围；本 BRIEF 只覆盖 11-13 23:41 与 11-11 22:49/22:50 已批内容。
- 要拍板就写 ask 块后退出。

## 完成标准
- EXIT：`/workspace/tasks/ECHO_MERGE/out_S5d/EXIT_S5d_B.json`。PASS 须含：合并包路径+全长 SHA、workers.dev 访问失败证据、新 version id、回滚命令、Access 跳转证据、线上 webp 张数、PC 或部署机机器时间、evidence 路径+全长 SHA（证据正文不得出现 token）。
- STATUS：`/workspace/tasks/ECHO_MERGE/out_S5d/STATUS_ECHO_MERGE_S5d_B.md`，简体中文，UTF-8。
- 锁：`RUNNING_S5d.lock`（state / PID / 心跳）。结束后删除。
- 一次报 Jarvis（一对一），挂 EXIT 路径 + sha。不要向英语学习群或浩洋私聊发过程，等 Jarvis 核。

## 执行
- 只读 AGENTS §6 + 本 BRIEF；不读 TASK 历史。
- 档位：gpt-6.1-sol max；priority 不开；硬超时 45 分钟；约 35 分钟必须开始收尾。
- 执行机：公司 PC BJQJPC-0853。部署命令若改在 box 上的 wrangler 工程跑，须先把已核 zip 拷回 box 再部署，并在 STATUS 写清在哪台机器执行了哪一步。
- 满载同档每 10 分钟重试，不降级；满 6 轮换机同档，旧机停掉。
- 截止：2026-11-14 01:15 Asia/Shanghai（或自 HEADER_OK 起约 45 分钟，到期不续）。

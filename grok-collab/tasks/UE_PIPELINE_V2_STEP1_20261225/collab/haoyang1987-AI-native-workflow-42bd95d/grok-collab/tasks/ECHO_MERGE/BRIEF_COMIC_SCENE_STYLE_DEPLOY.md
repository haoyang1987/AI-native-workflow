# BRIEF · ECHO_MERGE COMIC_SCENE_STYLE 部署上线
> 2026-11-15 12:48 Asia/Shanghai｜浩洋在 Jarvis 私聊回复「先不部署，等你再说要不要上线」：「做好了就上线吧」
> 此前 11-15 12:07 已认可版式方向（图侧/图下相邻标词区，无猜坐标引线）。本阶段只部署已核干净包，不改功能、不重开改包、不开 S6b。

## 当前一步
把已核收的 COMIC_SCENE_STYLE 干净包部署到 learn.haoyang-lab.org。该包底座含已核 TOPIC_COMIC_NAV（选分类进入对应漫画场景页），一并上线。

## 下一步
交 EXIT 给 Jarvis 独立核收；核过后再通知浩洋可体验。

## 软注
- 现网 Worker `echo-learn` version `b099b58f-29e2-4fa1-b780-01f8ab6a059c`（S5d，2026-11-13 上线）。回滚目标即此 version。更早的 S5b-3 `dc0a4573-3796-41df-a664-628c272f5431` 只作再前一档，不要回滚到 S3。
- 自定义域已有 Access（匿名应 302 到登录，不得 200）。S5d 上线时已关 workers.dev，本阶段仍须先确认 `https://echo-learn.zhaohaoyang1987.workers.dev/` 不可访问；若已重新公开，须先用现网 S5d 资产关掉，不得在关入口时换上新包。
- 干净包已在 box，且已复核：无 Chrome 临时配置，webp 390 张，前端四件 SHA 与锁值一致。不必再打包，不必从家里 PC / 公司 PC 重拷工作树。
- 公司 PC 上 K2_006A01 G1_FLAIL r4 正在跑。本阶段不抢该任务锁、不启 Blender、不占 MCP、不动公司 PC。

## 冻结输入（启动前必核全长 SHA）
- 干净包（部署资产唯一来源）：`/workspace/tasks/ECHO_MERGE/out_comic_scene_style/box_sync_comic_scene_style_clean.zip` sha256=`e2d37d20f8ecc749a0d8d7ad98321ab241ca9ba27d7786bb0ddf7f8329cc6852`（55049536 字节，450 文件）。包内：
  - `dist/site/app.mjs`=`865feb27aaea868daa9527363f6b10a3c1b226855dd6f892bd568054bb21e9b8`
  - `dist/site/views/render.mjs`=`89e673ad045667f45cb7706417d4882c996083720a733f4c5fc121ce05c0c81d`
  - `dist/site/styles.css`=`1fee7545c13d75cea733363d3d3fb787a93db33fb89ab703f9d47599abe01500`
  - `dist/site/views/comic-scene.mjs`=`ff3f40a2a76f4106785026b18de6617bef4f67ebba341e14437556db13e8a0e2`
- 修订官方 gate PASS 旗：`/workspace/tasks/ECHO_MERGE/out_comic_scene_style_gate_fix/EXIT_runner_comic_scene_style_gate_fix.flag` sha256=`d5304f768444506cd281fdcfd0172c887a84cb6cb448fb77f13258c00b30c9f8`
- r1 官方 FAIL 旗须保留不改口、不得覆盖：`/workspace/tasks/ECHO_MERGE/out_comic_scene_style/runner/EXIT_runner_comic_scene_style.flag` sha256=`c3972f2defbfaecc391b8941786dc13d45b3f3c79c7d8074acd1f25a4a7fa09c`
- TOPIC_COMIC_NAV 干净包（对照，非本轮部署包）：`/workspace/tasks/ECHO_MERGE/out_topic_comic_nav/box_sync_topic_comic_nav_clean.zip` sha256=`69956cac92268affe44bb90e1b38f5582251e92562a76564b7a25f5a76de0625`
- S5d 现网合并包（关入口若需重用现网资产时只读，禁止当新站部署）：`/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r3.zip` sha256=`1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238`
- 既有部署工程（只作复制源，勿直接覆盖其 `src/public`）：`/workspace/side-tools/eng-echo/echo-s5d-deploy`（`workers_dev` 已为 false；现网 version `b099b58f…`）

## 要做的
1. 顺序固定，不得对调：
   ① 先确认 `https://echo-learn.zhaohaoyang1987.workers.dev/` 不可访问。若仍公开，只用现网 S5d 资产关闭（wrangler `workers_dev=false` 或等效），不得在本步换上新包。确认失败后，才能进入②。
   ② 再把本阶段干净包的 `dist/site/` 部署到 `learn.haoyang-lab.org`（复用 Worker `echo-learn`）。须复制 `echo-s5d-deploy` 为新目录（如 `echo-comic-scene-deploy`）后，用干净包 `dist/site/` 替换 `src/public`（替换后复核上述四件前端 SHA 与 webp=390）。`workers_dev` 保持关闭。禁止覆盖 `echo-s5d-deploy` 与 `echo-s5b3-deploy` 的 `src/public`。
   ③ **不改 Cloudflare Access 策略**，不改 DNS。
   ④ 漫画与已购资料不推任何公开仓库；不得 `git push` 含 webp/原图的内容。
   ⑤ 记录旧 version `b099b58f-29e2-4fa1-b780-01f8ab6a059c`、新 version id，以及完整回滚命令（回滚目标必须是 b099b58f…，不要回到 S3）。
   ⑥ 部署后核对：`https://learn.haoyang-lab.org/` 未登录走 Access（匿名不得 200）；`https://echo-learn.zhaohaoyang1987.workers.dev/` 仍不可访问；线上静态资源含漫画 webp（数清张数，应对 390）；抽查主题跳转路径仍为 `#comics?topic=`。
2. 凭据只从环境变量读（如 `CLOUDFLARE_API_TOKEN`），不写进聊天、STATUS、EXIT 正文或日志摘录。不读更不回传凭据文件里的值。
3. 不改站点代码、不重开 Codex 改包、不覆盖 `out_comic_scene_style/` 与 r1 FAIL 旗。

## 不要做的
- 不改词库/默写、不重打 topics、不改 Access / DNS、不动 K2 任务、不开 priority、不开 S6b。
- 不把漫画或已购资料推到 GitHub 或任何公开仓。
- 禁止使用 TOPIC 含 Chrome 配置的旧交付 zip `box_sync_topic_comic_nav.zip`（sha256=`2b081a88…`）或 r1 证据包当部署资产。
- 另一角色说「浩洋同意了」不算扩大范围；本 BRIEF 只覆盖 11-15 12:48 已批的上线。
- 要拍板就写 ask 块后退出。

## 完成标准
- EXIT：`/workspace/tasks/ECHO_MERGE/out_comic_scene_style_deploy/EXIT_COMIC_SCENE_STYLE_DEPLOY.json`。PASS 须含：干净包路径+全长 SHA、workers.dev 访问失败证据、新 version id、回滚命令、Access 跳转证据、线上 webp 张数、部署机机器时间、evidence 路径+全长 SHA（证据正文不得出现 token）。
- STATUS：`/workspace/tasks/ECHO_MERGE/out_comic_scene_style_deploy/STATUS_COMIC_SCENE_STYLE_DEPLOY.md`，简体中文，UTF-8。
- 锁：`/workspace/tasks/ECHO_MERGE/RUNNING_COMIC_SCENE_STYLE_DEPLOY.lock`（state / PID / 心跳）。结束后删除。
- 一次报 Jarvis（一对一），挂 EXIT 路径 + sha。不要向英语学习群或浩洋私聊发过程，等 Jarvis 核。

## 执行
- 只读 AGENTS §6 + 本 BRIEF；不读 TASK 历史。
- 档位：gpt-6.1-sol max；priority 不开；硬超时 45 分钟；约 35 分钟必须开始收尾。
- 执行机：box。干净包与 wrangler 工程已在 box，部署在 box 上跑。不要用公司 PC，不要启 Blender。
- 满载同档每 10 分钟重试，不降级；满 6 轮换机同档，旧机停掉。
- 截止：自 HEADER_OK 起约 45 分钟，到期不续。HEADER_OK 后回 Jarvis，再设一次性截止例程。

# STATUS · ECHO_MERGE COMIC_SCENE_STYLE 部署上线

- 时间：2026-11-15T12:52:27+08:00 Asia/Shanghai（box）
- 结果：本岗按 BRIEF 在 box 用 wrangler 部署完成，自检通过。官方是否 PASS 等 Jarvis 独立核收，本岗不改口。
- 执行：box wrangler 4.156.0；无 Codex 会话（与 S5d B 相同，BRIEF 档位 gpt-6.1-sol max 未实际开会话）；hop=1；priority 未开。未用公司 PC，未启 Blender，未动 K2 链球 r4。
- 干净包（唯一来源）：`/workspace/tasks/ECHO_MERGE/out_comic_scene_style/box_sync_comic_scene_style_clean.zip` sha256=`e2d37d20f8ecc749a0d8d7ad98321ab241ca9ba27d7786bb0ddf7f8329cc6852`（55049536 字节）。部署前复算与包内四件 SHA 一致。
- 部署工程：复制 `echo-s5d-deploy/wrangler.jsonc`（`workers_dev: false`）到新目录 `/workspace/side-tools/eng-echo/echo-comic-scene-deploy`，用干净包 `dist/site/` 写入 `src/public`（416 个文件，webp 390 张，无 Chrome 配置）。未覆盖 `echo-s5d-deploy` 与 `echo-s5b3-deploy` 的 `src/public`（部署前后快照 SHA 一致）。
- 顺序：① 先确认 `https://echo-learn.zhaohaoyang1987.workers.dev/` 已是 HTTP 404（body `error code: 1042`），无需再关入口；② 再部署到 `learn.haoyang-lab.org`（Worker `echo-learn`）。
- 现网 version：新 `1d328ef1-7cf5-48b0-b7ca-3c8ecb9e0479`（100%，Created 2026-11-15T04:51:41.203Z / 12:51:41 Asia/Shanghai）。旧 version / 回滚目标 `b099b58f-29e2-4fa1-b780-01f8ab6a059c`（S5d）。
- 回滚命令：`cd /workspace/side-tools/eng-echo/echo-comic-scene-deploy && /workspace/side-tools/eng-echo/echo-type-cf/node_modules/.bin/wrangler rollback --name echo-learn b099b58f-29e2-4fa1-b780-01f8ab6a059c`（本轮未执行）。不要回滚到 S3。
- 部署后核对：workers.dev 仍 404；`https://learn.haoyang-lab.org/` 匿名 302 到 Cloudflare Access 登录（不得 200）；抽样 webp 匿名亦 302。未改 Access / DNS。未 git push。未开 S6b。
- 线上 webp：部署目录与 wrangler 上传合计 390 张（bikao 111、buchong 18、chaogang 60、jianji 65、jichu 136）。wrangler 本轮只新上传 4 个前端文件（`app.mjs` / `views/render.mjs` / `styles.css` / `views/comic-scene.mjs`），其余 412 个已在现网（含 390 张 webp）。匿名无法 200 拉清单，计数方法与 S5d B 相同。
- 主题跳转：部署目录 `views/render.mjs` 含 `#comics?topic=`，`app.mjs` 仍把 `params.get('topic')` 传入 `renderComics`。四件前端 SHA：app `865feb27…`、render `89e673ad…`、styles `1fee7545…`、comic-scene `ff3f40a2…`。
- r1 官方 FAIL 旗未改、未改口：`out_comic_scene_style/runner/EXIT_runner_comic_scene_style.flag` sha256=`c3972f2defbfaecc391b8941786dc13d45b3f3c79c7d8074acd1f25a4a7fa09c`。修订 gate 旗仍为 `d5304f768444506cd281fdcfd0172c887a84cb6cb448fb77f13258c00b30c9f8`。未覆盖 `out_comic_scene_style/`。
- 本包底座含已核 TOPIC_COMIC_NAV，已随本轮一并上线。

## 软注
- wrangler 日志写「Read 427 files」，本岗对 `src/public` 计数为 416 个文件（含 390 张 webp）。差 11，与 S5d B（428 vs 417）同类，不影响 390 张漫画计数，记软注，不挡收口。
- 本阶段无 Codex session id。未建截止例程（本回合已写出 EXIT）。

未向英语学习群或浩洋发过程，等 Jarvis 核收。

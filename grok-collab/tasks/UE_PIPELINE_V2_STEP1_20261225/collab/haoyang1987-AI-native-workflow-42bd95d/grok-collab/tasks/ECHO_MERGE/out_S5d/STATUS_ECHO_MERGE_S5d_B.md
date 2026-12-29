# STATUS · ECHO_MERGE S5d 块 B（部署上线）

结论：本岗自报 PASS（打包 + 固定顺序部署完成）。请 Jarvis 按 EXIT 独立核收后再通知浩洋可体验。未向英语学习群或浩洋私聊发过程。

机器时间：2026-11-13T23:51:56+08:00（Asia/Shanghai）

## 在哪台机器做了哪一步
- 打包：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。从已核工作树 `C:\Users\Administrator\echo_s5d_a2_r2\work\out_S5b_3\dist\site` 复制，并纳入同机 `work\comics_webp` 下 390 张 webp，写成 `C:\Users\Administrator\echo_s5d_b\box_sync_echo_S5d_A2_r3.zip`。
- 拷回：CopyToBox 到 `/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r3.zip`，box 复算 sha256 与公司 PC 一致。
- 部署：box 上 wrangler 4.156.0（工程 `/workspace/side-tools/eng-echo/echo-s5d-deploy`，从 `echo-s5b3-deploy` 复制后改，未覆盖 S5b-3 工程的 `src/public`）。凭据只读进程环境 `CLOUDFLARE_API_TOKEN`（未打印、未写入本 STATUS / EXIT / 证据）。公司 PC 无 wrangler、无该环境变量，故未把密钥拷到 PC。
- 未开 Codex 会话，未开 priority，未抢 K2_006A01 锁，未启 Blender，未占 MCP 9876，未 git push，未改 Access / DNS。

## 合并包
- 路径：`/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r3.zip`
- sha256=`1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238`
- 字节：42736405
- 内含 `dist/site/index.html`、主题页签与拼写/听写页、`dist/site/comics_webp/` 共 390 张 webp；`build.sha256` 内容为 `2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c`；冻结文件 SHA 与 BRIEF 一致。
- 产品 html/mjs/css 无「ECHO MERGE · S3」或「进度 · S3」。
- 禁止使用的 r2 FAIL 残包未被覆盖：`/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r2.zip` sha256=`6ec5fa3cac5996c88679d38c2e58ee69e17f69905edd99388802378de3099d09`（与收口时相同）。

## 部署顺序（未对调）
1. ① 只关 workers.dev，资产仍为现网 S5b-3（`src/public` 当时无 comics_webp，`build.sha256` 仍为 `9db557898d36a0b7e24e98571daf7b180b8166b0e9dc44a8d138878872bc6445`）。`workers_dev=false` 后 `wrangler deploy --name echo-learn`。中间 version `6a375849-4b7e-490b-a0c0-7a8856069063`。确认 `https://echo-learn.zhaohaoyang1987.workers.dev/` 为 HTTP 404 后才进入②。当时 `https://learn.haoyang-lab.org/` 仍为 Access 302。
2. ② 替换 `echo-s5d-deploy/src/public` 为合并包 `dist/site/*`（含 390 张 webp），并保留 S5b-3 的 `_headers` 与 `_redirects`。`workers_dev` 保持 false。再次 `wrangler deploy --name echo-learn`。
3. 现网 version（100%）：`b099b58f-29e2-4fa1-b780-01f8ab6a059c`（2026-11-13T15:50:05.965Z）。
4. 旧 version / 回滚目标：`dc0a4573-3796-41df-a664-628c272f5431`（S5b-3，不要回滚到更旧的 S3 `7d061bca-…`）。

回滚命令（未执行）：

```
cd /workspace/side-tools/eng-echo/echo-s5d-deploy && /workspace/side-tools/eng-echo/echo-type-cf/node_modules/.bin/wrangler rollback --name echo-learn dc0a4573-3796-41df-a664-628c272f5431
```

## 部署后核对
- `https://echo-learn.zhaohaoyang1987.workers.dev/`：HTTP 404（关闭前为 200）。
- `https://learn.haoyang-lab.org/`：匿名 HTTP 302，Location 到 `https://proud-recipe-1817.cloudflareaccess.com/cdn-cgi/access/login/learn.haoyang-lab.org`（未登录不得 200）。Access 策略未改。
- `https://learn.haoyang-lab.org/comics_webp/bikao/page_001.webp`：匿名同样 Access 302（资源也被门禁保护，属预期）。
- 漫画张数：部署目录 `src/public` 共 390 张 webp（bikao 111、buchong 18、chaogang 60、jianji 65、jichu 136）。匿名无法直接拉线上文件计张，故以本次上传目录与 wrangler 日志为准：读取资产 428 个、新上传 400、已在远端 15。

## 软注
- 回滚到 `dc0a4573-…` 可能恢复该 version 当时的 `workers_dev` 设置（当时 workers.dev 为公开 200）。回滚目标仍必须是 dc0a4573，不要回到 S3。若回滚，可能需再关一次 workers.dev。
- wrangler 日志写「Read 428 files」，本岗对 `src/public` 计数为 417 个文件（含 390 张 webp + `_headers` + `_redirects`）。差 11，不影响 390 张漫画计数，记软注，不挡收口。
- 本阶段无 Codex session id（非 Codex 出包）。BRIEF 档位 gpt-6.1-sol max 未实际开会话。

未开 S6b，未改词库/topics/Access，漫画未进任何公开仓库。

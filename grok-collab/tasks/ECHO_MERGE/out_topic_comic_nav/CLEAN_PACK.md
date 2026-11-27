# TOPIC_COMIC_NAV 干净交付包

- 生成时间：2026-11-14T18:04:04+08:00（Asia/Shanghai）
- 目的：上线前备包。已去掉隔离浏览器临时配置（chrome_topic_qa_* 等），并叠上 S5d 底座 `comics_webp`（390 张）及其余未改文件。
- 本轮未部署、未改 Access、未开 S6b。未覆盖 S5d 已核包 / EXIT_S5d_B / 本轮官方 runner 证据 zip。

## 包

- 路径：`/workspace/tasks/ECHO_MERGE/out_topic_comic_nav/box_sync_topic_comic_nav_clean.zip`
- sha256=69956cac92268affe44bb90e1b38f5582251e92562a76564b7a25f5a76de0625
- 字节=45021839
- 站点文件：dist/site 共 415 个（与 STATUS 所述 415 一致），其中 webp 390 张。

## 叠法

1. 从 S5d 已核包 `/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r3.zip`（sha256=1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238）解出 `dist/site/`。
2. 仅覆盖 3 个已改前端文件（字节与核收一致）：
   - app.mjs sha256=316eb08c5104dc967ef1e2a4ea385a7b5d2f51acd04c8534f45bfcf34f10f77d
   - views/render.mjs sha256=44e0c4593d63819d53bdab5c2c192d793d20135bf0a7de46df42949c63a66850
   - styles.css sha256=6efdf398cf4aae2e3e42b58f56f8b0b27e8721594b4888ecba2f638be32087d3
3. 冻结未改：index.html、build.sha256 内容 2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c、三个数据文件、page_001.webp，SHA 均与底座一致。

## 未改动的证据

- 官方 runner 原包仍保留：`box_sync_topic_comic_nav.zip` sha256=2b081a883969313cad7ef450cb697223ac40aee64fe281673f9a30ba625afc5a（内含 chrome 临时目录、0 张 webp，不作上线包）。
- S5d zip sha256=1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238，EXIT_S5d_B sha256=20b4a094926707ee8a412bdf8a8dab28d644b5da6692c44beb77d44061b3a0ea。
- 回滚目标仍是现网 b099b58f-29e2-4fa1-b780-01f8ab6a059c / 此前 S5b-3 dc0a4573-3796-41df-a664-628c272f5431。

## 门禁日志

- 本轮 `gate_full_topic_comic_nav.log` 仅 11 字节 `GATE_PASS`，已按 Jarvis 记软注，不改历史日志。下一轮恢复 `GATE_FULL=PASS` 标准形态。

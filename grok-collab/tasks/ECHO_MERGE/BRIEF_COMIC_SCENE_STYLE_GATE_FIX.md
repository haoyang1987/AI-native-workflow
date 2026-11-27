# BRIEF_COMIC_SCENE_STYLE_GATE_FIX

只重跑官方 gate，不重做样式，不新开 Codex，不部署。

## 父端已核事实（2026-11-14 22:40 Asia/Shanghai）

- 本轮官方 runner EXIT=FAIL，GATE_WHY=topic_jump_lost_in_app。不得改口为 PASS，不得覆盖 `out_comic_scene_style/` 既有 FAIL 证据。
- Codex 自报 PASS 不作数。
- 原因：r1 gate 只在 `out/dist/site/app.mjs` 搜 `#comics?topic=` / `comics?topic=`。该字面量从已核 TOPIC_COMIC_NAV 底座起就在 `views/render.mjs`（本轮仍在第 239 行 `href="#comics?topic=${encodeURIComponent(topic.id)}"`），底座 `app.mjs` 也不含这两段；同一检索打在已核底座上也会写下该 WHY。
- 本轮 `app.mjs` 的 `case 'comics'` 仍把 `params.get('topic')` 传入 `renderComics(...)`。截图 `desktop_topic_scene.png` 的 hash=`#comics?topic=natural_science`。主题跳转未丢失。
- `scrollTo` 未删除：条件从「仅带 topic 的漫画路由」放宽为「凡 comics 路由都滚到页首」。记软注，本轮不改代码。
- ASK 为误检（无 ASK_*.json，锁未改 waiting_ask），无需处理。
- 冻结包与 390 张 webp 未改；干净包无浏览器配置。

## 本轮只做

1. 使用已修订的 `_pc_runner_comic_scene_style/gate_comic_scene_style.py`（sha256=54b568e4752c0adce6d8210e3e9102b0a978d158dfb1a4222ced8ac9ea61b3b2）。不要用 r1 窄检索版。旧脚本备份为 `gate_comic_scene_style.py.r1_narrow_app`（sha256=50660df2ecd55e86e3ed5fe69e3271d3a1ec81f98276a96fb4ad1452494c67aa）。
2. 用同目录 `run_gate_only_comic_scene_style.sh` 在原工作树（家里 PC `C:/Users/Admin/Documents/Codex/echo_comic_scene_style`）上只跑官方 gate。禁止运行 `run_seg_home_comic_scene_style.sh`（那会新开 Codex）。
3. 开跑前核对下列锁值仍一致；不一致立刻停，不要改文件凑过门。不改任何站点文件、截图、EXIT json、STATUS、patch、干净包、证据包。
4. 新日志和新旗写到新目录，拷回 box `/workspace/tasks/ECHO_MERGE/out_comic_scene_style_gate_fix/`。禁止覆盖 `/workspace/tasks/ECHO_MERGE/out_comic_scene_style/` 及其中 r1 旗（c3972f2defbfaecc391b8941786dc13d45b3f3c79c7d8074acd1f25a4a7fa09c）。
5. 不部署、不改 Access、不开 S6b、不覆盖 TOPIC_COMIC_NAV / S5d 原包与干净包。
6. 原工作树若已不在：只读解出证据包/干净包，搭出 gate 所需的 `in/` 与 `out/` 布局后再跑；不要改 box 上的原件。

## 锁值（须仍一致）

- 干净包 `box_sync_comic_scene_style_clean.zip` sha256=e2d37d20f8ecc749a0d8d7ad98321ab241ca9ba27d7786bb0ddf7f8329cc6852
- `app.mjs` sha256=865feb27aaea868daa9527363f6b10a3c1b226855dd6f892bd568054bb21e9b8
- `views/render.mjs` sha256=89e673ad045667f45cb7706417d4882c996083720a733f4c5fc121ce05c0c81d
- `styles.css` sha256=1fee7545c13d75cea733363d3d3fb787a93db33fb89ab703f9d47599abe01500
- `views/comic-scene.mjs` sha256=ff3f40a2a76f4106785026b18de6617bef4f67ebba341e14437556db13e8a0e2
- 风格 BRIEF（`in/` 里仍用这一份，gate 仍校验它）sha256=1479d58af14c8329cf67e578c7cb9458dbccd728054f7e7df886c3e84ce2e23d
- 底座干净包 sha256=69956cac92268affe44bb90e1b38f5582251e92562a76564b7a25f5a76de0625

## 修订后的主题跳转检查（不得再放宽其他项）

- `views/render.mjs` 必须含 `#comics?topic=` 或 `comics?topic=`，否则 GATE_WHY=`topic_jump_lost_in_render`
- `app.mjs` 中 `renderComics(...)` 调用须传入 `params.get('topic')`，否则 GATE_WHY=`topic_param_not_passed_to_renderComics`
- 不再要求 `app.mjs` 含上述 href 字面量

## 退出

- 标准 `GATE_FULL=PASS/FAIL` 与 `GATE_WHY=` 两行日志（UTF-8，建议 LF；有 CRLF 也可，但须有这两行）。
- 新旗、新 gate 日志、本 BRIEF SHA、所用 gate 脚本 SHA 一并回传。
- 若仍 FAIL：停，把完整 WHY 和日志交 Jarvis，不要自行改站点或重开 Codex。

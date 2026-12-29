# BRIEF · ECHO_MERGE_S1（Echo 英语站 + MBA 备考站合并 · 第一阶段）
> 起草：2026-11-03 Asia/Shanghai（Grok 执行岗代 Jarvis 起草，待 Jarvis 核）｜任务书：`CODEX_TASK_ECHO_MERGE_S1.md`（同目录）
> 规则主本（不复制，只记 SHA256）：`/workspace/tasks/_rules/AGENTS.md` §6 `9d64b629…3a70dc`；skill `codex-dispatch` `ae8f1871…954839`
> TASK.md：已建（`/workspace/tasks/ECHO_MERGE/TASK.md`）。档位（Jarvis 2026-11-03 定）：**S1a = gpt-6-astra max；S1b = gpt-6.1-sol max**；priority 关。

## 1. 目标一句话
以 Echo 为主站、MBA 为板块，落一个**本地可开、无外链、离线可用**的合并站骨架：一套复习调度 + 一份统一题库 schema + 漫画场景词卡作为唯一英语词汇流程，英语词卡与数学/逻辑题共用一条复习队列。

## 2. 当前版本与输入锁（SHA256）
- 版本：S1 v0.1（新建，无旧包）。执行机：浩洋 Mac；工程建议 `~/Documents/Codex/echo_merge`。
- MBA 站 `/workspace/echo/mba_in/mba_family_pwa/`：index.html `b4a9146f…`｜fsrs-lite.js `048f6953…`｜fsrs.js `3e67e26a…`｜question-bank.schema.json `1956ff82…`｜question-bank.sample.json `66a81972…`｜sw.js `fe0eeb31…`｜manifest.webmanifest `dddb0749…`｜tests/fsrs-lite.test.mjs `d05dacc2…`（`mba_site_in/` 为旧子集副本，不用）
- 漫画卡 `/workspace/echo/`：english_comic_scene_interview_v3.html `89137f60…`｜build_v3.py `2b800d33…`｜v3_tpl.html `a2c8fc52…`｜scene_interview_v3.jpg `920332fb…`｜english_comic_address_v2.html `a6336216…`（单词一页，仅参考）
- Echo 工程（**已找到**）：源在家里 Windows 电脑 Haoyang（bf0da956）`C:\Users\Admin\Documents\Codex\eng-echo\echo-type`（fork Talljack/echo-type，Next.js 16 + React 19 + Dexie + **ts-fsrs 5.3.1**，非 git 仓库）；box 构建副本 `/workspace/side-tools/eng-echo/echo-type-cf`（wrangler.jsonc name=`echo-learn`，纯静态 `out/`）。线上 2026-10-30 为 `echo-learn.zhaohaoyang1987.workers.dev`；`learn.haoyang-lab.org` 绑定状态**待验证**（当时 STATUS 写未绑）。参考文件：`src/lib/fsrs.ts` `69a56596…`、`node_modules/ts-fsrs/dist/index.mjs` `cc5b31bf…`（MIT，LICENSE `73c7bdd1…`）。
- 完整 SHA 见任务书「输入拷贝清单」。

## 3. 已定方案（Jarvis + 浩洋）与本 BRIEF 的选择
- Echo 主站、MBA 板块；手机端底部导航；数据本地优先，可导出/导入。
- **调度只留一套：选 ts-fsrs 5.3.1 打包内联**（理由：①Echo 主站已依赖 ts-fsrs 5.3.1，卡片字段 `FSRSCardData` 直接兼容，阶段二并回 Echo/Dexie 零转换；②是真 FSRS 实现，有上游测试与参数，fsrs-lite 只是近似公式，补测试也证明不了「FSRS-compatible」；③dist/index.mjs 无 import、约 60KB，可内联。）废弃 `fsrs.js`（ESM 数字状态）、`fsrs-lite.js`（UMD 字符串状态）、v3 模板内嵌的 fsrs-lite 拷贝；旧卡由迁移脚本转成 ts-fsrs 卡。
- **统一题库 schema v2**：以 `answerIndex`（整数，0 起）为准；`subject` 用英文枚举 `english|math|logic`，界面显示中文；题库级必填 `bankId/version/license{name,sourceUrl,rightsVerified}`；题级必填 `source{type,title,license}`，`type ∈ original|licensed`（不收商业真题）。英语词卡也进同一 schema（`kind: vocab`，带 `book: kaoyan|mba`、场景坐标），数学/逻辑为 `kind: mcq`。
- 英语唯一流程：场景页 → 逐词三选一 → 每词单独进队列 → 进度可见。考研册、MBA 册两册同练法（S1 MBA 册为空壳「词表待补」）。
- 只放原创或已授权题。

## 3b. 第一阶段范围（**建议**，待 Jarvis/浩洋确认）
统一调度 + 统一题库 schema（含迁移/校验脚本与单测）｜站点骨架：今天/练习/英语/数学/逻辑/复习/进度/设置八页，底部导航 5 格（今天·练习·英语·复习·进度；数学/逻辑在「练习」内分段，设置在顶栏齿轮）｜v3 场景页接成英语模块并入统一队列｜离线缓存补全。不做部署/账号/扩词库。

## 4. 冻结项与禁改项
- 不做部署、不做账号、不扩充词库/题量（只用 v3 场景 5 词 + sample 3 题）；不改 `/workspace/echo/**` 与 Echo 工程任何文件（输入只读，拷贝后用）。
- 不真实上传/提交/发布（C14）；不推远程、不 commit 到 Echo 仓库。
- 不引入运行时外链（CDN、字体、统计）；ts-fsrs 版本锁 5.3.1。
- 插画不重画、不重出图；英文词仍由网页叠加。

## 5. 硬门与验收（全部要本轮新鲜证据）
1. `node --test` 全过（≥ 调度、迁移、schema 校验、队列、导出导入五组）。
2. 产物：静态目录 `dist/site/`（localhost 起服务可用、断网刷新可用）+ 单文件 `dist/ECHO_MERGE_S1_v0.1.html`（file:// 直接打开可用）；两者 grep 无 `http(s)://` 外链（SVG xmlns 等命名空间除外，需列白名单）。
3. 390×844 竖屏截图 5 张：今天／英语场景／三选一／复习队列／进度。
4. 答一题后：复习队列条目数/到期时间与进度页数字真实变化（截图前后对比 + 存储 JSON 片段写进 STATUS）。
5. 产出 `EXIT_ECHO_MERGE_S1.flag` + `STATUS_ECHO_MERGE_S1.md`（中文 UTF-8）+ `SHA256SUMS.txt`。

## 6. 浩洋最新原话（仍生效）
- 待 Jarvis 从 TASK 摘录；本稿据派活口径：「以 Echo 为主站，MBA 作为一个板块并进来」「只放原创或已授权题，不放商业真题」「数据本地优先，可导出导入」。

## 7. 当前一步与下一步
- **当前一步**：S1b B1–B6 已完成：`dist/site/`、单文件、版本化 SW/本地图标、外链白名单、5 张 file:// 截图、`delta.json`、断网刷新、11/11 单测和 56 文件 SHA 均有本轮证据。详见 `STATUS_ECHO_MERGE_S1.md`、`EXIT_ECHO_MERGE_S1.flag`。
- **下一步**：Jarvis 依据本轮 STATUS/EXIT、`shots/`、`SHA256SUMS.txt` 做两阶段抽查；通过后由派活岗从 Win11 拉回 box，后续再决定是否进入阶段二 Echo Next.js/Dexie 并入。
- 阶段二（不在本阶段）：并入 Echo Next.js 工程（`src/lib/fsrs.ts` 与 Dexie）、部署、扩词库。

## 8. 已知软注（事实/假设/待验证）
- 事实：MBA sample 与 schema 三处不一致（`answer` vs `answerIndex`；`英语/数学/逻辑` vs `english/math/logic`；sample 缺 `bankId/version/license`，多出 `schemaVersion/domain/difficulty/holdout/tags`）。
- 事实：MBA `sw.js` 只缓存 `./ index.html manifest`，无版本清理、无离线兜底；manifest `icons` 为空；index.html 加载 `fsrs.js` 但未调用。
- 事实：v3 场景页存储键 `echo-scene-v3`，MBA 站键 `mba-family-pwa-v2`，迁移脚本需读这两份。
- 假设：file:// 单文件不走 Service Worker，离线只在 localhost 静态目录验。
- 事实：Mac 上 codex-cli 0.162.1、node v24.16.0；模型 id 由 runner 启动参数传入（S1a `gpt-6-astra`）。待验证：Mac 无 Playwright 浏览器缓存，S1b runner 先装 chromium。
- 事实：本轮生成 `content/bank.v2.json`（3 道选择题 + 5 个场景词），题库级 `sourceUrl` 按约定为 `urn:local:original`。
- 已知软注：事实是 Win11 无 `python3` 命令，B5 用脚本内置 Node `http.server` 完成同等静态服务并通过断网证据；事实是单文件不注册 SW、场景 JPG 已内联、设置页显示 build SHA。待验证仅剩父端抽查与浩洋实拖；本轮未改 `inputs/**`、未部署、未上传/提交/发布。
- 已定（Jarvis 2026-11-03）：S1b 属截图/自测类，按 §6.1 第 3 条用 gpt-6.1-sol max。

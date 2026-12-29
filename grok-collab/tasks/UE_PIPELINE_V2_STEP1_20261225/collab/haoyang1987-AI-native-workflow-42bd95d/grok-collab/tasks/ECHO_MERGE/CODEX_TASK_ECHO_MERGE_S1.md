# CODEX 任务书 · ECHO_MERGE_S1（Echo + MBA 合并 · 第一阶段）
> 起草 2026-11-03 Asia/Shanghai｜执行机：浩洋 Mac｜档位：**S1a = astra max（gpt-6-astra）；S1b = 6.1 sol max（gpt-6.1-sol）**（Jarvis 2026-11-03 定），priority 关（default），模型 id 由 runner 启动参数传入，不写死｜每个会话新开，不 resume。
> 全程简体中文（C19）：STATUS、注释说明、提交说明一律中文；代码、路径、SHA、键名照原样。

## 0. 先读（只读这些，不读 TASK 历史）
1. `inputs/_rules/AGENTS.md` 的 **§6**（主本 box `/workspace/tasks/_rules/AGENTS.md`，SHA256 `9d64b6290122c7aa72a24ccc68ba78aada0534e5f393a556958aa1cb0a3a70dc`）
2. `inputs/_rules/codex-dispatch.SKILL.md`（`ae8f18714c50518a661b089ebb9eedf1d53bce4a8e2a7165b49731183b954839`）
3. `BRIEF_ECHO_MERGE_S1.md`（本任务唯一交接；与本任务书冲突以 BRIEF 为准，BRIEF 与 TASK 冲突以 TASK 为准并停下报 Jarvis）
4. 本任务书。大文件（v3 html 约 840KB、jpg）只读需要的部分，不整份读入上下文。

## 1. 工程目录（Mac，建议）
```
~/Documents/Codex/echo_merge/
  BRIEF_ECHO_MERGE_S1.md  CODEX_TASK_ECHO_MERGE_S1.md
  RUNNING.lock  EXIT_ECHO_MERGE_S1.flag  STATUS_ECHO_MERGE_S1.md  SHA256SUMS.txt
  inputs/            # 从 box 拷来，只读，不改（见 §7 清单）
  runner/            # run_s1.sh、prompt_S1a.md、prompt_S1b.md、logs/
  src/core/          # scheduler.mjs queue.mjs bank.mjs storage.mjs migrate.mjs（纯函数为主，无 DOM）
  src/vendor/        # ts-fsrs-5.3.1.mjs + LICENSE（MIT，原样拷贝不改）
  src/app/           # index.html app.mjs views/*.mjs styles.css sw.js manifest.webmanifest icons/
  content/           # bank.v2.json（3 题 + 5 词）、scenes/interview_v3.json、scenes/scene_interview_v3.jpg
  schema/            # content-bank.v2.schema.json
  scripts/           # migrate_bank.mjs validate_bank.mjs build.mjs shots.mjs offline_check.mjs scan_links.mjs
  tests/             # *.test.mjs（node --test）
  dist/site/  dist/ECHO_MERGE_S1_v0.1.html  shots/
```
依赖原则：站点产物零运行时依赖、零外链；开发依赖只允许 Playwright（截图/断网验证），锁版本写进 `package.json`；schema 校验优先手写零依赖（如用 ajv 须 devDependency 锁版本且不进产物）。

## 2. 会话切分（§6.1 第 2 条：一个会话一个阶段，约 1.5h / 150 次调用收尾）
- **S1a 实现**（gpt-6-astra max）：A1–A6，`node --test` 全过即收尾；不截图、不出最终包。结束更新 BRIEF「当前一步/下一步/软注」三栏，EXIT 写 `S1a PASS|FAIL`。
- **S1b 自检出证**（gpt-6.1-sol max）：B1–B6，runner 跑长活（构建、截图、断网、外链扫描），Codex 被唤醒后只读结果写 STATUS/EXIT。
- 超时未完：写 STATUS 进度 + BRIEF 三栏，EXIT 写 `S1a PART`，开新会话接。

## 3. S1a 实现清单
**A1 统一调度 `src/core/scheduler.mjs`**
- 内联 `src/vendor/ts-fsrs-5.3.1.mjs`（取自 Echo 工程 `node_modules/ts-fsrs/dist/index.mjs`，SHA 见 §7；文件头保留 MIT 声明）。
- 导出：`newCard(now)`、`review(card, rating, now)`、`isDue(card, now)`、`toData(card)`/`fromData(data)`；存储形状**与 Echo `src/lib/fsrs.ts` 的 `FSRSCardData` 完全一致**（due/last_review 毫秒、state 0–3、learning_steps 可选），便于阶段二并回 Echo。
- 参数：站点用 `generatorParameters({ enable_fuzz: true })`（同 Echo）；测试用 `enable_fuzz:false` 保证确定性。
- 评分映射（建议，写进 STATUS）：三选一/选择题 答对→`Rating.Good`，答错→`Rating.Again`；S1 不开 Hard/Easy 手动评分。
- 删除旧实现的使用：不拷 `fsrs.js`、`fsrs-lite.js` 进产物；v3 模板内嵌调度去掉。

**A2 统一题库 schema v2 `schema/content-bank.v2.schema.json` + `src/core/bank.mjs`**
- 顶层必填：`schemaVersion:"2.0"`、`bankId`、`version`、`license{name,sourceUrl,rightsVerified:boolean}`、`items[]`。
- 题项公共必填：`id`（全局唯一）、`kind ∈ mcq|vocab`、`subject ∈ english|math|logic`、`options[]`（mcq ≥2，vocab 恰 3）、`answerIndex`（整数，`0 ≤ answerIndex < options.length`）、`explanation`、`source{type ∈ original|licensed, title, license}`；可选 `domain/difficulty(1–5)/holdout/tags/locator/attribution`。
- `kind:vocab` 另必填：`book ∈ kaoyan|mba`、`word`、`phonetic`、`pos`、`meaningZh`、`example`、`sceneId`、`hotspot{x,y,zx,zy}`（0–100 百分比）；可选 `why`。
- 场景文件 `content/scenes/<sceneId>.json`：`sceneId/title/book/image(相对路径)/itemIds[]/note`；插画说明保留「AI 生成样张，英文词网页叠加」。
- `subject` 显示名映射放 `bank.mjs`：english→英语、math→数学、logic→逻辑。
- 校验拒收：`source.type` 非 original/licensed、`rightsVerified !== true`、answerIndex 越界、id 重复、vocab 选项数≠3、场景 itemIds 指向不存在的项。

**A3 迁移/校验脚本**
- `scripts/migrate_bank.mjs`：读 `inputs/mba/question-bank.sample.json` → 输出 v2：`answer→answerIndex`；`英语/数学/逻辑→english/math/logic`；补 `bankId/version/license`（license 取 sample 的 `CC0-1.0`，`sourceUrl` 无则用 `urn:local:original`，并在 STATUS 记一笔）；保留 domain/difficulty/holdout/tags。读 `inputs/echo/build_v3.py` 中 5 个词（或手抄成 JSON，需逐字段核对）→ vocab 项，`book:kaoyan`，`subject:english`，`source.type:original`。合并成 `content/bank.v2.json`。
- `scripts/validate_bank.mjs <file>`：退出码 0/1，中文逐条报错。
- `src/core/migrate.mjs`：本机旧数据迁移——读 localStorage `echo-scene-v3`（fsrs-lite 字符串状态 `new/review/relearning`，字段 `lastReview`）与 `mba-family-pwa-v2`（只有 attempts，无卡）→ 统一存储；状态映射 new→0、review→2、relearning→3，`lastReview→last_review`，缺字段补 ts-fsrs 默认；迁移幂等，只迁一次并打标。

**A4 统一队列与存储 `src/core/queue.mjs` + `storage.mjs`**
- 一条队列：键 `mcq:<id>` / `vocab:<id>`；英语词与数学/逻辑题同队列、同调度。
- 存储：localStorage 单键 `echo.merge.v1`（`{schemaVersion, cards{key:FSRSCardData}, log[{key,rating,correct,at}], settings, migratedFrom[]}`），封装成适配器接口，阶段二可换 Dexie。
- 导出/导入：设置页导出 JSON（含 schemaVersion、导出时间）；导入先校验再替换，失败不动现有数据。
- 进度统计纯函数：今日已答、今日到期、总卡数、各科/各册已学数、正确率、连续天数（按 Asia/Shanghai 日界）。

**A5 站点骨架 `src/app/`**（390×844 优先，桌面可用）
- 八页 hash 路由：`#/today #/practice #/english #/math #/logic #/review #/progress #/settings`。
- 底部导航 5 格（建议）：今天·练习·英语·复习·进度；`练习` 内分段切 数学/逻辑；设置走顶栏齿轮。适配 `safe-area-inset-bottom`。
- 今天：今日到期数、今日已答、开始复习/开始新词按钮。
- 英语：选册（考研册｜MBA 册=空壳「词表待补」）→ 场景页（v3 插画 + 叠加热点，点词看释义）→「开始逐词练习」→ 每词三选一（裁切图 + 词 + 音标 + 3 选项，答后显示例句与「已进复习队列，下次：…」）→ 结束跳进度。视觉沿用 v3 模板风格。
- 数学/逻辑：读 bank 里 mcq，答题写入同一队列。
- 复习：到期优先、混合英语词与题，显示 条目/科目/状态/下次时间。
- 进度：A4 统计 + 各册进度条。
- 设置：导出/导入/清空本机（二次确认）、迁移状态、版本与 build SHA。
- 不放商业真题；页脚标「原创/已授权内容」。

**A6 单测 `tests/*.test.mjs`（node --test，Node ≥20）**
- scheduler：新卡→Good 后 state≠0 且 due>now；Again 后 lapses+1；与直接调用 vendor ts-fsrs 结果逐字段相同；toData/fromData 往返不丢字段。
- bank：sample 原样校验**失败**（证明不一致被抓到）；迁移后校验通过；各拒收规则各 1 例。
- migrate：`echo-scene-v3` 样例 → 统一存储，幂等两次结果相同。
- queue：英语词与数学题混排；答一题后 due 计数与进度统计变化。
- 导出导入：往返一致；坏文件导入不改现有数据。

## 4. S1b 自检出证清单
- B1 `scripts/build.mjs`：`dist/site/`（静态目录，含 sw.js）+ `dist/ECHO_MERGE_S1_v0.1.html`（单文件：JS/CSS/JSON 内联，jpg 转 data URI，不注册 SW）。build SHA 写进页面设置页。
- B2 离线缓存：sw.js 缓存名带 build SHA；install 预缓存由构建生成的完整清单；activate 删旧缓存；fetch 缓存优先、导航请求离线回落 index.html；manifest 补本地图标（简单 SVG/PNG 即可）。
- B3 `scripts/scan_links.mjs`：扫 dist 下全部文本，`http(s)://` 只允许白名单（如 `http://www.w3.org/2000/svg`），其余即 FAIL。
- B4 `scripts/shots.mjs`（Playwright Chromium，viewport 390×844，deviceScaleFactor 3，`isMobile:true`）：对单文件版（file://）依次截 `shots/01_today.png 02_english_scene.png 03_quiz.png 04_review.png 05_progress.png`；在 03 答一题前后各抓一次存储 JSON 与复习/进度页数字，写 `shots/delta.json`（前后值必须不同，否则 FAIL）。
- B5 `scripts/offline_check.mjs`：`python3 -m http.server` 起 `dist/site/` → 首次加载 → `context.setOffline(true)` → 刷新今天/英语/复习三页仍可用，写 `shots/offline.json`。
- B6 `node --test` 再跑一遍留日志；`shasum -a 256` 出 `SHA256SUMS.txt`（dist 全部、shots、schema、content、src、scripts、tests）；写 STATUS 与 EXIT。
- 截图由 runner 一次跑完写结果；**Codex 不在会话里 sleep/轮询**（§6.1 第 1 条）。截图出来后 Codex 必须逐张看图核对页名与内容（无假 PASS，C9）。

## 5. runner / RUNNING.lock / EXIT 约定
- runner：`runner/run_s1.sh <stage:S1a|S1b> <model> <reasoning_effort>`；档位与速度只从参数读；**拒绝 `priority`**（参数里出现即退出）。每次新会话（`codex exec` 新开，不 resume）。
- preflight（任一不过即拒绝启动，写 `runner/logs/preflight_<stage>.log`）：
  1. 核 `BRIEF_ECHO_MERGE_S1.md`、`CODEX_TASK_ECHO_MERGE_S1.md` 的 SHA256 与 `runner/EXPECTED_SHA.txt` 一致（由派活岗在拷贝时写入；TASK.md 建好后一并核）。
  2. 核 §7 输入清单 SHA。
  3. 查 `RUNNING.lock`：存在且心跳 <90 分钟 → 不开第二份，退出；≥90 分钟 → STATUS 记一行「残留锁接管」后接管。
  4. 旧 `EXIT_ECHO_MERGE_S1.flag` 改名 `EXIT_ECHO_MERGE_S1_prev_<时间>.flag`。
- `RUNNING.lock` 内容（每行 `键=值`）：`session=<codex会话id> pid=<wrapper PID> stage=<S1a|S1b> machine=haoyang-mac started=<ISO8601+08:00> heartbeat=<ISO8601+08:00>`；runner 每 10 分钟刷新 heartbeat；结束（含失败）删锁。box 侧镜像锁 `/workspace/tasks/ECHO_MERGE/RUNNING.lock` 由 Grok 派活岗维护，Codex 不动 box。
- 启动后写 HEADER 到 `runner/logs/<stage>.runner.log`：`HEADER <stage> model=<…> reasoning_effort=<…> tier=default <时间>`，并从会话头回读核对，模型不符即停。
- 满载/限流：同档每 600 秒重试，最多 36 次，**不降级**（§6.2）；每次写日志。
- `EXIT_ECHO_MERGE_S1.flag`：首行 `S1a PASS|S1a FAIL|S1a PART|S1b PASS|S1b FAIL`，其后每行 `门名=PASS|FAIL 证据路径`（单测、外链、截图×5、delta、离线、SHA）。只有全部 PASS 才写 PASS。
- 进度文件 `runner/PROGRESS.md`：工程目录、runner 目录、PID、怎么重启（一行命令）。

## 6. STATUS_ECHO_MERGE_S1.md 模板（中文 UTF-8）
时间（Asia/Shanghai）｜阶段｜会话 id｜HEADER｜结论表（门/结果/证据路径）｜改动文件列表｜调度选型与评分映射｜schema 迁移差异表（旧字段→新字段）｜delta.json 摘要（答题前后数字）｜事实/假设/待验证（C8）｜未做/约束（未部署、未推远程、未改输入）｜审查栏（规格对照/质量，供父端填）。

## 7. 输入拷贝清单（box → Mac `~/Documents/Codex/echo_merge/inputs/`，拷完核 SHA256）
| box 路径 | Mac 目标 | SHA256 |
|---|---|---|
| /workspace/tasks/_rules/AGENTS.md | inputs/_rules/AGENTS.md | 9d64b6290122c7aa72a24ccc68ba78aada0534e5f393a556958aa1cb0a3a70dc |
| /workspace/tasks/_rules/skills/codex-dispatch/SKILL.md | inputs/_rules/codex-dispatch.SKILL.md | ae8f18714c50518a661b089ebb9eedf1d53bce4a8e2a7165b49731183b954839 |
| /workspace/echo/mba_in/mba_family_pwa/index.html | inputs/mba/index.html | b4a9146f0eb033cd828ca65f522584e265553d25f955d2da0749700d401bfb36 |
| …/mba_family_pwa/fsrs-lite.js | inputs/mba/fsrs-lite.js | 048f6953b889acdf81d99331692acbc593cc38f4a64f3e7bad9624f923c81021 |
| …/mba_family_pwa/fsrs.js | inputs/mba/fsrs.js | 3e67e26a87343779aafbf756ee9f7c02d548142ee86a8fe44fb1185c000cf805 |
| …/mba_family_pwa/question-bank.schema.json | inputs/mba/question-bank.schema.json | 1956ff823a54671ed83c1a0eb993bd31b9b3837e72546ddc2cf0931873c89702 |
| …/mba_family_pwa/question-bank.sample.json | inputs/mba/question-bank.sample.json | 66a81972666de59903a4449fd2f836abe0043b38651fd03f493a0059bf8f255f |
| …/mba_family_pwa/sw.js | inputs/mba/sw.js | fe0eeb31e6cc26f8985afa50205c0977e916710fa0a2563aa93c9f36381f4b64 |
| …/mba_family_pwa/manifest.webmanifest | inputs/mba/manifest.webmanifest | dddb0749b8b95d24a2a9e789bcdfa585c362fa943cf373db67197235998f7be7 |
| …/mba_family_pwa/README.md | inputs/mba/README.md | 9d7e17b58a352f0f760a3f627df0ca1c3ef8bcc6abd2aa7ce8a50c51dccbba69 |
| …/mba_family_pwa/word-card.svg | inputs/mba/word-card.svg | 1bc5b964d51f14edc440e425df8f96d515a3d5b16bd1cd27181f8739383947db |
| …/mba_family_pwa/tests/fsrs-lite.test.mjs | inputs/mba/tests/fsrs-lite.test.mjs | d05dacc20624dbe0af1f29cad7c97584034ff597834ddb9b336e13ec7f3c5d72 |
| /workspace/echo/english_comic_scene_interview_v3.html | inputs/echo/english_comic_scene_interview_v3.html | 89137f600c25cf713150228c63f238d14dc5df3ab64f88281d748824b53c596d |
| /workspace/echo/build_v3.py | inputs/echo/build_v3.py | 2b800d33ad16c22db7678c0a4c11f547ef22c7730a36adccbf8cb8af65477b6d |
| /workspace/echo/v3_tpl.html | inputs/echo/v3_tpl.html | a2c8fc523b6b8e264cfbfcc6fd28379afeb9ae2fd791d0a0f4acde43266ee5ee |
| /workspace/echo/scene_interview_v3.jpg | inputs/echo/scene_interview_v3.jpg | 920332fb3e85bc83561f5e7c80b6578a65c2e42ab8d05acb4cf71533b33c4d17 |
| /workspace/echo/english_comic_address_v2.html（参考，可选） | inputs/echo/english_comic_address_v2.html | a6336216ee22e1ec21f2152e5744555289113856de99df075f531b177f98d859 |
| /workspace/side-tools/eng-echo/echo-type-cf/src/lib/fsrs.ts | inputs/echo_main/fsrs.ts | 69a56596ad7fae0e298325d97cf93e12b8f47f4d957259ebd3acc9745f657979 |
| /workspace/side-tools/eng-echo/echo-type-cf/node_modules/ts-fsrs/dist/index.mjs | inputs/echo_main/ts-fsrs-5.3.1/index.mjs | cc5b31bfd972dd604fedef13d412c5512f2d4b9483120a7efd76529c11906e4b |
| /workspace/side-tools/eng-echo/echo-type-cf/node_modules/ts-fsrs/LICENSE | inputs/echo_main/ts-fsrs-5.3.1/LICENSE | 73c7bdd15a4242419aba5c7fafb63a1bc790ed3a57947451fe2331c2bc966796 |
| /workspace/tasks/ECHO_MERGE/BRIEF_ECHO_MERGE_S1.md | ./BRIEF_ECHO_MERGE_S1.md | 拷贝时现算，写入 runner/EXPECTED_SHA.txt |
| /workspace/tasks/ECHO_MERGE/CODEX_TASK_ECHO_MERGE_S1.md | ./CODEX_TASK_ECHO_MERGE_S1.md | 同上 |
- 不拷：`/workspace/echo/mba_site_in/`（旧子集）、`ref_style.jpg`、Echo 整个工程（S1 不需要，阶段二再定）。
- 如 Mac 能联网，也可 `npm pack ts-fsrs@5.3.1` 取 dist，但必须与上表 SHA 一致，不一致以 box 拷贝为准。

## 8. 停止条件（立即停，写 STATUS + EXIT FAIL，报派活岗）
- BRIEF 缺栏 / 与本任务书或 TASK 冲突；输入 SHA 不符；有活锁。
- 需要部署、账号、外链、商业真题、扩词库或改 `inputs/` 才能继续。
- 需要改动 v3 插画或另出图（C17 之外的新视觉方向）。
- 任何「真实上传/提交/发布」动作（C14）——一律不做。

## 9. 交付回传（S1b PASS 后，由派活岗从 Mac 拉回 box `/workspace/tasks/ECHO_MERGE/out_S1/`）
`dist/`、`shots/`、`STATUS_ECHO_MERGE_S1.md`、`EXIT_ECHO_MERGE_S1.flag`、`SHA256SUMS.txt`、`runner/logs/`、更新后的 BRIEF。Codex 不直接写 box、不发任何消息。

# K2_003P01_K2B v0.2「护店」改包任务书（Codex · gpt-6-astra ultra fast）

> 交付方：Web 前端开发执行端（2026-10-29 Asia/Shanghai）。本任务书开头两段是 box 任务卡 `/workspace/tasks/K2_003P01/TASK.md` 原文照抄，不改一字；其后是执行要求。

## 一、授权原文（TASK.md 末节，照抄）
## 2026-10-29 18:39 浩洋批 K2B v0.2 护店
浩洋原话（私聊，卡片点不了）：「我选B」= 批布局和 9 组键，但先低档小修第三张图点位。
- 批准：规格 /workspace/playable/wos1/k2b_v0_2/K2_003P01_K2B_v0.2_rules_spec.html（b5fe07e9…）9 组键（基线 CONFIG 3a94b0be…）；布局点位以 _layout_global.png aaff4bc8… 为准。
- 下一步：产品用 Codex 6.1 sol max 小修 _beat_choice.png（后厨提速贴位置按 global 图）→ 交 Web 走 Codex astra ultra 改 K2_003P01_K2B_v0.2.html（含 bot 实测损失量和到 CTA 的时长）→ 创意静音 → 浩洋实拖。改包不等第三张图修完也可先开（点位以 global 图为准）。
- 淘汰线：实拖后说不出与原版差异即停。

## 二、产品规则节：9 组 CONFIG 键与不动项（TASK.md「2026-10-29 产品｜K2B v0.2 护店细则」，照抄）
- **【需浩洋批】9 组 CONFIG 键**（基线 K2B v0.1.4 CONFIG `3a94b0be…7622`）：
  1. `cash.firstPickupPromptBills` 48→**30**
  2. `stickers.firstCashReveal` ['u_cutter','u_grill','u_counter']→**['u_guard','u_cutter']**（u_grill/u_counter 键值不动、不出现）
  3. `stickers.u_cutter.levels` 3 档 200/350/550 → **2 档：150 legs2 ×0.70；200 legs1 ×0.50**（坐标 (16.8,2.8) 不动）
  4. 新增 `stickers.u_guard`：pos [21.0,−3.2]、cost 150、campfireDog、firePos [28.4,4.6]、guardRadius 3.0、maxBitesInGuard 1
  5. `milestones` cumSpend [200,300,600]→**[300,300]**，effects→['heroToYouJin','revealSettle']
  6. 新增 `belts.autoOn` {trigger:'firstSale', delay:3}
  7. 新增 `thief.route`：W0 [34.5,11.5]、W1 [29.6,5.4]、S [28.2,2.8]、target counter、lostAt den
  8. 新增 `thief.pace`：biteInterval 0.5、maxCarry 3、firstSniff 1.0、speedIn 7.0、speedCarry 5.0、speedFlee 9.0、shooRadius 4.0、dropBackFly 0.35
  9. 新增 `thief.waves`：首波 {首卖后 6s、英雄离 g2 ≥8、桌上 ≥4 份、兜底 20s}、gap 12、桌上 <12 份 1 只 / ≥12 份 2 只、stagger 0.8、maxConcurrent 2、桌上 <2 份跳过、warnLead 1.5、结算即停、edgeHint 下边缘 inset 48
- **不动项**：stations（全部设施坐标、zones、grillSlots）、camera、hero、bear、combat、payStep 5、speed_fly_coin/max_num、proc 基线、queue（含 sellNeedsHeroInZone）、belts 几何、youjin、settle、carry 叠肉 4×12、d1/d5 继续不出现、d2/d3/d4、cash.max_coin、customer、currency。唯一沾到流程的是 #6 传送带提前，理由见上；不批 #6 的话方向 1 不成立。

## 三、权威输入（当前目录 `refs_v0_2\`，SHA256 已核）
- 规格 `refs_v0_2\K2_003P01_K2B_v0.2_rules_spec.html` `b5fe07e9cb0c9dced64e6fbaa7fc56278949663998f311d154d9f42acd46fff5`（**数值、键名、规则以规格 §2/§4/§5/§7 为准**；§5 表里的键名就是 CONFIG 里的键名：`thief.route.den/gate/steal/target/lostAt`，`thief.waves.first.afterSaleSec/heroAwayFromG2/minCounter/fallbackSec`，`sizeByCounter.lt12/ge12`，`edgeHint.side/inset/icon` 等）
- 点位 `refs_v0_2\K2_003P01_K2B_v0.2_layout_global.png` `aaff4bc87bd648d4ff9e36b999a4e3cb9b17378563d3bb5d568384d6511ee250`（**所有点位以这张为准**）
- 节拍参考 `refs_v0_2\K2_003P01_K2B_v0.2_beat_steal.png` `a7641ad9c04d506e5022e4a09da5cdbea1978e47b6b3b219136a4ed26aae6be2`（只看节拍：出现→叼肉→肉堆变矮→驱赶掉回）
- **不给 beat_choice.png**：产品正在小修，旧图里「后厨提速」贴位置画错了（画在前店篝火贴下面）。**后厨提速贴 = u_cutter，放后厨 (16.8,2.8)**（坐标不动），篝火犬岗 u_guard 放前店 (21.0,−3.2)，一前一后。
- CONFIG 门禁脚本（只读，可自查）：`node C:\Users\Administrator\k2b_v0_2\cfg_diff_k2b02.cjs C:\Users\Administrator\k2b_v0_2\cfg_base_3A94B0BE.ts src\config.ts C:\Users\Administrator\k2b_v0_2\cfg_diff_selfcheck.json`，必须输出 `pass=true`。它把基线 3a94b0be… 套上 9 组键后与你的 `src/config.ts` 逐叶比较，**任何多出/缺少/数值不同的键都 FAIL**（含给新块加额外字段、改注释外的任何值）。注释可以加。`src/config.ts` 保持「注释 + `export const CONFIG = Object.freeze({...});`」纯字面量结构（不引用别的常量、不加 TS 类型断言），否则门禁脚本解析失败也判 FAIL。

## 四、底包与工程
- 底包 K2B v0.1.4：`C:\Users\Administrator\playable_k2\k2b_v0_1_4\dist\K2_003P01_K2B_v0.1.4.html`（893,749 B，SHA256 `4cd85f56154dd2998513fb7bb49ba57e89cf309e19171c36cdece02f6cff88e7`，CONFIG `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`）。只读，不许碰。
- 当前目录 = 新工程 `C:\Users\Administrator\playable_k2\k2b_v0_2\`（robocopy 自 k2b_v0_1_4，排除顶层 dist/shots*，`src/config.ts` 仍是 3a94b0be…）。
- 执行端已改好：`tools/build_v12.mjs` 输出 `dist/K2_003P01_K2B_v0.2.html`，meta/title 版本串 `K2_003P01_K2B v0.2`；`tools/test_v12.mjs` 改为检查 `dist/K2_003P01_K2B_v0.2.html` 与版本串 v0.2（原来误查 v0.1 旧包）。改后 `npm test` 已 PASS（未改源码时）。**这两个文件和 tools/ 下其它文件不要再改**（runner 收尾核 SHA）。
- 上轮参考：`TASK_CODEX_v0_1_4.md`、`STATUS_K2_003P01_K2B_v0.1.4.md`、`tools_k2b_v014\`（acc/flow/shots 脚本，可复制改写到 `tools_k2b_v02\`）、`docs\`。

## 五、硬约束（违反即作废）
1. `src/config.ts` 只许改规格 §5 的 9 组键（值严格按规格），其余键一字节不动；改完重新冻结，在 STATUS 报新 CONFIG SHA。规格里没写清的细节（例如狼模型尺寸、空盘样式、篝火圈画法、bot 策略、净收入口径）写进 STATUS【假设】，**不要擅自新增或改动数值键**——要用的常量写在代码里并在 STATUS 列出。
2. 只在当前目录（和 runner 目录 `C:\Users\Administrator\k2b_v0_2\` 写临时文件）里干活。不碰 v0.1.x 任何旧包旧工程（`k2b_v0_1*`、`_bak_*`），不碰其它目录与进程（这台 PC 还有别的 Codex/runner 在跑：不要结束任何不是你自己启动的 node/codex/powershell/chrome 进程）。外部看门狗盯旧包 SHA，变了立刻杀会话。
3. 不改 `docs/`、`tools/`、`refs_*`；新脚本放 `tools_k2b_v02\`。单文件不外链；体积报字节（Meta ≤2MB，按 ≤2,000,000 B 算）。
4. 没有 `rg`，搜索用 PowerShell `Select-String` 或 `findstr`。Chrome：`C:\Program Files\Google\Chrome\Application\chrome.exe`（puppeteer-core，同 tools_k2b_v014）。
5. **不要自己建 `box_sync\` 或打 zip**——runner 在你退出、GATE 判定之后统一打包并写 manifest（上次 zip 过早打包装了半成品）。你只要保证下面「交付」列的文件在最终位置、内容是最终版。

## 六、改包内容（一次改完，按规格）
1. **CONFIG 9 组键**严格按规格 §5（见上「二」）。u_grill/u_counter 键值保留不动，只是不再出现；d1/d5 继续不出现；d2/d3/d4、payStep、camera、hero、bear、stations、proc 基线、queue（含 sellNeedsHeroInZone）、belts 几何、youjin、settle、carry、cash.max_coin、customer、currency 都不动。
2. **护店玩法**（规格 §2）：雪狼（灰白低模、贴地小跑，身长约熊 0.6 倍，比顾客矮）从左下雪地狼窝 W0 (34.5,11.5) 出来 → 钻左侧栅栏端口 W1 (29.6,5.4) → 到售卖桌左前角 S (28.2,2.8)；首波先嗅 1.0s，每 0.5s 叼 1 块熟肉、最多 3 块，肉叠在狼嘴上看得见（×1.3）；售卖桌那摞同帧少一层，叼空的摞位留灰色空盘圈直到再上肉；叼满或桌上没肉就原路 S→W1→W0 跑（5.0 格/s），回到 W0 出画才算真丢。英雄进狼 4.0 格内（不按键不打）→ 狼跳起松口、头上冒「!」→ 嘴上肉逐块弧线跳回售卖桌（0.35s/块，每块 +1 层）→ 狼空嘴 9.0 格/s 逃走。狼不被打死、无血条。售卖桌或狼不在画面里时，屏幕下边缘按英雄→S 方向、距边 48px 亮「狼头剪影 + !」橙红气泡（脉动，自绘不用 emoji），狼出生前 1.5s 先亮，整波结束消失。
3. **波次**（规格 §2 末行 + §5 #9）：首波条件 = 首次卖出后 ≥6s 且英雄离 g2 ≥8 格 且桌上 ≥4 份 → 预警 1.5s → 狼出生；兜底首卖后 20s 必出一次；之后每波结束（狼全出画）隔 12s 再来；每波开始时桌上 <12 份 1 只、≥12 份 2 只（隔 0.8s）；同屏最多 2 只；桌上 <2 份这波跳过、3s 后再判；进入结算即停。首波固定 1 只。
4. **英雄守前店就做不了饭**：不加新规则，靠空间成立——英雄只有一个，站前店赶狼/卖肉时，后厨与熊区就没人做；顾客仍只在英雄站 g2 时拿肉（不动）。
5. **传送带提前**：双传送带从「累计投币」改为首次卖出后 3s 自动开（沿用原落下动画 0.5s）。
6. **首收与二选一**：首收门槛 30 张（$150）；首收后同一帧只亮两张贴：**篝火犬岗 u_guard $150（前店 (21.0,−3.2)）** 和 **后厨提速 u_cutter Lv1 $150（后厨 (16.8,2.8)）**；钱只够买一张。u_guard 买后在 F (28.4,4.6) 点篝火、卧一只雪橇犬，地面暖橙守护圈半径 3.0（盖住 S 和 W1），狼进圈只能叼 1 块就被犬吠退（这 1 块仍要英雄追才拿得回）。u_cutter Lv1：3 腿出 1 块→2 腿出 1 块、切时 ×0.70；Lv1 买完才亮 Lv2 $200：1 腿出 1 块、切时 ×0.50（沿用 K2B 的升级表现、弹出刀）。桌上肉多（≥12 份）自然会来 2 只狼。两贴亮起 10s 内都没买：手指在两贴间来回闪，不替玩家选。
7. **结算**：累计投币 ≥$300（任买两张）→ 英雄变油金 → 4s 后 d2 亮（沿用 K2B「付清外观、踩上即结算」，若发现 d2 仍要付 $600 就如实写 STATUS，不改 d2.cost）→ 结算镜头 → CTA（一次）。整局没进结算按 K2B 现有 CTA 兜底。
8. **与 Inc-B 区分**：画面和代码里**没有车、货箱、订单、金额飘字（含 ±$ 红字）、血条**；损失只用「肉堆变矮 + 灰色空盘 + 狼嘴上的肉」表达。

## 七、自测（新建 `tools_k2b_v02\acc_v02.mjs`、`tools_k2b_v02\bot_v02.mjs`、`tools_k2b_v02\shots.mjs`；走真实流程，只允许 `debug.moveTo/stop/setTimeScale/state`；acc 可用 `grantCash` 做买贴分支检查，**bot 实测禁止 grantCash/改内部状态**）
结果写 `shots_v0_2\acc_v02.json`，格式 `{"pass":bool,"total":n,"passed":n,"failed":[名称…],"checks":[{"name","ok","detail"}…]}`。至少包含：
- S：无外链（静态 + 运行时请求 0）、0 pageerror/console.error、体积字节、版本串 `K2_003P01_K2B v0.2`、包内 CONFIG SHA = `src/config.ts` SHA 且 ≠ 3a94b0be…、cfg_diff_k2b02 pass=true、v0.1–v0.1.4 旧包 SHA 不变。
- F1 首收 30 张；F2 首收同帧只亮 u_guard + u_cutter（u_grill/u_counter/d1/d5 不出现），位置分别前店 (21.0,−3.2)/后厨 (16.8,2.8)（屏幕投影与 global 图一致，两贴都在画内）；F3 u_cutter Lv1 150 legs2 / Lv2 200 legs1，Lv2 只在 Lv1 后出现；F4 篝火犬岗：火+犬出现在 F，圈半径 3.0，圈内每只狼最多叼 1 块；F5 首卖后 3s 传送带自动开；F6 狼路线 W0→W1→S、每口 0.5s、最多 3 块、嘴上可见、桌面同帧 −1 层、空盘、只有回 W0 才计丢失；F7 驱赶半径 4.0、肉 0.35s/块跳回、狼空嘴逃；F8 波次（首波条件与兜底、gap 12、<12/≥12 份 1/2 只、同屏 ≤2、<2 份跳过、预警 1.5s、结算即停）；F9 售卖桌出画时下边缘提示（inset 48），在画内时不显示边缘提示；F10 累计 $300 → 油金 → 4s d2 → 结算 → CTA 恰 1 次。
- N：无车/货箱/订单/金额飘字/血条对象或 DOM 文本；狼不可被攻击致死。
- R 回退：前 3 秒画面与文本同 v0.1.4、镜头/英雄/熊/工位坐标不变、顾客只在 g2 拿肉、叠肉 4×12 不变。
任何一项没过就继续改，不许写「通过」。

## 八、bot 实测（`shots_v0_2\bot_v02.json`）
两条选择各跑 5 局（共 10 局）：`guard` = 首收先买篝火犬岗，之后补 u_cutter；`cutter` = 首收先买后厨提速 Lv1，之后买 Lv2（或篝火，按你定的固定策略，写 STATUS）。两条线用**同一个**打熊/做饭/卖肉/赶狼策略，只差买什么；5 局之间用不同随机种子/起步抖动。每局记录：`branch`、`seed`、`lostMeat`（真丢到 W0 的块数）、`recoveredMeat`（赶回的块数）、`grossIncome`（顾客实付 $）、`spent`（投币 $）、`netIncome`（口径写 STATUS，建议 = 到 CTA 为止顾客实付总额；另报 `income30sAfterChoice` = 首次分钱后 30s 内收入）、`ctaSec`（开局到 CTA 的游戏内秒数）、`reachedCta`、`wolves`、`waves`、`timeScale`。格式 `{"runs":[…],"summary":{"guard":{均值/最小/最大},"cutter":{…}}}`。两条线 30s 净收入差是否在 ±20% 内如实报（不达标不改数值键，写 STATUS 交产品）。

## 九、截图（`shots_v0_2\`，540×960 或 720×1280 真实流程，原始帧 `shots_v0_2\_raw\`）
必出（缺一不可，文件名固定）：
1. `K2B02_01_wolf_steal.png`：狼钻栏栅端口 W1 + 在售卖桌 S 叼肉（嘴上有肉、桌上少层/空盘），可拼 2–4 格连拍。
2. `K2B02_02_guard_vs_cook.png`：左右对比——英雄守前店（靠近、狼松口、肉跳回）vs 英雄在后厨/熊区做饭（狼叼走、下边缘狼头 ! 提示）。
3. `K2B02_03_choice_two_pads.png`：首收后两张二选一贴同帧（u_guard 前店 + u_cutter 后厨，价格 $150 可读）。
4. `K2B02_04_cta.png`：结算/CTA 画面。
5. `shots_v0_2\shots_log.json`：每张图的时刻、状态、关键坐标/投影、errors。

## 十、交付（全部完成后再退出）
1. `npm test` PASS；`npm run build` 生成 `dist/K2_003P01_K2B_v0.2.html`；跑 acc_v02、bot_v02、shots。
2. 当前目录写 `STATUS_K2_003P01_K2B_v0.2.md`（简体中文 UTF-8）：包 SHA256 全长/字节（Meta ≤2MB 是否满足）；新 CONFIG SHA 与 9 组键改后值；玩法实现要点；自测逐项（含数值）；bot 10 局表（每局丢肉量、净收入、到 CTA 时长）+ 两线汇总与 ±20% 结论；截图清单；未过项如实列；【假设】（规格没写清、你自己定的全部细节）；旧包 SHA。
3. 不建 box_sync、不打 zip（runner 做）。然后结束。

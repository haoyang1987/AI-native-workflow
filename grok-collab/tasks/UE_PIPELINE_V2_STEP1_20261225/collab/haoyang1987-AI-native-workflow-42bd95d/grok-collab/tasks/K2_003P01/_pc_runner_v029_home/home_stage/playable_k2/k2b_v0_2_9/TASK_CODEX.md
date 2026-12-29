# Codex 任务：K2_003P01_K2B v0.1「投币升建筑」（2026-10-28 浩洋 10:18 批「两条都批」）

工作目录就是本目录（独立分叉，只改本目录）。底座 = K2_003P01 v1.2.10 源码（src/ 已是 v1.2.10，docs/BASE_K2_003P01_v1.2.10.html 为原包，只读，不得覆盖）。
权威规格：docs/K2_003P01_K2B_upgrade_spec.html（全文为准）；布局图 docs/K2_003P01_K2B_upgrade_layout.png。只按规格做，不自行加改动；规格外想法写进 CODEX_REPORT.md 的「假设/未做」，不实现。

## 环境
- Node：C:\Users\Administrator\tools\node-v24.22.0-win-x64（已在 PATH）。node_modules 已就位。不要用 rg。
- 构建：`npm run build` → dist/K2_003P01_K2B_v0.1.html（单文件、file:// 可开、0 外链、竖屏 9:16）。静态门：`npm test`。
- tools/build_v12.mjs、tools/test_v12.mjs、tools/three_inline.mjs 归 Web 所有，**不许改**（会核 SHA）。版本串已由 build 写成 `K2_003P01_K2B v0.1`。
- 不联网、不发任何消息。

## CONFIG（src/config.ts）——只允许以下改动（浩洋已批解冻），其余字节不动
在 `CONFIG.v12.stickers` 内：
1. `firstCashReveal: ['d1','d5']` → `['u_cutter','u_grill','u_counter']`
2. 新增（数值逐字照规格 §6 示意）：
   - `u_cutter: { pos:[16.8,2.8], building:'cutter_qierouji', levels:[{cost:200,legsPerRaw:2,timeMul:0.70},{cost:350,legsPerRaw:2,timeMul:0.50},{cost:550,legsPerRaw:1,timeMul:0.35}] }`
   - `u_grill: { pos:[24.5,11.2], building:'grill_kaorouji', levels:[{cost:300,roastMul:0.75},{cost:450,roastMul:0.55},{cost:650,roastMul:0.40}] }`
   - `u_counter: { pos:[24.0,0.7], building:'counter_shoumaizhuo', levels:[{cost:200,revenueMul:1.25},{cost:400,revenueMul:1.50},{cost:600,revenueMul:2.00}] }`
   （levelEffects 按规格 §6#3 选「写进 levels」，不另建 upgrades 键。）
3. `d1` / `d5`：加 `shownAtStartOfS2:false`（效果改由里程碑触发，不再作为购买贴出现）。
4. `d2`：保留 cost 600 / effect settle，加 `appearOn:'milestone'`（里程碑 revealSettle 后出现，显示为“已付清”外观，玩家踩一下即进结算；不再由 d1 买下 4s 后出现）。
在 `CONFIG.v12` 下新增：
5. `milestones: { cumSpend:[200,300,600], effects:['heroToYouJin','bothBelts','revealSettle'] }`
**不改**：stations.* / camera / hero / bear / payStep(=5) / proc 基线 / queue 基线。所有新增行加注释 `// K2-B v0.1 (2026-10-28 UTC+8, 浩洋批 10:18)`。同时把旧 config 备份留在 docs/config_v1.2.10_4f8969ca.ts（已放好，勿改）。

## 运行时规则（按规格）
- 首次拾钱（原 v12RevealFirstCash）同一帧亮 u_cutter / u_grill / u_counter 三张升级贴（复用底座地贴网格/贴图风格与价格数字，显示“剩余价”），不压住设施本体（若重叠，只允许调贴的显示层尺寸，不改 CONFIG 坐标；写入报告）。d1/d5 永不显示、不可踩买。
- 站在升级贴上（半径同底座 2.2）：每次扣 payStep=5（节奏同 v12PaySticker：payCd=1/max_num），钞票飞向贴；离开不回退；付满当前档 cost → 该栋等级+1，贴数字切到下一档 cost（paid 归 0）；Lv3 后贴隐藏或显示 MAX。
- 累计投币 cumSpend（只算投进 u_* 的钱）：≥200 自动执行原 d1 效果（英雄→油金 v12SetHeroForm('youjin')，**不**再排 d2Delay）；≥300 自动执行原 d5 效果（两段传送带落下，与原 d5 分支同代码）；≥600 → 出 d2（位置 (8.0,1.8)，付清外观），踩上即 v12StartSettle()（d3/d4 仍仅展示，结算镜头/CTA 同底座）。只做主推「累计≥600」；「任意两栋≥Lv2」备选不做（数学上 600 必先到）。
- 等级效果（运行时 × 倍率，基线 CONFIG 不改）：
  - 切肉 Lv n：legsPerRaw 用 levels[n-1].legsPerRaw；切时 time_tuirou_to_shengrou × timeMul。
  - 烤炉 Lv n：roastTotalPerPiece 及 roastOut 延时（grillFlyTime+roastSwapTime+roastToPlateTime）整体 × roastMul；grillSlots 仍 14。
  - 售卖桌 Lv n：单客实收 = round(billsPerCustomer × revenueMul) 张（4→5→6→8），buyPerCustomer 仍 4；max_coin 上限照旧。
- 档位视觉（规格未定义 → 标【假设】，只做显示层）：每升一档该建筑本体看得出变化：整体缩放 1.00→1.08→1.16→1.25（以建筑自身原点缩放，不移位置）+ 色调/自发光逐档加暖 + 建筑上方 “Lv1/Lv2/Lv3” 角标（3D 贴片或 DOM 标签均可），升档瞬间复用底座 v12BuildFxAt 金圈。不改 CONFIG 数值。
- 前 3 秒保持 v1.2.10 开场不变，不加新的教学字。
- 调试钩子：在 `__WOS1.debug` 增加 `upgrades()` 返回 {cumSpend, levels:{cutter,grill,counter}, milestones:[已触发列表], stickers:{u_*:{shown,paid,cost,level}}}；`v12State()` 加 `upgrades` 字段；并加 `__WOS1.debug.grantCash(n)`（仅测试用，加钱到 V12Cash）。v12Emit 事件：`upgrade:cutter:1` 等、`milestone:200|300|600`、`stickerShown:u_cutter` 等。
- v12GuideTarget：把 d5/d1/d2 循环改为优先未满的 u_* 贴（再 d2）。

## 交付
1. `npm test` PASS + `npm run build` 成功；dist/K2_003P01_K2B_v0.1.html。
2. 写 CODEX_REPORT.md（中文）：改了哪些文件/函数、新 CONFIG SHA256、CONFIG 变更键清单（旧→新）、档位视觉做法【假设】、自测结果、未做/假设。
3. 可选：用 Chrome headless（C:\Program Files\Google\Chrome\Application\chrome.exe）自测：boot 0 报错；grantCash 后站三贴投币升到 Lv3、事件齐；累计≥600 出 d2 → 结算 → CTA。脚本放 tools_k2b/（不要改 tools/ 下 Web 文件）。

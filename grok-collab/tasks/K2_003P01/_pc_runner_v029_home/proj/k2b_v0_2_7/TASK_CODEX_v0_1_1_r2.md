# K2_003P01_K2B v0.1.1 修正轮 r2（只改显示层）

上一轮（见 `CODEX_REPORT_v0_1_1.md`）已完成主体。box 用真实流程验收（真实厨环到首收 → 站贴投币升到 Lv3）发现以下问题，请在**当前目录**修正。所有硬约束与 `TASK_CODEX_v0_1_1.md` 相同（`src/config.ts` 一字节不改，SHA256 必须仍是 `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`，看门狗会杀会话；不碰其它目录；不改经济/逻辑；d1–d5 购买贴不动；单文件不外链；前 3 秒画面与文本不变；版本串仍是 `K2_003P01_K2B v0.1.1`，输出仍是 `dist/K2_003P01_K2B_v0.1.1.html`）。
box 真实流程截图：`refs_v0_1_1\box_lv_grid_r1.png`（3×3：行=切肉/烤/售卖，列=Lv1/2/3）。

## 必修
1. **闪白后建筑永久变白（严重 bug）**：`v12StartUpgradeFx` 遍历建筑把 `mat.color` 设白再恢复；同一个材质被多个 mesh 共用时被重复记录，第二次记录到的是白色，恢复后整栋永久变白（真实流程里切肉机、烤炉升级后都变成白色）。改成不改共享材质的做法：例如闪白期间把每个 mesh 的 `material` 引用临时换成一个白色 MeshBasicMaterial（或叠一层白色 additive 克隆 mesh），结束后把原材质引用原样换回；同一栋连续升档、多栋同时闪白都不能出错。验收：升档 1 秒后，场景里**所有** mesh 的 material 引用与 `material.color` 十六进制和升级前完全一致（新加的描边 mesh 除外）。在 `__WOS1.debug` 加 `materialAudit()` 返回 `{meshes, changed:[...]}`，供 box 比对。
2. **金色描边不是 BoxHelper**：现在的描边是 `THREE.BoxHelper` 包围盒线框，看起来像调试选中框。改成贴着建筑轮廓的金色描边（推荐反向外壳：对建筑各 mesh 克隆几何，`side:BackSide` 金色 #FFC83D MeshBasicMaterial，按法线外扩或按 1.04–1.08 缩放；或 EdgesGeometry 金色线）。档位越高越明显（Lv1 细、Lv3 粗/更亮），可以再加一点整体提亮（不改色相），不给本体染色。售卖桌 Lv1/2/3 三档都要有一圈金边（桌面一圈金色边框即可）。
3. **v0.1 遗留的升级金圈不消失**：`v12BuildFxAt` 生成的金色圆环只在传送带落下动画时清理，升级时生成的环会永久留在地上（截图里三栋脚下的黄圈）。升级反馈里不要再调 `v12BuildFxAt`，或者让升级生成的环在约 0.5s 内淡出并移除。传送带落下时的原有效果不变。
4. **升级反馈太弱**：闪白 0.15–0.2s 要明显（整栋白）；向上箭头粒子数 6–10 个、尺寸加大（屏幕上每个 ≥ 18px），从建筑底部向上飘；效率图标（刀/火焰/金币，canvas 绘制，**不要文字和 `$` 字符**——金币用圆形+高光+内圈表示）放大到屏幕约 48–64px，从建筑顶部弹出上浮淡出，总时长约 0.5s。
5. **英雄被升级贴盖住**：贴改成 depthTest:false 后，英雄站在贴上投币时贴画在英雄身上。让英雄本体和背上的钞票/肉堆画在升级贴之上（例如英雄与 carryStack 的材质设为 transparent:true、opacity:1、depthWrite:true，renderOrder 高于贴；或其它等效做法）。设施仍在贴下面。
6. **贴的可读性**：参考 img_016，价格数字要大（数字高度约占底板 30–35%），建筑图标+向上箭头占上半部、清晰；绿色呼吸光要在 540×960 截图里看得出来（底板外一圈）。底板显示尺寸可以从 2.6 适度调整（不超过 3.0，世界坐标不变）。

## 截图（重写 `tools_k2b_v011\shots.mjs`，全部走真实流程，禁止直接改 V12Upgrades/V12Stickers/V12Cash 等内部状态）
可参考 `refs_v0_1_1\box_lib.mjs` 的 `cycleToRoast`/`sellAndPick`（只用 `__WOS1.debug.moveTo/setTimeScale/state`），升级用的钱允许 `__WOS1.debug.grantCash(5000)`（测试钱，报告里注明）。
1. `K2B11_01_firstcash_3stickers.png`：真实厨环走到第一次收钱（cashPickup 事件），之后英雄走到不挡贴的位置（例如 (21,4) 一带，三张贴都在画面内），截图。此时 HUD 金额应是真实首收金额，不是 5000。
2. `K2B11_02_lv123_compare.png`：grantCash 后英雄真实站贴投币，每栋每升一档后英雄走开，截一帧并按建筑屏幕包围盒裁出局部；拼成 3×3 合图（行=切肉/烤/售卖，列=Lv1/Lv2/Lv3，每格左上角小字标签可以有，合图本身不进包）。原始帧存 `shots_v0_1_1\_raw\`。
3. `K2B11_03_upgrade_moment.png`：时间倍率 1，真实投币到某栋升档，在 `upgrade:*` 事件后约 0.08–0.15s 截图，画面里能看到闪白、箭头粒子和效率图标。
另外：`K2B11_04_after_fx_1s.png`：同一栋升档 1 秒后，证明颜色已恢复、无残留金圈。截图全程 0 pageerror/console.error。`shots_log.json` 写 levelScales、upgradeFx、upgradeView、overlapReport、materialAudit 前后对比、errors。

## 缩放
缩放规则不变（压到相邻设施的退回 1.08/1.16/1.25）。现在 cutter、grill 已回退、counter 用 1.10/1.22/1.35，保持即可；`overlapReport` 保留。

## 收尾
`npm test` PASS、`npm run build`、跑截图脚本；写 `CODEX_REPORT_v0_1_1_r2.md`（简体中文）：每条必修怎么改的、自检数据、截图清单、包大小与 SHA256、config SHA256、未做/【假设】。

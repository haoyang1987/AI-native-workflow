# K2_003P01_K2B v0.1 → v0.1.1（只改显示层）

工作目录就是当前目录（v0.1 源码的副本 k2b_v0_1_1）。原目录 `..\k2b_v0_1\` 只读参考，**不许改**。
背景：创意静音门没过，已拍板只改显示层。v0.1 情况见 `refs_v0_1_1\STATUS_K2_003P01_K2B_v0.1.md`，v0.1 截图 `refs_v0_1_1\v01_firstcash_3stickers.png`（两贴被设施挡）、`refs_v0_1_1\v01_lv123_compare_all.png`（档位染色发暗发紫）。

## 硬约束（违反即失败）
- `src/config.ts` 一个字节都不许改。SHA256 必须仍是 `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`（外部看门狗每 30 秒检查，变了会立刻杀掉本会话）。CONFIG 里的坐标、价格、倍率全不动。
- 如果某一项**非改 CONFIG 不可**，就不做那一项，写进 CODEX_REPORT.md「未做/冲突」。
- 不改 `docs/`、`tools/build_v12.mjs` 以外的 `tools/*.mjs`（`tools/test_v12.mjs`、`tools/three_inline.mjs`、`tools/runtime_v12.mjs` 不动）。`tools/build_v12.mjs` 只允许改版本串和输出文件名（见下）。
- 不碰当前目录以外的任何文件（`..\k2b_v0_1`、`..\incb_p01_v0_1`、`..\k2_phaser_v3_6` 都有别的任务，绝对不要碰）。可以只读 `C:\Users\Administrator\playable_k2\k2_three\node_modules\puppeteer-core`。
- 资源不外链，包仍是单文件 HTML（图标一律 canvas 程序绘制或内联）。
- 游戏逻辑/经济/时序不变（升级扣款、倍率、里程碑、d2 结算都不改）。d1–d5 购买贴的绘制（`v12DrawStickerTex` 里非 u_* 分支）不动。
- 前 3 秒开场画面和 DOM 文本不变（不加新教学字）。

## 版本串
`tools/build_v12.mjs` 里 meta generator / k2-version / title 改成 `K2_003P01_K2B v0.1.1`，输出 `dist/K2_003P01_K2B_v0.1.1.html`。不要删除 dist 里的 v0.1 包。

## 要改的内容
建议把新的显示层代码放在新文件 `src/v12/upgrade_view.ts`（记得加进 modules.json/构建顺序，按现有方式），显示常量集中放这里，不放进 CONFIG。

### 0. 遮挡
切肉贴 `u_cutter`、售卖贴 `u_counter`（u_grill 也一起，统一处理）在显示层绘制到设施上层：升级贴材质 `depthTest:false`（或等效做法）+ 足够高的 `renderOrder`，不再被切肉台、短传送带、熟肉盘挡住。贴的世界坐标不动（CONFIG pos 不动）。英雄、顾客、钞票塔仍可以画在贴上面也可以不，按你判断（不要让贴盖住英雄，最好英雄 renderOrder 更高）。

### 1. 升级贴新样式（只作用于 u_cutter/u_grill/u_counter）
和 K2_002P01 v3.6.8 美术规格③同一套样式，照 `refs_v0_1_1\img_016.png`：
- 白色圆角底板（浅灰描边 + 轻微投影），平铺在地面；
- 中间：该建筑的图标（切肉=刀/切肉机，烤=烤炉/火，售卖=售卖桌/钱袋，程序绘制）+ 一个向上的绿色箭头；
- 下方：金币图标 + 当前档剩余价格数字（沿用现有剩余价格逻辑）；
- 外圈绿色呼吸光（#4CFF6A 一类亮绿，alpha 0.25–0.6 正弦呼吸，周期约 1.2s）；
- 保留投币进度（现有绿环进度或在底板上画进度弧，随已付/当前档价格 0→1）；
- 满级隐藏贴（沿用现有逻辑）；不加任何文字教学。
- 必须和 d1–d5 购买贴（深色半透明底 + 白角括号 + 绿钞票）一眼能分开；购买贴不动。
- 做成可复用的绘制函数，例如 `drawUpgradePad(ctx, {icon, price, progress, glow})`，图标绘制函数单独可复用。

### 2. 档位视觉
- 建筑缩放常量（显示层，现在在 `src/v12/scene.ts` 的 `v12UpdateUpgradeVisual` 里写死 `[1,1.08,1.16,1.25]`）改成 Lv1/2/3 = **1.10/1.22/1.35**，按建筑可单独回退。
- 自测：每一档放大后有没有压到相邻设施。方法：XZ 包围盒（Box3.setFromObject）与其它设施（6 个 stations + 两段传送带 belt1/belt2，不含贴、英雄、顾客、熊、掉落物）求交叠面积；判定“压到”= 该档交叠面积比该建筑 Lv0（缩放 1.0）时的交叠面积增加 > 0.05 m²，再配截图人工复核。哪一栋在某档压到了，**那一栋三档全部退回原值 1.08/1.16/1.25**（退回后再测一遍并记录）。最终每栋实际采用的数值写进报告，并通过调试接口暴露（见下）。
- 去掉暖光自发光染色（现在 `emissive 0x5a2d0a` 那段，看着发暗发紫），不给本体染色。改成：金色描边（例如反向外壳/EdgesGeometry/轮廓 mesh，金色 #FFC83D 一类）和/或整体轻微提亮（亮度提升，不改色相）。档位越高描边越明显。
- 售卖桌（counter_shoumaizhuo）Lv1/2/3 三档都加一圈金边。
- 保留头顶 Lv 角标，Lv3 仍显示 MAX。

### 3. 升级瞬间反馈（约 0.5s）
每次升档触发：建筑闪白（约 0.15–0.2s，结束后完全恢复原材质颜色）、向上箭头粒子（若干个绿色/金色向上箭头上浮淡出）、飘出效率图标（切肉=刀、烤=火焰、售卖=金币/钞票，各用各的图标，canvas 绘制的 sprite，**不用文字**）。总时长约 0.5s，结束后清理对象。原来的金圈可以保留也可以替换。

## 调试接口（box 验收要用，必须有）
在 `window.__WOS1.debug` 上加：
- `levelScales()` → `{cutter:[1,a,b,c], grill:[...], counter:[...]}` 实际采用的缩放表；
- `upgradeFx()` → `{active:当前活动反馈对象数, history:[{key, level, t:世界时间, flash:true, arrows:箭头粒子数, icon:'knife'|'flame'|'coin'}...]}`；
- `upgradeView()` → 三张升级贴的 `{renderOrder, depthTest, style:'upgradePad'}` 和三栋建筑当前 `{level, scale, outline:true/false, emissiveTint:false}`；
- `overlapReport()` → 每栋每档（临时把缩放设到该档测完再恢复）与相邻设施的 XZ 交叠面积、相对 Lv0 增量、是否压到、是否回退。
不要改已有的 debug 接口行为。

## 截图（headless，必须生成）
写 `tools_k2b_v011\shots.mjs`（node + `C:\Users\Administrator\playable_k2\k2_three\node_modules\puppeteer-core`，Chrome `C:\Program Files\Google\Chrome\Application\chrome.exe`，参数 `--use-angle=swiftshader --enable-unsafe-swiftshader --no-sandbox`，视口 540×960 isMobile），对 `dist/K2_003P01_K2B_v0.1.1.html` 生成到 `shots_v0_1_1\`：
1. `K2B11_01_firstcash_3stickers.png`：首次收钱时三张升级贴同亮（可用 `__WOS1.debug.moveTo` 走真实流程，或参考 `refs_v0_1_1\box_lib.mjs` 的 cycleToRoast/sellAndPick；英雄不要站在贴上挡住贴）；
2. `K2B11_02_lv123_compare.png`：三栋建筑 Lv1/Lv2/Lv3 合图（可用 `debug.grantCash` 加测试钱投币升档，每档截一张再拼 3×3 或 3×1 合图；拼图可用 canvas 在 Chrome 里拼）；
3. `K2B11_03_upgrade_moment.png`：升级瞬间（闪白/箭头粒子/效率图标可见，触发后约 0.1–0.2s 截）；
另可加：开场 t=1s/t=3s、overlap 检查图。截图过程 0 pageerror/console.error。脚本运行结果写 `shots_v0_1_1\shots_log.json`（含 levelScales、upgradeFx、overlapReport、errors）。

## 构建与自检
- `npm test` PASS；`npm run build` 生成 `dist/K2_003P01_K2B_v0.1.1.html`。
- 跑 `node tools_k2b_v011\shots.mjs`，确认三张截图存在且非空白。
- 自查 `src/config.ts` SHA256 未变。
- 写 `CODEX_REPORT_v0_1_1.md`（简体中文）：改了哪些文件/函数；每栋实际缩放值与是否回退（附 overlapReport 数字）；遮挡做法；新贴样式说明；升级反馈说明；截图清单；包大小与 SHA256；config SHA256；未做/冲突/【假设】。

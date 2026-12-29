# BRIEF · K2_003P01 K2B v0.2.11（05c 取帧 + bot puppeteer 路径）
> 写于 2026-11-04 22:55 Asia/Shanghai｜Web 按 Jarvis 拍板开｜执行机：家里 PC Haoyang（machineId bf0da956-5960-4ecc-9262-e5ad29506691）｜档 gpt-6-astra / max / service_tier=default（禁 priority）｜新会话｜hop=1
> 起因：v0.2.10 EXIT FAIL（2026-11-04 22:37:46 Asia/Shanghai，hard_gate=acc_new 32/33）。诊断 `out_v0210/DIAG_v0.2.10_home.md`。
> **状态：HEADER 已出，等 EXIT**（2026-11-04 22:53:41 Asia/Shanghai）

## 目标一句话
只改 05c 取帧，让 05c 一眼看得出「飞肉回程」或「狼离桌」并过 acc_new；同时修好 bot 门的 puppeteer 路径。src / CONFIG 不动。

## 当前版本与锁
- 底座 v0.2.10：工程 `C:\Users\Admin\playable_k2\k2b_v0_2_10`；dist `K2_003P01_K2B_v0.2.10.html` SHA256 `BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC`（922516B，只读）
- CONFIG `src/config.ts` 继续冻：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（不得改）
- 本版工程 `C:\Users\Admin\playable_k2\k2b_v0_2_11`（自 v0.2.10 复制，不覆盖旧包）；版本串已升 v0.2.11
- 本版 dist（仅版本串，src 全锁）：`dist/K2_003P01_K2B_v0.2.11.html` = `45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282`（922516B）；硬门要求最终 dist = 此值且 ≠ BC539BCF…
- 前缀 K2B0211 / shots_v0_2_11 / tools_k2b_v0211；runner `C:\Users\Admin\Documents\Codex\k2b_v0_2_11\`
- 规则主本：AGENTS.md SHA `FBD29D91…`；K2.md SHA `6E0EB753…`（只读路径+SHA）

## Jarvis 拍板口径（原样）
- 底座是 v0.2.10：工程 C:\Users\Admin\playable_k2\k2b_v0_2_10，dist BC539BCF…32FC。CONFIG src/config.ts 继续冻在 1C83BC65…D582AA，不得改。
- 只改两处：
  ① 05c 取帧：优先在飞肉水平回程中段取帧；取不到就等目标狼实际位移 ≥0.9，并且画面单狼优先（两狼不重叠）。
  ② bot_box1x 的 puppeteer 路径改回 C:/Users/Admin，最好改成按当前用户目录自动取（os.homedir 之类）。这个 bot 文件要从 runner 保护清单里放开，只许改这一行。
- acc :86 的 dropBackFlyMid 条件不放宽，只允许把它和「单狼 + 位移≥0.9 + 离桌可见」并列成二选一；05c 画面必须看得出回程或离桌。
- 05a/05b 维持；cta_slow 只记不挡；版本串升 v0.2.11；不覆盖旧包。
- 模型 gpt-6-astra，reasoning max，service_tier=default，禁用 priority；新会话；只跑家里 PC。
- PASS→报 Jarvis 再静音交创意；FAIL→停下报 Jarvis，不开下一轮。

## 落地方式（Web 预置 / Codex 做）
- ① Codex：只改 `tools_k2b_v0211\shots_v0211.mjs` 05c（优先 dropBackFlyMid 窗口 = 目标狼 shoo+meatReturning、wolfShooed 后 0.10–0.25s、飞肉水平离狼≥0.45；兜底 = 目标狼相对 route.steal 实测位移≥0.9 + visibleWolfCount=1 + leaveTableVisible=true）；log 记 path。
- ② Web 已预改 `bot_box1x_v0211.mjs` 第 11 行：`require(require('node:os').homedir().replace(/\\/g,'/') + '/playable_k2/k2_three/node_modules/puppeteer-core')`（PC 上已实测解析到 Admin 目录）。bot 从 SHA 保护清单移除，改为「仅第 11 行可变」守护（其余 504 行哈希 3B32E016…，行数 505）。
- acc：Web 已预改 `acc_v0211.mjs` L86 = `dropBackFlyMid || (单狼 && 目标狼可见 && 相对 CONFIG route.steal 位移≥0.9 && leaveTableVisible)`，锁 SHA `A1B39756…96B5`；其余断言与 acc_base（`7F6D6935…`）只改版本串。
- src 全锁（thief.ts 锁在 v0.2.10 终版 `69F92747…`）；build/test 锁 `824D09EF…` / `43C67D9B…`。

## 冻结项与禁改
- 禁改 CONFIG 任何键、CTA 数值、src/**、tools\*、acc_*、cfg_*、refs_*；禁开 priority；禁真实上传/发布。
- 禁动 ECHO_MERGE（wrapper 20900 / codex 3984）/ AI_BOARD / Inc-B / K2_002 / 旧 k2b 目录与进程。
- 自然运行取帧，禁摆拍/写状态。

## 硬门与验收
- runner：npm test + shots + acc_base≥41 + acc_new 全过 + bot guard/cutter 2×5 + v0.2.4 对照；STATUS 中文 UTF-8 含 dist/CONFIG 全 SHA。
- 允许唯一 gap=`cta_slow_gt180s`（只记不挡）。
- 已知风险（事实）：acc 另有「05c 飞肉可见或落桌≤0.08s」断言未改；兜底路径（狼位移≥0.9）时肉可能已落桌较久 → 实际更可能靠优先路径过。不放宽，FAIL 照报。

## 浩洋最新原话（仍生效）
- （无本版新原话）CONFIG 解冻/改数值须浩洋批——本版不解冻。

## 停止 / 交付
- EXIT PASS/DONE(仅 cta_slow) → 拉回 `out_v0211/` → Web 一对一报 Jarvis → 再静音交创意。
- EXIT FAIL → 停下报 Jarvis，不开下一轮。

## 当前一步 / 下一步 / 软注
- 当前：已 HEADER，等 EXIT（session=01a1a70c-f3a1-7bb0-8c2e-b99f15d9f433；wrapper=35472；cmd=18008；codex=40300；档 gpt-6-astra/max/default）。看守提示 `out_v0211/WATCH_HINTS_v0211_home.md`。
- 下一步：父端建看守，等 EXIT；本 Web 子任务拿到 HEADER 即回报，不等 EXIT。
- 软注：与 ECHO_MERGE S4 / AI_BOARD S1r3 同机并行（不同任务）可；禁同任务双开。

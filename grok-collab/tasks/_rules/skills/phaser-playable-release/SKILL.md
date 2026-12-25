---
name: phaser-playable-release
description: Phaser 产品试玩出新包时核 CONFIG、自测、局内回归、候选帧、创意与实拖。玩法原型另走 demo 流程。
metadata:
  owner: Jarvis
---
# Phaser 试玩出包

> 只用于已在做、保留 Phaser 原栈的试玩产品包。新 demo 默认 `tools/packages/playable-core`，见 main `workflow/lines/web-playable.md#技术栈`（2026-12-22 13:47 浩洋拍板）。

适用 [v1.1](../../PLAYABLE_COMMON_RULES_v1.1.html) 与[制作通则](../../PRODUCTION.md)。Web 派活，Codex 连续完成修改、构建和验证。按 BRIEF 取编号、版本、基线、冻结项、局数、渠道和本轮交付范围。按[派活协议](../codex-dispatch/SKILL.md)收口。

## 1–3. 核对、修改、构建

- 新玩法、新场景先走 [layout-first](../layout-first/SKILL.md)；换皮、改数值、改镜头参数不需要。在新目录复制上一版工程，输出 `<编号>_v<版本>.html`。隔离旧包和同名预构建包，保留旧 SHA。核 `src/config.ts` 差异及 SHA256，按 main 线路说明的 CONFIG 流程处理改值，冲突报 Jarvis，未批准不改。
- 玩法数值入 CONFIG，显示常量在代码。美术版冻结整表。按 main 线路说明的 C4（一版只改一类变量）区分实验与关联修复。
- 运行工程的构建、`npm test` 和 acc/selftest，脚本以项目为准。acc 只验玩法、CONFIG、版本和错误。版本含 `<编号> v<版本>` 及 CONFIG SHA 前八位，旧版本串与控制台报错均为零。显示构图和取帧时间不纳入 acc。失败追根因，修复后复核回归，未解决项不标通过。

## 4–6. 核实终包

1. runner 按约定一次跑完 N 局，记局数、到 CTA 时长、胜率表和 `bot_runs.json`。仅显示小改且 CONFIG 哈希、玩法代码均未变，可按约定样本量做胜率回归，逐局与基线一致且 `allSame=true`。不得换口径凑通过。
2. 外部请求为零。按 v1.1 §6 核字节数与渠道档，超档先无损压缩，仍超则明示未进档，报 Jarvis。新包 SHA256 与上一版、预构建包均不同。
3. runner 从终包 `file://` 按约定窗口与数量连拍，含局内特写。`shots_log` 记时刻、文件名、包 SHA。缺可用帧只记 gap，创意需要才补拍。来源 SHA 不符须重采，不因构图缺口整包重跑。

## 6b–8. 交接与验收

- Codex 写 `STATUS_<编号>_v<版本>.md`，含包路径、完整 SHA、字节、档位、CONFIG SHA、自测、局数、候选帧、gap、已知问题。EXIT 关联终包、CONFIG、acc 日志、跑局或抽查结果、外链扫描、`shots_log` 和 STATUS。runner 另核三处包 SHA 一致，Web 或 Jarvis 抽查证据。失败不交创意，只修影响项。
- Web 一对一交创意挑帧和静音评审。对照 v1.1 适用要求，包括英雄 ≥96 px、关键物 ≥48 px、建筑开关与 img_101 色板。未过回修，纯显示小版仍核 CONFIG 与抽查。
- Jarvis 抽核 SHA 和体积。按[拍板与交付](../haoyang-decision-card/SKILL.md)由 Web 交一次。定稿：作为试玩广告上线的由浩洋实拖整局决定；只为录屏做的试玩看完整成片即可定稿（见 [AGENTS §2.1](../../AGENTS.md)）。Jarvis 记原话。需返修时开新版本，保留已核且不受影响的证据。

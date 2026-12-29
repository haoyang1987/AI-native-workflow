# SLG_INTEL P0 日报附录 · 2026-11-12

## 五维分数与分级

评分口径：D1=素材试玩下一步，D2=新机制新形态，D3=竞品读数，D4=AI工作流可抄，D5=海外 UA 语境；每项 0–2 分。硬筛只保留命中 `competitor` 的 `app_update` 变化条目；同一对象的 GP / App Store 在 7 天窗口内合并。`topn.competitor=5`：六个聚簇先按信息量保留五个候选，Quarantine: Sporefall 留作 TopN 外 C 条目；本轮没有达到 B 级及以上的对象。

| 对象 | 源 / 聚簇 | D1 | D2 | D3 | D4 | D5 | 合计 | 级 | 是否进正文 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Last War: Survival | `store_public`（GP + App Store） | 0 | 0 | 2 | 0 | 0 | 2 | C | 否 |
| War Day: Survival（即 LW2） | `store_public`（GP） | 0 | 0 | 2 | 0 | 0 | 2 | C | 否 |
| Last Z: Survival Shooter | `store_public`（GP + App Store） | 0 | 0 | 2 | 0 | 0 | 2 | C | 否 |
| Dark War: Survival | `store_public`（GP + App Store） | 0 | 0 | 2 | 0 | 0 | 2 | C | 否 |
| Z Route: Redemption（三七） | `store_public`（GP） | 0 | 0 | 1 | 0 | 0 | 1 | C | 否 |
| Quarantine: Sporefall（IGG） | `store_public`（GP；TopN 外） | 0 | 0 | 1 | 0 | 0 | 1 | C | 否 |
| Tiles Survive!（对照组） | `store_public`（GP + App Store） | 0 | 0 | 0 | 0 | 0 | 0 | C | 否（对照组） |

`actionable_gate`：Last War、War Day、Last Z、Dark War 可以写出“由产品策划核对本次更新日志并决定是否跟进”的下一步，但仍因总分低于 4 级为 C；Z Route 与 Quarantine 的 `What's new` 为空，无法写出基于原文的具体 UX / UA 动作，直接降 C。拒收规则未发现需要另行排除的链接或品类条目；没有创作者或工具条目进入评分。

## 抓取统计

| 来源 | 采集数 | 入报数 | 拒收数 | 状态 / 失败原因 |
|---|---:|---:|---:|---|
| `store_public` | 45 | 0 | 7 | 45 条抓取成功；38 条 `changed=false` 只用于昨日去重，7 条 `changed=true` 进入筛选后均为 C；另有 2 款因 GP 包名或链接待补而跳过。 |
| `creator_play` | 0 | 0 | 0 | 本轮无结构化可入报条目；原始抓取状态与停用项见“未采到的源”。 |
| `x_public` | 0 | 0 | 0 | 账号清单待补。 |
| `industry_news` | 0 | 0 | 0 | RSS 列表待补。 |
| `sensortower_public` | 0 | 0 | 0 | 非周一不跑。 |
| `ad_library_public` | 0 | 0 | 0 | 在投素材见飞书周报，本轮不抓。 |
| `feishu_internal` | 0 | 0 | 0 | P0 不接登录态源。 |
| `datalens_creative` | 0 | 0 | 0 | P0 不接登录态源。 |

总计：采集 45，入报 0，拒收 7；相对昨日基线 `C:\Users\Administrator\slg_intel\run_20261111\work\raw\store_public\20261111.jsonl`，商店只把 `changed=true` 的条目作为今日候选。

## 未采到的源

github：停用，未抓。  
TapTap 安卓预约榜 / Apk Gaming / Deconstructor of Fun：`creators_disabled`，未抓。  
sensortower_public：非周一不跑。  
x_public：账号清单待补。  
industry_news：RSS 列表待补。  
ad_library_public：在投素材见飞书周报，本轮不抓。  
feishu_internal：P0 不接登录态源。  
datalens_creative：P0 不接登录态源。  
adclaw Sensor Tower / 小红书 / AGG / UX Insights / own_perf：未采（P0 不接登录态源）。

## 用到的 UX 理论清单条目

1. 未用：没有玩家任务描述，无法标注 Jobs-to-be-done。  
2. 未用：没有玩家类型或行为样本。  
3. 未用：没有动机问卷或行为数据。  
4. 未用：变化条目没有可拆的机制—动态—美学链路。  
5. 未用：原文没有 30 秒 / 5 分钟 / 1 天核心循环。  
6. 未用：没有使用下载或收入估算。  
7. 未用：没有 Steam 评价样本。  
8. 未用：没有榜单与买量联合证据。  
9. 已用：用 GP、App Store 与昨日快照交叉核对 `changed=true`，避免把旧文案当今日变化。  
10. 未用：没有进入素材拆解，未做“先产品后素材”。  
11. 已用：附录将事实、假设、待验证分开。  
12. 未用：没有成功与失败样本对照。  
13. 未用：没有用户社区样本，未做样本偏差判断。  
14. 已用：统一按 2026-11-11 → 2026-11-12 快照窗口核对，版本与更新日期单列。  
15. 未用：没有进行实机体验或录屏。  
16. 已用：对每个候选给出筛选后的下一步判断；低于 B 级不硬凑正文。

## 原文摘录

### 【事实】

- **Last War: Survival**：GP 与 App Store 均为 `changed=true`。What's new 为 “Bug Fixes: Fixed an issue where the Alliance Star Party would disappear unexpectedly under special circumstances.”；App Store 版本为 `1.0.369`，更新显示 `12h ago`。证据：[Google Play](https://play.google.com/store/apps/details?id=com.fun.lastwar.gp&hl=en&gl=US)、[App Store](https://apps.apple.com/us/app/id6448786147)；raw：`work/raw/store_public/20261112.jsonl`、`work/snap/store/com.fun.lastwar.gp.gp.html`、`work/snap/store/6448786147.ios.html`。
- **War Day: Survival（即 LW2）**：GP 为 `changed=true`，What's new 为 “new version 1900 (1.0.10)”，更新显示 `Nov 10, 2026`。证据：[Google Play](https://play.google.com/store/apps/details?id=com.ss.warday.gp&hl=en&gl=US)；raw：`work/snap/store/com.ss.warday.gp.gp.html`。
- **Last Z: Survival Shooter**：App Store 为 `changed=true`，What's new 为 “fixed bugs”，版本为 `1.250.732`，更新显示 `20h ago`；同对象 GP 条目为 `changed=false`。证据：[App Store](https://apps.apple.com/us/app/id6503272652)；raw：`work/snap/store/6503272652.ios.html`、`work/snap/store/com.readygo.barrel.gp.gp.html`。
- **Dark War: Survival**：App Store 为 `changed=true`，What's new 为 “Optimization: We will fix some known issues and optimize some feature experiences.”，版本为 `1.250.671`，更新显示 `20h ago`；同对象 GP 条目为 `changed=false`。证据：[App Store](https://apps.apple.com/us/app/id6670441558)；raw：`work/snap/store/6670441558.ios.html`、`work/snap/store/com.readygo.dark.gp.gp.html`。
- **Z Route: Redemption（三七）**：GP 为 `changed=true`，更新显示 `Nov 10, 2026`，What's new 为空。证据：[Google Play](https://play.google.com/store/apps/details?id=com.zroute.global&hl=en&gl=US)；raw：`work/snap/store/com.zroute.global.gp.gp.html`。
- **Quarantine: Sporefall（IGG）**：GP 为 `changed=true`，更新显示 `Nov 10, 2026`，What's new 为空。证据：[Google Play](https://play.google.com/store/apps/details?id=com.quarantinesporefall.android&hl=en&gl=US)；raw：`work/snap/store/com.quarantinesporefall.android.gp.gp.html`。
- **Tiles Survive! 对照组**：GP 与 App Store 均为 `changed=false`。当前快照仍显示 Nuclear Age、Pet System 等旧文案，未作为今日变化或竞品名额。证据：[Google Play](https://play.google.com/store/apps/details?id=com.funplus.ts.global&hl=en&gl=US)、[App Store](https://apps.apple.com/us/app/id6738109752)；raw：`work/snap/store/com.funplus.ts.global.gp.html`、`work/snap/store/6738109752.ios.html`。

### 【假设】

- 将同一 `watchlist_name` 的 GP 与 App Store 变化视为同一对象，在 7 天窗口内合并；没有把平台差异推断成玩法或投放差异。
- 将今日快照中的 `changed=true` 视为相对昨日快照的唯一“今日有变化”信号；没有把 `changed=false` 的旧文案重新写入正文。

### 【待验证】

- Z Route: Redemption 与 Quarantine: Sporefall 的更新日期发生变化，但 `What's new` 为空，具体版本内容未核实。
- `creator_play` 的 `20261112.jsonl` 为空，因此没有创作者试玩或工具工作流条目可进入评分；任何 AI / 创意方向都未从空结果外推。
- 版本修复是否带来留存、买量或素材启发，当前没有独立数据源验证；收入、榜单、在投素材均未写入本附录，需时见飞书周报。

## 配置版本

- `filter_rules.yaml` version `0.1`，SHA256 `687c8b0c480663e50427304bfc3f8321ec8da3d5ee8f323f7886effdfdc29fb2`（Python 对 `inputs/filter_rules.yaml` 实算，与 BRIEF 一致）。
- `sources.yaml` version `0.2`，SHA256 `c52d2ffc2950767d6e57b045c407062f0332c3fe9c9ba2df36c7a905cd45e41e`（Python 对 `inputs/sources.yaml` 实算，与 BRIEF 一致）。
- 本轮仅使用 RD 内 `inputs`、`work/fetch_summary.md` 与 `work/raw`；未改动 inputs 与 raw。

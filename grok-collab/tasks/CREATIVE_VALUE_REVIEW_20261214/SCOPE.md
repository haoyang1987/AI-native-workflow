# 创意灵感并集范围 · CREATIVE_VALUE_REVIEW_20261214

生成：2026-12-14 Asia/Shanghai

## 结论（先看这个）

评审主集以 **创意库本地源 daily_items_v8_3_19.json 的 120 条灵感日报** 为准（2026-11-16～2026-12-14）。  
业务总控工作台 sqlite 另有 **116 条「创意灵感」+ 3 条「行业资讯」**（2026-11-09～2026-12-10）；其中灵感与日报高度重叠，并多出少量研究卡/编辑整理条目。  
按规范标题去重后，三套材料标题并集约 **133**；不要只评工作台那 116 条。

个人选题台（副业）**不在本次范围**。

## 各来源

| 来源 | 条数 | 日期 | 说明 |
|---|---:|---|---|
| 创意库 v8.3.19 daily_items | 120（去重后；raw 123 / deduped 3） | 2026-11-16～2026-12-14 | 最新本地源；优先正文。部署 HTML 有 U+FFFD，勿当正文 |
| 业务总控工作台 workbench.sqlite items | 119 = 创意灵感 116 + 行业资讯 3 | 2026-11-09～2026-12-10 | 浩洋说「帮助有限」主要指这里的创意灵感呈现 |
| 旧 SLG 创意库工作台 workbench_data.json | 110 | 2026-11-16～2026-12-10 | 来自 v8.3.16 快照，是 daily 子集 |
| 标题并集（三套 norm title） | 133 | — | sqlite∩daily=106；daily⊇aihot(110)；三套共有 106 |

## 重叠关系（事实）

- workbench_aihot 的 110 条 id 全部落在 sqlite 的 119 里。
- daily 120 覆盖到 12-11、12-14；sqlite/aihot 停在 12-10，故 daily 更新。
- sqlite 相对 daily 多出：行业资讯 3、研究卡/编辑手记等非纯日报灵感（origin 非「日报归档」的部分）。
- 创意库页面核验口径（PUBLISH_STATUS）：灵感日报 120；话题过滤可见 K1 35、新孵化 78+研究 4、K2 5（多为同一批日报卡的话题切片，不是另一套互斥库存）。

## 非灵感（勿混进灵感价值结论）

- 工作台 lane=行业资讯：3 条。单独标明。
- 日报原文 SLG_INTEL/reports 是采集过程产物；本次附最近样本与全量文件名索引，完整历史在 reports/，不必逐字复述。

## 信息源（浩洋 11:32 补充）

完整清单见 inputs/sources/SOURCE_INVENTORY.md：
- 采集源类 22（含 trial/停用/P1）
- 视频原型表行 52
- 创作者 42
- 竞品观察 41
- 列出合计 157（跨文件有重叠，评审时按出处理解）

原文：sources.yaml、video_sources_v1.md、video_sources_scan_rules_v1.md、creator_sources_v1、competitor_watchlist_v1 均已放入 inputs/sources/。

## 现行规则（实际在用副本）

- filter_rules.yaml v0.2（日报收创意灵感，每天 6–8，可参考视频原型）
- sources.yaml v0.4
- FORMAT_v3.md、POSITIONING_v1.1.md、SLG_INTEL TASK.md
- K2_REF_LIBRARY TASK.md、PLAN_v8_scope_20261111.md

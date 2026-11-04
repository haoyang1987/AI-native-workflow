# K1_CLIP_WINRATE · 数据侧方案 v1（数据分析，2026-11-04 19:20 UTC+8）
对齐 Jarvis `PLAN_v1.md`。本文件只写数据侧细节。CLI 能力与试跑详情见 `MODULE1_inventory.md`，原始输出在 `trial5/raw/`。

## 1. CLI 能力结论（P0）
- 【已核实】material-understanding = `adclaw-cli embedding caption` + `embedding search`（只读）；caption 自带按内容切的片段 `segments[ss,to,visual,text_overlay,voice]` + 整条 18 维 tags。近一年 K1 视频覆盖 99.6%（10,414/10,451）；图片、试玩覆盖为 0 → 第一阶段只做视频。
- 【已核实】片段级检索 `media_types=video_clip` 返回 clip_index、起止秒、片段描述、score、gif 缩略图；不带消耗/ROI。
- 【已核实】整片视频相似 >20MB 被拒，5/5 失败 → 用「片段文本→video_clip」检索代替。
- 【已核实】没有起因/动作/结果字段，也没有片段级功能标签（钩子/冲突/…/节奏）→ 由 Codex 按创意 v0.2 词表从 segments 文本抽取，算单源，创意抽检。
- 【已核实】material-evolution 是编排：同 `material_number`=已确认变体（登记表），跨编号相似=候选（高/中/低，不出数值）。
- 【未核实】调用配额、search limit 上限、W 类编号（KOA_VPAR…W01）是否算 K1 自有素材 → 需 AdClaw 对接人；`ignis ask` 重做理解需上传和建任务 → 需浩洋授权，本轮没跑。

## 2. 胜负标签 SQL 口径（参数化，放在模块二，改口径不用重切片段）
参数 `params.yaml`：`gate_cost=3000`、`gate_days=30`、`early_dn=D30`、`mult_window`、`payback_line`、`bucket=paid`、`as_of`。
1. 素材池：`v_koa_creativeplus_material_id`，data_type='material-id'，is_deleted=0，material_type='video'，applicant_time 在 2025-11-01～2026-10-31。
2. 表现：`v_koa_agg_fpid_material_roi`（有 app_id、country、source_group、cost、dN_revenue_c 到 d150）。付费桶 = cost>0 且 source_group 不在 Organic/Untracked；app_id LIKE 'koa.%'，Global、军团分开算，不合并。credit_v2 视图没有 app_id 和 ROI，只用于核对消耗。
3. 门槛：付费累计消耗 ≥ gate_cost，且首个消耗日 ≤ as_of − gate_days。不过门槛的标「尚不能判断」，不进样本库，也不算未胜出。
4. 前期 ROI：素材 × app × 渠道，只取已成熟的 D30 队列（install_date ≤ as_of−31），ROI30_C = ΣD30_revenue_c ÷ Σcost。成熟占比 = 已成熟队列的消耗 ÷ 总消耗，写进每一行。
5. 倍率：`v_koa_agg_marketing_roi_test_geo`（有 D360_REVENUE_C），按 app × 渠道，队列取 install_date ≤ as_of−361（as_of=2026-11-03 时 ≤2025-11-07，往前 12 个月），mult = ΣD360_revenue_c ÷ ΣD30_revenue_c，同源，先求和再相除。Incent CPE 单独一组倍率（10-22 报告里 D30/D3 只有约 1.64，偏低），不和其他渠道合并。
6. D360_est = Σ渠道(cost × ROI30_C × mult) ÷ Σcost。胜出条件：D360_est ≥ payback_line。历史规则只有「约 12 个月回本底线」，没有经过认证的阈值，所以默认 100% 只是占位，**待浩洋定**。D7 单点不算胜出；ROI-C D3/D7/D15 只作证据列。
7. 上线不满一年的素材没有实际 D360，标签就是推算值。另外拿 2024-11～2025-05 的 campaign 队列做倍率外推校验：用更早的窗口算倍率，去推算后来的实际 D360，给出误差区间；误差过大就把胜负判定降为「尚不能判断」。

## 3. 样本与对照配对
- 胜出 20–30 条、对照 20–30 条，都从过门槛的素材里取；对照 = 过门槛但 D360_est 没达标。
- 配对键：同 app_id、同主渠道（消耗占比最大的 source_group）、同上线月、同测试期预算档（首 14 天消耗分档），不按总消耗配。
- 家族估算：8–9 月 ≥3K 的 52 条素材对应 46 个编号（0.88）→ 20–30 条约等于 18–27 个编号家族；按内容再合并跨编号近亲后会更少（估 15–25，**未核实**）。建议直接按家族抽，每个家族取消耗最高的一条代表；D/B 另入差值组。
- 原版 ID：登记表同 material_number 下最早的非 D/B 条目（规则推定，需创意确认）；跨编号只标「候选」。
- 新作：浩洋没给清单的话，默认取近 30 天上线、有 caption 的 K1 视频 5–10 条。

## 4. 模块一（我们的轻量版，字段对齐中台思路）
1. caption 拉取：MVP 约 50–70 条，每条 1 次调用。
2. Codex 抽片段表（模板 `segment_table_template.csv`）：素材ID、片段序号、起止秒、位置、起因、动作、结果、功能标签、4 个细分字段、素材标签（caption 18 维 + label_list 方向）、family_id、原版ID、原版来源、缩略图。v0.2 要求完整片段：试跑 32 段里估计 1/4–1/3 需要拆或并，由 Codex 按 visual 文本处理。
3. 近似：两层。召回用 skill 的 video_clip 检索（先把片段改写成只讲玩法动作的短句，去掉题材皮，limit 30，用 category_types 过滤）；判定用标签规则：功能标签 + 核心动作 + 冲突相同 = 强近似，核心动作相同 = 弱近似；skill 分数只用来排序。分数阈值由回测定（试跑分数集中在 0.51–0.62，区分度窄）。注：v0.2 把「包装」算进强近似，和群里「不看外皮」冲突，**需创意确认**。

## 5. 模块二：结论、证据和分档
- 片段簇 → 家族去重 → 簇内胜出家族数 ÷ 过门槛家族数；负证据 = 同簇里未胜出家族的条数。
- 控制差异：按 app × 渠道 × 上线月分层，算期望胜率，看实际比期望高多少（间接标准化），不用原始胜率直接比。
- 每条结论必带：近似片段样本数（家族数）、成熟占比、置信度高/中/低、正负证据、ROI-C D3/D7/D15。家族数 <5 的写「尚不能判断」（门槛待回测修正）。
- D/B 差值组：同家族内 D/B 对原版的 ΔD360_est 和 ΔROI30，单独列成近单变量证据。
- 首轮只出高/中/低；百分比要等校准过关、浩洋批准后再出。

## 6. 回测
- 家族切分：GroupKFold（5 折，以 family_id 分组）。时间切分：上线 ≤2026-06 的当训练，2026-07～09 的当验证（10 月的素材不满 30 天，排除）。
- 指标：Top-K 命中率（K=5/10）、高档的 Precision/Recall、分档校准（各档实际胜率要满足高>中>低，用 bootstrap 区间检验）。过关线**待 Jarvis/浩洋定**；回测不过就不对新作出档位。

## 7. 双源与缺口
- 素材层的 cost 和 revenue 汇总 SQL 在 AdClaw 和 DataLens 上各跑一次，逐格比对，差异为 0 才算交叉支持；冲突不取平均。
- 本轮 AdClaw 读登记表报 FAILED_READ_FILE，登记表目前只能用 DataLens，标单源。片段和标签只来自 skill/Codex，标单源。
- 已知缺口：Google 资产约 $1.28M、Incent 约 $0.57M 归不到素材，相关素材会被低估，报告里标明。

## 8. 用时与分工（MVP 规模）
| 步 | 内容 | 执行 | 预计 |
|---|---|---|---|
| P0 | 能力清单 + 5 条试跑 | 数据分析（已交） | 11/4 |
| P1 | 胜负标签表 + 倍率 + 对照配对，双源 | Codex astra max（规则清楚）；SQL 约 6 条 | 0.5–1 天 |
| P2 | caption 拉取 + 片段表 + 近似召回（约 300–450 段，同等数量的检索调用，要先确认配额） | Codex astra max；创意抽检 10% | 1–1.5 天 |
| P3 | 回测两种切分 + 分档 | Codex astra ultra（要设计判断） | 1 天 |
| P4 | 近似片段卡 + HTML 小结 | Codex astra max | 0.5 天 |
Codex 按 AGENTS.md §6：用 runner 加 RUNNING.lock，一会话一阶段，BRIEF 交接，hop=1。

## 9. 待确认
1. payback_line（D360 回本线）、early_dn 默认 D30（浩洋）。
2. W 类编号是否纳入；调用配额（AdClaw 对接人）。
3. 原版 ID 规则；「包装」是否参与近似判定（创意）。
4. 是否授权 ignis ask 补做片段理解（浩洋）。

理论清单：1、2、3、4、5、6、7、8、9、10、12、13、14、15、16、17；18 留到 P4。

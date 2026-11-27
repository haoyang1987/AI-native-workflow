# P3 素材级单变量对照·口径草稿（不跑数）
草稿 2026-11-11 · 数据分析 · 待 Jarvis 核 · 不改 p1/params.json 任何阈值与 CONFIG

## 1 单位
素材对 A/B（来自创意 P3_pairs_v1.csv，只收看片确认的对）：B 相对 A 只改 1 个变量（钩子/滤镜/速度/结构段等）。一对一行；同一 A 对多个 B 拆多行。素材身份读 p3/registry_fix/material_registry_override.csv，再读冻结表。

## 2 指标（付费桶）
- 范围：fpid 视图，app_id LIKE 'koa.%'，source_group 排除 Organic/Untracked Install Source，COST>0；时区 UTC+0、USD、收入 _C 口径（同 P1）。
- 每素材×App×渠道：spend、installs、CPI=Σcost/Σinstalls、ROI-C D3/D7/D30=Σrev_Dn/Σ成熟cost_Dn（分子分母用同一成熟队列）。
- D360_est = D30 ROI × 同 App 同渠道 D30→D360 倍率（取 p1/multipliers.csv 同法，军团链式），**参数可切换**：倍率窗口 w360/w180、链式开关。
- 差值/比值：同一对、同 App、同渠道、同投放窗口内先 Σ 再除，得 ΔROI=ROI_B−ROI_A、比值 ROI_B/ROI_A；跨渠道汇总按 Σ(rev×倍率)/Σcost，不对比率求平均。

## 3 对照维度
App、渠道、上线月、国家、疲劳期（按上线后第 N 天对齐：A、B 各取首个 COST>0 日起同长窗口，窗口长度见 §7）。任一维不对齐 → 该格不进对比，只列出。

## 4 双源校对
- AdClaw 与 DataLens 跑同一 SQL，逐格比 spend、revenue（及 installs）。
- 容差：沿用 analysis_rules_from_history.md §4/§5.3 与 P1 实践——无跨指标统一硬阈值，同 SQL 期望差异为 0；任一格非 0 即冲突。
- 冲突只诊断（时区/币种/归因/去重/延迟回传/截断），不取平均、不自动认任一侧为真；一致→「交叉支持」，单侧成功→标单源。

## 5 样本门槛与三档证据
门槛（params.json 原值）：付费 spend ≥3K（gate_cost）且上线 ≥30 天（gate_days），A、B 都要过。
- 尚不能判断：A 或 B 未过门槛；或双源冲突未解；或对照维度不齐；或 D30 未成熟仍要下结论。
- 观察到：A、B 均过门槛、双源一致，描述单对的 Δ/比值；D30 及以后若成熟队列不足（install_date > as_of−31）标「未成熟」，只写 D3/D7。
- 支持：≥2 个独立对（不同编号或不同 App/渠道）同向，且各自达「观察到」并成熟；不写因果。

## 6 输出表字段 P3_pair_metrics.csv
pair_id, var_changed, mat_a, mat_b, app_id, source_group, country, launch_month_a/b, align_window_days, spend_a/b, inst_a/b, cpi_a/b, rev_d3/d7/d30_a/b, cost_mat_d3/d7/d30_a/b, roi_d3/d7/d30_a/b, d30_mature_flag, mult_d30_d360, mult_source, d360_est_a/b, delta_roi_d30, ratio_roi_d30, delta_d360_est, gate_a/b, dual_source_status, evidence_level, maturity_note, registry_note, as_of, sql_ref

## 7 已知限制
1. H4：14881U01 字幕表 url 误指 D01 文件，已出 override；p2_r3 冻结表 涉 D01/U01 共 41 行，其中 21 行作废或待复核。全 KOA 字幕表另有 104 个 url 被 208 个 ID 共用，P3 入对素材须先查 override/同 url。
2. 军团包无满 360 天队列，倍率链式（本 App D30→D180 × Global D180→D360），军团 D360_est 可能偏高，尚不能判断。
3. payback_line=1.0 仍为占位·待浩洋定；P3 只报 Δ/比值，不判胜负。
4. 14881D01/U01 消耗 $2.76/$10.12，远低于门槛，即便入对也是尚不能判断。

## 8 用到的 checklist 条目
1 多源交叉、2 冲突不取平均、3 数据卫生、4 口径统一、5 成熟度、6 cohort、7 先求和后相除、8 辛普森（按渠道/国家拆）、9 归因窗口（沿平台口径）、10 相关≠因果、11 基线与季节性（上线月对齐）、12 区间（日重抽样）、13 小样本、14 效应大小、15 多重比较、16 证据措辞、17 可复现。

## 9 待 Jarvis/浩洋 拍
a 国家：作控制（逐国配平）还是分层（主国+其他）；b 疲劳期对齐窗口长度（14/30 天）；c D360 倍率窗口 w360 vs w180 及军团是否改用自有 D180 截断；d payback_line；e 「支持」所需独立对数（草稿=2）；f 单侧过门槛的对是否保留在表里展示。

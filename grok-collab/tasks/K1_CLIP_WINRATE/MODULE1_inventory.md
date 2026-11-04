# K1_CLIP_WINRATE · 模块一能力清单（adclaw CLI）+ 5 条试跑结果

- 数据分析，2026-11-04 19:15（UTC+8）。机器：浩洋 Mac（只读排查授权），adclaw-cli 0.3.17，DataLens CLI v1.0.10。
- 全程只读：SELECT/LIMIT 小查询 + `embedding caption/search`（CLI 帮助自述「所有命令均为只读，不会生成文案或操作任务队列」）。**没有跑 `ignis upload/ask`**（会在远端建资产和分析任务，见 §4 阻塞）。没有跑 telemetry。
- 原始输出：`trial5/raw/`（每次调用一份 JSON；SQL 与 DataLens 原始返回同目录）。

## 1. 两个 skill 对应的命令（已核实）
| skill（Mac `~/.adclaw/skills/current/`） | 实际命令 | 输入 | 状态 |
|---|---|---|---|
| adclaw-material-understanding | ①`adclaw-cli embedding caption`（读已有理解结果）②`embedding search`（文本/视频URL/图片URL 搜相似，含片段级 `video_clip`）③`ignis upload`+`ignis ask`（对指定素材重新深度理解，按 `references/material-understanding-prompt.md` 输出 JSON） | ①②只要素材 ID 或 URL，不要本地文件 ③要本地文件或 Ignis file_id | ①②已核实可跑；③**未跑**（有写入，需授权） |
| adclaw-material-evolution（=溯源） | 没有单独命令，是编排：inventory 查同 `material_number` 变体 → `embedding caption` → `embedding search`（分镜文本 / 整体摘要 / 整片视频）→ query-remote-data 查表现 → 按 synthesis-contract 定关系（已确认同编号变体 / 跨编号灵感候选 / 前代候选 / 衍生候选，强度高中低，不出数值） | 我方完整 material_id；不支持本地路径 | 已核实（SKILL.md + references 三份） |

## 2. 输出字段（已核实，样例来自 trial5/raw）
**A. `embedding caption`（=中台已有理解结果，表 `rs_dw.ad_tech.v_koa_creativeplus_material_caption.caption` 同一份 JSON）**
| 字段 | 粒度 | 样例（KOA_16680D05） |
|---|---|---|
| segments[].ss / .to | 片段，秒 | 5.5 / 9.5 |
| segments[].visual | 片段，画面+动作+结果自由文本 | 「蓝色方阵（1000人）跨过木桥…玩家点击红色方阵…剧烈爆炸…红色士兵炸飞入河」 |
| segments[].text_overlay / .voice | 片段 | 字幕 / 配乐与口播描述 |
| summary / voice_over / on_screen_text | 整条 | 叙事结构总结、口播全文 |
| tags.{18 维} | **整条**，多值 | ad_structure=[挑战失败→成功, 低级→高级进化展示]；emotion=[爽感碾压, 逆袭翻盘]；gameplay_type=[塔防, 大规模战争/RTS]；另有 color_tone, content_type, cta_type, editing_technique, game_element, game_genre, has_voiceover, language, music_genre, music_mood, scene_type, tempo, transition_style, visual_style, voiceover_type |

**B. `embedding search`（media_types=video_clip）每条结果**：material_id, md5, category_type, clip_index, clip_start_ts, clip_end_ts, text_content（该片段描述）, score（0–1 余弦类分数）, media_url, cover_url, gif_url（缩略动图，签名 URL 有过期时间）, cluster_id（试跑均为空）。clip_index/起止秒与 caption.segments 一一对应（KOA_VFUN4723B01 clip 3 = 15–24.5s = segments[3]，已核实 1 例）。**不带消耗/ROI**，表现要另查数仓。

**C. ignis ask 模板输出**（未跑，字段来自模板文件）：timeline[]{start/end_seconds, visuals, actions_and_events, camera_and_editing, ui_and_text, audio}、creative_hook{opening,hook_types}、gameplay{core_loop, mechanics, progression_and_feedback, win_or_fail_conditions}、visual、audio、text_and_cta{selling_points,cta}、likely_audience_and_emotion、tags{themes,mechanics,art_styles,creative_patterns}、evidence、uncertainties。

## 3. 对 Jarvis/创意问题的直接回答
1. **能否直接给带起止秒的片段**：能（已核实）。caption 自带 segments，按场景/事件切，段数不固定（近一年视频：5–6 段最多，≥8 段 2,236 条，1–2 段 94 条；q5）。
2. **能否输出「起因-动作-结果」**：**没有结构化字段**（已核实）。visual 文本里多数段能读出起因/动作/结果，需 Codex 从 visual 抽成三列；ignis timeline 也只有 actions_and_events 一列。
3. **功能标签（钩子/冲突/玩法/成长/反馈/卖点/CTA/UI/节奏）**：caption 里**没有片段级功能标签**；18 维 tags 是整条素材级（已核实）。ignis 模板有 hook、progression_and_feedback、selling_points、cta、camera_and_editing、ui_and_text，但同样不是「每段一个功能标签」（模板已核实，实际输出未核实）。→ 片段功能标签 + 动作/包装/情绪/实机一致性 4 细分字段，需要 Codex 按创意 v0.2 词表从 segments 文本打（单源、需创意抽检）。
4. **只给素材 ID 能否跑**：caption 和文本搜索能；整片视频相似（video_url）**大于 20MB 的视频被拒**——试跑 5 条全部失败（45.9–80.4MB，错误码 EMBEDDING_API_400004）。片段级相似只能走「片段描述文本 → video_clip 检索」，或请中台放宽/给压缩版 URL（未核实可行）。
5. **配额**：CLI 帮助、SKILL.md 均未写调用限额（未核实；需 AdClaw 对接人确认）。试跑 15 次调用无限流。单次 search `has_more` 分页，limit 上限未核实。
6. **D/B 原版ID从哪取**：登记表 `v_koa_creativeplus_material_id`：material-id 行的 parent_id 指向 material-number 节点，D/B 与原版共用 material_number（KOA_16680 下 A01–A03、B01–B03、D01–D11，已核实）。登记表**没有「基于哪一条」的字段**，原版=同编号下最早的 A/G/U 等非 D/B 条目（规则推定，需创意确认）。跨编号的衍生只能由 evolution 给「候选」，不是事实。

## 4. 覆盖（DataLens 单源；AdClaw 读登记表报错 FAILED_READ_FILE `creativeplus_material_id.tsv`，见 raw/q3_adclaw.json）
- caption 表（koa）共 23,077 条：oss 21,881（更新时间 2026-03-06 20:43 至 2026-11-04 01:09 UTC+8）、zilliz_rebuild 1,196。
- 近一年（登记 2025-11 至 2026-10，未删除）新素材 12,651 条：**视频 10,451 条，有 caption 10,414（99.6%）**；图片 2,132、试玩 68 条 **caption 覆盖 0**。
- 累计付费消耗 ≥3K（不限上线天数，credit 视图）441 条：视频 399 条 caption 覆盖 100%；图片/试玩 42 条无 caption → 本课题第一阶段只做视频。
- 9 月视频 452 条有 31 条缺 caption、10 月 5 条缺（未核实原因，可能排队中）。
- 检索命中里有大量 `KOA_VPAR…W01`/`KOA_VFUN…B01` 编号（category_type=W），W 不在 KOA 类型字典里（未核实含义，需中台/投放确认是否算 K1 自有素材）；铺开时用 `category_types` 参数过滤。

## 5. 素材级标签来源（已核实）
| 来源 | 表/字段 | 内容 | 覆盖 |
|---|---|---|---|
| caption.tags 18 维 | v_koa_creativeplus_material_caption.caption → tags | 结构、情绪、玩法类型、画风等 | 同 caption，视频 99.6% |
| 生产标签 | v_koa_material_label_list（CATEGORY_NAME/LABEL_NAME） | 类型（A类/二创/迭代…）+ 创意方向（军团对抗/地图战/世界观/骑砍…） | 8–9 月新素材 99.9%（10-16 双源） |
| creativeplus 标签 | v_koa_creativeplus_material_tag(+_bind) | 文件名解析、投放渠道、dsp 方向（SLG/骑砍/模拟经营…）、制作管线 | 见 raw/q4 |
| 四维（画风×题材×战斗×玩法） | **无表**（AI-14 已确认无正式字典） | — | 不可用 |

## 6. 5 条试跑
| 素材 | 角色 | 累计消耗 | 首末消耗日 | caption 段数 | 整片相似 | 片段检索（首段文本→video_clip Top10） |
|---|---|---|---|---|---|---|
| KOA_16680A01 | 原版，过门槛 | $37,236 | 07-18～11-03 | 6 | 失败(65MB) | 10 条全是 VPAR/VFUN 编号，未命中同家族 |
| KOA_16680B02 | B，过门槛 | $7,874 | 08-08～10-15 | 6 | 失败 | 自身+KOA_16678A01/A02（跨编号，0.59–0.62） |
| KOA_16680D05 | D，过门槛 | $5,021 | 08-28～09-24 | 7 | 失败 | 10 条 VPAR，未命中同家族 |
| KOA_16680D06 | 对照（同族 D，<3K） | $1,835 | 09-05～10-15 | 7 | 失败 | 命中 16680A01/D01/D08/D10/A03 的开头片段（0.52–0.54） |
| KOA_17575G02 | 对照（异族，<3K） | $1,441 | 09-11～09-14 | 6 | 失败 | 命中同族 17575B01/G01/K01 + 15368/15740/12795 |
消耗来自 `v_koa_agg_material_roi_credit_with_creator_v2` 付费桶，DataLens 单源，截至 2026-11-03（UTC 日）；**尚未算 D360 胜负**，「过门槛」≠胜出。

**对照 v0.2 的评估**
- 片段边界：多数段是完整「起因-动作-结果」（如 D05 5.5–9.5s：遇敌→点炸弹→敌军炸飞）。但有长段合并多个事件（A01 13.8–28.5s 含建塔、+30 门、-10 区三件事），也有只到动作没结果的短段（D05 3.5–5.5s 只有建城+人数跳）。约 1/4–1/3 段需要拆或并（目测 32 段，未经创意复核）。
- 标签：18 维是整条级，可直接作「素材标签」；片段功能标签、动作/包装/情绪/实机一致性须二次加工。
- 相似：分数集中在 0.51–0.62，区分度窄；文本检索易被画面描述措辞带偏（A01/D05 未命中同族，D06 命中）→ 只看玩法内容时要先把 visual 改写成「玩法动作」短句再检索，并做阈值回测。
- 溯源：同编号家族靠登记表即可（16680 族 17 条）；evolution 的跨编号候选在 B02→16678 上有信号，需人工确认。

## 7. 未核实 / 需谁提供
- 调用配额、search limit 上限、W 类编号含义、caption 生成触发规则（新素材多久有 caption）→ AdClaw/CreativePlus 对接人。
- 整片视频 >20MB 限制能否放宽或有压缩 URL → AdClaw 对接人。
- ignis ask 实际输出质量（需浩洋授权上传/建任务）。
- AdClaw 读登记表失败是临时还是权限 → AdClaw 对接人；目前登记表只能 DataLens 单源。

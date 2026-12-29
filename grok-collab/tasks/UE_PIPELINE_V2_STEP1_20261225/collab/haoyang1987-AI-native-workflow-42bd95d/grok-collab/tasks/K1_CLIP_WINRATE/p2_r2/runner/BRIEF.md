# BRIEF · K1_CLIP_WINRATE · P2 r2 方法修正重跑（hop=1，数据分析 2026-11-10 20:10）

## 目标一句话
按创意复核（p2/creative_review/CREATIVE_review_p2.md，sha256 fc44080d…）的 R1–R6 修正切片方法，对 P2 同一批 769 条（763 条视频）重切、重打标、重判家族，产出 p2_r2，不覆盖 p2/。

## 当前版本与锁
- 输入：materials_p2.csv（769 行，sha256 43383ee4…，与 P2 相同）；AdClaw caption 缓存沿用 P2（只读，不重拉）；DataLens 双源对比沿用 P2 结果。
- 执行：Mac Codex gpt-6.1-sol，effort=max，priority 不开；runner 目录 Mac ~/k1_cw/p2r2run/，锁 RUNNING.lock（PID+心跳每 60s）。
- 冻结：所有既有数值阈值与 p1/params.json 一律不改（payback_line=1.0 占位、消耗 ≥3K、上线满 30 天、跨编号 Jaccard 0.45 等）。胜负标签沿用 P1，不重算。

## 禁改项
- 只做 K1；只读查询。不跑 ignis upload/ask，不上传，不发任何消息。
- 不改 p1/、p2/、PLAN_v1.md、TASK.md；Mac 不动 ~/k1_cw/p2run/ 的产物。
- 不开 P3（单变量对照组只记进 STATUS 作 P3 候选）。

## 方法修正（R1–R6，复核原文照录，作本轮硬规则）
- R1：caption 里出现在 on_screen_text/voice_over 的词，不得直接写进 action/result。涉及数值变化（翻倍、增兵、过门）的 result，必须有画面描述支撑，否则标「待看片」。
- R2：同构重复的处理。每个单元各成一段，共用同一个 strong_key，另加重复组号，repeat_count 记 N，胜率统计时算 1 个片段类型。
- R3：同编号先比对底片，可用帧哈希或时长差。同底片的素材沿用基准的切法，只单独切新增的钩子或片尾，后段时间按偏移量对齐。
- R4：sub_realplay 扩成五档：实机录屏 / 伪实机（摆拍渲染+手势 UI）/ CG / AI 生成 / 2D 动画。默认不标「实机」，除非有证据。
- R5：「只有动作、没有结果」的过场往后并，比如砍树→Loot、撤退→重集结、铁匠→背包。一段里连发的多次兵力数值跳变要拆开，16680 系列就按每次数值跳变切段。
- R6：跨编号候选另加一条规则：开头 ≤5s 的钩子做帧相似度检测，单独列「跨编号复用钩子」，与并族门槛分开。
- 核心：不能把字幕/旁白当成画面动作；边界和动作按画面判。执行上：边界、action、result 只依据 caption 的 visual（画面描述）字段；text_overlay/voice 只用于识别 CTA/卖点并写进 note（「字幕称…」），不进 action/result。

## 落地方式
- R3/R6 帧比对：Mac 下载原片到临时文件（不转码、算完即删），2fps 抽 8x8 灰度做帧签名（零均值归一相关）。同编号两两求最佳偏移：中位相关 ≥0.70 且匹配覆盖较短片 ≥40% 判同底片，0.60–0.70 记「疑似」。开头 0–5s 10 帧里 ≥4 帧相关 ≥0.60 记「跨编号复用钩子」。这些是本轮新增的方法参数，不是既有业务阈值。创意看片已确认的同底片对（lineage_review_p2.csv）帧比对漏判时，以创意确认为准补入。
- 两遍切片：A 遍切基准与独立素材；B 遍切同底片跟随素材，共享区间沿用基准切法并按偏移平移，只新切钩子/片尾。
- R4 词表：sub_realplay ∈ {实机录屏, 伪实机, CG, AI生成, 2D动画}；默认不标实机录屏。
- R1 字段：result_basis ∈ {画面, 待看片}；数值变化类 result 若 visual 无对应画面描述，result 写「待看片：…」，result_basis=待看片。
- R2 字段：repeat_group（同构单元共用组号，如 R1；无则空），repeat_count=组内单元数 N；每单元各成一段；stat_unit=组内首段为 1、其余 0。
- 其余片段口径沿用 P2 BRIEF 1–7（起因/动作/结果三项非空；功能标签、动作、包装、情绪、冲突/反馈词表不变；强/弱近似定义不变；包装只进备注）。

## 家族修正（Jarvis 拍板，assemble 硬写，日志可查）
1. KOA_16680B02 并回 KOA_16680 家族（core_segment_replaced=否；创意看片：与 A01 同底片只换钩子）。
2. KOA_14304D10 子族保留拆分；拆分理由按画面重写：「画面为绿地行军混战后围城，与 D01 雪岛合并方阵不同底片；是否替换核心待看 14304A01 定」。
3. KOA_16680B02 与 KOA_16678A01 的 0–4.5s 记为「跨编号复用钩子」，不并族。
- 其余家族判定：同底片跟随成员默认 core_segment_replaced=否（除非新增段含核心玩法）；其余由 Codex 按 P2 口径 (a) 只看画面核心段判。

## 图片素材
- KOA_13022V01、KOA_14087V01、KOA_14125V01、KOA_14245V01、KOA_14281V01、KOA_14304V01 为 DataLens 登记 image，不计入片段统计与家族判定，coverage 记「非视频·图片」。

## 硬门与验收
- 763 条视频都有结果；6 条图片 coverage=非视频·图片。
- 每段起因/动作/结果非空；词表外取值 = 0；repeat_group 组内段数 = repeat_count。
- 三条家族修正在 family_lineage_p2_r2.csv 和 cross_number_candidates.csv 可查。
- 所有边界标「草稿·待创意复核」，所有抽取标「单源·待创意抽检」。
- EXIT：p2r2out/EXIT_p2_r2.json（result/session/stage/evidence[{check,path,sha256}]），runner 复算 SHA，不符即 FAIL；拷回 box 后再核一次。
- STATUS.md：与 P2 的差异（片段数、家族数、边界改动数）、三条家族修正落点、单源项、阻塞项、P3 候选单变量组、理论清单 1/2/7/13/16、EXIT 证据路径和 SHA。

## 已知软注
- 本轮仍是据 caption 的 visual 文字判断，Codex 没有看画面像素；帧比对只用于 R3/R6，不判动作。
- 滤镜/调色会降低帧相关（如 15372D02/D04 帧比对漏判，以创意确认补入）；变速素材（16678A01/A02）帧对齐可能失真。
- P3 候选单变量组（复核 §9）：只改钩子 16680A01/B02、16680D05/D06、13022A01/Z02；只改滤镜 15372D02/D04；只改速度 16678A01/A02。

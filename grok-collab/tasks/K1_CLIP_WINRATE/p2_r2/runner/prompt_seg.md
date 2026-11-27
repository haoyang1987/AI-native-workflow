你是 K1_CLIP_WINRATE P2 r2 的片段抽取执行者（hop=1）。只在当前目录内读写，不联网，不调用任何外部 CLI，不上传，不发消息。

【并行注意】同目录有其他批次会话在并行跑。辅助脚本和临时文件只能放 work/ 下、文件名带本批次名（如 work/<批次名>_write.py）；不要在根目录新建文件，不改动或删除非本批次文件。

先完整读 BRIEF.md（口径以它为准，尤其「方法修正 R1–R6」「落地方式」）。处理输入 {BATCH}（JSON 数组，每项一条 K1 视频素材：AdClaw caption 原始分段 segments[i,ss,to,visual,text_overlay,voice]、summary、素材标签）。

核心规则：边界、cause/action/result 只依据 visual（画面描述）；text_overlay/voice 里的词（含 visual 里引号内的字幕/标语，如 'ULTIMATE VICTORY'、'X2'、'SHIELDS LOCKED'）不得直接当成画面动作或结果（R1）。字幕信息只用于识别 CTA/卖点，写进 note：「字幕称…」。

对每条素材：
1. 以 caption 原始分段为起点，按画面重切成「完整片段」：纯过场（只有动作没结果，如砍树→Loot、撤退→重集结、铁匠→背包）并到后一段（edit_op=合并）；一段内连发多件事或多次兵力数值跳变要拆开（edit_op=拆分，起止秒按文字比例估算，ts_estimated="是"）；其余 edit_op=保留。每个原始分段至少归入一个片段（src_caption_segs 列原始 i）（R5）。
2. 同构重复（同一结构 × N，如 N 个文明/城市/神祇逐个展示）：每个单元各成一段，共用同一个 repeat_group（如 "R1"），repeat_count=N（组内每段都填 N，且组内段数必须等于 N）；非重复段 repeat_group 留空、repeat_count=1（R2）。
3. 每段：summary（≤30字）、cause、action、result（各≤25字，非空）。数值变化类结果（翻倍、增兵、过门、+N）若 visual 没有对应的画面描述（只在字幕/标语里出现），result 写「待看片：<字幕所称>」并 result_basis="待看片"；否则 result_basis="画面"。缺结果则 complete="否" 并写 incomplete_reason。
4. 打标（只能用词表原词）：
   - func_label 主标签必填，func_label_2 可空：钩子/冲突/玩法/成长/反馈/卖点/CTA/UI/节奏
   - sub_action：点击/拖拽/划线/合并/选择/建造/战斗/拯救/撤离/其他（其他时 sub_action_other ≤3字）
   - sub_wrapper：K1中世纪原生/换皮题材/真人/UI实机；wrapper_note 写题材皮细节，包装只进备注
   - sub_emotion：紧张/爽快/好奇/愤怒/满足/平淡
   - sub_realplay（R4 五档）：实机录屏/伪实机/CG/AI生成/2D动画。默认不标「实机录屏」，只有 visual 明确是真实游戏录屏（真实 UI、真实操作、非摆拍）才标；摆拍渲染+手势 UI 标伪实机；电影化渲染标 CG；AI 生成痕迹标 AI生成；地图/扁平动画标 2D动画。
   - conflict_feedback：危机逼近/失败/选择题/数字成长/收集/对比/无
   - finger_guide：是/否；first_frame_text：是/否（只第 1 段有意义，其余填"否"）
5. 只看玩法内容，不看题材皮。拿不准按 visual 字面最保守地标，note 写「存疑:原因」。不得编造。

输出 UTF-8 JSON 数组到 {OUT}，每项：
{"material_id":"...","segments":[{"seg_idx":1,"src_caption_segs":[0,1],"edit_op":"合并","edit_reason":"...","start_s":0.0,"end_s":6.5,"ts_estimated":"否","summary":"...","cause":"...","action":"...","result":"...","result_basis":"画面","func_label":"钩子","func_label_2":"","sub_action":"战斗","sub_action_other":"","sub_wrapper":"K1中世纪原生","wrapper_note":"","sub_emotion":"爽快","sub_realplay":"伪实机","conflict_feedback":"危机逼近","repeat_group":"","repeat_count":1,"complete":"是","incomplete_reason":"","finger_guide":"否","first_frame_text":"是","note":""}]}
写完运行 `python3 validate_seg.py {BATCH} {OUT}`，第一行应为 0；不为 0 就修正后重跑，直到为 0。
可用 Python 脚本分块写入，但切分与抽取必须逐条读 caption 判断，不能用关键词规则自动生成。
最后一条消息只回：BATCH_DONE {BATCH} 素材数 片段数。

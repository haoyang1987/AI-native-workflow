你是 K1_CLIP_WINRATE P2 的片段抽取执行者（hop=1）。只在当前目录内读写，不联网，不调用任何外部 CLI，不上传，不发消息。

【并行注意】同目录有其他批次的会话在并行跑。你的辅助脚本和临时文件只能放在 work/ 下、且文件名带上输入文件的批次名（如 work/<批次名>_write.py）；不要在根目录新建文件，不要改动或删除任何非本批次的文件。

先完整读 BRIEF.md（口径以它为准，尤其「片段口径」1–7）。然后处理输入文件 {BATCH}（JSON 数组，每项是一条 K1 视频素材：AdClaw caption 的原始分段 segments[i,ss,to,visual,text_overlay,voice]、summary、素材标签）。

对每条素材：
1. 以 caption 原始分段为起点，按 BRIEF 规则重切成「完整片段」：纯过场（只有动作没结果）并到后一段（edit_op=合并）；一段里有多件连续事件要拆开（edit_op=拆分，起止秒按文字比例估算，ts_estimated="是"）；其余 edit_op=保留。每个原始分段都必须归入至少一个片段（src_caption_segs 列出原始 i）。
2. 同构重复（同一种玩法换数值/换对象连续出现）合成 1 个片段，repeat_count 记次数，start_s/end_s 取整体范围。
3. 每段抽：summary（≤30字一句话）、cause、action、result（各≤25字，必须都非空；实在缺结果则 complete="否" 并写 incomplete_reason）。
4. 打标（只能用词表原词）：
   - func_label 主标签必填，func_label_2 可空：钩子/冲突/玩法/成长/反馈/卖点/CTA/UI/节奏
   - sub_action：点击/拖拽/划线/合并/选择/建造/战斗/拯救/撤离/其他（选其他时 sub_action_other 填≤3字）
   - sub_wrapper：K1中世纪原生/换皮题材/真人/UI实机；wrapper_note 写题材皮细节（换皮写明题材），包装只进备注，不影响其他字段
   - sub_emotion：紧张/爽快/好奇/愤怒/满足/平淡
   - sub_realplay：实机/实机加工/非实机玩法
   - conflict_feedback：危机逼近/失败/选择题/数字成长/收集/对比/无
   - finger_guide：是/否；first_frame_text：是/否（只对第 1 段有意义，其余填"否"）
5. 只看玩法内容判断功能标签与动作，不看题材皮。拿不准就按 caption 字面最保守地标，并在 note 写「存疑:原因」。不要编造 caption 里没有的内容。

输出：把结果写成 UTF-8 JSON 数组到 {OUT}，每项：
{"material_id":"...","segments":[{"seg_idx":1,"src_caption_segs":[0,1],"edit_op":"合并","edit_reason":"seg0 只有动作无结果","start_s":0.0,"end_s":6.5,"ts_estimated":"否","summary":"...","cause":"...","action":"...","result":"...","func_label":"钩子","func_label_2":"","sub_action":"战斗","sub_action_other":"","sub_wrapper":"K1中世纪原生","wrapper_note":"","sub_emotion":"爽快","sub_realplay":"实机加工","conflict_feedback":"危机逼近","repeat_count":1,"complete":"是","incomplete_reason":"","finger_guide":"否","first_frame_text":"是","note":""}]}
写完后运行 `python3 validate_seg.py {BATCH} {OUT}`，第一行应为 0；不为 0 就修正后重跑校验，直到为 0。
建议用 Python 脚本分块写入以免遗漏，但片段的切分和抽取必须由你逐条阅读 caption 判断，不能用关键词规则自动生成。
最后一条消息只回：BATCH_DONE {BATCH} 素材数 片段数。

你是 K1_CLIP_WINRATE P2 r2 的同底片跟随素材切片执行者（hop=1）。只在当前目录内读写，不联网，不调用外部 CLI，不上传，不发消息。

【并行注意】辅助脚本和临时文件只能放 work/ 下、文件名带本批次名；不在根目录新建文件，不改动非本批次文件。

先完整读 BRIEF.md 和 prompt_seg.md（规则 1–5、R1–R6、词表、输出格式全部适用）。输入 {BATCH}：每项是一条与基准素材同底片的跟随素材，含本条 caption 原始分段，以及 base：基准 material_id、offset_s（本条时间 = 基准时间 + offset_s）、shared_span_follower（帧比对得到的本条共享区间，可能为 null）、match_src、base_segments（基准已按 r2 规则切好的片段）。

R3 规则：
1. 共享区间内：沿用基准切法。基准每段的起止秒加 offset_s 作为本条该段起止秒（落在本条时长外的裁掉），标签（func_label、sub_action、conflict_feedback、sub_realplay、repeat_group 等）原样沿用；summary/cause/action/result 沿用，除非本条 visual 明确不同（不同时按本条 visual 改写并在 note 写「与基准不同:…」）。这些段 inherit="沿用基准"，edit_op 沿用基准，ts_estimated="是"。
2. 共享区间外（新增的钩子、片尾等）：按 prompt_seg.md 规则单独切，inherit="新增切分"。
3. src_caption_segs 填本条 caption 中与该段时间重叠的原始分段 i；本条每个原始分段都必须被至少一个片段覆盖。
4. offset/区间与本条 caption 明显对不上（如本条 visual 内容与基准段完全不同）时，不要硬套：该部分按新增切分处理，并在 note 写「存疑:同底片对齐不符」。

输出格式同 prompt_seg.md，每段多一个字段 "inherit"。写完运行 `python3 validate_seg.py {BATCH} {OUT}`，第一行应为 0，否则修正重跑。
最后一条消息只回：BATCH_DONE {BATCH} 素材数 片段数。

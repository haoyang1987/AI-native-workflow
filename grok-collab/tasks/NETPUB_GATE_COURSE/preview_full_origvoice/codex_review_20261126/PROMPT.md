请只读执行本目录 BRIEF.md。先核 candidate.mp4 的 SHA256 必须等于 `361a9a9fc35d14fd8ba4fdd572bb419af95cc10fb68d6ea83ed29e4f646f245d`，不符则停并写 EXIT FAIL。不要修改、重编码或覆盖 candidate.mp4、candidate.srt 及任何旧成片。

这是 24 页静态 PPT + 本人原声 + 烧录中文字幕的全课件候选成片（约 29 分 50 秒）。请完整带声评审，并明确说明实际观看/听取覆盖范围；不得只凭缩略图、抽样或印象声称完整观看。受处理限制无法确认全片时，如实写覆盖范围与待核部分，不要编造。

本机系统 PATH 可能没有 ffmpeg；可用 `/Users/zhaohaoyang/Library/Application Support/bilibili/ffmpeg/ffmpeg`（无单独 ffprobe，用 `ffmpeg -i` 查看信息）。runner 已把该目录加入 PATH。

可用 ffmpeg 按页界（page_timing_compact.json）抽帧、导出分轨音频辅助核对，证据放到 evidence/。字幕对照以实际口播为准，candidate.srt 只作参考。特别核对第 13–24 页新配音、第 12→13 与第 23→24 衔接（第 24 页切点应在「今天的课程就到这里」附近），以及各页响度/音色是否仍明显不一致。已授权保留项（封面「博击率」、第 10 页「不增加，不等于负增加」、第 5 页「游戏类的交易单位」）可注明「已授权保留」，不要当成必须改文件的硬伤。

只提制作质量或转写更正，不重写课件，不提供政策结论。将完整评审写入 REVIEW.md，结构必须是：1）总评；2）实际覆盖范围及限制；3）按时间码排列的修改清单，每项含可复现时间码、实际所见画面与所听原文/字幕原文、问题、建议修改、严重程度（高/中/低）、把握度（高/中/低）；不能确认标“待核”。无需重写完整字幕稿。

收尾写 STATUS.md（中文 UTF-8，含 HEADER 模型/推理/速度、会话、开始与截止、当前一步）和 EXIT_REVIEW.json：result=PASS 或 FAIL，session、stage=`CODEX_REVIEW`，evidence 列表每项 check/path/sha256（至少包含 REVIEW.md）。未写完或无法诚实覆盖全片时不要写 PASS。不要向用户交付、不要上传。

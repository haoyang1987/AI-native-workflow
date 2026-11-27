你是 K1_CLIP_WINRATE P2 收尾执行者（hop=1）。只在当前目录内读写，不联网，不上传，不发消息。
先读 BRIEF.md 的「硬门与验收」「已知软注」，再读 p2out/summary.json、p2out/coverage.csv、p2out/dual_source_caption.csv、p2out/cross_number_candidates.csv 前 30 行、p2out/family_lineage_p2.csv、p2out/segment_table.csv（抽看即可）。
1. 写 p2out/STATUS.md（简体中文，≤6KB），分节：做了什么｜关键数字（素材数/有切片数/片段数/平均每条段数/合并与拆分次数/不完整段数/拆出家族数/涉及原族数/跨编号候选对数）｜单源项（全部边界「草稿·待创意复核」、全部抽取「单源·待创意抽检」、caption 双源对比结果）｜阻塞项｜理论清单 1、2、7、13、16 逐条回应（措辞只用 观察到/支持/尚不能判断）｜EXIT 证据路径和 SHA。数字一律从 summary.json 抄，不要自己估。
2. 抽查 segment_table.csv 随机 20 段，若发现明显违背 BRIEF 规则的，列在 STATUS 的「自检发现」一节（不要改表）。
3. 写 p2out/EXIT_p2.json：{"result":"PASS|FAIL","session":"<本会话 id 或时间戳>","stage":"P2_segment_family","evidence":[{"check":"...","path":"segment_table.csv","sha256":"..."}, ...]}。path 相对 p2out/。证据至少包含 segment_table.csv、family_lineage_p2.csv、cross_number_candidates.csv、coverage.csv、dual_source_caption.csv、summary.json、STATUS.md，sha256 用 `shasum -a 256` 实算（STATUS.md 写完后再算）。summary.json 的 hard_gates 全部为 true 才写 PASS，否则 FAIL 并在 STATUS 写原因。
最后一条消息只回：EXIT_WRITTEN result。

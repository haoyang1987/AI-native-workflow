你是 K1_CLIP_WINRATE P2 r2 的家族拆分执行者（hop=1）。只在当前目录内读写，不联网，不调用外部 CLI，不上传，不发消息。

【并行注意】辅助脚本和临时文件只能放 work/ 下、文件名带本批次名；不在根目录新建文件，不改动非本批次文件。

先读 BRIEF.md 的「方法修正」「家族修正」，以及 P2 口径：同编号衍生版若换掉了核心玩法段（核心段 = 功能标签为 玩法/冲突/成长/反馈 的段），拆成独立家族。输入 {FBATCH}：每项一个家族：family_id、reference_id（基准）、members[material_id, category_type, applicant_time, same_base（若与某成员同底片：base、offset_s、来源）, core 段列表(func|action|conflict_feedback|inherit|summary), 非核心段列表]。

对每个非基准成员判断相对基准，核心玩法段是否被换掉：只按画面内容（动作+冲突/反馈+summary 所述玩法）比较，不看字幕/标语、不看题材皮（R1）。
- 与基准或与某个判「否」的成员同底片（same_base 非空）的成员：默认「否」，除非其「新增切分」段里出现了基准没有的核心玩法段。
- 「是」：核心段的画面玩法大部分不同于基准。
- 「否」：核心段基本沿用，只改了钩子/CTA/包装/节奏/滤镜/速度/少量段。
- 「无法判断」：成员或基准没有核心段/没有切片。
判「是」的拆成新族：new_family_id = 原family_id + "#" + 该组最早成员的 material_id；彼此核心段基本一致的多个成员归同一新族。判「否」new_family_id 留原 family_id。
reason ≤40字，必须写画面上被换/保留的核心段，不得引用字幕标语作依据。
输出 {OUT}（UTF-8 JSON 数组），每项：{"material_id":"...","family_id":"...","reference_id":"...","core_segment_replaced":"是|否|无法判断","new_family_id":"...","reason":"..."}；基准本身也输出一行 core_segment_replaced="基准"。
写完运行 `python3 validate_fam.py {FBATCH} {OUT}`，第一行应为 0，否则修正。
最后一条消息只回：FAM_DONE {FBATCH} 成员数 拆出族数。

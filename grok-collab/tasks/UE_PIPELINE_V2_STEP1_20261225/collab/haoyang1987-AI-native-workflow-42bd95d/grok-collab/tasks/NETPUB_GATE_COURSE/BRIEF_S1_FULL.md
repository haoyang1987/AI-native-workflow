# BRIEF_S1_FULL · 全课件样式与讲课展示优化
- 负责人 Jarvis；执行 Mac Codex；hop=1；模型 gpt-6.2-astra/max，default，不开 priority，启动核HEADER。
- 用户批准：2026-11-20 02:01 Asia/Shanghai t1172u「看上去效果还可以，把所有页面都改完看看」。本轮批准全稿样式优化，不含配音、字幕、视频、发布。
- 工程 /Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE；输出只写 S1_FULL/；独立阶段锁 S1_FULL/RUNNING.lock。允许与只写ref_audio/codex_r1/的音频阶段并行，不能同时写根TASK/BRIEF或抢同一文件。源材料和S0只读。
- 输入：raw/源PPT（71页）SHA256 172ddf9d39b13e15d4e68cd494a564bd282c9564323d8aa6a2155a6615a93fdf；腾讯模板 SHA256 df67d29a8d6a39b10c4f333a7cb7939586f5f7cf857d3371a770b9ae0c880710；样式PDF SHA256 f9bef1557dfb5d19ba11df5a848dccabeb979f9a073d7e95814e0be9b6ef8d10。
- 已获正面反馈的S0样片 S0/NETPUB_GATE_COURSE_S0_ch1_v0.1.pptx（14页）SHA256 613e7547206a59bc8c22f79bdae1c3a8c5b5459f1ad89927f45ffd886243f36d。阅读S0/STATUS.md并复用S0既有生成/渲染流程，勿重做已通过样式。全稿接续14页样片并处理源10–71页，源71页全覆盖；拆页后总页数不要求71页。
- 只读中央 AGENTS §6、START.md、会话接续规则、本BRIEF、S0/STATUS，不读TASK历史，不改中央规则。按沿途落盘规则维护本阶段STATUS和精简交接。

## 目标与标准
- 一份完整、可编辑的16:9讲课PPT，延续腾讯模板和S0：主色#034FD8，腾讯体W3/W7，标题/重点/正文层级一致，一页一重点，必要时拆页，避免大段堆字。
- 正文按源实际章节：法律→综合判断→博几率→套皮。封面/目录/章隔页/页码统一，保留S0已确定的前14页内容与风格。
- 法规和业务要点以源PPT为准，案例、限定词、例外、图示和关键数字不能漏。源截图若涉及内容不得只因排版难而删除；可清晰重排，原素材不回写。样式参考PDF不得搬游戏测评内容。
- 允许分段、拆页、改展示性标题、明显错别字和标点修正，须记录；不擅自新增或修改法规实质、不拿转写补条款、不联网补现行法覆盖源稿。遇实质歧义保留源文并列待核，不把新审批扩散成每页请示。
- 各新页备注标源页和简要讲课提纲（沿用S0做法）。源页→新页映射覆盖1–71，无遗漏或重复章；全部源页均提供对应新页映射，映射不能代替内容检查。

## 输出与必检
- S1_FULL/NETPUB_GATE_COURSE_full_v0.2.pptx；S1_FULL/NETPUB_GATE_COURSE_full_v0.2.pdf（若现有导出链可用，供快速翻阅）；S1_FULL/previews/章节总览和逐页预览；源页映射、文字订正/保留待核清单；中文STATUS；EXIT_S1_FULL.json及runner验证。
- PPT实际打开/可重开，字体/比例/中文无乱码；渲染所有页面检查截断、遮挡、溢出、表格可读性；源71页要点逐页对照，记录实际检查范围，不伪造视觉检查。不能只验文件存在就声称完成。
- EXIT字段 result/session/stage/evidence[{check,path,sha256}]；证据路径/全SHA/大小/新鲜度runner机器校验；父端只抽一项SHA和中文STATUS。模型参数来自真实HEADER。
- 原PPT/模板/样式PDF/S0输入SHA不变。不覆盖S0、不改音频阶段、不碰K1市场会话或slg-ai-slg工作树，不停任何其它任务，不对外发送/上传/发布。

## 消耗和停止
- 可直接后台exec独立新会话，用户已允许后台派单，不等手机可见；不重启桌面/app-server，不改sqlite。先核同阶段锁/PID防重。
- HEADER_OK起90分钟收口；最多一轮全稿生成+一轮排版修正，不无限美化。到点交已完成全稿或准确标未完成源页/缺口，留BRIEF交接；未覆盖71源页不能PASS，不能用空白占位凑完整。禁止偷偷开第二轮或续长会话。
- 音频转写不应被PPT启动抢占到失效，避免同时吃满CPU/内存；必要时按两个阶段各自runner顺序安排重负载，不能杀任务。

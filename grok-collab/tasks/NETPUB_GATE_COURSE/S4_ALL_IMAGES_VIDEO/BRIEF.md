# S4：全图替换、删路线页并制作临时女声字幕视频
owner Jarvis；hop=1；用户授权 t1224u，2026-11-21 18:53 Asia/Shanghai。当前工作是已批准的既有PPT编辑及视频生产，不新增课件内容或重写结构。只读AGENTS§6/本项目入口/本BRIEF与必要输入，不读TASK全历史。
输入：最新R6 PPT/讲稿JSON/映射、R6十三页截图实图对照及对应已找到候选、既有Serena声音与音轨。先核输入SHA记HEADER；保留旧版。新建本阶段目录 S4_ALL_IMAGES_VIDEO，锁含state/PID/heartbeat、会话、开始截止、hop。只在现有课件thread单次queue继续。沿该会话实际6.2-astra/max/default，不priority；核实际HEADER，不静默换型号。阶段约90分钟，自HEADER_OK算；按已授权顺序先PPT合并机器门通过再视频，若90分钟内不及全部完成，先保存并如实写剩余，不偷续第二轮。
交付与步骤：1) 以R6保留当前腾讯封面，删除第二页『全课路线』，其余顺序及法律正文/数表/结论不变。2) 将本会话最新找到并列在R6实图对照中的图片全部落实到对应课件页，不再只是对照展示；包含此前例外的商店页，最新用户『全部替换』已覆盖旧保留限制。不需要重新搜图。多候选按同页说明选最贴合讲解对象者，必要时成对，禁止机械堆满；记录每页旧/新图片来源路径与SHA、采用项及剩余问题。若最新候选仍有明确机制/事实冲突，局部保留并写ASK，不编造游戏事实；不因仅非同帧就再找用户复审已批准图片。不擅自替换模板装饰/商标等非截图。3) 另存R7全图替换删路线页版PPT、同步备注/讲稿JSON/页码映射；以真实页数为准预计24页；仅删除路线页对应讲稿，指图描述可小幅匹配，实质讲稿不重写；封面配音沿已有确认，不自行加长。实渲检查所有被换图页及首尾，无丢图、拉伸、遮挡、页码或备注错位。PPT门未过不出视频。4) 通过后本阶段已授权直接制作该版全片临时女声配音+中文字幕，沿用户已确认 Qwen3-TTS CustomVoice Serena，不退Tingting，不克隆用户声音，不收费。复用仍匹配的现有Serena音轨，不匹配才补合成；仅spoken_script入音，不读备注标记。删除路线页后重算完整时间线/翻页/字幕，不能用旧25页画面只改编号。保留『标着价格』轻声识别问题的试听检查，字幕按原讲稿正确文字。输出手机可播放 H.264/AAC MP4、SRT、60–90秒试看、页级时间线与配音清单。用ffprobe/字幕时间线/音画时长与最终页覆盖核验，明确未能人工试听之处。
验收：STATUS中文UTF-8含HEADER/模型/推理/速度是否回显/开始截止/会话/PID/当前一步下一步软注。EXIT_S4_ALL_IMAGES_VIDEO.json含result/session/stage/evidence各项check,path,sha256，runner重算存在SHA新鲜性及与STATUS一致；未结ASK不得写PASS。PPT子门单独记录后才转视频。旧R6及更旧稿、完整v0.4/所有旧预览不覆盖；不发飞书、不上传发布、不付费，不改仓库/中央规则。完成副本放Mac Downloads/NETPUB_GATE_COURSE，不覆盖旧名。完成通知派活岗一次，未接通通知则父端唯一截止核收；禁止周期查询和在会话里sleep轮询。到截止未完保存停报，不偷重启。

## 本次核实输入（2026-11-21 18:54 Asia/Shanghai）
工程根目录：/Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE
唯一课件会话：01a1f93a-fb4d-7b01-9e89-135064811b77
以下相对工程根目录：
- S3_VIDEO_PREVIEW_R3/博几率问题把关要点_独立稿_模板封面版R6.pptx；75436958字节；SHA256 0b345e666ecc9da86161362638fed0743cf5526b127d8652c5390b0cfa0f08a8
- S3_VIDEO_PREVIEW_R3/第三章_逐页讲稿_R6.json；105773字节；SHA256 20d8710a62a41bbc3970e919be27391d545255d5f2ebb60dc385cd2a8ca06efa
- S3_VIDEO_PREVIEW_R3/第三章_内容映射清单_R6.md；4074字节；SHA256 0cffbb95f7cc1126b1a9871a8dcfd35373d3887808c6c405b52cbabfe453b070
- S3_VIDEO_PREVIEW_R3/13页截图实图对照_R6/逐页实图对照.html；SHA256 fc95a8c21bdeb66a1ea4300a4cddfb2c86491089134da2f05e6dec2bbe130d5c
- S3_VIDEO_PREVIEW_R3/13页截图实图对照_R6/13页截图实图对照.pdf；SHA256 1d64509655d1e0cfc8228669c0dd55f9b8e1e5c0da52583f21058e8d89ea0c38
- S3_VIDEO_PREVIEW_R3/13页截图实图对照_R6/图像来源与核验.json；SHA256 5b8792cfaeadacefec6b742459141bc76d3b7d03f6db25d1537061691587e146；对应该目录资产，13页21候选，不是旧15候选清单。
- S3_VIDEO_PREVIEW_R3/EXIT_S3A_IMAGES_ORDER.json；SHA256 63a24f83d424254272f2e0bafb14711178ac915e24d3dde577b0cf62a5db5e7d；R6 PASS。
既有Serena声音和音轨入口：S2_VIDEO_PREVIEW/截图与配音复审/复审记录.md、复审验收.json、讲课女声_逐页时间线.json、逐页音轨/；核对匹配后复用，不退回Tingting。
本机当前有效全局规则入口 /Users/zhaohaoyang/.codex/AGENTS.md，当前文件未设§6编号；按其中任务范围与授权、探索验证与收尾、工具与并行等本任务相关条款执行，不改中央规则。S1_CH3_NOTES/START_HERE.md是历史阶段入口，其新会话/不制作限制不适用于本次用户明确批准的S4。
核查时S3/S4均无阶段活锁，原PID38050退出；根S0历史锁不动。R6存在PowerPoint ~$占用文件，不接管或打断用户应用，只读取原稿并另存R7。

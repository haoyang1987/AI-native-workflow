# S3A：已审图片与原版页序合并
- owner Jarvis；hop=1；2026-11-21 16:42 Asia/Shanghai。
- 用户t1218u授权图片替换和顺序一起进行；t1219u明确沿现有任务继续，逐页对照候选图全部可替换。沿用户指认课件可见会话01a1f93a-fb4d-7b01-9e89-135064811b77接续，覆盖旧BRIEF必须新开限制。不exec，不碰其他会话，不打断活任务。
- 工程 /Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE。
- 当前一步只合并PPT、讲稿页码和图片映射，实渲验收；下一阶段才制作视频。档位6.2 sol/max/default，不开priority；HEADER实际核实，不静默降级。90分钟自HEADER_OK收口。
- 只读中央规则AGENTS §6、START/TRIAL相关段及本BRIEF；不读TASK历史或无关研究。

## 输入
先将box以下文件传入工程S1_CH3_NOTES/inputs/，不覆盖旧件：
- 博几率问题把关要点_独立稿_讲稿合并版R3.pptx，SHA256 fef384c557cd927ad3a32dc70c2103287f66e73660ffb3b287ab531c8e47bb5c。
- 第三章_逐页讲稿_R3.json，SHA256 2b38a33f724fec4f7b9e6ff3641a230e7456523cb3ec63bf22e00bdee438aa4b。
- 第三章_内容映射清单_R3.md，传入后核SHA留证。
已审PDF S2_VIDEO_PREVIEW/截图与配音复审/课件原图与候选截图_逐页对照.pdf，SHA256 e4cc1394cf959e7ab881c7987d8cd87393798e51de2ca3e0e7e50d6051f83997。
候选清单 S2_VIDEO_PREVIEW/evidence/截图候选核验.json，SHA256 b68797488f198167a265fc58d740d7ef22240192805f6b66a9fca4c263e2b955。
15份候选在 S2_VIDEO_PREVIEW/截图与配音复审/对照素材/。

## 范围与冻结项
24页R3为顺序底座；新首页源37正文“虚拟资产转移与游戏币回流”，去后加标题页，不恢复源36隔页，其他顺序保持。旧R2页→新页：2→1、10→9、13→12、17→16、18→17、20→19、21→20、22→21、23→22；候选P编号仍是旧页。
本轮落实除「立即刷新商店」外的已审页替换；多候选页按讲解对象自主采用整图/配对/局部，形成图片对象级落图清单，采用/不采用原因完整记录，不机械塞满。不再找图或重复审图。部分为类似机制/其他界面，不伪称同帧高清。
t1220u（2026-11-21 16:44 Asia/Shanghai）：旧R2第18页（新第17页）「立即刷新商店」的现有候选找得不好，本轮一律不替换该页，保留原卡片货架图（含P18_候选1.jpg与P18_候选2.gif均不采用）。不要把一念逍遥天机阁列表式商品图替入。该页缺口记入STATUS/映射，留给下一轮再找更接近原卡片货架布局的图；本阶段不得开新一轮搜图。
法律正文、数表、结论与待核口径不变。讲稿不重写，仅可同步页码和不改实质的指图描述，记录差异；新图与关键事实冲突不能化解则ASK，不编造。保留旧图片证据。
另存R4图片合并PPT、对应讲稿JSON、映射。完整v0.4、R2/R3和S2成片均不覆盖。实渲目标9页及首尾页，页脚1–24、备注对应，无缺图/拉伸/遮挡关键按钮。

## 下一阶段基线（本轮不启动）
以合并稿重出24页视频、SRT、60–90秒试看，沿最新Qwen3-TTS CustomVoice Serena讲课女声，不退回Tingting，不克隆用户。可复用匹配旧P02–P25音轨，但须重算24页时间线、翻页与字幕。仅spoken_script朗读；旧18页“标着价格”试听提示保留。正式版等本人录音。

## 收口与停止
只写S3_VIDEO_PREVIEW_R3/；锁用本目录RUNNING.lock，state/PID/heartbeat齐全，活锁不重复，根S0锁不清。STATUS含实际HEADER、会话、档位、PID、开始/截止（Asia/Shanghai）；速度未回显如实写。EXIT_S3A_IMAGES_ORDER.json含result/session/stage/evidence(check,path,sha256)，runner校SHA、存在、新鲜与STATUS一致，未结ASK不PASS；父端抽查。不上传发布、不发飞书、不计费、不改中央规则/repo，不碰市场thread 01a07190-b4f6-77d1-8dae-fec4f1f4e7c0。输入不符、活任务重复、事实冲突、到点未完均保存并停止报告。

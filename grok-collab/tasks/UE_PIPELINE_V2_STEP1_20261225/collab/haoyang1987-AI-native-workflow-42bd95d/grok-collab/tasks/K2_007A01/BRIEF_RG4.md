# BRIEF · K2_007A01 RG4（26s至片尾尸潮受击/推进因果修改）
- 日期：2026-11-23 Asia/Shanghai；owner=Jarvis；hop=1；已准备未开工。执行机=公司PC（Cursor标签 BJQJPC-0853，现场名 WIN-GBFB1H6D049）。启动须父端在006宿主确认后安排；本轮不启Codex/runner、不上锁、不建例程。
- 档位：gpt-6.2-astra / ultra / default，priority禁开。含视觉判断与因果返工，非纯重渲。HEADER须现场核验模型与推理强度，不匹配即停，无静默回退；default由启动参数确认。
- 截止：HEADER_OK起90分钟；仅一个RG4阶段、一个约90分钟/约150调用新会话；FAIL/ASK不自动重开。不续旧会话，尤其01a1f1ad-d647-76c0-8e51-7bcd72cb1f9f。长活由runner一次跑完再唤醒，不轮询。父端据HEADER建一次截止核收。
- 新W=`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg4`。必须新隔离副本，禁止覆盖RG3及历史PASS产物。
## 目标一句话
只修26秒后尸潮受击/推进因果：英雄命中消灭前排、前沿因此后移，后排持续向英雄推进，不得整群向后平移；出26s至片尾灰模H.264与对照证据，止于G5。
## 当前版本与输入锁
- TASK主本`/workspace/tasks/K2_007A01/TASK.md`。只读AGENTS §6、K2、本BRIEF、skill `codex-dispatch`与`blender-greybox-delivery`；不读TASK全历史。完整输入表见同目录`INPUT_LOCKS_RG4.json`，开工复制为`W\INPUT_LOCKS_RG4.json`并重核，不符ASK停。
- 权威RG3（只读）`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg3`。工作副本现场重核=96adceda99eb0040d872922494cd3598e94bfc32e6e3d7fb9626bacadba08b48；成片=6b82433e9657af6ef0b179dca0fe8d8c8447026b428706000cc4688d439f1cca。box证据`/workspace/tasks/K2_007A01/greybox_rg3/`。RG3官方PASS保留，但不视为视觉定稿。
- 唯一起点：上述RG3工作副本。复制到新W为`work\K2_007A01_rerender_rg4.blend`，先核复制SHA再改；不得从L4/RG2重搭，不得回写RG3。
- 母版assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；CONFIG无仍不得自行改数值。参考片=2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f。
- 沿用计划锁值：camera_plan=29854b7c7bc6cfa819f0b6cd2f28c5bf534ee96e55b2b51822db16b4dd8ce0a1；squad_timeline_26-end=44517bdbe3dc9c7577d4b5c0268cdfd82cec71ee7959e82e26a856eedc17b202；boss_cta_plan=54d19c2e59ab10201071636c4f9ddab20796ed40ccf59fe1561fc37476670941。规则主本AGENTS=9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6；K2=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505。不改规则/仓库。
- 全片1525帧/30fps/720×900，视频流排他终点50.833333333s，不拿容器时长定长度。
## 冻结项与禁改项
- 已通过0–26s只读不改。保留现布局/机位/事件边界/镜头衔接与结尾。r1/r2官方FAIL与r3/RG3官方PASS历史保留，不得改写或覆盖。母版不回写。
- 所有Blender仅Codex做。9876为与006共享的单例端口：有无关owner或父端未确认006宿主占用则ASK停；不杀共享端口或他任务进程，只清理自己W及本会话PID。独立后台宿主须父端确认，不得自开。
- 不重设计站位/镜头/走位，不改人数/事件边界/规格/切镜。需越界冻结配置/机位/数值必须ASK，写明改前值、改后值与理由，不自批、不私降/加严验收门。
- 纯灰无ImageTexture；UI/FX/失败面板/Logo/徽标仅灰模锚点。不上正式皮、不上色、不调Seedance、不自动拼整片、不上传/提交/发布。
## 帧范围与实现
- 仅781–1525（含两端），745帧=24.833333333s，30fps、720×900，H.264/yuv420p无音轨，须手机可播。time=(frame-1)/30，PTS从0起。不重复780、不生成1526。
- S07=781–960；S08=961–1140；S09=1141–1400；S10=1401–1525。1454末战场帧，1455/48.466667s切宣传棚；无新增切镜。末样本1525/50.800s，排他终点50.833333333s。
- 26s/781帧同一PERSP相机`K2_L3_纵向连续透视`：location=[13.609999656677246,29.399999618530273,8.979999542236328]，rotation_euler_rad=[0.7853982448577881,3.893860878179112e-08,1.5707964897155762]，lens=31.799999237060547；衔接差0。
- 人数7→5→2→0；脚圈扣减1083/1175/1393；倒地可见1089/1181/1401，按squad_timeline。Boss动作、回血、末击、失败、宣传CTA依boss_cta_plan。
- 只改26s后尸潮受击/推进因果：英雄命中消灭前排，前沿因前排消失而后移；后排持续向英雄推进。禁止整群向后平移或“所有怪物一起往后走”。不得把后排停压当解法。
## 硬门与验收
### 交付合格标准
- `out\K2_007A01_v0_rg4_S07-S10.mp4`：745帧/24.833333333s/30fps/720×900/H.264/无音轨，手机可播；ffprobe实测。
- 全745帧胶囊对墙/门/家具BVH：`qa\K2_007A01_rg4_collision_summary.json`及逐帧CSV，hits=0，horde_wall_hits=0，报最小余量。原碰撞门必须回归，但不能只证碰墙门就当视觉改好。
- 新版本检测必须同时有：①前排消灭事件可视证据；②后排持续向英雄推进的可视证据；③逐帧/对象统计。写入`qa\horde_front_elim_events.json`、`qa\horde_rear_advance_stats.json`及与RG3同刻对照图。缺任一项不得PASS。
- S07–S10每镜俯视动线图+总览；每镜参考同刻vs灰模并排图、镜头参数与偏差，并与RG3同刻对照，足以看出因果修改。
- G5：`qa\greybox_review.json`静音/小屏/关键帧联系表三项；`qa\g5_playback.json`可见ffplay静音1.0x全段不跳播、墙钟≥745/30秒；环境拒绝写FAIL。
### 必须检查项
- `qa\base_sha_before.json`/`after.json`、`src_copy_sha_before.json`、输入前后锁；母版前后SHA必须仍为上列锁值。`qa\ffprobe.json`、`camera_vs_l4.json`（781衔接差0、PERSP、唯一1455切镜）、`squad_vs_l4.json`、`boss_cta_vs_l4.json`。
- 碰撞回归与因果统计均入EXIT evidence；mtime晚于本会话开始。RG3及历史PASS只读。
- `STATUS.md`简体UTF-8，含当前一步/下一步/软注，产物路径与全长SHA、规格、各门数值、failures；事实/假设/待验证分开；回读无乱码。
- `EXIT_RG4.json`：result、真实session、stage=RG4、母版前后SHA、evidence{check,path,sha256}。runner机器校验文件存在、SHA重算一致、路径/SHA与STATUS一致、mtime新鲜。未结ASK不得PASS。
- Codex生成`_runner\validate_rg4.ps1`，映射既有门+因果可视门；不得改中央runner或输入规则。runner收尾独立执行validator；缺validator或任一门未过必FAIL。
### 可选改进项
无新增强制项；材质微差不在本阶段返工，未知如实软注。
### 谁能决定
Codex仅在BRIEF内实现；需改布局/机位/数值/时长/验收或真正缺口则ASK停，附前后值与理由。Jarvis抽查SHA及STATUS，不自动放行拼片。启动权在父端。
## 浩洋最新原话
- 2026-11-23 10:01 Asia/Shanghai，本私聊 t1233u（回复006/007现状）：「这两个继续吧」。007范围：恢复修改26s后尸潮表现；0–26s已通过不改。
- 2026-11-19 13:45 Asia/Shanghai，t1131u 审RG3成片：「怪物退是因为英雄攻击消灭了前排的怪物，而不是所有怪物都往后走的感觉」。
- 仍生效但不扩大：11-19 10:34「按现版开始成片」只覆盖当时RG3；11-13「007 全片过」不授权改0–26s。
## 当前一步 / 下一步 / 已知软注
- 当前一步：已由 Jarvis 于 2026-11-23 13:29 Asia/Shanghai 截止核收，官方技术门 PASS（非视觉定稿）。EXIT/STATUS/validation/runner_gate 与成片已拷回 /workspace/tasks/K2_007A01/greybox_rg4/。session=01a20688-f8bb-7e63-8143-ce2cf7198d00 已结束，不续。
- 下一步：交浩洋本私聊审看成片因果；不自动开 RG5，不拼片、不上色、不调Seedance。006 由父端按 11:55 批准接续 r14，本岗不派 006。
- 软注：31.8mm为反推非真实内参；C18无走路action，不谎称骨骼走路。RG3已记遮挡、路缘残留、小字偏淡、S07横道/S09间距/宣传首帧动感，非本因果证据不得视为已解决。

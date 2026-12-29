# BRIEF · K2_007A01 RG3（L4 r3现版26s至片尾灰模）
- 日期：2026-11-19 Asia/Shanghai；hop=1；代表Jarvis派活；公司PC BJQJPC-0853 Codex执行。
- 档位：gpt-6.2-astra / ultra / default，priority禁开。现场可用models_cache已核该slug含ultra。动态实现与G5视觉判断非纯重渲；HEADER不匹配就停，无静默回退。
- 截止：HEADER_OK起90分钟（Asia/Shanghai）；仅此一个RG3阶段、一个约90分钟/约150调用会话；FAIL/ASK不自动重开。子代理不建例程，父端据HEADER建一次截止核收；不轮询EXIT、不外发。
- 新W=`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg3`。必须新session，不resume任何旧会话，尤其01a1ef50-7cfa-7a03-9b21-dcdeaae97984。
## 目标一句话
从已批准L4 r3工作副本沿用布局、镜头、人数、事件，出26s到片尾S07–S10灰模H.264及现行证据，止于G5；不自动拼整片。
## 当前版本与输入锁
- TASK主本`/workspace/tasks/K2_007A01/TASK.md`；PC TASK仅启动快照，不读长历史；只读BRIEF、AGENTS §6、K2规则、本流程两skill。
- 完整输入路径和全长SHA在`W\INPUT_LOCKS_RG3.json`，sha256=32fd7f1325d247e2081825c25172dacaf85537e6bc635c9f2741f437fcb84702。开工前/收尾后全量重核只读输入；任一不符ASK停，记录before/after。
- 唯一起点：`C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3\work\K2_007A01_layout_l4_r3.blend`，现场重核=1027834c53a5ba7c5d2ae64a6d74bf83c9d2ceedb84f0bb31b034f63cca0fcb1（r3沿用r2）。复制work及依赖到新W，命名`work\K2_007A01_rerender_rg3.blend`，先核复制SHA再改；不得从RG2重搭。
- 母版assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；灰模阶段CONFIG无，不等于可自行改数值。
- L4 r3上游qa：camera_plan 29854b7c7bc6cfa819f0b6cd2f28c5bf534ee96e55b2b51822db16b4dd8ce0a1；squad_timeline_26-end 44517bdbe3dc9c7577d4b5c0268cdfd82cec71ee7959e82e26a856eedc17b202；boss_cta_plan 54d19c2e59ab10201071636c4f9ddab20796ed40ccf59fe1561fc37476670941。
- 参考片=2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f；全片1525帧/30fps/720×900，视频流排他终点50.833333333s，不拿容器50.943s定长度。
- 规则主本`/workspace/tasks/_rules/`及所需快照SHA见`W\RULES_SHA.json`；只读AGENTS §6、K2、TRIAL有关节，不改在途制度或规则。结束可清本W快照，不动主本。
- 流程skill：`_rules\skills\codex-dispatch.md`、`blender-greybox-delivery.md`。RG2 BRIEF/validator实现模板在`ref\templates`，只作资料，不沿用旧阶段数值。
## 冻结项与禁改项
- 当前“等布局批准”已解除；r1/r2官方FAIL与r3 PASS历史保留。0–26s、L2/L3/RG1/RG2/greybox_full/stitch及旧布局树只读；母版不回写；006 waiting_ask不解除、不接管。
- 所有Blender操作仅Codex做，含启动host、编辑、渲染。先查现有C18引用资产和动画，再在新W实现。派活方不启动Blender；`_mcp`是本W模板，由Codex调用；9876有无关owner则ASK停，不杀共享端口或他任务进程，只清理自己W及确认本会话PID。
- 不重设计站位/镜头/走位、不改人数/事件/规格。需改布局/数值或真正缺口写ASK退出，不私降/加严验收门，不拿静帧PASS顶替动态检查。
- 纯灰无ImageTexture；UI/FX/失败面板/Logo/商店徽标仅灰模锚点。不上正式皮、不上色、不调Seedance、不拼整片、不上传/提交/发布/对外发消息。
## 帧范围与实现
- 仅场景帧781–1525（含两端），745帧=24.833333333s，30fps、720×900，H.264/yuv420p无音轨。全局time=(frame-1)/30，输出PTS从0开始。前段1–780共780帧；不重复780、不生成1526。
- S07=781–960；S08=961–1140；S09=1141–1400；S10=1401–1525。1454末战场帧，1455/48.466667s切宣传棚；其余无新增切镜。camera_plan的50.833333s是排他终点，末样本1525/50.800s，不外插一帧。
- 26s/781帧同一PERSP相机`K2_L3_纵向连续透视`：location=[13.609999656677246,29.399999618530273,8.979999542236328]，rotation_euler_rad=[0.7853982448577881,3.893860878179112e-08,1.5707964897155762]，lens=31.799999237060547；衔接差值0。
- 人数7→5→2→0；脚圈扣减帧1083/1175/1393；倒地可见帧1089/1181/1401，成员及隐藏按squad_timeline。Boss四动作组、回血轮廓、末击、失败、宣传CTA依boss_cta_plan，不另造官方技能或永久变异事实。
- 能沿用已有动画就沿用，只补齐已批准事件的动态实现及灰模可读性，不变更冻结值。既有软注不能冒充已解决。
## 硬门与验收（沿现行）
### 交付合格标准
- `out\K2_007A01_v0_rg3_S07-S10.mp4`：上述745帧/24.833333333s/30fps/720×900/H.264/无音轨；ffprobe实测，不凭渲染设置。
- 全745帧胶囊对墙/门/家具BVH最近距离：`qa\K2_007A01_rg3_collision_summary.json`及逐帧CSV，hits=0；报最小余量actor/obstacle/帧，隐藏或切墙具名；尸潮horde_wall_hits=0。不能拿静帧记录顶替。
- S07–S10每镜俯视动线图（墙、门洞、路径、起止点）+总览；每镜参考同刻vs灰模并排图、镜头参数表、偏差。
- G5：`qa\greybox_review.json`静音/小屏/关键帧联系表三项；`qa\g5_playback.json`可见ffplay静音1.0x全段不跳播、墙钟≥745/30秒；环境拒绝写FAIL，不拿解码或连帧图冒充。
### 必须检查项
- `qa\base_sha_before.json`/`after.json`、`src_copy_sha_before.json`、输入前后锁检查；`qa\ffprobe.json`、`camera_vs_l4.json`（781衔接差0、PERSP、唯一1455切镜）、`squad_vs_l4.json`（逐帧人数事件）、`boss_cta_vs_l4.json`。
- 两份参考测量及需入evidence的沿用计划，在本会话按字节重写到W\qa，内容SHA仍等锁值、mtime晚于SESSION_RG3_START；不得touch或保留旧mtime蒙混，旧源只读。
- `STATUS.md`简体UTF-8，产物路径和全长SHA、规格、各门数值、failures；事实/假设/待验证分开，回读中文无乱码；新工作副本和每项PASS证据进入EXIT evidence。
- `EXIT_RG3.json`：result PASS|FAIL、真实session、stage RG3、母版前后SHA、evidence列表{check,path,sha256}；无未结ASK方可PASS；每项存在、SHA重算一致、mtime晚于会话开始。
- Codex先基于`ref\templates\validate_exit_RG2.ps1`生成本任务`_runner\validate_rg3.ps1`；严格映射以上既有门：745帧、26s接缝、批准1455切镜、人数/事件；不得改原模板/runner/gate wrapper/锁文件或输入规则。runner收尾独立执行validator，再复验evidence；缺validator、缺门或任一未过必改FAIL，并备份原EXIT。
### 可选改进项
无新增强制项；窗灯/描边/材质微差不在灰模返工，未知如实软注，不改冻结数值。
### 谁能决定
Codex仅能在BRIEF内实现；需改布局/数值/时长/验收或真正缺口ASK停报父端；浩洋另批才续。Jarvis抽查SHA及STATUS，不逐条重审、不自动放行下一阶段。
## 浩洋最新原话
2026-11-19 10:34 Asia/Shanghai，本私聊回答选择卡t1128s4823：「按现版开始成片」。仅本RG3灰模阶段，不含Seedance/上色/发布/拼片/修改0–26s或006。
## 当前一步 / 下一步 / 已知软注
- 当前一步：执行中，HEADER_OK=2026-11-19 10:42:03 Asia/Shanghai，session=01a1f1ad-d647-76c0-8e51-7bcd72cb1f9f；截止12:12:03 Asia/Shanghai。PC启动快照不回写。按既定核锁/复制r3→动态→渲染/逐帧检查→G5→EXIT，不另派续会话。
- 下一步：runner验证后记NOTIFY_PENDING，不发网络通知；父端一次截止核收，只回Jarvis；FAIL/ASK不自动重开，不拼片或发浩洋。
- 软注：31.8mm等为可行反推非真实内参；C18上游无走路action，位移+起伏不谎称骨骼走路；门板可短暂遮挡、路缘残留、UI文字偏淡；净空为算法保守下界；不确定如实待验证。

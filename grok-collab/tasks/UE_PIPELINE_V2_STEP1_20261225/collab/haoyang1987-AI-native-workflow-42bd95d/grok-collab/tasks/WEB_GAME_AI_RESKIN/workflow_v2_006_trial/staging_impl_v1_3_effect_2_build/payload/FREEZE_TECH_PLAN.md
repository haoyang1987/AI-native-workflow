# 006 工作流 v2 技术说明冻结登记（当前：v1.2 + v1.3 增补）

登记时间：2026-11-28 21:58（Asia/Shanghai）
登记人：Jarvis（官方 `EXIT_TECH_PLAN_v1_3.json` 为 PASS。父端复算 EXIT、候选增补稿、资产盘点、现网 v1.2 技术说明与上一版冻结登记字节后核冻。写稿完成不等于已冻结；核冻不等于能玩或可交实拖。）

上一版 v1.2 登记保留在 `FREEZE_TECH_PLAN.md.bak_v1.2`（SHA256 `7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9`，7013 字节）。v1.1 / v1.0 对照备份路径不变。**v1.2 技术说明正文 `TECH_PLAN.md` 字节未改**，v1.3 作为增补与它配套阅读，不替换、不改写 v1.2 正文。实现须同时认本文件里的当前路径与 SHA256。

本轮依据：已核效果目标 `EFFECT_GOALS_v1_3.md`，以及 Jarvis 21:36 三项拍板 `EFFECT_GOALS_v1_3_DECISIONS.md`。创意方案第九章建议改值仍不得写入实现契约。

## 当前冻结对象

不得改下列文件字节。实现会话只认这里的路径与 SHA256。

| 文件 | 盒上路径 | SHA256 |
| --- | --- | --- |
| 技术说明 v1.2（正文未改） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN.md` | `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节） |
| 技术说明增补 v1.3 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN_v1_3.md` | `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201 字节） |
| v1.3 资产实盘 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/K2_ASSETS_RAW_INVENTORY_v1_3.md` | `9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf`（2192 字节） |
| 效果目标 v1.3 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/EFFECT_GOALS_v1_3.md` | `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7`（14960 字节） |
| 三项拍板 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/EFFECT_GOALS_v1_3_DECISIONS.md` | `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14`（1775 字节） |
| 创意方案 v1（效果目标；第九章两项仍只作观察） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/CREATIVE_PLAN.md` | `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f` |
| 已冻 CONFIG 快照 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/inputs/CONFIG_APPROVED_SNAPSHOT.json` | `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e` |
| 冻结 v1.2 登记对照备份 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/FREEZE_TECH_PLAN.md.bak_v1.2` | `7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9`（7013 字节） |
| 冻结 v1.1 对照备份 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN.md.bak_freeze_v1_1` | `e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646`（31105 字节） |
| 冻结 v1.0 对照备份 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN.md.bak_freeze_v1` | `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630`（21745 字节） |

写稿会话：`01a22267-cf2f-7252-b9ba-0b8edfdecee5`（实现不得 resume 此会话，也不得 resume 写稿 `01a21d0f`、失败实现 `01a21db6` / `01a21fac`、修订 `01a21e20` / `01a220d8`、实现 v1.2 hop1 `01a22165`、hop2 `01a2216d`、hop3 `01a221c5-9595-71e1-b190-5009f74b976e`）
工作目录：`C:\Users\Administrator\codex-runs\006_workflow_v2_techplan_v1_3`
HEADER：2026-11-28 21:46:02 Asia/Shanghai，`gpt-6.2-astra` / `ultra` / `default`，`priority_open=false`，sandbox `workspace-write`。官方 EXIT 2026-11-28 21:53:42，result=PASS，无未结 ASK，SHA256 `75c9d108686056e88583748494ba9a9b098f114fe25d906bdf4171f9ed46c9cb`（3629 字节），盒上 `write_techplan_v1_3/EXIT_TECH_PLAN_v1_3.json`。
候选增补稿（现已安装为现网 `TECH_PLAN_v1_3.md`，含文首「待 Jarvis 核冻」原句，冻结后不改其字节）SHA256 `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`。
BRIEF：盒上原件（未追加截止行）SHA256 `3336417060df7f0ddbdd2eda9cece0c63b9101c8dd0cfde140f38b43173f7653`（11606 字节）；工作目录副本（已追加截止行）SHA256 `abc02d1c55d07c83cc0a56901c1de719d7defcedf91a1d19229eaa9da274c452`（11690 字节）。EXIT 证据指向工作目录副本，父端已用 `BRIEF_WRITE_TECH_PLAN_v1_3.md.workdir_post_deadline` 复算一致，不视为改写会话原件。

## 本轮纳入冻结的增补（相对仍有效的 v1.2）

- **人带着链转**：行进方向与挥动转角分开；按住时从当前姿势累进连续转角，原地能转，边走边甩时脚点仍沿输入方向移动。髋带动躯干转向，支撑脚着地段留在原位。手臂 IK 贴到与模拟相同的唯一世界握点；关闭手臂修正后也应读得出人在转。
- **握把发力甩开、有牵引、有份量**：发力点在握把；球离身后握把略领先球，沿行进方向做功。传力沿用 v1.2 运动学握把、八段动态链和单个动态 CCD 球，由 Rapier 求解。转圈、甩链、砸墙只对标 006 原片；指定研发录屏只作观感与完成度最低条。不引入群岛工坊 HTML、移动城堡玩法或 16:9 编辑器壳。玩法仍为单球三档。
- **砸墙进房**：沿用已批双门（相对速度 ≥4 m/s，且同步正法向冲量合计 ≥1.15 Ns），技术方案不改门。用加强后的甩动砸开 `A-front` 实砖，再从同一破口走进 A 房。若加强甩动后实拖仍不能稳定砸开，先停报 Jarvis，不默改已批 CONFIG。
- **默认就是 K2 角色，建筑逐件落实**：英雄和三名幸存者必须接 v0.2 K2_SKIN。本趟实盘 `k2_assets_raw` 共 893 个文件；散装 93 个 FBX 均为角色/配件，0 个 GLB/glTF；未核出可直接进包的仓棚、牌楼、可破砖墙或铺地网格。能转进包的建筑逐件替换；缺网格部位保留冻结外壳，用与 K2 协调的正式材质覆盖，不现编资产、不为贴图改已冻尺度。不等建筑凑齐再交包，交包时分列实换模型、正式材质覆盖和剩余缺口。

## 仍不可改的尺度、经济账与门

与 v1.2 相同，增补未改这些契约：

- 墙顶与碰撞顶 2.40 m；完整石砖 0.561×0.362×0.420 m，6 皮。
- 仓棚顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m；门洞梁下净高 2.30 m、门净宽 3.00 m。
- 球 1/2/3 档半径 0.34 / 0.425 / 0.51 m，每档刚体总质量 2.80 kg；串联总有效约束长 2.16 m；英雄原缩放。
- 沿用 v1.2 布局坐标、43° 正交俯角与 `camera_width=10.8`。资产适配既有包络；效果确须动镜头或坐标时只列待拍板，涉及冻结数值由浩洋批。
- 经济账：每怪 6 币共 36 币，升球 10 / 12 币；全拆 36 砖，升棚 8 / 12 砖，容量 8 / 12 / 16。
- 砸墙速度门 4 m/s 与冲量门 1.15 Ns 不改。创意第九章两项仍只作观察。硬约束仍为 Three.js + Rapier，不以研发编辑器为底座。

## 实现门禁（由 Jarvis 控）

按浩洋 2026-11-28：不要因为不影响效果的细节问题终止流程；直接交可在 Chrome／Edge 实拖的正式包，不要只交截图或短录屏就停。v1.2 登记里的解析余量和避让关系仍作布局依据，但毫米级取证或其它不影响本次交包效果的细节，不得再拿来停流程。若加强甩动后仍不能稳定砸开可破坏墙，或必须动已冻尺度／经济账／双门，先停报 Jarvis，不得在实现里自批解冻或默改 CONFIG。

## 下一步

可玩素材另开**新的**实现会话，优先公司 PC。默认 6.2 sol max / default，禁 priority。禁止 resume 上述任一旧会话，包括本轮写稿会话。只带本冻结对象（v1.2 正文 + v1.3 增补及上表 SHA）、效果目标与三项拍板、已冻 CONFIG。不改仍冻结的尺度、经济账与双门。发现技术说明有错则停止实现、交回修订并重新冻结。本轮核冻不能写成能玩或可交实拖；实现完成后以可运行正式包交浩洋实拖。

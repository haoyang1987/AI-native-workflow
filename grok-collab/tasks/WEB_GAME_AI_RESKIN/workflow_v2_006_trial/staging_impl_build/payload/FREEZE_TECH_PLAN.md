# 006 工作流 v2 技术说明冻结登记

登记时间：2026-11-27 23:27（Asia/Shanghai）
登记人：Jarvis（内容核后冻结；不以 STATUS 自称 PASS 为据，也不把官方 EXIT 改写成 PASS）

## 冻结对象

不得改下列文件字节。实现会话只认这里的路径与 SHA256。

| 文件 | 盒上路径 | SHA256 |
| --- | --- | --- |
| 技术说明 v1.0 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN.md` | `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630`（21745 字节） |
| 创意方案 v1（效果目标；第九章两项仍只作观察） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/CREATIVE_PLAN.md` | `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f` |
| 已冻 CONFIG 快照 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/inputs/CONFIG_APPROVED_SNAPSHOT.json` | `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e` |

公司 PC 同源工作目录：`C:\Users\Administrator\codex-runs\006_workflow_v2_techplan`  
写稿会话：`01a21d0f-b664-7963-98d9-84c35a422a37`（实现不得 resume 此会话）  
HEADER：2026-11-27 20:51:42，`gpt-6.2-astra` / `ultra` / `default`。HEADER 文件 SHA256 `6ebdaf5888f2f67db469a8acf6d8a17b471dfea2c05f7ea407f3ca24c369470e`。

## 内容核（冻结依据）

已对照 v0.5 冻结尺度与创意约束抽查技术稿正文：

- 墙顶与碰撞顶 2.40 m；完整石砖 0.561×0.362×0.420 m，6 皮。
- 仓棚顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m。
- 球 1/2/3 档半径 0.34 / 0.425 / 0.51 m，每档刚体总质量 2.80 kg；串联总有效约束长 2.16 m；英雄原缩放。
- 经济账仍按已冻：每怪 6 币共 36 币，升球 10 / 12 币；全拆 36 砖，升棚 8 / 12 砖，容量 8 / 12 / 16。
- 创意第九章两项（牌楼梁顶造型余量、大球视觉重量感）未写入正文或契约，未见 0.25–0.35 m 上探、改质量或阻尼改值。
- 稿内可见工作流 §3.2 要求的导出名、主路径、布局坐标、碰撞、正交相机、1/60 累加器、按 tick 同核重播、皮肤分离、1080×1920 录屏与交接证据项。硬约束仍为 Three.js + Rapier，未把研发编辑器当底座。

## 官方 EXIT 的处理

官方 `EXIT_TECH_PLAN.json` SHA256 `0d4c651b64513f5817cb8992031955fe826f6905c58083190870fe35d5105385`，result 仍为 FAIL。7 条错误全是 `evidence_mtime_before_header`，对象均为 HEADER_OK 之前放入的依据文件（工作流、开工说明、创意方案、CONFIG 快照、运行键说明、量测、AGENTS §6 摘录）。这些是派工前输入，不是本阶段产出；该门不阻断本次冻结登记。

不要改这些依据文件的时间戳，不要重跑写稿来凑过门，不要改 `TECH_PLAN.md` 字节。校验脚本可稍后单独修（依据文件不应要求 mtime 晚于 HEADER），修完再验同一批文件即可，不是冻结或开实现的前提。

`STATUS_TECH_PLAN.md` 文首仍写「执行中」、后文自称 PASS，与官方 EXIT 不一致，不能当作冻结依据。

## 下一步

可玩素材另开**新的**实现会话（优先公司 PC；默认 6.2 sol max；禁止 resume 写稿会话）。只带本冻结技术说明（含 SHA）、创意方案里的「做成什么样」、已冻 CONFIG。不启 T-2，不出包，不改 v0.5 冻结数值。发现技术说明有错则停止实现、交回修订并重新冻结。

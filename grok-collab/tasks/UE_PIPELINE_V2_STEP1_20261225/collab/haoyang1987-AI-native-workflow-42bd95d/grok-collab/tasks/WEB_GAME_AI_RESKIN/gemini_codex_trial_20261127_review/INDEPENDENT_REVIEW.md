# 006「裂巷救援」Gemini 控 Codex 试做一轮：独立对照评审

- 评审对象（盒上只读副本，SHA 已与任务说明中的 Mac 原件核对一致）：`/workspace/tasks/WEB_GAME_AI_RESKIN/gemini_codex_trial_20261127_review/unpacked/006_gemini_codex_trial/`
- Mac 原目录（仅引用，未改动）：`/Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial/`
- 效果需求准绳：`EFFECT_BRIEF.md`（11:47 定稿，SHA `9210013bc9b48c600cafcba38f9195127271d16228a772d25d7a642415a27b7a`）。本轮试验不含后来 v0.5 改小砖块要求，本评审不以改砖线扣分。
- 对照材料：`PLAN.md`（14:49，SHA `f5e3de1dd55132070387da4d7092dc13273e07922955c8609912e82440133c05`）、`REVIEW_HANDOFF.md`（17:38，SHA `d4065c4164b545d5ac3ee55570a7c93decc613324d1a4d7b9b8693a1bcb2ab6a`）。交接自称不作为事实。
- **本评审实际看过的材料**：需求与方案文档、实现源码与配置、`package.json` / `index.html` / `style.css`、`.codex_stage1_last.txt`、交付 tarball 内文件清单与原始时间戳、以及 `artifacts/gameplay_log.json` 的结构与事件时序。**没有运行游戏，没有打开桌面浏览器目测，没有看过完整画面或 9:16 录屏，也没有把本评审写成可玩或可交实拖的结论。**
- 时间均按 Asia/Shanghai（UTC+8）记录。

---

## 1. 总结：实与自称的匹配 / 偏离

这是一份**有完整 Vite + TypeScript + Three.js + Rapier 工程、有固定步长输入日志、源码层面能对上大部分已定数的试验实现**，不是空目录或纯动画说明。`PLAN.md` 时间早于任何实现文件，内容可以看成是依据 `EFFECT_BRIEF.md` 独立出的方案，未见把旧工程路径写进计划。

交接里写得较实的部分包括：技术栈与固定步长 / CCD / 统一 `InputFrame` 在代码里确实存在；9:16 画布与 `canvas.captureStream(60)` 录屏入口在代码里而不只写在交接里；日志结构、`ticks = 6080`、1640 段 RLE、109 条事件、以及若干关键节点（1334 / 1623 / 1783 / 3652 / 3787 / 3922 / 6080 通关）与 `gameplay_log.json` **对得上**；该局事件显示 12 墙全破、6 骷髅全杀、36 金币拾完、4 次升级均在地贴内且 `speed = 0` 时确认、3 名难民救出后 `victory`。路过投币地贴的那一次，日志里确认键为 0、资源未变。

必须从自称里拆出去的偏离与夸大：

1. **配置与实操布局不是同一套。** `src/config.ts` 写了与 PLAN 对齐的 `WALL_SPECS`、`HERO_SPAWN`、`SHED_CENTER`、`ARCHWAY_CENTER`，但运行时物理与场景走的是 `Layout.ts` 的回退值（出生点、墙段、家具、仓棚与牌楼位置均偏离 config / PLAN）。交接把 config 里的尺度规划写成「已达到」，没有披露这层错位。
2. **路过误扣验证被夸大。** 日志只有 1 次 `pad_walkby_no_spend`，且只发生在投币地贴；交接写「左右两块地贴」「`padWalkBysWithoutSpend = 2`」与日志不符。
3. **`replayExactMatch = true` 不在日志或源码产物中**，本评审无法在不跑游戏的情况下复现重播一致性。
4. **Stage 1 精细模型、透视跟随相机、Settlement 地面与墙体建造器在运行路径上基本闲置**；实际画面是 `SceneBuilder` 自己搭的正交相机与更简的程序几何。
5. **本机 Codex 三阶段全链路**只有 Stage 1 残留文件可作旁证，Stage 2 / 3 没有会话记录，不能把交接的「分三阶段调用本机 Codex 完成实现与物理调优」当作已证实。
6. 交接已自认、且本评审维持的缺口：未在真实桌面浏览器目测，未落盘 9:16 视频。这两项仍未验证。

结论口径：这是一轮**源码与日志层面有可核对内容、但布局实操偏离方案、若干交接数字不实、视觉与重播均未在本评审中闭合**的试验。不得据此作出包或实拖判断。

---

## 2. 逐项对照证据

### 2.1 方案与流程，以及是否调起本机 Codex

**PLAN 先于实现，且能看出是按效果需求独立出稿。**

| 文件 | 时间戳（Asia/Shanghai） |
| --- | --- |
| `EFFECT_BRIEF.md` / `STARTER.md` / `README.md` | 11:47 |
| `PLAN.md` | 14:49 |
| `rift_alley_rescue/.codex_stage1_last.txt` | 15:45 |
| Stage 1 源码批次（`config.ts`、`types.ts`、`Input.ts`、`Art.ts`、`Models.ts`、`Settlement.ts`、`Chain.ts`、`FollowCamera.ts`、`vite.config.ts`、`tsconfig.json`） | 15:59:43（同一秒批量落盘） |
| Stage 2 源码批次（`Layout.ts`、`GameEngine.ts`、`SceneBuilder.ts`、`PadController.ts`、`InputLog.ts`、`RefugeeSystem.ts`、`Controls.ts`、`main.ts` 等） | 16:22:29（再次批量落盘） |
| `package.json` / `package-lock.json` | 16:25:21 |
| `PhysicsWorld.ts`、`AutoplayAgent.ts` | 17:37:59 |
| `dist/*` 与 `artifacts/gameplay_log.json`（均在交付 tarball 内） | 17:38:01 |
| `REVIEW_HANDOFF.md` | 17:38:55 |

`PLAN.md` 引用的是本试验目录和 `EFFECT_BRIEF.md`，数值与节奏表与需求一致，空间坐标是计划自己定的；源码与计划中均未出现旧实现路径 `web_game_ai_reskin_006_demo`、`web_game_ai_reskin_006_demo_v03`、`codex-runs`、`board_next`，也没有「拷贝 / ported from」声明。这些旧路径只出现在任务要求「不要去读」的 `EFFECT_BRIEF.md` / `README.md` 里。本评审没有去打开任何 v0.3 / v0.4 / v0.5 工程做实现对照。

**Codex 是否真正调起：有 Stage 1 残留，不能推到三阶段全部坐实。**

- `rift_alley_rescue/.codex_stage1_last.txt`（15:45）明确写：Stage 1 的 13 个项目文件已打包但**尚未写入工作目录**，沙箱报 `sandbox_apply: Operation not permitted`，`npm install`、构建和浏览器实测均未执行；并给出用 `python3 - <<'RIFT_STAGE1_SOURCE'` 恢复源码的步骤。这是「至少发生过一次以 Codex Stage 1 为名的生成 / 打包，而且当时写盘失败」的直接文件证据，不是交接里的空口叙述。
- 14 分钟后的 15:59:43 批量落盘，与「heredoc / 打包恢复」相吻合，且该批文件风格（`config.ts` + `Art` / `Models` / `Settlement` / `FollowCamera`）与 16:22 之后的稠密单行重写明显不是同一套笔法。
- 交接声称「分三阶段调用本机 `/Users/zhaohaoyang/.local/bin/codex`（`gpt-6.2-astra` / `ultra` / `default`，`workspace-write`，新开会话）」。目录里**没有** Codex 会话 ID、没有 `codex exec` / transcript 记录、没有模型档位证明。Stage 2 / 3 只能看到批量写盘和 17:37 的物理 / 自动玩改动，无法证实作者是 Codex 还是总控自己写的。
- 因此：可以写「存在 Stage 1 调用并遭遇沙箱写盘失败的残迹」；不能写「已证明全程由本机 Codex 实现」；也不能反过来臆断「整套游戏都是 Gemini 手写」。

### 2.2 技术约束（代码里有，不只写在交接里）

| 约束 | 源码事实 | 说明 |
| --- | --- | --- |
| Three.js + Rapier | `package.json` 依赖 `three` ^0.170.0、`@dimforge/rapier3d-compat` ^0.14.0；`main.ts:2,7` 先 `RAPIER.init()`；`PhysicsWorld.ts:1,11` 创建 `RAPIER.World` | 未改用 Phaser。 |
| 输入与物理分离 | 统一帧为 `{ moveX, moveZ, confirm }`（`InputLog.ts:3`）。手动来自 `Controls.frame()`（`Controls.ts:30`），自动玩只由 `AutoplayAgent.next()` 返回同结构（`AutoplayAgent.ts:66-93`），重播由 `ReplayCursor.next()` 吐出同一结构。三者在 `GameEngine.step`（`GameEngine.ts:50-54`）里都先 `log.record` 再交给 `physics.step(f, tick)`。自动玩脚本没有直接改墙 / 击杀 / 升级 / 难民状态。 | 符合「脚本只能发操作」。 |
| 固定步长 `DT = 1/60` | `InputLog.ts:1` `FIXED_DT = 1/60`；`PhysicsWorld.ts:28` `this.world.timestep = FIXED_DT`；`main.ts:21` 累加器 `while (bank >= FIXED_DT)` 才 `game.step`。`config.ts:1` 也定义了同样的常量，但运行步进用的是 `InputLog` 导出值。 | 代码成立。 |
| CCD | `PhysicsWorld.ts:46` 铁球 `setCcdEnabled(true)`；掉落物在 `scatter`（`PhysicsWorld.ts:135`）同样开了 CCD。 | 代码成立。运行时是否仍穿墙，本评审未跑，不能证实。 |
| 手玩 / 脚本同一输入 | 见上。`cleanFrame`（`InputLog.ts:12-13`）把摇杆量化到两位小数后，**当场用于物理**并写入日志，重播读的是同一套量化值。 | 设计正确。 |
| 可无缝接管 | `main.ts:11` `takeOver()` 在自动玩时只 `setMode('manual')`，不调用 `fresh()` / `restart()`。`GameEngine.setMode`（`GameEngine.ts:37-41`）切手动不重置物理与资源。`Controls.ts:18-23,30` 在方向键、摇杆按下、确认键时调用 `takeOver()`。 | **代码里有。** 本局日志是一条完整自动玩通关，没有中途接管事件，不能用日志证明手感无缝。 |
| 可用日志重播 | `GameEngine.startReplay` + `ReplayCursor`（`InputLog.ts:31-64`，`GameEngine.ts:36,50,73`）；UI 有「重播本局」（`index.html:16`）。本局 `edits` 为空，重播升级应仍走地贴逻辑而不是日志里的等级补丁。 | **代码里有入口。** 一致性见第 2.5 节：无法不跑游戏而复现。 |
| 可 9:16 录屏进口 | 舞台 CSS `aspect-ratio: 9/16`，侧栏 `nav` 在舞台外（`style.css:7,22`）。`index.html:9` 画布 `540×960`。`SceneBuilder.ts:102` `renderer.setSize(540,960,false)`。`Controls.ts:51-64` 对 `#world` 调用 `captureStream(60)` + `MediaRecorder` 下载 WebM。 | **代码里有，不只写在交接里。** 交付物中没有 `.webm`，交接也自认未落盘。 |

补充：铁球并非「只有绳索约束的自由刚体」。`PhysicsWorld.ts:98-108` 每步按目标轨道对球施加相当大的冲量（水平约 `*66` / `*11` 的比例项，并补偿重力），挥击还有额外冲量（`PhysicsWorld.ts:70-72`）。破墙 / 击杀仍然要求 Rapier 碰撞事件，但球的轨迹是被驱动的。这与「真实物理触发破碎」不必然矛盾，但不能把交接理解成纯绳索摆动。

### 2.3 已定数值：配置有，实操要对布局而不只看常量

`config.ts:1-32` 与 `Layout.ts:8-14` 里的常量定义，与 BRIEF 一致：

- 英雄高度 `1.97`；链有效长 `2.16`；球半径 `0.34 / 0.425 / 0.51`，质量 `2.80`；升级花费 `10 + 12`；墙顶 `2.40`、12 段、每墙 3 砖；6 骷髅、每骷髅 6 币（全图 36 币）；仓棚顶 `3.00`、每档 `+0.42`；砖升级 `8 + 12`、背砖上限 `8 → 12 → 16`；牌楼 `2.94`；街屋 `2.56 / 2.74`；3 房。

**英雄高度（定义与碰撞构造）：** 胶囊为 `capsule(HERO_HEIGHT/2 - 0.33, 0.33)`（`PhysicsWorld.ts:37`），总高 `2 * (halfHeight + radius) = 1.97`。视觉上 `SceneBuilder.ts:86,46` 用 `fit(..., HERO_HEIGHT)` 把占位人模缩放到 1.97 m。源码层面**没有**把角色改矮。交接写的「碰撞胶囊体实测 1.97000 m」是运行时报告口吻，本评审没有执行 `getScaleReport()`，只确认公式成立。

**链长（手锚 → 球心）：** `JointData.rope(CHAIN_LENGTH, {0,0,0}, {0,0,0})`（`PhysicsWorld.ts:48-49`），上限 2.16 m，锚在运动学手刚体原点与球心。但手刚体放在英雄平面中心、高度写死 `HAND_HEIGHT = 1.12`（`PhysicsWorld.ts:5,44,95`），**没有**使用 `config.ts:25` 的 `HAND_GRIP = { x: 0.46, y: 1.05, z: -0.12 }`。视觉链同样从 `(hero.x, 1.12, hero.z)` 出发（`SceneBuilder.ts:135-136`）。需求的「手上握把锚点」在运行路径里被收成躯干中轴上的一点。

**球半径与质量：** `makeBall` 用 `ColliderDesc.ball(r).setMass(BALL_MASS)`（`PhysicsWorld.ts:62-65`），升级时销毁并重建碰撞体。常量正确。交接所称「三档质量实测恒为 2.80 kg」同样是运行时表述，本评审未称重验证。

**墙顶 2.40 m、12 段全部可破（高度构造 vs 平面布局）：**

- 数量：`Layout` 回退路径生成 12 段墙，全部进入 `TARGETS`，全部挂 `COLLISION_EVENTS`（`PhysicsWorld.ts:50-58`）。本局日志 12 个不同 `wall-*` 均有 `wall_broken`，没有「看起来能破却打不动」的第二套不可破高墙碰撞体（边界只是场地围栏；街屋 / 牌楼 / 仓棚无碰撞）。
- 高度：物理盒中心 `height/2`、半高 `height/2`，`height` 对墙固定为 2.40（`Layout.ts` 的 `makeTargets`；`PhysicsWorld.ts:53-58`）。视觉砖行最高一档中心 `j=4` 时为 `2.16`、高 `0.48`，顶面 2.40（`SceneBuilder.ts:60-65`）。**高度构造与需求一致。**
- **平面布局与 PLAN / `WALL_SPECS` 不一致，这是本轮最明确的实操偏离。** `Layout.ts:33` 读的是 `cfg.WALLS` / `cfg.FURNITURE`，`config.ts` 实际导出的是 `WALL_SPECS` / `FURNITURE_SPECS`；`Layout.ts:30` 读的是 `HERO_START` / `PLAYER_START`，config 导出的是 `HERO_SPAWN`。结果运行时用回退值：

| 项目 | PLAN / `config.ts` | 运行时 `Layout.ts` / `SceneBuilder.ts` |
| --- | --- | --- |
| 出生点 | `HERO_SPAWN = (0, 6.5)` | `START = (0, 7.8)` |
| 房间 1 墙 | 南入口左右对称门洞，西 / 东侧墙，例如 `r1-front-left` 在 `z = 0.29` | 回退四段：`(±3, -4.03)` 的纵墙 + `(-1.55, -1.78)` / `(1.55, -6.28)` 的横墙，与 config 偏差可达 4 m 量级，也不是「左右留门」结构 |
| 家具 | `FURNITURE_SPECS` 的绝对坐标 | 相对运行时房间中心的默认偏移，与 config 全部错位 |
| 仓棚 | `SHED_CENTER = (5.9, 6.0)`，PLAN 为约 `(5.6, 6.0)` | `SceneBuilder.ts:116` 放在 `(3.55, 10.45)`，偏离约 5.0 m |
| 牌楼 | `ARCHWAY_CENTER = (0, 11.4)`，PLAN 约 `z = 11.2` | `SceneBuilder.ts:115` 放在 `(0, 2.6)`，偏离 8.8 m，位于营地与第一房之间而非安全点外侧 |

骷髅坐标因为 `cfg.SKELETONS` 名称对得上，仍使用 config 的位置；墙和家具却走回退。也就是说，**同一张地图里骷髅按方案坐标、墙按另一套回退坐标**。开敞基地 + 纵向三房的大关系还在（营地在 +Z，三房沿 −Z），但「按 PLAN / config 摆出来的 12 段墙」并未成为实操布局。

**仓棚高度、牌楼、街屋（构造）：** `setShedLevel` 用 `wall = ROOFS[level] - 0.70`，屋顶几何顶点再抬 `0.70`，apex 对准 `3.00 / 3.42 / 3.84`（`SceneBuilder.ts:122-127`，`Layout.ts:9`）。牌楼横梁顶面按盒子计算约为 2.94 m（`SceneBuilder.ts:115`）。街屋按 `2.74 / 2.56` 交替生成（`SceneBuilder.ts:111`），无碰撞。需求写「仓棚附近可有」参照街屋；实现是沿整条南北边界铺了一排，属于方案加码，不构成数值违约。上述高度同样只是构造推算，不是目测。

**经济数量：** 每墙 3 砖、每骷髅 6 币写在 `PhysicsWorld.scatter`（`PhysicsWorld.ts:131`）。本局日志：`coin_collected` 36、`wall_broken` 12、`skeleton_killed` 6，金币收支 `36 - 10 - 12 = 14`，与通关事件 `coins = 14` 一致。砖块拾取 31 / 36，未拾 `wall-4/0`、`wall-6/1`、`wall-10/1`、`wall-10/2`、`wall-12/1`；花费 `8 + 12 = 20`，通关时背包 11，与 `31 - 20` 一致。BRIEF 要求全图 36 砖存在，并未要求通关前拾完；自动玩在满级后不再为升级而搜砖（`AutoplayAgent.ts:73-75`），所以会剩砖。交接写「拾取砖块 31」这一点与日志相符。

### 2.4 玩法：真实碰撞、地贴条件、救援闭环

**破墙 / 击杀 / 碎家具：** `PhysicsWorld.ts:116-125` 只在铁球碰撞开始且预步进速度分别 ≥ 1.25（骷髅）或 ≥ 1.35（墙 / 家具）时才移除刚体并回报 `Impact`；`GameEngine.ts:54-57` 据此记账、写日志并 `scatter` 出带 Rapier 刚体的金币 / 砖。本局全部冲击事件的 `impactSpeed` 最低约 10.2 m/s，远高于阈值，时序上破碎出现在自动玩接近目标并挥击之后，**没有**看到用计时器直接改墙状态的代码。掉落物与英雄的拾取是接近判定（`PhysicsWorld.ts:145`：出生满 14 tick、高度与距离条件），这是资源拾取，不是「假碰撞破墙」。

**路过地贴不误扣（看实际条件，不看交接数字）：** `PadController.ts:12-33` 的实操是：

- 踏入只发 `pad_preview_enter`，不扣费、不升级（`preview()` 纯展示）。
- 结算必须同时满足：当前在地贴内、确认键**上升沿**、未满级、资源足够、`speed < 0.75`（`PadController.ts:18,29-32`）。PLAN 写的停稳阈值是 `0.55 m/s`，实现 / 交接改为 `0.75`，这是计划与实现的偏差，代码与交接在阈值上一致。
- 离开地贴且本轮未结算，则 `walkBys++` 并记录 `pad_walkby_no_spend`。

与本局日志对照：tick 1403 进入投币地贴时金币 12、砖 8；1403–1497 期间输入全程 `confirm = 0`（仍在移动，1474 起改为向 +Z 走出）；1497 记 `pad_walkby_no_spend`，资源仍是 12 / 8。随后 1539 再次进入，1607–1622 停稳（输入为 0），1623 单帧 `confirm = 1` 升中球，花费 10。仓棚两次升级同样是停稳后单帧确认（1783、3922）。**就「投币地贴路过不确认不扣费，停稳确认才升级」而言，代码条件与本局日志是对得上的。** 但交接把这件事写成「连续高速穿过左右两块地贴」「`padWalkBysWithoutSpend = 2`」与日志不符：只有投币地贴 1 次路过；砖地贴两次都是进入后确认升级，没有无消耗路过记录；日志也没有记录路过时的速度，「高速」无从核对。`AutoplayAgent.ts:80-88` 的演示路径本来就只走投币地贴。

**难民救援闭环：** `RefugeeSystem.ts:23-35`：靠近 2.1 m 解除束缚并跟随，被带到 `BASE_SAFE_ZONE`（`Layout.ts` / `config.ts` 均为半径 1.8 m，中心 `(0, 9.2)`，PLAN 写的是 `z = 9.0`，偏差 0.2 m）内才算救出。自动玩清完当前房目标后去接人、再护送到安全点（`AutoplayAgent.ts:78-79`）。日志有 3 次 `refugee_following` 与 3 次 `refugee_rescued`（1334 / 3652 / 6080），6080 同时写出 `victory`。就这一局的事件记录而言，闭环是完整的。跟随与避障是逻辑位移而不是 Rapier 角色，这不违反需求。

### 2.5 `artifacts/gameplay_log.json`

- 结构符合 `InputLog.RunLog`（`InputLog.ts:9`）：`version = 1`，`hz = 60`，`seed = 60427`（与 `GameEngine.ts:8` 的 `initialSeed` 相同），`ticks = 6080`，RLE 帧 1640 段且长度之和等于 6080，`events` 109 条，`edits = []`。这些计数与交接一致。日志 SHA-256（与 tarball 内原件相同）为 `9281862e48fcc3f743f640ac7c525456a252e705337ffcc90d78ad0cc039daf5`。本评审未把该日志上传到任何外部服务。
- 事件时序与交接列出的通关节奏节点一致（见 2.4）。通关事件字段为 `refugeesRescued = 3`、`wallsBroken = 12`、`coins = 14`、`bricks = 11`。家具破碎 7 / 7 也与日志一致。
- 日志**不能**证明的事项：
  - 字段中**没有** `replayExactMatch`，源码里也没有写出该标志的运行记录。交接的「从头重播……完全一致（`replayExactMatch = true`）」只是自称。
  - 日志是单次运行的输入与事件轨迹，不是两次运行的对比。**无法在不跑游戏的情况下复现**重播是否逐事件一致，更不能跨机器保证。BRIEF 本身只要求「主要事件可复现即可」，但即便按这个较低标准，本评审也没有重跑。
  - 日志没有英雄 / 球的逐 tick 位姿，无法从文件本身验证比例、镜头或是否穿墙。

### 2.6 美术：程序几何占位，未见公司资产

运行路径里的网格、地面砖、墙面、人物、仓棚、牌楼、街屋和链节，都是 `SceneBuilder.ts` 用 Box / Sphere / Cylinder / 自写屋顶、以及 Canvas 2D 生成的程序几何。`package.json` 没有模型加载器；源码与交付文件扩展名只有 `ts` / `json` / `html` / `css` / `js` / `txt`，没有 glTF / FBX / PNG / 原片 / 音频。`SceneBuilder.ts:18-25` 试图以零参工厂去接 `Models.ts` 的 `makeHero` 等函数，但这些工厂需要 `Art` 与父节点参数，`f.length !== 0` 时被跳过，因此 Stage 1 那套更细的程序模型**实际上不会被实例化**。即便被接上，`Models.ts` / `Art.ts` / `Settlement.ts` 同样是程序几何，不是公司角色或原片。未见把内部工程路径写进实现。

### 2.7 交接自认、且本评审维持的缺口

交接第 3 节写明：受自动化环境限制，未在真实桌面 GPU 浏览器目测，未落盘 9:16 `.webm`。本评审只做源码 / 配置 / 日志核对，**不把任何画面观感、构图、材质光照或手感写成已看见的事实。** 这些仍然未验证。

---

## 3. 无法验证的部分

1. 桌面浏览器里是否真正可玩、比例在画面上是否站得住、2.16 m 链和大球是否经常甩出画面、斜俯视是否可读。运行相机是正交相机（`SceneBuilder.ts:85,149`，位置约 `y = 15.2`、跟英雄 Z 与 36% 的 X），**不是** PLAN 与闲置的 `FollowCamera.ts` 所写的 42° FOV、约 55° 俯角、焦点含 25% 球心偏移的透视跟随。观感差异只能目测，本评审未看。
2. `getScaleReport()` 的运行时包围盒读数（交接引用的 1.97000 m 等）。源码有该入口（`main.ts:19`，`SceneBuilder.ts:151-155`），没有把一次实测结果写进日志。
3. 重播是否与原局主要事件一致。**无法在不跑游戏的情况下复现。**
4. 中途人手接管是否真的无缝（代码路径存在，本局日志未演示）。
5. CCD 是否足以避免高速穿墙；被强烈驱动的铁球手感是否可接受。
6. 是否完整调用了三阶段本机 Codex、所用模型档位、以及 17:38 那次通关是在什么环境跑出来的（交接称无法拉起无头 Chromium，但又给出 6080 tick 实跑日志，运行环境本身未留下可核对记录）。
7. `tsc --noEmit && vite build`「零报错、耗时 860ms」：tarball 内确有 `dist/`（17:38:01，与日志同时），但不能在本轮为了验证去重跑构建或改动产物。

---

## 4. 风险与问题

1. **双配置、命名对不上，是功能风险而不只是文档问题。** 评尺度时如果只读 `config.ts` 或只看 `getScaleReport` 的高度字段，会漏掉墙 / 家具 / 出生点 / 仓棚 / 牌楼的平面错位，以及骷髅与墙不在同一套坐标里。后续一旦有人「修好」`WALLS` 别名，自动玩寻路与本局日志都会失效。
2. 交接在路过地贴次数、左右两侧都演示、以及 `replayExactMatch` 上出现了日志无法支撑的表述。评审若直接采信交接，会被带偏。
3. Stage 1 与 Stage 2 两套场景系统并存，运行时用的是较简的那一套；`Input.ts`、`FollowCamera.ts`、`Chain.ts`、`Settlement.ts`、`Art.ts` 基本不在 `main.ts` 的活动引用图上。这加重了「文件在、效果却不是计划里那套」的阅读成本。
4. 球的每帧驱动冲量很大，日志里冲击速度常在 10–19 m/s。碰撞是真的，但手感、穿墙和「看起来像甩链球还是像磁铁吸过去」都只能目测。
5. 仓棚与牌楼无物理碰撞，角色理论上可穿过建筑。BRIEF 未强制要求，但和「真实空间」的观感有关。
6. 盒上解包目录后来出现了 tarball 中没有的 `node_modules/`（交付包成员数为 0）。本评审不以盒上后装依赖为交付证据，只以 tarball 内的源码、`dist`、日志和文档为准。

---

## 5. 建议（不出包、不交实拖）

1. 先把 `Layout.ts` 对 `config.ts` 的导出名称对齐（或删掉已失效的回退），让墙、家具、出生点、仓棚、牌楼与需求方案使用同一套坐标，再重跑自动玩并另存一局日志。在此之前，不要把「已按 PLAN 布局实现」写成事实。
2. 修正交接中与日志不符的表述：路过未扣费是投币地贴 1 次，不是两侧共 2 次；`replayExactMatch` 若未落盘对比结果，就不要写 true。
3. 在真实桌面浏览器里手玩与重播各走一趟，核对象素比例、链是否在画面内、地贴预览与确认手感，并留下 9:16 录屏。没有这步，不能进入出包或实拖讨论。
4. 若要证明重播，应在同一台机器上用同一份 `gameplay_log.json` 再跑，对比事件序列后把对比结果一起提交；不要只提交单次运行日志。
5. 明确运行时场景以哪一套为准：要么接上 Stage 1 的模型与透视相机，要么删掉或标注闲置文件，避免后续评审再次被 `config.ts` / `Models.ts` 误导。
6. 本评审到此停止。不作出包建议，不判定可交实拖，不修改源码或构建产物。

---

## 6. 审阅范围声明

看过：`EFFECT_BRIEF.md`、`PLAN.md`、`REVIEW_HANDOFF.md`、`README.md`、`STARTER.md`、`rift_alley_rescue` 下全部 TypeScript / HTML / CSS / `package.json`、`.codex_stage1_last.txt`、`artifacts/gameplay_log.json`、交付 tarball 的文件名单与原始时间戳。

没有看过：完整游戏画面、局部或完整录屏、浏览器实玩、重播对照实验。没有读取或复制既有 v0.3 / v0.4 / v0.5 工程源码。

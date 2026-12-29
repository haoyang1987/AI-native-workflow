# K2 与新 SLG 前期玩法方向（Gameplay Atlas 规则版）

## K2 当前基线
来源：`haoyang1987/K2-blender/README.md`、现有 K2 规则。

K2 当前不是一个单一玩法，而是“现代战争 + 骷髅末日”的 team RPG / 泛 4X 概念，用 Blender 白模母版与双轨换肤/风格扩展，快速测试多方向 UA 表达。当前已验证/重点线索包括：
- BEAM_RESCUE_V1：救援/光束/被围困目标的即时表达。
- BEAM_RESCUE_REF028：用户指定《突围》式连续跟随镜头与节奏映射。
- K2 的后续筛选应从“题材包装”转为可组合机制字段。

## K2 方向的 Atlas 字段化

### A. Beam Rescue / 救援推进
- system：combat + command + defense
- tags：planning / spatial / risk / information / progression
- scope：medium；play：solo
- loop：发现被围目标 → 规划救援路径/火力 → 打开通道 → 护送/转移 → 获得新单位或区域
- key decision：先救谁、走哪条路线、火力投入还是撤离安全
- UA表现：一条清晰主路、倒计时/受困目标、路径被堵、一次救援成功改变战场

### B. Skull Apocalypse Team RPG / 骷髅末日小队成长
- system：combat + progression + command
- tags：progression / risk / planning / information
- scope：medium→large；play：solo
- loop：侦查废墟 → 选择小队/技能 → 突破敌群 → 带回资源/新角色 → 扩展营地
- key decision：立即拿资源还是保留战力、英雄搭配、风险路线
- UA表现：小队人数/能力条从 1→3→完整编制，敌人类型迫使换阵容

### C. Tactical Base-to-Frontline / 基地到前线的供给线
- system：building + automation + combat
- tags：planning / optimization / spatial / economy / risk
- scope：medium；play：solo
- loop：建立生产点 → 铺设供给/运输 → 前线推进 → 线路被打断 → 改线或升级防守
- UA表现：一条供给线从断裂到恢复，前线颜色/范围立即扩大

## 新 SLG 前期玩法方向

### 1. Logistics Rescue Under Fire
- system：command + defense + combat
- tags：planning / spatial / risk / information
- scope：small→medium
- 核心：不是先造城，而是先把资源/幸存者/列车送过危险区。
- 参考：Rail Guard、Steel Republic Rail Defender、Mercyrail: Haven Bound。
- 前期素材：断桥/袭击 → 改路线/加防御 → 运输成功 → 新区域解锁。

### 2. Production Chain to Territory
- system：automation + building + commerce/command
- tags：planning / optimization / economy / progression
- scope：medium
- 核心：生产链不是后台数值，而是直接决定地图可推进范围。
- 参考：OrderlyWorld、Powerplay、Warfactory 设计日志。
- 前期素材：缺一项关键材料 → 玩家补一条生产链 → 城墙/前线立刻升级。

### 3. Intent-Preview Tactical Expansion
- system：combat + command + puzzles
- tags：information / planning / risk / spatial
- scope：small
- 核心：敌人下一步公开，玩家排布有限指令，再看结果。
- 参考：Gameplay Atlas 的 intent preview / simultaneous orders 类机制，Conquerors: Domination 的资源控制 + 战术战斗框架。
- 前期素材：红色攻击预览 → 玩家只改一处部署 → 结果完全改变。

### 4. Base-Building + Wave Defense + Push Out
- system：building + defense + combat
- tags：planning / spatial / risk / progression
- scope：small→medium
- 核心：前期每波防守都必须转化为一次向外推进，不停留在纯塔防。
- 参考：Rail Guard、Territory: Farming and Warfare、ValeGuard。
- 前期素材：敌人压境 → 建一处关键防线 → 反推敌方据点。

### 5. Farming/Resource Care as Military Readiness
- system：farming/gathering + economy + combat
- tags：economy / planning / risk / progression
- scope：medium
- 核心：粮食/药品/燃料不是长期经营背景，而是直接决定下一次出兵窗口。
- 参考：Territory: Farming and Warfare、Mandate Order。
- 前期素材：资源短缺导致部队停摆 → 优先改种/采集 → 立刻恢复进攻。

### 6. Mobile Squad Automation with Manual Override
- system：command + combat + progression
- tags：information / planning / timing / risk
- scope：small
- 核心：默认自动战斗，但玩家在关键节点接管单个单位/技能。
- 参考：公开讨论中的 Demolitors（自动/手动切换）以及 RTS/auto-battler 混合方向。
- 前期素材：自动战斗即将失败 → 玩家只接管一个关键单位 → 反杀并夺点。

## 初步优先级

1. Logistics Rescue Under Fire：与 K2 的 BEAM_RESCUE 兼容，画面因果清晰，最适合第一轮素材验证。
2. Base-Building + Wave Defense + Push Out：最接近传统 SLG 的前期闭环，易做对照组。
3. Intent-Preview Tactical Expansion：机制新鲜，适合做“看懂即想试”的短素材。
4. Production Chain to Territory：可接 K2 的末日资源/供给线，但实现成本更高。
5. Mobile Squad Automation with Manual Override：适合做技能高光，但需要控制认知门槛。
6. Farming/Resource Care as Military Readiness：更适合长线经营包装，第一轮素材优先级较低。

## 证据边界

- K2 当前基线来自现有 GitHub/工作区规则与项目记录。
- 外部新方向来自公开 Steam/官方页面的产品描述；“适合 UA”是基于机制可视化程度的推断，不是买量数据结论。
- 下一步应为前 3 个方向各做一张机制卡：同一题材、同一 15 秒结构、只替换核心循环，比较理解率与动作意愿。

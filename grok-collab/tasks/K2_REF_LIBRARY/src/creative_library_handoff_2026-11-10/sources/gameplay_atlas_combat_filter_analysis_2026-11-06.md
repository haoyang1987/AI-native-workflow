# Gameplay Atlas 战斗玩法筛选规则拆解

来源：https://gameplayatlas.loopyhop.com/?system=combat&show=24
数据入口：页面公开的 `index.json`（280 条玩法条目）；筛选逻辑在前端 `app.js`。

## 1. 页面把“玩法筛选”拆成五层

1. **玩法系统 system**：单条机制的主分类。当前 combat =「战斗与对抗」，不是游戏类型。
2. **系统族 family**：把系统放进更高层的设计目的：
   - 照料与维持：种田、钓鱼、烹饪、采集、生存、生态
   - 生产与经营：自动化、建造、经营、收益积累
   - 组合与分配：背包、解谜、卡组、消除、单位调度、轮选争夺
   - 操控与应对：战斗、探索、移动、投射、潜行、防守、节奏、驾驶
   - 养成与互动：成长、关系、合作、叙事
3. **原型复杂度 scope**：不是原作规模，而是建议最小原型的复杂度：
   - small：轻量规则原型，少量规则与状态
   - medium：多系统联动
   - large：复杂状态与交互，较多实时状态、物理或行为逻辑
4. **原型参与方式 play**：solo 单人决策、cooperative 合作互助、competitive 玩家对抗。注意：描述的是建议原型，不代表原作一定支持该模式。
5. **体验标签 tags**：对玩家体验/设计问题的抽象，多选是 AND 交集，必须全部命中。

## 2. URL 参数与筛选算法

- `system=combat`：只保留 `m.system === 'combat'`。
- `family=action`：按系统所属的 family 筛选；如果已有 system，family 会被忽略。
- `scope=small|medium|large`：按 `m.prototype.scope` 筛选。
- `play=solo|cooperative|competitive`：按 `m.prototype.interaction` 筛选。
- `tags=a,b,c`：按 `selectedTags.every(tag => m.tags.includes(tag))` 取交集。
- `q=关键词`：在名称、摘要、规则、循环、关键取舍、参数、示例回合、原型建议、标签、案例游戏名、系统族等文本中做 AND 关键词搜索。
- `show=24`：只控制当前展示数量，不改变筛选结果。默认 12，点击“再看 12 个”递增，最多允许 10000。
- `sort=discover|scope|new|name`：
  - discover：先按系统分组交错输出，避免结果被单一系统占满。
  - scope：small → medium → large。
  - new：按 edition 倒序。
  - name：按当前语言名称排序。

## 3. combat 页面当前结果

`combat` 共 18 条机制。全部为 solo 原型建议；scope 分为 small / medium / large；每条还带 `related`、`combinesWith` 和 `combinationIds`，用于后续关联和组合，而不是额外过滤条件。

### 18 条战斗机制

- 攻防共用耐力：timing / risk / planning；small
- 瞬间招架：timing / precision / risk；medium
- 无敌帧闪避：timing / dexterity / spatial；medium
- 失衡积累与处决窗口：timing / risk / progression；small
- 部位弱点瞄准：precision / information / risk；medium
- 部位破坏改写战局：planning / precision / progression；medium
- 掩体与侧翼包抄：spatial / planning / risk；small
- 地表元素连锁：planning / creativity / spatial；medium
- 连招变化奖励：dexterity / creativity / timing；medium
- 战斗牌库循环：planning / randomness / optimization；small
- 敌人下一步提前公开：information / planning / risk；small
- 推拉敌人改变站位：spatial / planning / risk；small
- 移动攻击共用行动点：planning / economy / spatial；small
- 留守警戒与反应射击：planning / spatial / risk；medium
- 双方先排指令再同时执行：planning / time / information；large
- 暂停战斗再分配指令：planning / information / time；medium
- 范围攻击也会伤到队友：spatial / risk / planning；small
- 炸开掩体重画战场：spatial / planning / risk；medium

## 4. 标签定义

- **planning / 规划**：玩家要提前安排顺序、位置、资源或行动，不是即时反应。
- **timing / 时机**：结果取决于在窗口、节拍或恢复节点执行。
- **precision / 精确控制**：瞄准、落点、方向或输入精度直接影响结果。
- **risk / 风险取舍**：更高收益伴随暴露、失败代价或不可逆风险。
- **economy / 经济**：行动点、资源、库存、产能或机会成本的分配。
- **spatial / 空间**：位置、距离、遮挡、路线、范围或地形改变选择。
- **information / 信息判断**：读取意图、弱点、隐藏信息或预测结果。
- **cooperation / 协作**：玩家之间或单位之间需要互补、分工或同步。
- **progression / 成长**：能力、装备、状态或可用策略随过程变化。
- **creativity / 创造**：组合、实验或非唯一解带来有效差异。
- **optimization / 优化**：在约束下寻找更高效率、更低损耗或更稳方案。
- **time / 时间**：倒计时、同时执行、暂停窗口或节奏压力。
- **randomness / 随机**：随机抽取、波动、机会与不确定性构成决策的一部分。
- **discovery / 发现**：通过探索、线索或试错发现新规则、资源或路线。
- **narrative / 叙事**：选择主要改变角色关系、事件走向或信息理解。
- **dexterity / 操作**：连续输入、动作组合和手部操作熟练度影响结果。

## 5. 它真正筛选的不是“题材”，而是五个问题

- 玩家每轮在做什么动作？
- 这个动作受什么约束？
- 玩家要在什么信息下做取舍？
- 系统用什么反馈改变下一轮？
- 这个机制能否压缩成一个最小可玩原型？

## 6. 对我们内部玩法筛选的可复用版本

建议内部筛选表直接采用：

`主系统 → 体验标签（AND） → 原型复杂度 → 参与方式 → 核心循环 → 关键取舍 → 可调参数 → 反馈信号 → 组合输入/输出 → 最小验证问题`

用于 K1/NEO/K2 时，不要只写“像某游戏”，而要写成可筛选的机制组合。例如：

- combat + risk + spatial + small：低成本验证“掩体/侧翼 + 暴露风险”。
- combat + information + planning + small：验证“敌人意图公开 + 玩家预判”。
- combat + progression + precision + medium：验证“弱点瞄准 + 部位成长”。
- combat + economy + spatial + small：验证“移动与攻击共用行动点”。

## 7. 需要注意的边界

- 标签和循环是编辑分析，不等同于原作开发者意图。
- `prototype.scope` 是建议原型的编辑估计，不是原作制作规模或工期。
- 案例截图分为 mechanic screenshot 与 system reference；系统参考图不能独立证明完整动态规则。
- 网站把“组合”作为设计提案：一个机制的输出连接到另一个机制的输入，再加入一个迫使玩家取舍的约束；不声称组合已经存在于原作。

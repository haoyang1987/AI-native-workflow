# 公司工作流 · 读取与职责

从 [START](START.md) 开始。公司规则只补充当前项目边界。任务历史、归档、备份、旧 runner 和输入快照都不进入默认读取。

## 四层资料

| 来源 | 使用时机 | 维护 |
| --- | --- | --- |
| 用户全局 | 始终遵守用户协作和授权要求。十条发行判断先验仅在对应业务意图下完整加载 | 用户级主本，盒子不抄正文 |
| 仓库与项目 | 进入对应工作区，读[公司协作](AGENTS.md)、项目路由与对应项目文件 | 仓库规则按其写权，盒子规则由 Jarvis 维护 |
| 专业方法 | 只取当前所用的流程、质量标准和脚本 | Jarvis 维护方法，专业岗提出证据和改进 |
| 当前任务 | 执行者读 BRIEF 和必要输入，遇冲突定向查 TASK，接续读 STATUS、有效证据和待答状态 | Jarvis 唯一维护 TASK、BRIEF，执行者维护 STATUS 和产物，runner 管锁与校验回执 |

## 岗位归属

派活条件和职责见 [AGENTS §4](AGENTS.md)。下表只用于需要独立 owner 的公司课题，归属变化由 Jarvis 更新并单独通知当事人。

| 课题 | owner 与协作 |
| --- | --- |
| 可玩素材、试玩 demo | 可玩素材统筹。创意策划管理题材、前三秒、录屏脚本及效果，产品策划管理玩法循环、验收和经营结合 |
| 组内创意库 | 创意策划。可玩素材接入 demo、录屏与变体，产品策划筛选方向与学习条件 |
| K1、K2、孵化 | 各由同名岗位负责 |
| 指挥台 | AI 应用专家，Web 前端按需实现。沿用现有只读视图 |
| 市场洞察和调研 | UX，优先接续任务卡指定的 Codex 主会话，不另开平行主线 |

发行提效、UA 按需调用。AI 应用专家和 UX 的上述归属不覆盖项目业务。其余非公司事项保持原有隔离。

## 按需读取

- 派活与校验用 [codex-dispatch](skills/codex-dispatch/SKILL.md)，不另维护选档表。短任务无需建立新调度链。
- Jarvis 记决定、修摘要、管理规则变更时读 [task-card-sync](skills/task-card-sync/SKILL.md)。交浩洋决定或验收时读 [haoyang-decision-card](skills/haoyang-decision-card/SKILL.md)。
- 视频、试玩和灰模由[制作通则](PRODUCTION.md)按意图分流。数据查询按项目的正式业务范围、授权及指标口径执行。
- 追溯变更查 [CHANGELOG](CHANGELOG.md)。`archive/`、`*.bak*` 仅追溯。`refs/` 的文件在文本镜像中可能只有索引。不能从镜像缺失推断执行机缺失。

## 历史条号查找

| 原条号 | 现行位置 |
| --- | --- |
| §0、§3、§3.1、§4、§5 | [AGENTS](AGENTS.md) 对应节和本页岗位表，§5.1–5.4 见拍板与交付技能 |
| §1、§2.2、§2.3、§6.3 的 C1–C7、C10–C13、C16–C18、C20–C22 | [制作通则](PRODUCTION.md) 按原 C 编号查找 |
| §2.1、C8/C9、C14/C15、C19 | [AGENTS](AGENTS.md) §2、§3、§5 |
| §6.1 第 1–9 条、§6.2、旧 README §9-7 | [派活协议](skills/codex-dispatch/SKILL.md) 同编号及满载、锁接管段落 |
| 旧三层读法、BRIEF 栏目与接续 | [START](START.md)、[任务卡维护](skills/task-card-sync/SKILL.md)、AGENTS §6 |

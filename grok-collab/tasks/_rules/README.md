# Grok 运维规则 · 读取与职责

> **业务规则以 GitHub main 为准**（haoyang1987/AI-native-workflow `main`）。本目录只留 Jarvis 自己的运维规则：派活、飞书、群聊、额度、任务卡格式和拍板边界。

从 [START](START.md) 开始。任务历史、归档、备份、旧 runner 和输入快照都不进入默认读取。

## 资料来源

| 来源 | 使用时机 | 维护 |
| --- | --- | --- |
| 业务规则 | 制作、编号、抓数、质检、线路做法 | main：`AGENTS.md`、`workflow/`、`topics/`、`reference/`、`decisions/`、`tools/`；修改由 Codex 在功能分支上改，提 PR，浩洋合并 |
| 项目事实、台账、周报 | 进入项目 | `project/K1`、`project/K2`、`project/K3` 分支 |
| box 运维规则 | 派活、飞书、群聊、额度、任务卡、拍板边界 | Jarvis 维护本目录，不能放宽 main 的硬规则 |
| 当前任务 | 执行者读 BRIEF 和必要输入，遇冲突定向查 TASK，接续读 STATUS、有效证据和待答状态 | Jarvis 唯一维护 TASK、BRIEF，执行者维护 STATUS 和产物，runner 管锁与校验回执 |

## 岗位归属（§3.1）

派活条件和职责见 [AGENTS §4](AGENTS.md)；角色与终端以 main `workflow/roles.md` 为准。下表只用于需要独立 owner 的公司课题，归属变化由 Jarvis 更新并单独通知当事人。

| 课题 | owner 与协作 |
| --- | --- |
| 可玩素材、试玩 demo | 可玩素材统筹。创意策划管理题材、前三秒、录屏脚本及效果，产品策划管理玩法循环、验收和经营结合 |
| 组内创意库 | 创意策划。可玩素材接入 demo、录屏与变体，产品策划筛选方向与学习条件 |
| K1、K2、孵化 | 各由同名岗位负责 |
| 指挥台 | AI 应用专家，Web 前端按需实现。沿用现有只读视图 |
| 市场洞察和调研 | UX，优先接续任务卡指定的 Codex 主会话，不另开平行主线 |

发行提效、UA 按需调用。AI 应用专家和 UX 的上述归属不覆盖项目业务。其余非公司事项保持原有隔离。NEO 已结束，不再派活。

## 按需读取

- 派活与校验用 [codex-dispatch](skills/codex-dispatch/SKILL.md)。短任务无需建立新调度链。
- Jarvis 记决定、修摘要、管理规则变更时读 [task-card-sync](skills/task-card-sync/SKILL.md)。交浩洋决定或验收时读 [haoyang-decision-card](skills/haoyang-decision-card/SKILL.md)。
- 制作业务条文按 [制作通则索引](PRODUCTION.md) 的旧 C 编号找 main 的位置。数据查询按项目的正式业务范围、授权及指标口径执行。
- 追溯变更查 [CHANGELOG](CHANGELOG.md)。`archive/`、`*.bak*` 仅追溯。`refs/` 的文件在文本镜像中可能只有索引。不能从镜像缺失推断执行机缺失。

## 历史条号查找

| 原条号 | 现行位置 |
| --- | --- |
| §0、§3、§3.1、§4、§5 | [AGENTS](AGENTS.md) 对应节和本页岗位表，§5.1–5.4 见拍板与交付技能 |
| §2.1、C8/C9、C14/C15、C19 | [AGENTS](AGENTS.md) §2、§3、§5 |
| §6.1、§6.2 | [AGENTS](AGENTS.md) §6.1、[派活协议](skills/codex-dispatch/SKILL.md) |
| C1–C7、C10–C13、C16–C18、C20–C22 | [制作通则索引](PRODUCTION.md) 按原 C 编号查 main 或 box 位置 |
| 旧三层读法、BRIEF 栏目与接续 | [START](START.md)、[任务卡维护](skills/task-card-sync/SKILL.md)、AGENTS §6 |

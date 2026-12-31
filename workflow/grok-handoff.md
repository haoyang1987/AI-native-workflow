# Grok 接手说明

2026-12-31 起，常规素材的日常跟片、逐轮反馈修改与出片交付统一交给「素材制作」agent；Jarvis 专注总控、流程与通用底座迭代、规则沉淀及新方向试跑，见[角色与终端](roles.md)。

2026-12-22 起，日常统筹由 Grok Bot（Jarvis）负责。本文件说明 Grok 要读什么、box 规则怎么改、第一周做什么。

## 先读

1. [`AGENTS.md`](../AGENTS.md)：所有 AI 共用的硬规则。
2. [业务工作流](README.md)：目标、两条线、每周循环、三层检查、效率五个数。
3. [角色与终端](roles.md)：谁做什么、事实存在哪、冲突听谁的。
4. [每周操作](weekly-runbook.md)：每周一到周五的具体动作。
5. 用到时再读：[每周抓数](data/weekly-pull.md)、[编号匹配](data/material-matching.md)、[项目路由](data/projects.md)、[能力登记表](capabilities.md)、两条线的说明（[`WEB`](lines/web-playable.md)、[`UE`](lines/ue.md)）。

## box 规则怎么改

原则：业务工作流的规则只在 `main` 维护，box 的 `_rules/` 只留 Grok 自己的运维规则（派活、飞书、群聊、额度、任务卡格式），并在开头加一句“业务规则以 GitHub `main` 为准”。

标“浩洋已确认”的四条，2026-12-22 浩洋原话“四项都按建议改”，按新规则执行；Grok 记进对应任务卡和 box `CHANGELOG.md`。

| box 规则 | 处理 | 新位置 |
|---|---|---|
| §0 升级规则 | 保留。业务规则升层的目标改为 `main`，经 PR 由浩洋合并 | box |
| §1、C1–C3 命名 | 改为新的内部编号，加 `K1_`、`K3_` 前缀和线路标记 | [编号匹配](data/material-matching.md#内部编号) |
| §2.1 定稿必须浩洋实拖 | **浩洋已确认**：只为录屏做的试玩，看完整成片即可定稿；作为试玩广告上线的仍要实拖 | [`WEB`](lines/web-playable.md#制作规矩) |
| §2.3、C22 Antigravity 与 Codex 两路同步实现 | **浩洋已确认**：从 2026-12-22 起再跑 3–5 轮，每轮在创意单记胜出方；跑完只留胜出的一路 | [`WEB`](lines/web-playable.md#制作规矩)；box 的 C22 改为指向这里 |
| §3 授权、C14 上传发布要授权 | 保留，与 `AGENTS.md` 一致 | 两处一致 |
| §3.1 课题 owner | 保留 | box |
| §4 档位、§4.2 重活交 Codex | 保留；档位同时登记进能力登记表 | box + [能力登记表](capabilities.md) |
| §5 沟通、飞书 | 保留 | box |
| §6.1 额度、BRIEF 格式 | 保留；BRIEF 加上创意单号、label、线路三栏 | box |
| §6.2 满载 | 保留 | box |
| C4 一版一类变量、C7 关键帧先过创意、C13 细节放最后 | 移到线路说明 | [`WEB`](lines/web-playable.md#制作规矩) |
| C10 CONFIG 改值流程 | **浩洋已确认**：“可用”模板预批范围内的改值不用再批；其他照旧 | [素材模板规范](lines/templates.md#参数范围预批) |
| C5、C6 Phaser 默认 与 v3 的 Three.js + Rapier 冲突 | **浩洋已确认**：新 demo 默认用 `tools/packages/playable-core`；已在做的试玩保留原栈 | [`WEB`](lines/web-playable.md#技术栈)；box 的 C5、C6 改为指向这里 |
| C8 不编数据、C9 无假 PASS、C19 中文 | 保留，与 `AGENTS.md` 一致 | 两处一致 |
| C11 布局示意图先行 | **浩洋已确认**：只要求新玩法、新场景；换皮、改数值、改镜头参数不需要 | 两份线路说明；box 的 C11 和 `layout-first` 技能按此收窄 |
| C12 复刻以 GitHub 为准 | 保留；2026-12-25 起路径改为右栏 | `reference/playable-reference/` |
| C15 Jarvis 拍板边界 | 保留，加一句：模板预批范围内的数值改动不算“改数值”，Jarvis 可直接放行；越界仍报浩洋 | box + [素材模板规范](lines/templates.md#参数范围预批) |
| C17 出图交 Codex | 保留 | box |
| C16、C20 Blender 灰模 | 暂停：Blender + Seedance 不在两条主线内 | 能力登记表标“暂停” |
| C18 NAS 资产与共享状态表 | 移到 UE 线说明 | [`UE`](lines/ue.md#模板化) |
| C21 视频附 H.264 | 并入技术检查 | [工作流](README.md#三层检查) |
| `K2.md` 编号、试玩摇杆 | 保留 | box |
| `K2.md` 灰模口径 | 随 Blender 暂停 | box 标暂停 |
| `NEO.md` | neo 已结束，归档 | box `archive/` |
| `PLAYABLE_DEMO_WORKFLOW.md` v3 | 保留为网页线新 demo 的做法；“Three.js + Rapier 已批准栈”改为默认 `playable-core`，双路实现和实拖按上面已确认的条目调整 | box，`WEB` 说明链接过去 |

## 第一周清单

- [ ] 读完“先读”五份。
- [ ] 按上表改 box `_rules/`，在 `CHANGELOG.md` 记一条，跑一次 box → `grok/collab` 同步。不要改 `main`，`main` 只走 PR。
- [ ] 把表里所有“浩洋已确认”的条目记进 box 任务卡和 `CHANGELOG.md`，并通知在做试玩的岗位：已在做的试玩保留原栈和原流程，下一个新 demo 起按新规则。
- [ ] 读[素材模板规范](lines/templates.md)，派 Mac 的 Codex 把 `T-WEB-gate-runner` 做到“可用”：按[待办](backlog.md#模板化)迁目录、补参数表，再把参数范围做成拍板卡给浩洋预批。
- [x] 建 `project/K3` 分支，写好项目事实和空台账（2026-12-22 已完成）。
- [x] 把 `main` 合进 `project/K1`、`project/K2`；K1 写入中世纪写实定位，K2 写明“AdClaw 可用（2026-12-22 浩洋确认）”；各建空台账（2026-12-22 已完成）。以后 `main` 有新提交时，照此合进三个项目分支，并更新 `PROJECT.md` 里的共享基线。
- [ ] 让公司 PC 的 Codex 用 AdClaw 抓 1 条 K2 素材的完整字段（去掉账号和链接），结果写进 `workflow/data/material-matching.md` 的“待补”。
- [ ] 向浩洋要叫号命名规则，同样写进“待补”。
- [ ] 让 Codex 把已经提交过的素材补进各项目分支的 `ledger.csv`（台账已建好，目前是空的）。
- [ ] 问浩洋：K3 素材投放时挂在哪个项目下，写进 `project/K3/PROJECT.md`。
- [ ] 加一个每周一 10:00 的例程：按[每周操作](weekly-runbook.md)启动周循环。
- [ ] 停用 `NEO` 相关例程和岗位派活。

## 同步注意

- box 是 `grok/collab` 分支的源，同步会整份覆盖 `grok-collab/tasks/`。box 比 GitHub 旧时不要同步。
- `main` 不由同步脚本改。业务规则的修改由 Codex 在功能分支上改，提 PR，浩洋合并。
- 不 force push。

## 给 Grok 的接手指令

浩洋可以把下面这段直接发给 Grok：

> Jarvis，从今天起你负责 AI 素材工作流的日常统筹。先读 GitHub 仓库 haoyang1987/AI-native-workflow 的 main 分支 `workflow/grok-handoff.md`，按里面的“先读”顺序读完，再按“box 规则怎么改”改你的 `_rules/`，按“第一周清单”逐项推进。业务规则以 main 为准，你的 box 规则只留派活、飞书、群聊、额度这些运维内容。表里标“浩洋已确认”的四条我已经批了，直接按新规则改，记进任务卡和 CHANGELOG。重活照旧交公司 PC 和 Mac 上的 Codex，家里的 PC 不派活。每周一按 `workflow/weekly-runbook.md` 跑周循环。

# Codex 会话映射（2026-11-19 17:15 Asia/Shanghai 只读核验）

- 机器：HaoyangMacBook Pro（computer name：赵浩洋的MacBook Pro）
- hostname：HaoyangMacBook-Pro.local
- machineId：`1c4e281f-300d-4b31-ae1e-6f044a08cd59`（当时 connected=true）
- 用户目录：`/Users/zhaohaoyang`
- Codex CLI：`/Users/zhaohaoyang/.local/bin/codex`（codex-cli 0.169.0）
- ChatGPT 桌面与 `codex app-server`（pid 62467）自 2026-11-19 17:01:22 UTC+8 起在跑
- 结论：存在 app-server 写锁环境，本轮未使用 `codex exec resume`，未 `codex queue`，未发会启动任务的消息，未清锁、未打断在跑工作

## 截图「AI 课题」自定义分组（现场精确匹配）

来源：`~/.codex/.codex-global-state.json` → `sidebar-custom-sections-v3.fc8af91e-7cf2-4184-b83a-356d66f31a97.sections[3]`
分组名：`AI 课题`（id `f5c04ef2-c45e-4310-b499-b3a527063779`）
侧栏顺序与截图描述一致：K1 之下是两则「K1｜…」，再下是 K2。

| 序 | thread id | 标题 | 现场 cwd / 主要工作区 | 判定 |
|---|---|---|---|---|
| 1 | 01a06249-f083-7592-9315-5a93c57f0949 | K1 | 工作树 `/Users/zhaohaoyang/.codex/worktrees/bff3/AI 工作台`（branch `project/K1`，commit 134f3f8）；rollout mtime 2026-11-18 11:12:14 | 同组会话，像分组入口/旧线，不作为本轮默认写入目标 |
| 2 | 01a07190-b4f6-77d1-8dae-fec4f1f4e7c0 | K1｜市场机会洞察 | 工作树 `/Users/zhaohaoyang/.codex/worktrees/1727/AI 工作台`（detached HEAD，同 commit 134f3f8）；另有可写根 `/Users/zhaohaoyang/Documents/Codex/2026-11-19/slg-ai-slg`（产物，非规则入口）。rollout 仍存在且 2026-11-19 17:10:40 UTC+8 仍有写入 | **精确匹配已知市场 thread**；可能仍在活动，本轮不得写入该工作树 |
| 3 | 01a07190-9f99-7d53-87b0-65b20da49559 | K1｜素材与产品复盘迭代 | 工作树 `/Users/zhaohaoyang/.codex/worktrees/de7d/AI 工作台`（branch `codex/k1-material-product-review`）；另有产物根 `/Users/zhaohaoyang/Documents/Codex/2026-11-16/roi-html-adclaw-roi-top10`。rollout mtime 2026-11-18 18:17:49 | **精确匹配**；可作规则同步目标，但工作树内尚无 `_rules`，新入口须父端先审 |
| 4 | 01a06249-f01b-75e0-9ce7-ac1083a135f4 | K2 | 本地无 rollout；仓库另有工作树 `/Users/zhaohaoyang/.codex/worktrees/dc87/AI 工作台`（branch `project/K2`），**未核到该 thread 的 cwd，不能凭猜测写入** | 截图可见，仅列候选 |
| 5 | 01a06249-f26e-7790-8686-ce33894c62a4 | neo | 本地无 rollout；仓库另有工作树 `/Users/zhaohaoyang/.codex/worktrees/10b5/AI 工作台`（branch `project/neo`），未核到 cwd | 截图可见，仅列候选；勿写入 `/Users/zhaohaoyang/Documents/neo pals`（当前桌面 active-workspace-roots，另一工作区） |
| 6 | 01a125b4-beb5-7cb1-913b-105c9fefda5a | 设计买量转化ROI链路界面 | cwd=`/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台`（主工作台 checkout）；rollout mtime 2026-11-12 18:14:58 | 同组候选，非本轮默认目标 |
| 7 | 01a12512-4cf8-7341-b1e1-7a257e34d242 | CPP 课题｜AI-42 | 无本地 rollout；threadHost=remote-control（公司 PC） | 不在本机写 |
| 8 | 01a12512-0137-7ad1-96e7-e3576f09db3c | Blender 课题｜AI-41 / AI-49 | 无本地 rollout；threadHost=remote-control（公司 PC） | 不在本机写 |
| 9 | 01a06256-e19b-7ef3-9b96-5d380c41cc78 | 设计 Obsidian 个人工作台 | 无本地 rollout | **个人工作区，不同步** |

主工作台（多会话共享、但是 git checkout）：`/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台`
- 远程：`https://github.com/haoyang1987/AI-native-workflow.git`
- 当前分支：`main` @ 39d5de9（2026-09-16 19:31:02 +0800），跟踪 `origin/main`
- 已有未提交修改：`AGENTS.md`、`README.md`、`docs/project-routing.md`、`docs/taskboard-workflow.md`
- 没有 `grok-collab/`、`tasks/`、`_rules/`
- `research/` 未被 git 跟踪；目前只有 `SLG_CREATIVE_TREND/`

## 截图外、不要凭猜测批量派送的候选（仅登记）

- `K1｜个人素材学习闭环` `01a0622f-b6fa-71e3-b241-70386e6d0682`
- `K2｜个人素材学习闭环` `01a0622f-b82f-7100-8e93-99eacf956bef`
- 侧栏其它自定义组：短剧机会工作区、blender素材工作流、PC端、AI 工具与环境、旅游攻略、Railway Revival、KOA-AI-workflow（远程）
- 今日个人会话例如「制作鹈鹕骑车 SVG 动画」；产物在 `~/Documents/Codex/2026-11-19/b/`

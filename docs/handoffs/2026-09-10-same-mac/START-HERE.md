# 同一台 Mac 切换 Codex 账号：交接入口

准备日期：2026-09-10。目的：使用新 Pro 账号，继续读取这台 Mac 的既有工作流、项目与文件。**本交接不等于已经换号或新账号已验收。**

## 用户只需要做三步

1. 等当前任务结束，特别是 K2；本次准备没有中断任务或冻结队列。切换前确认面板没有 `in_progress` / 等待自动派发的任务，Codex 没有仍在执行的相关任务。
2. 在 Codex 中手动退出旧账号、登录新账号。继续使用同一个 macOS 用户，不卸载 Codex、不删除或重建本地目录、不另设 `CODEX_HOME`。
3. 打开原文件夹 `/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台`，粘贴本目录的 `NEW-ACCOUNT-PROMPT.md`。如果旧任务仍可见，优先继续原任务；如果看不到，先在原文件夹完成只读接入检查，再决定是否创建替代任务和调整绑定。

旧侧边栏、历史对话、自动记忆和新账号插件授权的可用性，需要登录后实际确认。交接不依赖它们自动出现。不能用“文件存在”冒充“账号数据已迁移”。

## 本地如何共享

同一台 Mac、同一 macOS 用户、两个 Codex 账号轮流登录：**共用原路径即可，不需要再建共享盘、复制整个工作台、同步两个副本或重新克隆。** 当前未提交成果也在这些原目录中，新账号在权限允许时可直接读取。

| 用途 | 保留的实际目录 | Git 分支 / 接手入口 |
|---|---|---|
| 通用工作流优化 | `/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台` | `main`；先读 `AGENTS.md`、`personal/POLICY.md`、`docs/task-contract.md` |
| K1 默认任务 | `/Users/zhaohaoyang/.codex/worktrees/bff3/AI 工作台` | `project/K1`；`PROJECT.md` 与对应 `runs/` |
| K1 市场机会洞察 | `/Users/zhaohaoyang/.codex/worktrees/1727/AI 工作台` | 当前 detached HEAD；原目录保留，不自动切分支 |
| K1 素材与产品复盘迭代 | `/Users/zhaohaoyang/.codex/worktrees/de7d/AI 工作台` | `codex/k1-material-product-review`；专项入口见下文 |
| K2 | `/Users/zhaohaoyang/.codex/worktrees/dc87/AI 工作台` | `project/K2`；先确认当前 AI-18 及旧 AI-15 的最新状态 |
| neo | `/Users/zhaohaoyang/.codex/worktrees/10b5/AI 工作台` | `project/neo`；`PROJECT.md` |
| 旅游攻略 | `/Users/zhaohaoyang/Documents/ChatGPT/旅游攻略` | 本地文件保留，尚无 Git 提交；先读 `README.md`、`handbook/WORK_STATUS.md` |

上表是导航，不把项目事实或业务结论写成共享规则。`.codex/worktrees` 中的项目目录不能因为名字中有 `.codex` 就被清理；但也不要把整个 `.codex` 复制或上传。

## 专项交接（同机直接读，不必解压到另一份工作区）

- K1 标签体系：`/Users/zhaohaoyang/.codex/worktrees/de7d/AI 工作台/runs/20260910-material-tagging-handoff/交接总览.md`。同目录有 `接手Agent提示词.md`、`待办与验收清单.md`、核心包与完整包。AI-14 已阶段结项，AI-17 的后续工作以实时看板和本项目最新交接为准。
- K2 Blender：`/Users/zhaohaoyang/.codex/worktrees/dc87/AI 工作台/runs/20260910-ai15-account-handoff/START-HERE.md`。同目录有 `NEW-ACCOUNT-PROMPT.txt` 与 `AI15-Blender-Handoff.zip`。**该包是早先快照；随后 AI-15 已结项、AI-18 已启动，接手不能依据旧包重开 AI-15。** 从 `PROJECT.md`、最新议题记忆与看板读取增量；历史制作脚本不能自动重跑。
- 通用 Taskboard 兼容：源码在 `/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source`；日常受控入口 `/Users/zhaohaoyang/Applications/AI 工作台 Taskboard.app`。AI-16 的剩余验收不能由本次换号准备自动完成。

## GitHub 怎样使用

- 工作流仓库：`haoyang1987/AI-native-workflow`，本次确认私有。
- Taskboard 软件仓库：`haoyang1987/AI-codex-taskboard`，本次确认私有；本机源码对应 `codex/compat-1.1.22` 的 `5b492be97af72465d43ce1318456bbb5ef57e2df`，远端一致。软件仓库的 `main` 仍为初始说明，不能拿它替代实际兼容分支。
- 本次工作流交接发布分支及确认提交以本目录 `DELIVERY.md` 为准。它是恢复/交接快照，**不是要求在原脏工作区切过去或合并**。
- 本地工作文件仍是当前环境的依据。每次同步由 Codex 审阅本轮文件后按 `docs/github-sync.md` 执行；没有自动上传、文件监听或定时同步。新账号的首次动作不是 `git pull`。
- 本次不会把原生会话、凭据、Taskboard 数据库/活动状态、视频、大型产物、旅游订单或所有历史运行文件上传 GitHub。项目原目录和已准备的专项交接包继续本地保留。完整本地文件可继续访问，不代表全盘已有远端备份。

## 记忆和能力接续

长期规则：用户级 `/Users/zhaohaoyang/.codex/AGENTS.md` 与项目 `AGENTS.md`；已确认个人偏好：`personal/POLICY.md`；待确认学习：`personal/LEARNING-CANDIDATES.md`。项目事实按对应 `PROJECT.md` / `runs/` 读取；不要全量加载所有项目历史。

本机 Skill 与 CLI 原安装保持不动。`local-inventory.json` 记录文件入口、Skill 名称/受管链接与哈希、Git HEAD 和未提交路径，不记录登录材料。它是时间点快照；实际能力与权限以新登录后的只读检查为准。不要全量重装 Skill 或重新登录所有中台。

Codex 官方文档说明本地配置及状态位于 `CODEX_HOME`（默认 `~/.codex`），其中也包括文件或系统钥匙串形式的认证材料；因此本次只保留既有安装和路径，不整体复制这个目录。[官方配置与状态位置](https://learn.chatgpt.com/docs/config-file/config-advanced#config-and-state-locations)

## 换号后验收清单

可先运行只读本机核对：

```sh
node '/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/docs/handoffs/2026-09-10-same-mac/check-local.mjs' --taskboard
```

脚本比较文件和原分支，并读取面板状态，不做修复。`changedFiles` 可能只是切换后合法新修改，不能自动拿旧快照覆盖。Skill 清单覆盖三个用户/项目入口目录，不冒充插件缓存与系统 Skill 的全量清单。若环回读取遇沙箱限制，仅为原命令申请权限，不换地址或暴露运行配置。

1. 从 Codex 账号界面确认新账号与 Pro；通过宿主 usage 工具确认可读额度，不读取认证文件，不输出账号凭据。
2. 核对以上目录、Git 分支/HEAD、未提交路径和必要产物；只比较，不自动恢复旧快照或覆盖切换后新增成果。
3. 确认用户级/项目规则能加载、实际使用的 Skill 存在。需要某中台时，再用其只读身份命令检查登录；只报告通过/失败，不展示原始配置。
4. 列出原 Codex 任务可见性。先复用原项目、原任务和原 worktree；若不可见，说明缺少哪项身份，不擅自新建替代或跨项目接管。
5. 按 manage-taskboard 使用受控 CLI 只读核对看板、所属项目和完整五字段绑定。若“我的任务”变空，先核对用户筛选；当前兼容源码的用户标识按登录邮箱派生，换号可能影响筛选/归属显示。不要因此删除旧任务、导入数据库、改历史作者、复制旧执行 turn/租约或批量改绑定。
6. 核对已有自动化与插件可见性/权限，不因为暂不可见就重复创建。没有通过接入检查前不自动重跑业务或触发旧队列。

完成接入检查后，只报告“可用 / 待确认 / 阻塞”，等待用户指定继续哪个项目、哪项工作。本准备没有执行账号切换或迁移 Taskboard 所有权。

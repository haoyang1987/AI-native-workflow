# 工作流规则镜像

本地暂存只读取仓内 `AGENTS.md` 及 `docs/` 下的 `workflow.md`、`orchestration/roles.md`、`orchestration/weekly-runbook.md`、`data/projects.md`、`data/weekly-pull.md`、`data/material-matching.md`。原文件仍是权威来源。`workspaces.json` 仅保留历史映射，路径相对 `HOME`（`~/...`），暂存和发布均不使用。脚本不采集工作区、对话、任务、账号或个人项目。发布目标库默认是 `$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/Haoyang的知识库/个人工作台`，可用 `OBSIDIAN_VAULT` 覆盖。

## 暂存

从仓库根目录选择新批次，运行 `node integrations/obsidian-publish/stage-rules.mjs output/<批次>/vault`（替换占位符）。在 `70-AI事项/工作流规则/` 生成 7 份脱敏镜像和索引，包含源路径、原文 SHA-256。缺源、路径越界、链接或已有目标目录时停止。审阅镜像差异，只使用完整批次。

## 在获准访问目标库的设备上发布

- `node integrations/obsidian-publish/publish.mjs --source output/<批次>/vault` 读取目标库并预览。范围限于工作流规则及既有 AI 专项首页、复盘和历史目录。旧议题记录只允许出现在既有清单中，无法作为发布输入。
- 如需改动尚未接管的页面，先审阅现有内容，再用 `--reviewed <JSON文件>` 提供相对路径到已审阅原文 SHA-256 的映射。不得自动为未审阅页面生成授权。
- 已获对应发布授权后才加 `--apply`。脚本用 `apply_patch` 写入，核对本批次哈希并维护 `output/obsidian-publish-state/manifest.json`。目标发生未审阅变更、已登记页面被移除或路径存在链接时停止。保留批次外清单和旧页面，不删除、不回写源文件。
- 在目标端核对链接及阅读视图。跨设备同步需另行验证。

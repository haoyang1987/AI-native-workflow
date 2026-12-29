# SKILL_CLI_PATCH：ue-material SKILL.md 接入 ue-mat 的修改说明

状态：草案，等浩洋验收后再合入团队包、飞书说明文档，并提 GitHub PR。现在没有改 SKILL.md 原文。

原则：同事仍然只对 Codex 说白话。Codex 按 skill 决定下一步，遇到下面这些固定步骤时调用 `ue-mat`。判断和确认节点继续留在 skill 里。

下文 `ue-mat` 在 Windows 上指 skill 目录里的 `ue-mat.cmd`，其他系统指 `python3 ue_mat.py`。

## 一、首次配置：本机临时解压工程目录

在 SKILL.md「开工前」增加：

> 首次执行 `ue-mat`（安装、更新、体检，或之后的资产拷贝）时，如果 `local.config.json` 里的 `local_temp_project_dir` 没有配置或仍是占位符，Codex 先问制作人：临时解压工程放在本机哪个剩余空间大的本地盘目录？不要选 NAS 或网络盘。拿到路径后，把它作为 `--temp-dir <本机目录>` 传给 `ue-mat`。`ue-mat` 会校验这个路径是本机盘、不是 NAS UNC 路径或网络盘，然后写进 `local.config.json`，以后直接复用，不再询问。
>
> `ue-mat` 退出码 5 表示还需要先配置这个目录。看到退出码 5 时按上一段询问制作人，不要自己猜一个路径。

## 二、固定步骤改为调用 ue-mat

| SKILL.md 位置 | 现在的写法 | 改为 |
| --- | --- | --- |
| 安装与更新 | Windows 上运行 `install_or_update.ps1` | 安装：`ue-mat install`；更新：`ue-mat update`。仍由原脚本执行，已有 `local.config.json` 不会被覆盖。装好后跑一次 `ue-mat doctor`，把 FAIL 项告诉制作人 |
| 开工前第 1 条，读本机配置 | 读 `local.config.json` | 不变。路径仍只从 `local.config.json` 读取 |
| 制作步骤第 4、5、6 步的自动检查 | 先自动检查和 AI 看片 | 自动检查改为 `ue-mat qc check --run-dir <本轮导出目录> --report-dir <本轮报告目录>`。导出目录按流程 v2 第 1 步 2A 统一导出逐帧、事件、规格和资产清单。退出码 1 或 3 都不算通过，把报告里的不通过项和数据不足项交给制作人看。AI 看片不变 |
| 制作步骤第 9 步，制作档案 | 写制作档案：每步轮数、耗时、每轮反馈原话、自动检查和 AI 看片查出的问题 | 改为 `ue-mat record build --asset-id <素材编号> --round 示意图=<目录> --round layout=<目录> --round 成片=<目录> --spec-card <规格卡> --qc-report <qc_report.json> --ai-review <AI 看片结果>` |
| 制作档案与使用记录第 2 条，预览 | `python sync_usage_log.py --config local.config.json --input <草稿> --dry-run` | `ue-mat log check --input <本条素材的记录草稿.json>` |
| 制作档案与使用记录第 3 条，推送 | `python sync_usage_log.py --config local.config.json --input <草稿> --push` | 制作人确认预览后：`ue-mat log sync --input <本条素材的记录草稿.json>`。只想再预览一次用 `ue-mat log sync --input <草稿> --dry-run` |

使用记录的规则不变：先给制作人看脱敏预览，确认后才推送；发现敏感内容先删掉再跑；推送失败保留本地记录，不改推别的分支。

## 三、P1 工作副本可调用的步骤

接入团队包前先在工作副本核验。实际工程约定见 RENDER.md。

| 步骤 | 工作副本调用 | 已定口径 |
| --- | --- | --- |
| 选景核资产时查 NAS 资产 | `ue-mat asset index` / `ue-mat asset list` | 先建 KOA 压缩包索引，再接按需拷贝 |
| 开工时取一套场景和角色 | `ue-mat asset pull --kit <套件>` | 只读拷贝，解压到 `local_temp_project_dir`，绝不往 NAS 解压 |
| 做完清理临时副本 | `ue-mat asset clean --id <登记ID> --dry-run`，核对后去掉预演参数 | 只清理本工具登记的临时目录 |
| 第 8 步三尺寸 | `ue-mat render sizes --project-dir <工程目录> --dry-run`，正式执行时去掉预演参数 | 定稿工程里预先放好三画幅相机，原生重渲，不靠裁切 |
| 正式叫号后台账回填 | `ue-mat record ledger --asset-id <asset_id> --material-id <material_id>` | 回填到同一条两段式编号记录，不另造第二套号 |

## 四、继续留在 skill 里的判断和确认

- 开工前读 knowledge/ 知识包，填「本次引用规律 ID」和「本次验证假设」。
- 原片拆解和规格卡怎么写；规格卡由制作人自行确认。
- 选哪个场景、选哪套角色，资产是否整套齐全，有缺口时列备选方案并由制作人自行确认。
- 示意图、layout、成片怎么做，画面好不好。
- AI 看片意见的整理和制作人勾选。
- 各步制作人自行确认的节点。
- 6 条完整资产标准、比例与材质、开火动作与特效同步、只读和 UE 锁等硬规则。

## 五、团队说明文档（README_TEAM / 飞书）同步时的建议

- 指令 1 安装、指令 2 更新：把“放到 skills 目录”之后的执行改为让 Codex 调用 `ue-mat install` / `ue-mat update`，并在首次执行时询问本机临时解压目录。
- 指令 4 同步使用记录：预览改为 `ue-mat log check`，推送改为 `ue-mat log sync`。
- 仍然只给同事发给 Codex 的白话指令，不要求同事自己敲命令。

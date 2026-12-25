---
name: material-weekly-loop
description: 用于 K1、K2、K3 素材工作流的周循环任务：每周用 AdClaw 抓数并回填正式编号、写周报和台账、起草创意单、导出提交清单、登记网页线或 UE 线的成片。不用于一次性查询、单纯解释素材或不在周循环里的生成请求。
---

# 素材周循环

先读仓库根目录 `AGENTS.md`，再按本次 BRIEF 要做的事读对应说明。只做 BRIEF 写明的步骤。

## 选做法

| 本次要做 | 读 | 写到 |
|---|---|---|
| 抓数、回填、周报 | `workflow/data/weekly-pull.md`、`workflow/data/material-matching.md` | 项目分支 `pulls/<YYYY-Www>/`、`ledger.csv`、`weekly/<YYYY-Www>.md` |
| 起草创意单 | `workflow/README.md`、`templates/creative-card.md`；涉及方向判断时加读 `reference/publishing-principles.md` | 项目分支 `cards/` |
| 网页线制作 | `workflow/lines/templates.md`、`workflow/lines/web-playable.md` | 成片按内部编号命名；`ledger.csv` 记模板号、版本、`params_sha` |
| UE 线制作 | `workflow/lines/templates.md`、`workflow/lines/ue.md` | 模板脚本和参数进 git；成片按内部编号命名；`ledger.csv` 记模板号、版本、`params_sha` |
| 新建或升级模板 | `workflow/lines/templates.md`、`templates/template-card.md` | `tools/material-templates/<web 或 ue>/<模板号>/`；更新模板登记表 |
| 导出提交清单 | `workflow/data/material-matching.md#匹配流程` | 发给 Grok 的清单 |

## 开工前

1. 确认当前在哪个分支。项目工作只在 `project/<项目>` 分支写；在 `main` 上只改共享规则、模板和工具。
2. 读项目分支的 `PROJECT.md`。K1 先确认本次包体范围；K3 只按 label name 记录，不发起依赖 K3 项目身份的 AdClaw 调用。
3. 确认这台终端有本次需要的工具：抓数要 AdClaw 已登录；网页线要 Mac；UE 线要公司 PC。缺了就以 ASK 报 Grok，不换别的路绕过去。

## 做的时候

- AdClaw 只读。查询参数、行数、是否截断写进 `query.md`，不写凭据和带授权的链接。
- 正式编号只填叫号系统返回值。对不上标“待回填”。
- 缺失和未成熟的数据留空，不填 0。
- 改台账已有的值时，在 `notes` 写旧值、新值和原因。
- 做模板变体时，构建前先用模板的 `params.schema.json` 校验参数文件。越界、或模板还不是“可用”状态却要改数值，就以 ASK 报 Grok，不自行改范围。

## 交付

以 EXIT 通知 Grok 一次，附：

- 写了哪些文件（分支 + 路径）和提交号；
- 抓数的行数、是否截断、待回填数量（抓数任务）；
- 技术检查结果、表达检查初筛、效率五个数（制作任务）；
- 没做完的部分和原因。

需要浩洋决定的事以 ASK 报 Grok，不自行决定。

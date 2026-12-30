# AI Native Workflow

以 AI 为核心的游戏买量素材工作流。

**终局目标**（浩洋 2026-12-25 定）：获客全流程自动化。

```text
市场抓取 → 规律更新 → 写创意单 → 出片（网页线 / UE 线）→ 质检
  → 提交叫号 → 投放 → 抓数 → 规律更新
```

现阶段「提交叫号」「投放」由人做，见 [`AGENTS.md`](AGENTS.md#硬规则) 第 1 条。其他环节先跑稳，连续 4 周不用人改，再提议去掉人工确认。

仓库分两块：

- **工作流**：每周照着跑的做法，产出素材。
- **课题**：为了让工作流出更多赢家而开的研究和建设。结论写回工作流的规则、模板和创意单。

## 工作流

```text
周一抓数 → 周报 → 选方向 → 制作（WEB 网页试玩录屏 / UE）→ 质检 → 浩洋提交叫号 → UA 上线 → 下周一抓数
```

完整流程图（角色分工、仓库边界、每周主循环、两条制作线、质检和课题反哺）：

```mermaid
flowchart TB
  %% ===== 角色与仓库边界（图例） =====
  subgraph LEGEND["角色与分工"]
    direction LR
    lH["浩洋<br/>定目标、选方向、确认、定稿<br/>提交叫号、合并 PR"]
    lJ["Jarvis（Grok Bot）<br/>日常统筹：写任务卡、派活<br/>收结果、汇总周报"]
    lC["Codex<br/>执行：公司 PC 做 UE 线和每周抓数<br/>Mac 做网页线"]
    lG["Gemini 等<br/>创意案和独立评审"]
    lK["Kiro<br/>大方案和评审"]
    lU["UA（人）<br/>上线测试素材"]
    lH ~~~ lJ ~~~ lC ~~~ lG ~~~ lK ~~~ lU
  end
  subgraph REPO["仓库边界"]
    direction LR
    rM["main<br/>共享规则、模板和工具"]
    rP["project/K1 · project/K2 · project/K3<br/>项目事实、台账、创意单、抓数记录、周报和课题结果"]
    rM ~~~ rP
  end

  %% ===== 主循环：每周工作流 =====
  pull["① 周一抓数<br/>Codex · 公司 PC<br/>回填正式编号"]
  report["② 周报<br/>Codex 出稿 · Jarvis 汇总给浩洋"]
  pick["③ 选方向<br/>浩洋选"]
  card["④ 写创意单<br/>Jarvis 起草，或派 Gemini 出创意案<br/>按创意单需要选线<br/>两样都要或说不清：两条线同题各做一版"]
  pull --> report --> pick --> card

  web["网页试玩录屏线 WEB<br/>Codex · Mac<br/>适合：真的能玩、玩法逻辑多、要大量数值变体<br/>AI 做网页试玩，脚本跑一局并录成视频"]

  subgraph UE["UE 制作线 · Codex · 公司 PC"]
    direction TB
    spec["规格卡<br/>制作人自行确认"]
    sketch["场景示意图<br/>制作人选定场景"]
    layout["短试片 / layout<br/>制作人确认风格和战斗节奏"]
    film["约 45 秒成片<br/>制作人确认 · 画面锁定"]
    audio["配音效与 BGM<br/>默认不加人声配音"]
    sizes["三尺寸 9:16 / 16:9 / 1:1<br/>UE 原生重渲，不裁切"]
    spec --> sketch --> layout --> film --> audio --> sizes
  end

  card -->|"WEB"| web
  card -->|"UE"| spec

  subgraph QC["质检"]
    direction TB
    tech["技术合格<br/>六项 AV 检查 · 不合格自动打回"]
    expr["表达合格<br/>AI 截关键帧初筛 · 人复核，人决定"]
    tech --> expr
  end

  web --> tech
  sizes --> tech

  submit["⑤ 提交<br/>AI 出提交清单"]
  human["人工边界<br/>浩洋提交叫号 → UA 上线投放"]
  nextpull["下周一抓数<br/>结果回流，进入下一轮"]
  market["市场表现（第三层检查）<br/>CTR、IPM、CPI、3 秒播放率<br/>只有这一层定输赢<br/>投放数据回素材规律库"]

  expr -->|"两层都过"| submit --> human --> nextpull --> market
  nextpull -->|"下一周"| pull
  expr -.->|"不合格，退回并写明哪一项没过"| card

  %% ===== 课题反哺 =====
  subgraph TOPICS["课题 · 结论写回工作流的规则、模板和创意单"]
    direction LR
    cp["素材规律库 · 长期，每周转<br/>反哺：K1 每周方向周报<br/>K2 创意单和模板参数"]
    ev["入口兴趣到长期价值 · 一次性，2027-03 收尾<br/>反哺：K2 下一批素材方向"]
    ual["UE 素材库 · 建设，分阶段<br/>反哺：UE 线选材"]
    cp ~~~ ev ~~~ ual
  end


  %% 只用于排版
  LEGEND ~~~ pull
  market ~~~ TOPICS

  classDef step fill:#dbeafe,stroke:#2563eb,color:#0f172a
  classDef line fill:#dcfce7,stroke:#16a34a,color:#0f172a
  classDef check fill:#fef3c7,stroke:#d97706,color:#0f172a
  classDef human fill:#ffe4e6,stroke:#e11d48,color:#0f172a
  classDef topic fill:#f3e8ff,stroke:#9333ea,color:#0f172a
  classDef neutral fill:#f1f5f9,stroke:#64748b,color:#0f172a

  class pull,report,card,submit,nextpull step
  class pick,human human
  class web,spec,sketch,layout,film,audio,sizes line
  class tech,expr,market check
  class cp,ev,ual topic
  class lH,lJ,lC,lG,lK,lU,rM,rP neutral

  style UE fill:#f0fdf4,stroke:#16a34a,color:#0f172a
  style QC fill:#fffbeb,stroke:#d97706,color:#0f172a
  style TOPICS fill:#faf5ff,stroke:#9333ea,color:#0f172a
  style LEGEND fill:#f8fafc,stroke:#94a3b8,color:#0f172a
  style REPO fill:#f8fafc,stroke:#94a3b8,color:#0f172a
```

每条 UE 素材由制作人负责。示意图前先填一页[规格卡](workflow/lines/ue-spec-card.md)，过程改动由制作人自行确认，不加抽查。试点看首条成片耗时、每步返工轮数、卡点数和制作人打分。正式叫号 skill 接入后再看投放结果对同期。

| 想知道 | 看 |
|---|---|
| 目标、两条制作线、每周循环、三层检查、效率五个数 | [业务工作流](workflow/README.md) |
| 谁在哪台机器做什么、事实存在哪 | [角色与终端](workflow/roles.md) |
| 每周一到周五具体做什么 | [每周操作](workflow/weekly-runbook.md) |
| Grok 怎么接手 | [接手说明](workflow/grok-handoff.md) |
| 两条制作线 | [网页试玩录屏线](workflow/lines/web-playable.md) · [UE 线](workflow/lines/ue.md) · [素材模板规范](workflow/lines/templates.md) |
| 数据怎么抓、编号怎么对、项目怎么路由 | [每周抓数](workflow/data/weekly-pull.md) · [编号匹配](workflow/data/material-matching.md) · [项目路由](workflow/data/projects.md) |
| 用了哪些 AI 能力、怎么接新的 | [能力登记表](workflow/capabilities.md) |
| 不定期评审 | [评审](workflow/review.md) |
| 流程最近改了什么、以后怎么记录更新 | [工作流变更记录](workflow/CHANGELOG.md) |
| 工具的已知问题 | [待办](workflow/backlog.md) |

## 课题

一个课题一个文件夹，打开就是它的计划。实时进度在 Jarvis 的任务卡，这张表只在换阶段时更新。怎么新开课题见 [`topics/`](topics/README.md)。

| 课题 | 类型 | 要回答什么 | 阶段（截至 2026-12-25） | 结论用在哪 |
|---|---|---|---|---|
| [素材规律库](topics/creative-patterns/README.md) | 长期，每周转 | 哪些内容和画面特征，与投放数据关联高 | 计划已合并，阶段 0（词典 v1.1）待派 | K1 每周方向周报；K2 创意单和模板参数 |
| [入口兴趣到长期价值](topics/entry-to-value/README.md) | 一次性，2027-03 收尾 | 哪些素材表达拉来的人，留得住、肯付费 | 已做历史对照，下一轮实验未启动 | K2 下一批素材方向 |
| [UE 素材库](topics/ue-asset-library/README.md) | 建设，分阶段 | 公司 UE 资产怎么按整套选材、自动入库、再共享给创意团队 | 方案已定（2026-12-23），从阶段 0 起 | UE 线选材 |
| [自主研究系统](topics/research-lab/README.md) | 长期，每周转 | 持续整理全量信息源、自主深研并定期沉淀可验证结论 | 计划待合并，第 1 周（信息源与问题清单）启动（2026-12-29） | `knowledge/` 知识包、每周研究周报、月度深度报告 |

不用公司数据的课题（SLG 市场雷达、扩圈方向、副业等）放在 [research-hub](https://github.com/haoyang1987/research-hub)。

## 项目

| 项目 | 要找什么 | 分支 |
|---|---|---|
| K1（老项目，中世纪写实） | 能跑赢当前主力素材的新机会 | `project/K1` |
| K2（新项目） | 用户群够大、吸量够强的素材方向 | `project/K2` |
| K3（新项目） | 验证移动堡垒玩法 | `project/K3` |

`main` 只放共享规则、模板和工具。项目事实、台账、创意单、抓数记录、周报和课题结果放在各项目分支。

## 谁做什么

| 谁 | 做 |
|---|---|
| 浩洋 | 定目标、选方向、批费用、提交叫号、合并 PR |
| Jarvis（Grok Bot） | 日常统筹：写任务卡、派活、收结果、发飞书、请浩洋拍板 |
| Codex | 执行：公司 PC 做 UE 线和每周抓数，Mac 做网页线 |
| Kiro | 大方案和评审 |
| Gemini 等 | 创意案和独立评审 |

细则见[角色与终端](workflow/roles.md)。

## 目录

```text
workflow/    工作流：周循环、分工、两条制作线、抓数和编号、能力登记、评审、待办
topics/      课题：一个课题一个文件夹
reference/   参考资料和方法：发行先验、渠道规格、竞品试玩拆解、安全
decisions/   为什么这样设计（决定记录），以及 2026-12-22 之前的归档
templates/   创意单、台账、周报、能力卡、项目事实
personal/    浩洋确认过的长期偏好和学习候选
tools/       工具代码：制作和质检工具、同步发布、素材模板、试玩样例、测试脚本
AGENTS.md    所有 AI 共用的硬规则
CONTEXT.md   术语
```

## AI 从哪里开始

所有 AI 先读 [`AGENTS.md`](AGENTS.md)，里面按角色列了接着读什么。术语见 [`CONTEXT.md`](CONTEXT.md)。只读本次要用的文件，不通读历史。

## 测试

从仓库根目录运行 `npm test`。它会依次执行 `node --test`、Python 单测和 Markdown 相对链接检查。Python 单测需要 `fastjsonschema`；`tools/packages/factoryctl/nodes/test_gate.py` 还需要 Pillow。

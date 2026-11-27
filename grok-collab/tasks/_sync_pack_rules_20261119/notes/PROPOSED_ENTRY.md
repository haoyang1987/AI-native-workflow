# 待父端审落后才能写的最小入口（本轮未落盘到 Mac）

原则：不覆盖任何已有 AGENTS.md/README.md；不写 `~/.codex/AGENTS.md`；不污染副业/个人工作区；不改 git 已跟踪文件、不 checkout、不提交、不推 GitHub；市场会话工作树 1727 在 rollout 仍可能活动时不写入。

## 建议路径（新目录，不与根 AGENTS.md 撞名）

在主工作台未跟踪的 `research/` 下新增：

```
/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/research/_company_rules/
  README.md              # 精确镜像 box _rules/README.md
  AGENTS.md              # 精确镜像 box _rules/AGENTS.md（不是工作台根 AGENTS.md）
  TRIAL_20261118.md      # 精确镜像
  K2.md                  # 精确镜像
  NEO.md                 # 精确镜像
  CHANGELOG.md           # 精确镜像
  START.md               # 短启动入口（新文本，只能 Jarvis/父端落笔）
```

可选任务层（仍算新文件，需审）：

```
research/WWW_OVERSEAS_CREATIVE/BRIEF_S0.md
research/WWW_OVERSEAS_CREATIVE/BRIEF_S1.md
research/K1_CLIP_WINRATE/BRIEF.md
```

SLG 两份 BRIEF 已在对应目录且 SHA 一致，不必再写。

不要把规则放进：
- `~/Documents/Codex/2026-11-19/slg-ai-slg`（今日研究产物）
- `~/Documents/Codex/2026-11-16/roi-html-adclaw-roi-top10`（月报产物）
- `~/Documents/Codex/` 根或其它日期目录
- `~/Documents/neo pals`、`~/Documents/New project`、短剧目录、旅游攻略

## 工作树可见性（必须单独决定）

三个目标会话的 header cwd 是 git worktree，不是主 checkout。主工作台 `research/` 不会自动出现在 1727/de7d/bff3。父端审过之后，可选：

1. 市场会话确认空闲后，把同一 `_company_rules/` 精确镜像到 1727（先备份、校 SHA）；
2. 复盘会话工作树 de7d 同步一份；
3. 或只在下次新会话/新阶段把 cwd 指到主工作台，或在短消息里给出绝对路径。

在 1727 空闲前，不要为了同步去改它。其中已有未跟踪产物 `runs/20261118-wild-water-world-overseas/`。

## 不建议的写法

- 用现行 `_rules/AGENTS.md` 覆盖工作台根 `AGENTS.md` 或 `~/.codex/AGENTS.md`
- 在未审补丁的情况下改写已有根 AGENTS.md 来“加一段指针”
- 向 Codex queue 发送会启动/续跑任务的消息
- 在 app-server 持锁时 `codex exec resume`

## 若父端允许给已有根 AGENTS.md 追加指针（仅草稿，未应用）

只追加、不改原文；应用前必须先备份原文件（保留 mtime/内容），并确认 SHA 仍是 `a01eaeba3e03e185eaf8564652fc19aaad7841d3fa89c0e171da771028f33f4c`，否则停止。草稿见 `POINTER_APPEND_DRAFT.md`。

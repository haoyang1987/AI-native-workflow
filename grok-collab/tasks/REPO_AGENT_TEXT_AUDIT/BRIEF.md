# BRIEF · JAR-53 / REPO_AGENT_TEXT_AUDIT · 阶段 agent_text_audit

- hop: 1
- 档位：6.2 astra ultra（CLI：`-m gpt-6.2-astra` + `-c model_reasoning_effort=ultra`），速度 default，开新会话，不 resume
- 执行机：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）
- 规则：只读本目录 `rules/AGENTS_s6.md`（即 AGENTS §6）、本 BRIEF、`rules/codex-dispatch.md`、`PROMPT.md`。不读 TASK 历史（除本 BRIEF 指定）。不读 `/workspace/tasks/_rules/AGENTS.md` 原文件（有未确认 Diff）。
- 审计仓库副本（独立）：`C:\Users\Administrator\AINW_AUDIT_JAR53\AI-native-workflow`（禁止改 `D:\orca\AI-native-workflow` 与 Orca 配置）
- 派活工作目录：`C:\Users\Administrator\AINW_AUDIT_JAR53`

## 目标一句话
对 GitHub 私有仓 `haoyang1987/AI-native-workflow` 的 agent 面向非结构化文本做审计盘点/分类/可执行化提案与盲测消融评分卡，按图片 prompt 原文执行；允许在审计副本内直接删改对应正文；派活侧不 push。

## 课题定位与完整目标
本仓是公司 AI-native 工作流与规则/技能/架构说明的主库。agent 读入的 AGENTS、skills、cursor rules、architecture/spec markdown 占用上下文；目标是弄清哪些文字真正赚回窗口成本，把能自动化的约束迁到 lint/type/test，只保留不可约的判断类短文。本阶段是审计与证据，不是立刻改主库。

## 最终要达成的目标
交付一份可复核的审计报告与 scorecard：每份文档/规则/技能的字节与三类分类；可执行化提案（patch/对照表，落在 audit-out）；盲测消融若能跑则有预注册剪枝规则与分数证据，跑不了则如实写原因；建议删除/转检查/保留的清单。源文件保持原样，待浩洋采纳后再改。

## 当前版本与包/CONFIG 锁 SHA
- 仓库：`haoyang1987/AI-native-workflow`，分支 `main`
- 审计对象 commit：`b5015be44d693f981dae133d677fcdf3520fcba0`
- 公司 PC `D:\orca\AI-native-workflow` 已核等于该 SHA，本任务不得覆盖它；只用独立副本
- 本任务无游戏 CONFIG / 出包锁

## 冻结项与禁改项
- **禁止** push、合并 main、`--force`、删改旧历史备份
- 剪枝按 prompt 可直接改审计副本；派活侧不 push
- **不要**改 `/workspace/tasks/_rules/AGENTS.md`（那份 Diff 还在等浩洋确认）
- **不要**动公司 PC 上的 Grok daemon、任务目录、定时例程；不建新 Bot；不碰个人项目；不改 `D:\orca` 内 Orca 配置
- 消融实验若要再开 Codex：只在隔离副本/独立 worktree，本地实验分支，各条件提交只能差「被测文本」；**禁止**把实验提交推到远端；额度/隔离/裁判做不到就如实写，**禁止编造分数**
- 不得真实上传/提交/发布（C14）；不把密钥、token、webhook 写入任何产物
- 不要周期性 wait/sleep/轮询；跑完由 runner 调本机 `notify_exit.py`

## 硬门与验收
交付合格标准：
- `audit-out/REPORT.md`（中文为主可含英文专名）：盘点表（路径、字节、三类分类）、可执行化提案索引、scorecard、未打开文档清单、消融结果或未跑原因
- `audit-out/INVENTORY.csv` 或同等机器可读盘点
- `audit-out/PROPOSALS/`：对照表/patch 提案（不直接改源）
- `STATUS.md` 中文 UTF-8
- `out/EXIT_agent_text_audit.json`：result/session/stage/evidence（含 REPORT、INVENTORY、STATUS、HEADER 证据的 path+sha256）
- HEADER 必须为 `gpt-6.2-astra` + reasoning effort `ultra` + service tier `default`；不符则 runner 终止，不静默回退

必须检查项：
- 未 push、未改 D:\orca、未改 box `_rules/AGENTS.md`
- 消融分数若给出，必须附可复核证据路径；否则明确写未跑

可选改进项：
- 若时间有余，可附最小 lint/test 草样于 `audit-out/PROPOSALS/`（仍不进源树）

谁能决定：
- 是否采纳删除/转检查：浩洋
- 本阶段审计是否收口：runner 校验 EXIT，Jarvis 抽查

## 浩洋最新原话（仍生效）
「用codex 6.2 astra ultra执行图片中的prompt，来审计我们的GitHub仓库」（t1731u）

## 当前一步与下一步
当前一步：在独立副本上按 PROMPT 原文完成盘点→分类→提案→尽量盲测消融→scorecard→EXIT。
下一步：Jarvis 抽查报告后交浩洋决定是否采纳提案。

## 已知软注
- 图片附件子代理读不到；PROMPT 已含图片原文，必须原样执行其步骤，硬约束优先于其中的删除动作
- 公司 PC 无 GitHub 登录；副本已从本机 `D:\orca\AI-native-workflow` 克隆，勿再向远端匿名拉
- Windows tar 会弄坏中文文件名；不要用 tar 解压本仓
- 不要周期性轮询；截止只作兜底

## 截止时间
预估截止：2026-12-10 03:02 Asia/Shanghai（自派活约 90 分钟）。若 HEADER_OK 时刻晚于本 BRIEF 写入超过 15 分钟，则改为自 HEADER_OK 起 90 分钟，并把实际截止写入 STATUS / HEADER.json。

## 产物与通知
- STATUS：`STATUS.md`
- EXIT：`out/EXIT_agent_text_audit.json`
- 审计输出：`audit-out/`（也可同步写在仓库副本旁的派活根目录 `audit-out/`，以 STATUS 标明权威路径）
- runner 校验完 EXIT 或 ASK 后立刻调用本机 `notify_exit.py`（task=JAR-53）；不得把密钥或 URL 写入产物

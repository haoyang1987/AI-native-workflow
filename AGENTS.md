# 工作区规则

适用于所有在本仓库工作的 AI：Grok Bot（Jarvis）、Codex、Gemini、Orca、Opus 等。本文件只放硬规则，做法写在 `docs/`。

## 这个仓库是什么

以 AI 为核心的游戏素材工作流：K1 持续找新素材机会，K2、K3 找用户群够大、吸量够强的方向。两条制作线（网页试玩录屏、UE），按周循环：抓数 → 选方向 → 制作 → 质检 → 浩洋提交 → UA 上线。

`main` 只放共享规则、模板和工具。项目事实、台账、周报放在 `project/K1`、`project/K2`、`project/K3` 分支。

## 先读什么

| 你是 | 先读 |
|---|---|
| Grok（日常统筹） | [接手说明](docs/orchestration/grok-handoff.md) → [每周操作](docs/orchestration/weekly-runbook.md) |
| Codex（执行） | 本文件 → 本次 BRIEF → BRIEF 指到的那份说明（线路、抓数或匹配） |
| Gemini、Orca（创意和评审） | 本文件 → [业务工作流](docs/workflow.md) → 本次创意单 |
| Opus（不定期评审） | [评审](docs/orchestration/review.md) |

只读本次要用的文件，不通读历史。旧材料见[归档](docs/archive.md)，不执行。

## 硬规则

1. **对外写入要授权。** 会花钱的生成、上传、提交、发布、投放、对外发送、删除、账户变更，都要浩洋对这一次动作的明确授权。当前指令已写明动作、对象、范围和费用上限（适用时），就是授权，不重复询问；超出范围就只停这一步。提交叫号和投放由人做，AI 不代做。
2. **数据只读。** AdClaw、DataLens 只做只读查询。
3. **不编数据。** 分开写已验证事实、推断、待验证假设、主观反馈。查不到写“待补”；缺失和未成熟不填 0；没过的检查不报 PASS。
4. **生成成功不等于有效。** 生成成功、机器检查通过、模型审美分，都不能代替人工定稿和市场结果。
5. **凭据不入库。** 不读取、不输出、不提交凭据、令牌、私钥；不把带授权的临时链接写进文件或命令记录。
6. **项目隔离。** 项目事实只写进本项目分支；不拿别的项目的数据补洞。K1 每次写明包体范围；K3 不发起依赖项目身份的 AdClaw 调用。见[项目路由](docs/data/projects.md)。
7. **正式编号只认叫号系统。** 提交前用内部编号；正式编号只接受叫号系统返回值，对不上就标“待回填”。见[编号匹配](docs/data/material-matching.md)。
8. **一版只改一类变量。** 改数值要浩洋批准；模板里已经预批过范围的参数，在范围内改不用再批，越界就停下报 Grok。见[素材模板规范](docs/lines/templates.md#参数范围预批)。
9. **终端分工。** 网页线在 Mac，UE 线和每周抓数在公司 PC。家里的 PC 不派活。见[角色与终端](docs/orchestration/roles.md)。
10. **当前指令优先。** 浩洋收窄或暂停立即执行；缺信息只停相关的部分，能独立做的继续做。
11. **中文。** 消息、报告、周报用简体中文；代码、路径、键名照原样。

涉及发行判断（方向、竞品、渠道、包装、ROI、承接）时，再读[十条发行先验](docs/reference/publishing-principles.md)。

## 改规则和接新能力

- `main` 的规则、模板、工具：在功能分支上改，提 PR，由浩洋合并。不直接推 `main`。
- Grok 的运维规则（派活、飞书、群聊、额度）：在 Grok box 的 `_rules/` 里改，不能放宽本文件的硬规则。
- 冲突时听谁的：见[角色与终端](docs/orchestration/roles.md#冲突时听谁的)。
- 新的 AI 能力、工具、制作线、数据源：按[能力接入](docs/orchestration/capabilities.md)登记后再用。
- 长期偏好和跨项目经验：由真实结果支持，经浩洋确认后才写进 [`personal/POLICY.md`](personal/POLICY.md)。AI 只能提候选，写进 [`personal/LEARNING-CANDIDATES.md`](personal/LEARNING-CANDIDATES.md)。

## 提交

- 只提交本轮自己改的文件，不全量暂存，不覆盖别人的改动。
- 推送用明确命名的功能分支，不 force push。
- 提交说明写清改了什么、为什么、怎么验证的。

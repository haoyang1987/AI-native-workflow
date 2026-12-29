# AI-19：调度提示词剩余重复审查（只读）

范围：仅审查 `1.1.22-personal-compat.4` 的 `project-serial-dispatch.mjs`、`worker-20x.mjs` 与 `issue-memory.mjs` 的派发、steer、packet/instructions 构造；不把 compat.4 已移除的 execution history、memoryState 或政策副本计入。

## 结论

**没有可安全落地的 `delete:`、`yagni:` 或 `shrink:` 发现。** 剩余的表层复述均承担一个不同的后备路径、执行阶段或不可省略的边界；为减少字节而删会削弱 `issueMemory` 未注入、旧议题或 Worker 20X 不可使用 `taskctl` 时的合同。

## 已验证事实

- `/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.4/server/project-serial-dispatch.mjs:222-231` 的桌面首轮提示同时服务有、无 `issueMemory` 两条路径：`memory` 和其 instructions 由可选链加入（226-227），但正文、评论、附件和 `sourceFingerprint` 均始终随 packet 发送（231）。因此 224、228-229 中看似与 `issue-memory.mjs` 重合的约束仍是无记忆服务时的后备合同。
- 同文件 `274-281` 的 steer 只携带新评论的序列化快照；`276` 要求通过 `taskctl` 重读该评论和附件，与首轮 `224` 的完整来源/绑定核对不是同一阶段。删去它会使即时修正缺少最新来源与附件的核验路径。
- `/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.4/server/issue-memory.mjs:263-269` 各自分别约束写入目标、变更语义、生命周期/来源失效、回执格式和交付前状态；其中 267 的 JSON schema 与 268 的服务回执条件互补，不能合并为仅“写回执”。
- `/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.4/server/worker-20x.mjs:116-120` 为 Worker 20X 单独建立了不使用 `taskctl` 或 board credentials 的 packet 协议；它没有拼入 `issueMemory.instructions()`，故与桌面提示的相似内容不是可直接删除的副本。
- 可比的源码行字节数（UTF-8，包含源代码引号/缩进，不等于实际模型 token）：桌面首轮 224/228/229 分别为 517/451/239 B；议题记忆 263/265/268/269 分别为 151/372/450/129 B。数值只用于定位复查优先级，不能证明可以安全删除。

## 已否决的表层候选

- `project-serial-dispatch.mjs:224` — **Ponytail 标签：`shrink:`（否决）**。其中“下方资料、指纹一致可复用、指纹变化重读”的文字与 `issue-memory.mjs:265,269` 相近；但 227 是条件性加入，224 为无 `issueMemory` 的完整来源/绑定与附件处理后备。最小改动建议：**不改**。
- `project-serial-dispatch.mjs:228` 对比 `issue-memory.mjs:268` — **Ponytail 标签：`shrink:`（否决）**。两处都提及最终可读结果和 `in_review`，但前者涵盖派发队列生命周期和无专属记忆回退，后者涵盖 memory checkpoint 的提交后条件。最小改动建议：**不改**。
- `worker-20x.mjs:116` 对比 `issue-memory.mjs:263-269` — **Ponytail 标签：`shrink:`（否决）**。Worker 没有调用后者，且必须明确禁止 taskctl/凭据、限定 `memory.md` 与 JSON 回传；最小改动建议：**不改**。

## 推断与未知

- 推断：若未来废除 `issueMemory` 可选路径，并用同一、已测试的 packet/instructions 生成器覆盖桌面与 Worker，才可能合并部分来源/交付措辞；这会改变兼容边界，超出 AI-19 的最小精简。
- 未知：本次未调用真实模型，不能从字节数推出 token、费用、时延或执行质量变化。
- 未知：在该 release 的限定名称检索中未发现与这三模块同名的测试文件；是否由更高层集成测试覆盖需由主实现者按其实际测试入口确认。

## 必要测试

无代码改动，因此本子任务不要求新增或运行测试。若后续有人仍决定合并首轮文本，最低限度应覆盖：

1. `issueMemory` 缺失时，`turn/start` 仍含正文、评论、附件、完整绑定和来源失效后的重读指示。
2. `issueMemory` ready 时，来源指纹不变可复用、变化时要求重读；`state.json` 仍不可手改。
3. Worker 20X 的 packet 路径仍不要求 `taskctl` 或 board credentials，并保留 checkpoint 字段来源规则。
4. `turn/steer` 仍绑定当前 turn，并处理新评论及附件、保持 FIFO/其他议题隔离。

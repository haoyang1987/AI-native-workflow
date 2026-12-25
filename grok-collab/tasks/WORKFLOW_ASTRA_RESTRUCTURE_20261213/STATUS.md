# STATUS · WORKFLOW_ASTRA_RESTRUCTURE_20261213

- 目标：公司 PC Codex gpt-6.3-astra ultra 基于现行工作流做整体梳理/结构优化/精简方案（含旧 task board 删除范围评估）
- 阶段：restructure_review · **已启动**
- 执行机：BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）
- 工作目录：`C:\Users\Administrator\workflow_astra_restructure_20261213`
- 主仓只读查阅：`D:\orca\AI-native-workflow`（main @ b5015be）

## 会话头（HEADER_OK，Asia/Shanghai）

| 项 | 值 |
|---|---|
| session | `01a26f67-5f57-7050-89ab-e5d706a2cef1` |
| model | gpt-6.3-astra |
| reasoning effort | ultra |
| speed | default |
| HEADER | HEADER_OK @ 2026-12-13 20:37:08 +08 |
| started | 2026-12-13 20:36:08 +08 |
| runner_pid | 24404 |
| codex_pid（cmd 包装） | 3104 |

## 参考材料是否交给 Codex

**是。** 启动前已写入 materials，并在 PROMPT 末尾点名：
- `materials/REFERENCE_20261213_深度体检_规则架构.md`（浩洋 20:28；只作参考，非必须照做）
- 并写明：浩洋 20:26 对旧 task board「可考虑删掉」以后来的为准；报告 5.4 保留 Taskboard 建议只作对照

## 完成后通知

- 主路径：runner 结束调用 `%USERPROFILE%\.config\codex-dispatch\notify_exit.py`（本机已存在 NOTIFY_OK）
- 截止兜底：本 executor 侧无 UpdateRoutine；请父端如需补一次性截止例程（约 HEADER_OK + 1.5h ≈ 22:07 Asia/Shanghai）
- 不轮询

## 产物预期

- PC：`...\deliverables\workflow_astra_restructure_20261213.html`
- 完成后复制回盒子：`/workspace/tasks/WORKFLOW_ASTRA_RESTRUCTURE_20261213/deliverables/`
- 另有 STATUS.md / EXIT.json

## 授权边界（未越权）

- 未删/改/推 GitHub；未改规则正文；未改 main

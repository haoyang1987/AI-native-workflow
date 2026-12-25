# 确定性工作流工具

从仓库根目录运行 `python tools/packages/workflow-tools/workflow --help`。下文将这个前缀简写为 `workflow`。只用当前目标需要的工具。生产环境及审批边界见 [factoryctl](../factoryctl/README.md)。

| 入口 | 用途 |
|---|---|
| aggregate、inventory、git-manifest、probe | 数值分布、文件大小与 SHA、代码版本和跟踪清单、媒体流。普通数值汇总不用于业务归因 |
| experiment | 按[实验字典](../../../reference/experiment-evidence.md)离线核对投放实例和成熟队列，不查询外部服务 |
| contract、preflight | 校验任务输入，按 `--offline --profile aggregate` 等实际类型预检 |
| asset-pack、variant、verify | 编译资产、单文件试玩、重播及布局验证。执行项目脚本前核对来源和写区 |
| matrix-plan、matrix、studio-render | 在 PC 生成范围计划。具备对应环境时再运行矩阵或单条渲染 |
| av-qa、av-batch | 在媒体环境解码，核对尺寸、帧率、画面、响度及 Swift Vision OCR。批量输入为 video、rig、seconds、expected_ocr 的数组 |
| gallery、staging-pack | 汇总审片证据并核实本地文件。矩阵子集单独评审，不能用全量封装入口 |

## 从同一基础规格派生

```text
workflow variant custom NEW_DIR --project TRUSTED_DIR --spec GAME_JSON --plan
workflow matrix-plan --spec GAME_JSON --scope preview --out preview.json
workflow matrix-plan --spec GAME_JSON --scope selected --masters H1-rush H2-rally --out chosen.json
```

- custom 要求显式提供含 rules.js 的可信目录、兼容的游戏规格和全新输出目录。计划只读输入并写摘要。实际打包去掉 --plan 并换新目录，按实际 HTML 重放到结算。保留 ember、frost、sunset 旧样例调用。计划文件不是构建或实玩证明。
- 媒体的现有实现仅适用 K2 007A01 故事模板。默认基础为 k2-007p01。衍生时 bodies.mjs 按 rush、close、rally 改写故事 ID 与相应玩法参数，结合可选调色板生成独立规格。受冻结约束不允许该变化时不用这条线路。其他玩法不回退到这个样例。
- 可传 `--creative RECEIPT`。lookdev.palette 直接供画面和字幕使用。beats、player_action、feedback 留给输入、事件和反馈审阅，opening、turn、handoff 按 H1–H4 对照首镜、转折和接管。比对两份计划的 intent_sha256 可定位受影响的分发件。该值只代表意图，不覆盖外部钩子、运行工具或实际成片。不能据此跳过 QA。
- 探索时 preview 做 12 个母版各一条 4x5 EN。selected 只扩选中的母版，每个生成 2 画幅 × 2 语言。明确要求全量或使用既有 factoryctl 矩阵时仍是 full 的 48 条，不会自动减项。计划不会产生媒体。
- 在已验证的 Mac 媒体环境中用同参数的 `workflow matrix`，--out 改为新暂存目录，按需传 --hooks。每条使用真实视频做六项硬检查。通过 `python tools/packages/workflow-tools/media/verify_matrix.py DIR --scope selected --masters H1-rush H2-rally --out audit.json` 独立核对选集。预览用 --scope preview，全量省略范围并额外核对叙事与视觉差异。返修使用原目录及 --repair-failed 或 --grade-edits，冻结输入变化则另起版本。审美、实玩与市场结论分别验收。

## 收到完成通知后再测量

`python tools/packages/workflow-tools/benchmark.py --job-id JOB_ID --out new-result.json` 只读一次持久事件。排队含退避，墙钟从 submitted 到首个执行终态，审批另计。未采到的客户端提交耗时和重放字段留空。返回 0 表示待审或已批，1 表示失败或取消并有记录，2 表示尚未结束、证据有冲突或无法写入。不得据此循环查询。

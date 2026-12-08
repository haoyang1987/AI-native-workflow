# 确定性工作流工具

从仓库根目录运行 `packages/workflow-tools/workflow --help`。大结果写入指定文件，命令输出路径与摘要。所有子命令均可离线完成计算；`preflight` 选 `--offline` 即只用本地依赖。

| 入口 | 计算与输出 |
|---|---|
| aggregate | JSON 数值路径的计数、极值、和，MP4 元数据和 SHA-256 |
| inventory / git-manifest | 输入文件大小与哈希，或当前代码版本及已跟踪文件清单 |
| probe | 批量视频流、音轨、帧数与时长 |
| av-qa / av-batch | 单片或四路批量解码、画幅、60 fps、黑冻帧、响度、Swift Vision 文字识别 |
| contract / preflight | 任务 JSON Schema 验证，本机工具与真实硬编自检 |
| asset-pack | 标准化 GLB、贴图与动画，按体积和三角面预算输出编译收据 |
| variant / verify | 单 HTML 试玩变体编译、重放哈希、布局与玩法验收 |
| studio-render | 固定步长采集、原生构图、硬编、音轨、封装与实测 |
| gallery / staging-pack | 按验收与审片回执生成接触表，封装待审清单 |

批量质检例子：`workflow av-batch inspections.json --out new-results`。输入为数组，每项提供 `video`、`rig`（4x5 或 9x16）、`seconds` 和 `expected_ocr`（例如 `{"19.5":"PLAY NOW"}`）。帧及时间点均从交付的 MP4 解码。要复现实测，`benchmark.py --contract contract.json --key UNIQUE --out new-result.json` 从客户端提交测到持久终态，记录轮询墙钟与数据库阶段事件。

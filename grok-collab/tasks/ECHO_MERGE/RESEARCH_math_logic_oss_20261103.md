# 数学 / 逻辑：学法与可用开源（2026-11-03，个人非商用）

## 推荐学法（并进站里）
1. **短题刷 + 错题进 ts-fsrs**：和词卡同一复习队列（数学/逻辑 kind 分开）。
2. **限时小卷**：10–15 题一轮，练节奏（参考 GMAT Focus 小节时长，不照搬真题）。
3. **步骤反馈**：不只对错，展示简短解法/陷阱点（类似句乐部成分提示）。
4. **分类标签**：算术/代数/应用题；充分性/批判推理/排列组合逻辑——按弱项抽题。

## 优先可复用开源（需再核 LICENSE 原文后再入库）
| 项目 | 用途 | 许可线索 | 备注 |
|---|---|---|---|
| [OpenMat](https://github.com/DMDaudio/OpenMat) | GMAT Focus 原创题+课 | 内容 CC BY-SA 4.0；代码 MIT | **首选参考**：结构化 JSON/MD，明确不写真题原文 |
| [ultimate-aptitude](https://github.com/atmamoon/ultimate-aptitude) | Quant/逻辑/DI 浏览器刷题 | 代码 MIT；题库 CC BY 4.0 | 无登录、本地可跑，适合嵌练习形态 |
| [ASDiv](https://github.com/chaochun/nlu-asdiv-dataset) | 英文应用题 2305 | CC BY-NC 4.0 | 贴「个人非商用」；难度有 grade |
| [Gmat-Math-Trainer](https://github.com/thai-max-nguyen/Gmat-Math-Trainer) | 浏览器刷题 UI | MIT（题库来源需开跑前再核） | 学交互，不直接假定题可商用拷贝 |

## 慎用 / 先别进库
- MathGames（PRISTEM）：仅研究评测，禁训练/衍生——**不进个人站课包**。
- 任何「真题库」客户端：许可不清或疑似真题——**禁用**。

## 落地建议（S2→S3）
- S2：从 OpenMat / ultimate-aptitude / ASDiv 各抽合法子集，做成 ≥20 数学 + ≥20 逻辑，STATUS 写 source+license。
- S3：精读用公版短文/演讲节选；数学逻辑保持刷题形态，不塞进精读页。

## Jarvis 短名单补强（2026-11-03 23:27，报告 /workspace/echo/reports/math_logic_learning_sources_20261103.md）
- 本地嵌站优先仍：Ultimate Aptitude（MIT+CC BY）+ OpenMat（CC BY-SA）；逻辑量不足再抽 ooakdata/lsat-reasoning（CC BY）合法子集。
- LogiCola 只外链勿嵌代码；ETS/GMAC 官方样题与高校管综 PDF：只外链/个人对照，禁止 OCR 整卷入库。
- S2 形态：五选一+短解析(+错因)；充分性固定 A–E；S2 先无图文字题，SVG 图留 S3 后。
- 优先 fork ultimate-aptitude；禁盗版真题站。

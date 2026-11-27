# 内容把关课程 · 全稿 S1_FULL

## 会话头

| 字段 | 值 |
| --- | --- |
| 模型（turn_context） | `gpt-6.2-astra` |
| 推理档（turn_context） | `max` |
| 速度档 | `default`（阶段启动锁；本次 exec 无 priority 参数，turn_context 未提供服务端速度回执） |
| 会话 ID | `01a1f4ff-a12a-7b92-a1db-51760018084e` |
| 会话开始（Asia/Shanghai） | 2026-11-20 02:09:16 |
| HEADER_OK（Asia/Shanghai） | 2026-11-20 02:10:13 |
| 最晚收口（Asia/Shanghai） | 2026-11-20 03:40:13 |
| 启动来源 | 独立后台 codex exec，hop=1，PID 30293 |

## 交付

S1_FULL 全稿 v0.2 已完成。源 71 页编为讲课版 87 页，前 14 页沿用样片，新增 73 页。封面、目录接四章，所有讲课页均附源页和备注。操作范围为本地全稿制作和检查。

[可编辑 PPTX](NETPUB_GATE_COURSE_full_v0.2.pptx) · [快速翻阅 PDF](NETPUB_GATE_COURSE_full_v0.2.pdf) · [章节总览](previews/00_章节总览.jpg) · [逐页预览](previews/index.html)

[源页映射](源页映射.md) · [文字订正与待核](订正与待核.md) · [核验说明](evidence/核验说明.md)

| 章节 | 源页 | 讲课页 |
| --- | --- | --- |
| 封面、目录与第一章　审查依据和法律解读 | 1–9 | 1–14 |
| 第二章　审读中的综合判断 | 10–35 | 15–47 |
| 第三章　博几率问题把关要点 | 36–58 | 48–72 |
| 第四章　套皮以及未开放系统等其它问题 | 59–71 | 73–87 |

## 核验结果

LibreOffice 与 Artifact Tool 均打开全 87 页。87 页最终画面已目视检查，1,000 行文字均在 PDF 对应位置检出，新增段 96 张案例图逐图对源。前 14 页的幻灯片与备注逐字节匹配 S0。四项输入的起止 SHA256 均符合 BRIEF。[逐项证据](evidence/核验说明.md)

Microsoft PowerPoint 的对象接口确认目标文件已登记；后台 AppleEvent 回读第 87 页超时。PowerPoint 的逐页显示未作验证。

## 讲课前待核

- 源 38／讲课 51 的浮动服务费原表，第 1、3 行差额与前两列相减不符。原图、表内数值和百分比均照录，并在该页加注。
- 源 58／讲课 72 的“每天操作上限50次”保留为 2025 年 6 月源稿表述。计次对象、适用范围及与“构成违规”的关系待核。另有原稿引文和不完整句，见[清单](订正与待核.md)。

## 交接

本阶段制作与对源验收已收口，待浩洋审阅全稿。成品 PPTX 为 `554d55c2b200604c402fad06689dff85639688c3b6efafba8ddc4a3f381f9130`，PDF 为 `0bad7e9fb1d73d70d48a81da5f314b57b1b82be9de4e1876a00cc44a18fd94bf`。独立 runner 校验阶段结果、证据路径、全 SHA256、大小与时间。[EXIT](EXIT_S1_FULL.json) · [校验回执](RUNNER_VERIFY.json)

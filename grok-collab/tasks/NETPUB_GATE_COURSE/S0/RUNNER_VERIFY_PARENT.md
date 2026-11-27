# S0 岗位只读核收与 runner 校验补做（2026-11-20 01:50 Asia/Shanghai）

- 执行：box 岗位只读核收，不改 Mac 工程、不改 PPT、不清工程根锁。
- 会话：`01a1f464-7ec1-7031-90d5-6408dd18dd13`；阶段 S0；EXIT.result=PASS。
- 会话开始 2026-11-19 23:19:50；HEADER_OK 23:21:27；EXIT 收口 23:48:22；截止 2026-11-20 00:51:27。以上均为 Asia/Shanghai。
- Mac 工程未见独立 runner 校验原件；下列为岗位按 codex-dispatch 步骤 7 补做的校验，不以 EXIT 口头 PASS 跳过。

## 抽查（1 项）

- 检查：样片 PPT 路径与全长 SHA
- 路径：`S0/NETPUB_GATE_COURSE_S0_ch1_v0.1.pptx`
- EXIT 记载 SHA256：`613e7547206a59bc8c22f79bdae1c3a8c5b5459f1ad89927f45ffd886243f36d`（729497 字节，mtime 2026-11-19 23:39:12 Asia/Shanghai）
- Mac 重算：一致；box 复制后重算：一致。
- STATUS 所载最终 PPT SHA 与此项一致。中文 UTF-8，无 BOM，无 U+FFFD。

## runner 校验项（补做）

- 证据文件均存在；EXIT 所列 12 项 artifacts SHA256/字节均与磁盘一致，mtime 均晚于会话开始。
- 预览目录文件集与 EXIT 完全一致（1 张总览 + 9 张对照）。
- 只读解包 PPT：`ppt/slides/slide[0-9]+.xml` 共 14，与 EXIT/STATUS「14 页」一致。
- 三个输入 SHA 与 EXIT `inputs_sha256` 及既有 BRIEF 记载一致（模板 `df67d29a…80710`，样式 PDF `f9bef155…ef8d10`，源课件 `172ddf9d…93fdf`）。
- 未见未结 ASK 文件。
- EXIT 自身 SHA256：`1db7decc939d581a03db7444947c6de04efc9ebe74db32d08177aaed93109477`（5080 字节）；STATUS SHA256：`2d3a050b64e56c6d89a182da53bb63f591cf5695534efe038fa0a59735ee22bd`（6525 字节）。box 副本哈希相同。

## 缺口

- 工程内无既有 runner 校验文件或 runner 日志可复制；本文件为岗位补做记录。
- EXIT 字段为 `session_id` + `artifacts`，不是技能所列 `session` + `evidence[].check`。内容可核对，格式不完全对齐。
- STATUS 写明速度档来自启动锁 `service_tier`，`turn_context` 未另列后端回执。
- 工程根 `RUNNING.lock` 仍为 S0 running，PID 12940 已不在，心跳停在 2026-11-19 23:20:28 Asia/Shanghai；按父端要求暂不清锁。
- Mac 上 PowerPoint 仍打开该样片（存在 `~$NETPUB_GATE_COURSE_S0_ch1_v0.1.pptx`），未关闭。
- 业务审阅（浩洋看样片）尚未发生；不在本次机器门范围内。

## 结论

机器门：抽查通过，artifacts/哈希/新鲜度/页数/STATUS 中文回读通过。可把样片交浩洋看。工程根锁留待父端决定。

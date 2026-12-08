# Phase 2 本机验收 · 2026-12-08

Phase 2 在 Apple M1 Pro 上从 Phase 1 的 `dd8b2e6` 分出。控制面、确定性生产和 Staging 可本地复验。Gemini 返回账号地区资格错误，无法用 Before/After 模型分数评价审美跃迁。Ignis 的升级契约报错，本次运行使用本地 Hook。此分支供终审。

## Staging 入口

本机终审入口和逐项收据如下。GitHub 保存代码与本报告，原片和数据库留在本机。

| 内容 | 本机入口，以 `~/.local/share/ainw-factory/` 为根 |
|---|---|
| 48 条成片的画廊 | `jobs/c12dd73c9a0d47e58831c04ea1a379d2/staging/staging_contact_sheet.html` |
| 批次清单 | `jobs/c12dd73c9a0d47e58831c04ea1a379d2/staging/READY_FOR_REVIEW.json` |
| Lookdev 前后对照 | `phase2-evidence/lookdev/staging/staging_contact_sheet.html` |
| 历史及新工作流逐任务核对 | `phase2-evidence/benchmarks/` |
| 断流、审批和限流演练 | `phase2-evidence/control/` |

每个成片都有 0 秒、3 秒、中段和 CTA 图、独立 QA 记录以及勾选框。审批通过本机 `factoryctl issue-token JOB_ID` 和 `factoryctl approve JOB_ID --token - --staging-only` 完成。生产批次等待人工复核。

## 1. 受理、断流和授权

`factoryctl` 使用单机 SQLite WAL、唯一幂等键和四条独立进程组。提交校验 Draft 7 Schema，同键异参拒绝。任务先持久化，再由脱离客户端的 scheduler 原子认领。可安全重试的临时错误使用 30、60 秒退避；受理不明的外部生成不盲目补交。status、artifacts 仅回短 JSON，逐条 QA 和日志在磁盘上。

预检离线入口读取 agy 可执行权限和 Mach-O 元数据，并对 FFmpeg/FFprobe 校验哈希、实编码、实读包。首轮离线连续五次外墙 228.94、224.39、224.31、226.21、225.83 ms，三次在线 943.05、995.32、922.75 ms，8/8 成功。矩阵开发负载另暴露 448.5、491.9 ms 两次子检查全过而健康阈值误拒，已保留为 failed_preflight。离线健康阈值调至 500 ms。受理时共享相同工具指纹的短周期成功预检，独立 CLI 仍执行实际探测。最终安装版本的运行以本节末表为准。

真实回环 TCP 客户端提交后关闭连接，服务端写回发生 BrokenPipeError。新客户端接连三次用原键重放，SQLite 中只有一行、一次 pipeline_started，任务达到 ready_for_review。该演练使用实际 aggregate 生产链。第一次重载实测 submit 峰值 504.59 ms、status 127.47 ms。修正后的完整演练首次受理 398.14 ms，三次重放 66.45–68.61 ms，status 48.70–51.42 ms、81–173 B，artifacts 47.98 ms。依据为 `control/gateway.json` 和 `control/gateway-v2.json`。此实验模拟 Grok 网关断流，未切换现网守护服务。

| 最终代码实测 | 结果 |
|---|---|
| 已安装预检，连续 5 次离线外墙 | 320.79、340.60、333.00、278.27、252.83 ms，5/5 exit 0 |
| 在线实时依赖，连续 3 次外墙 | 1,756.28、977.28、1,797.88 ms，3/3 exit 0；submit 使用离线准入 |
| 真实 TCP 断流 + 实际 aggregate | 首次 453.88 ms，三次重放 90.29–107.19 ms；同一 ID、1 行、1 次开工、0 丢失、0 重复 |
| 实际 status / artifacts | status 73.69–86.60 ms、84–173 B，artifacts 67.71 ms |
| 四发起端 / 六个隔离任务 | 峰值 4 个工人，26 次控制调用均 <500 ms；submit 峰值 443.82 ms，status 53.50 ms，artifacts 48.59 ms |
| 可重试故障与取消 | 实际退避 30.145、60.588 s，取消后已验证后代结束、临时工作区清理 |
| 人工审批 | 隔离库模拟签发 174.01 ms，拒绝错误、重放和清单篡改。生产库拒绝模拟，已编译 LocalAuthentication helper 并验证设备可用；未做生产签发 |

上表来源为 `control/preflight-final.json`、`gateway-final.json`、`drill-final.json`、`owner-presence.json`。独立演练首版的并发 submit 曾录得 603.04 ms；修正跨解释器的时钟后，上表重新实测。审批只更新本地记录。

## 2. Gemini 与 Lookdev

两个节点都实际使用本机 `agy -p`、指定模型、JSON Schema、JSON 输出、禁用斜杠命令和 180 秒超时。创意节点期望节奏、光照与 HUD 令牌、4 个 Hook 分镜与 Ignis prompt。审美节点评五维，各行有只在图像中可见的校验码。先验玩法收据与六项 AV 结果，还核对视频、PNG 哈希。按同一组图保存尝试，重放可取旧结果；低分且整改产生了不同画面才进入后续复评，最多两次。模型鉴权或配额失败交人工。

| 实测 | Before | After |
|---|---:|---:|
| 单 HTML | 48,117 B | 52,158 B |
| 最高 Draw Calls | 14 | 16 |
| 固定开场躯干与相邻路面的中位亮度对比 | 1.437∶1 | 3.537∶1 |
| Gemini 五项分数 | 空，地区资格拒绝 | 空，地区资格拒绝 |
| 审美调用墙钟 | 4.708 s | 8.129 s |

创意节点 xhigh 首次实际调用 5.195 s，退出 1；未产生创意 spec。高档审美的两次真实拒绝均有 provider 回执，标为 `AESTHETIC_GATE_SKIPPED`。改稿依据为用户列出的具体缺陷与原片：暖路面、亮蓝队伍、加粗的半透明能量门、枪火与命中粒子、大号飘字和明亮 CTA。上述亮度指标只测固定区域，商业吸引力待人工判断。

玩法专属规则和 spec 共 318 行，连同专属验收和图像比较脚本共 535 行。八个浏览器关键 tick 的 stateSha 与 Phase 1 全同，四次终态重放也一致。相同 4:5 母版重复渲染，1,800/1,800 解码帧和 PCM 一致。最终单机串行渲染 30 秒原片，4:5 为 7.970 s、9:16 为 10.165 s。重载时另录得 28.586 s，无法把 15 秒视为多作业负载下的硬上界。第一次 Lookdev 的静态 CTA 被冻帧检查拦截，审美调用数为 0；修复后六项全过，−16.15 LUFS，10.823 Mbps，Vision 识别出 PLAY AGAIN。详见 `lookdev/summary.json`、`lookdev/{before,after}/qa.json` 与 `lookdev/after/solo/`。

## 3. K2_007A01 视频生产

每条 20 秒。0–3 秒为外层 Hook，后 17 秒为同源模拟；正文占 85%。三套剧本各自编译、验证、按两种原生相机采集。四个不同的开场镜头与三套剧本正交组合形成 **12 套独立母版**。每套各出 4:5 和 9:16，并各有 EN、ZH，合计 **48 个分发规格**。FFmpeg 通过 `h264_videotoolbox -allow_sw 0` 四路拼装。六项 AV 检查实际解码片源，OCR 由 `swiftc` 构建的 Apple Vision 工具运行。

| 确定性剧本 | 枪战结算 | 独立核查点 |
|---|---|---|
| 爽杀 rush | 30 人存活，Boss 归零 | 击倒 712 个普通敌人，零减员 |
| 惜败 close | 0 人存活，Boss 剩 8 HP | 全队损失 30 人，非假胜利结算 |
| 反杀 rally | 14 人存活，Boss 归零 | 变异后击破，损失 16 人 |

首批 `9a4368a6db144defb4aa59795281bb40` 的媒体阶段用时 323.784 s，45/48 技术首过（93.75%），状态保持 failed_verify。三条 H3 9:16 中文规格在同一开头字幕被全帧 Vision 漏读。限定到预先定义的字幕区域后对完全相同的像素重新识别，三条均通过。人工画面抽查还发现片头局部顶栏被裁、CTA 三角符号轻微碰字。正式批次使用完整原生取景与调整后的 CTA；首批的文件、QA、失败状态和耗时均保留。

正式批次从 submit 到 ready_for_review 的观测墙钟为 **333.643 秒（5 分 34 秒）**，其中媒体生产 327.815 秒，正文 6 条原生渲染共 38.289 秒。**48/48 首遍通过六项检查，100%**。每条为 1080×1350 或 1080×1920、60 fps、1,200 帧、48 kHz 双声道 AAC，实测视频码率 10.939–11.010 Mbps，整片响度 −16.05 至 −16.03 LUFS，240 个指定时点的 OCR 均在全帧直接通过，正式批次未用到字幕区域复核。29,877 B 的 HTML 含 48 个复选框，逐一检查 144 个缩略图、视频和 QA 链接均可打开；READY 清单 1,012 B。正式成片再次调用 status 为 56.75 ms/173 B，artifacts 为 63.46 ms/644 B。

独立审计复核 48 份文件哈希与机检记录，排除字幕区域后比较开头和正文画面，确认 12 套不同 Hook/剧本输入、两个胜利结局和一个惜败结局，48 行复核状态均有记录。审美节点真实提交第一组 8 条接触表，4.570 s 后服务以账号地区拒绝；其余 40 条按同一服务错误熔断，全部进入人工 Staging，分数为空。矩阵复用此前 xhigh 失败收据，额外实际调用 1 次 high，无成功审美响应。逐项数据见 `benchmarks/matrix-{final.result,checks,shadow}.json`。首批和正式批次分别独立计时，四路编码、六项机检和独立审计的时间不重复加总。

**受控云端 Hook**。只读 `ignis models show` 核实 draft 仅 480p、最短 4 秒；`seedance-2-5-from-draft` 退出 1，原文为 `invalid material contract`。`ignis limits` 的 available=100 指并发席位。本次查到的服务契约没有单条金额或金额上限。未确认计费上限，实际付费提交 0 条、由本轮生成产生的费用 0；没有云端任务 ID、单条生成用时或成功率可报。代码支持显式授权后四条各 4 秒并发、持久化每条受理收据和按槽本地降级。离线断流回归验证同一账本重跑仍最多 4 次提交。此项保留为待实测，未计算 AIGC 成本降幅。

## 4. 三类任务的 Shadow Eval

`packages/workflow-tools/workflow` 提供 14 个本地入口。聚合、文件与 Git 清单、批量 probe、单片/批量六项 AV QA、契约验证、预检、资产编译、变体编译、独立玩法验证、Studio Render、画廊和 Staging 打包可通过 `--help` 查看。批量验收直接复用了 Phase 1 的渲染和玩法验证器。独立核查分别使用真实浏览器、SQLite JSON1 和解码像素。

历史分母在 `thread_history_1.sqlite` 与 `state_5.sqlite` 只读重算。窗口从北京时间 2026-11-08 00:00 到 2026-12-08 14:20:15。按冻结查询匹配 cwd 与标题并选择有耗时的 turn；忙碌时间对并行区间取并集，有效会话时间再加不超过两小时的相邻空档。通过对应归档 JSONL.zst 内的 `token_usage_record.response_id` 去重统计可观测模型响应。空档和 userMessage 条目都无法直接换算为人工分钟。重算脚本与结果在 `benchmarks/history-{recount.py,records.mjs,paired.json}`。

| 工作流 | 历史事实 | 新链实测至 Staging | 独立核对 |
|---|---|---|---|
| 网页试玩 | 37 turn、955 个 reasoning 项、696 条命令、1,140 个有计量的模型响应（35/37 turn 有回执）。忙碌 3.030 h，有效会话 6.240 h，首尾跨度 96.479 h | ember/frost/sunset 三个同引擎变体分别 2.722、3.082、2.723 s。运行中模型往返 0，人工介入 0 | 3/3 由独立 Chromium 重放，终态均与离线及旧规则哈希一致 |
| 本地多源批处理 | K1_CLIP_WINRATE 78 turn、4,153 个 reasoning 项、2,250 条命令、2,395 个有计量的响应（78/78 turn）。忙碌 7.341 h，有效会话 7.360 h | 三组真实 K1 batch JSON、运行收据、历史视频，以修复后的有效受理计，分别 2.046、1.977、1.950 s。模型往返 0，人工介入 0 | 3/3 由 SQLite JSON1 独立计算统计和 ffprobe 实数包对齐，视频为 989、1,350、820 帧。另有 2 次早期预检误拒，未进入生产 |
| 视频矩阵 | 历史 color_r1 计划四段，out 现存三条候选，经 ffprobe 都是 834×1112@24，无一满足 4:5，合格交付 0/4 | 本地 Hook 正式批次 333.643 s，含 3 个剧本、12 套母版、48 个分发规格。运行中人工操作 0，终审待办；首批整改单列 | 12/12 身份与三套结算吻合，48/48 技术验收，人工审美待办 |

新链试玩与批处理运行阶段的有计量模型响应分别从历史样本的 1,140、2,395 降到 0，计算口径内降幅 100%。分母涵盖历史开发、返工和大批处理，新分子是已建工厂上的三个变体和三个批次的小样；工程实施、用户决定、最终人工审片另计。上述 6 个就绪样本的机械结果与各自参考核对全部一致。原历史工作和新样本产出范围不同，无法将两组时间相除作为全流程提速，也不能据此认定历史 K1 胜率报告、审美或投放效果完全等价。本次没有取得投放数据。


## 复验入口

在仓库根目录运行下列只读状态与本地验收命令。第二条用于定位完整 Staging 路径，最后一条带有新输出路径以保存独立审计结果。

~~~sh
factoryctl status c12dd73c9a0d47e58831c04ea1a379d2
factoryctl artifacts c12dd73c9a0d47e58831c04ea1a379d2
python3 packages/workflow-tools/media/verify_matrix.py \
  ~/.local/share/ainw-factory/jobs/c12dd73c9a0d47e58831c04ea1a379d2/staging \
  --out /tmp/phase2-matrix-audit.json
~~~

本轮发布物止于待审清单。GitHub 同步分支名为 `feat/phase2-factoryctl-tri-engine`，基线 `feat/phase1-playable-studio-core`，人工决定后再合并。

# BRIEF · dispatch_go_live（最小能用闭环）

本文件由 Jarvis 按浩洋 2026-11-06 12:54 原话落笔：「全部部署直到我能用吧，看看grok这1%的额度能不能搞定」。旧研究 BRIEF.md 与 BRIEF_DISPATCH_LOCAL_IMPL.md 不覆盖。

## 授权与目标
把公司 PC 上的调度下沉做到浩洋本人能用：他给飞书 bot 私聊发单，系统能收下、能回执/推拍板卡（真发）、四类自动推进已启用。一次做完最小闭环，写 EXIT 一次报 Jarvis。不要分段来回问、不要自动再开下一阶段。

能用的验收（须同时成立，并写【验·未验】）：
1. 长连接收单已在 WSL 真连并保持运行（或等价常驻且可核存活），能收到浩洋私聊。只认 open_id `ou_8145d79426096fdcc0e374b4f5c33ac5`（已写入 `~/.dispatcher.env`，禁止回传任何凭据值）。
2. 发送适配器已切到真通道（不再默认 mock/dry-run）；向 bot 私聊 `oc_760b3871f16e21e7dd67592a5ebfa99c` 发出一条标明【联调/上线核验】、不触发任务的回执或说明，飞书 API code=0。
3. `rules.json`：autoAdvance 精确为 补件 / Fin复核 / 同BRIEF重渲 / 自检；K2_002P01.enabled=true（仅接收真活，无新单不空跑、不用历史回放或空跑当试点）；maxParallelPerMachine=3；gateSelfFix 禁改 numeric_threshold。
4. 现场核并记录：企业自建应用类型、发送 scope、WSL 长连接出网。任一项失败如实 FAIL/部分【未验】，不得宣称整套可用。
5. 给 Jarvis 的 STATUS 用中文写清：浩洋怎么用（往哪发、什么样的单会执行、什么样的单会先推卡片等他确认）。

## 执行约束
- 机：公司 PC BJQJPC-0853；WSL 用户 haoyang；目录 `/home/haoyang/aal-dispatch` 与 `/home/haoyang/dispatcher/feishu`。
- 档位：gpt-6-astra / max / default / workspace-write；hop=1（≤3）；不开 priority。
- Codex 账号 CodexSandboxOnline 仍不能调 wsl.exe。凡写入 WSL、启动监听、核 SHA：用 Administrator 调 `wsl.exe -u haoyang`（与 r5 / wsl_sync 同路）。不要给该沙箱放通 WSL，不要把 runner 改回 danger-full-access。
- 可做：接线/启监听/切真发/改 rules 启用位、最小联调消息、出网与 scope 探针、补缺的最小胶水代码。
- 不做：不改数值阈值；不扩大 autoAdvance 类别；不启 K2_002P01 空跑/回放；不动 K2B；不读不回传 `~/.dispatcher.env` 值；不扩权限到无关目录；不部署其他业务服务；不改 AGENTS.md 数值门。
- 高风险单（部署、解冻 CONFIG、开新阶段、改数值）仍须先推飞书卡片、浩洋确认后才执行——这是产品行为，不要拆掉。
- 凭据已在 `~/.dispatcher.env`（mode 600）：FEISHU_APP_ID/SECRET、JARVIS_WEBHOOK_URL/KEY、FEISHU_OWNER_OPEN_ID。缺键才报 NEEDS_CREDS（只写键名）。

## 证据与 EXIT
- EXIT 文件：`EXIT_dispatch_go_live.flag`（工作区与 PC runner 各一份；并回传 `/workspace/tasks/AI_APP_LANDSCAPE/`）。
- 首行格式：`PASS|FAIL dispatch_go_live … <ISO时间>`。
- 列出每个改动文件的绝对路径 + sha256；监听进程如何拉起/如何核存活；联调飞书 message_id（可写）与 API code；【验·未验】三项。
- 证据目录建议：`C:\Users\Administrator\agent_autoloop_install\evidence\dispatch_go_live` 并回传到 `/workspace/tasks/AI_APP_LANDSCAPE/evidence/dispatch_go_live/`。
- STATUS 中文。secrets 永不进证据正文。

## 引用
- 方案 v3.1：`pc_dispatcher_plan.md`（以仓库/任务目录现行稿为准）。
- 前序：BRIEF_DISPATCH_LOCAL_IMPL.md sha256 `deaf3d8da8dff111cf2d7f31114ed602f8bbfd3cc5b0505b4d755a9ad28f3185`；WSL 同步 EXIT sha256 `85a928101a55a4cbbd735a409e958289dd50b9221c7ee010ac904cf47e998a9c`。

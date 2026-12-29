# BRIEF · dispatch_close_loop（执行闭环补齐 + 验收）

依据：浩洋 2026-11-06 12:54「全部部署直到我能用吧」+ 2026-11-10 14:22「好，那继续吧」（接 Jarvis 11-10 盘点建议：先补齐调度闭环验收）。

## 现状（11-06 证据）
- go_live PASS：真发 code=0；长连接当时 pid=550；rules 四类启用；K2_002P01.enabled=true。
- 缺口：classify_fail.py / exit_check.py / lock_guard.py / retry_hop.py 仍为 r4 骨架；端到端「浩洋发单→收下→执行→回报」未验；11-06 pid 不能证明现在仍活。

## 本阶段要做
1. 现场核监听：进程是否在、状态文件是否 running；不在则按原命令拉起，并补一个开机/WSL 重启后自拉起的最小方式（用户级，不扩权限）。
2. 把四个骨架脚本按方案 v3.1 补成可用：EXIT/SHA 机器校验、RUNNING.lock（PID+心跳，90 分钟无心跳算残留）、FAIL 分类（可自修格式类 vs 需判断）、满载同档每 10 分钟重试 / hop≤3。附离线单测。
3. 接线：intake 收单 → 校验 → 派公司 PC Codex（按 BRIEF 档位，不开 priority）→ 读 EXIT → 飞书私聊回报；需拍板/FAIL 需判断才 webhook 叫醒 Jarvis。
4. 端到端干跑：用一张标明【闭环测试】的测试单（kind=自检，不触碰任何真实素材/CONFIG/K2B）走完全链路，留 message_id 与 EXIT。真活收单仍等浩洋本人发。

## 禁区
不改数值阈值；不扩 autoAdvance 四类；不动 K2B；CodexSandboxOnline 不放通 WSL、不改 danger；WSL 写入走 Administrator + wsl.exe -u haoyang；凭据不回传；高风险单仍先推确认卡。

## EXIT
`EXIT_dispatch_close_loop.flag`：首行 PASS|FAIL + 时间；改动文件路径+sha256；监听存活证据（当场）；测试单 message_id 与链路各步结果；【验·未验】。STATUS 中文写清浩洋怎么发第一张真单。回传 /workspace/tasks/AI_APP_LANDSCAPE/。
档位：公司 PC · gpt-6-astra / max / default · workspace-write · hop=1。

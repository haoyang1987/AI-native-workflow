# STATUS · dispatch_close_loop

- 时间：2026-11-10 14:59:00 Asia/Shanghai
- 结果：**PASS（调度闭环已接线并干跑通过）**。本阶段用本地注入的【闭环测试】单（kind/next=自检）走完「收单→校验→派公司 PC Codex→读 EXIT→飞书私聊回报」。**浩洋本人从飞书私聊发来的真单仍【未验】**，不自动开下一阶段。

## 浩洋怎么发第一张真单

1. 打开与 bot「浩洋的贾维斯」的**私聊**（chat `oc_760b3871f16e21e7dd67592a5ebfa99c`）。只认你本人 open_id `ou_8145d79426096fdcc0e374b4f5c33ac5`，群聊一律拒。
2. 发固定格式（四字段 + next 缺一不可）：

```
#派单
任务编号: K2_002P01
BRIEF: <该任务 BRIEF 的绝对路径，路径字符串必须包含任务编号，且文件内须有 kind: 与 next:>
改动: <一句话，不要含糊词>
优先级: 普通
next: 补件
```

3. `next` 只能是：补件 / Fin复核 / 同BRIEF重渲 / 自检。这四类会自动推进（`K2_002P01.enabled=true`）。**不要**用别的任务的 BRIEF 去填当前任务编号，否则 intake 会判 `cross_task_brief` 并停下等拆单。
4. 若「改动」或 next 命中「部署 / 解冻CONFIG/改数值 / 开新阶段 / 真实上传/提交/发布 / 删除 / 花钱 / 对外发消息」→ **先推飞书确认卡**，你点确认后才派，不会自动执行。
5. 缺字段、含糊（看着办/先弄一下/随便/不确定）、BRIEF 不存在或缺少 `kind:`/`next:`、跨任务路径 → 不派、落盘。需拍板或需判断的 FAIL 才会 webhook 叫 Jarvis。
6. 此前 11-06 那张 `#派单` 失败是因为 BRIEF 路径无效（`brief_missing_or_invalid`）。请改用真实存在、且路径含任务编号的 BRIEF。历史收件箱里的「继续 / 那张失败派单 / test」不会被重跑。

闭环测试已经证明：合法自检单会被收下、派到公司 PC Codex（gpt-6-astra / max / default / workspace-write / hop=1，不开 priority），写出可 SHA 校验的 EXIT，并私聊回报一条【闭环测试】消息。

## 本阶段做了什么

1. **监听**：11-06 pid 550 已死。2026-11-10 14:37:36 Asia/Shanghai 按 go_live 原命令拉起，pid **479**，已连 `wss://msg-frontier.feishu.cn`（conn_id `7706428230375132158`）。14:51 仍收到飞书事件（`im.message.message_read_v1` 无处理器，属噪音，说明长连接活着）。
2. **自拉起（用户级，不扩权限）**：haoyang crontab `@reboot` + `*/5` 跑 `start_ws_intake.sh`；Windows 计划任务 `aal_ws_intake_onlogon`（登录时）与 `aal_ws_intake_watch5`（每 5 分钟，上次 14:57:01 结果 0，下次 15:02）。任务以交互登录方式运行，未提权。真实开机/WSL 重启后的拉起【未验】。
3. **四个插件按方案 v3.1 重写**并离线单测 14/14 OK：EXIT/SHA/mtime/三方对齐；RUNNING.lock 查 Windows PID + 心跳，90 分钟无心跳算残留；`waiting_ask` 不算残留（24h 后 nudge）；FAIL 分类（满载→超时→gate 脚本 bug→产物缺项→未分类）；满载同档每 600s、最多 6 轮；hop≤3。
4. **接线**：WSL intake → lock_guard → 在 `close_loop_jobs` 写任务目录 → 经 `powershell.exe` 调 Windows `run_codex_job.ps1`（不走 CodexSandboxOnline、不放通 WSL、不改 danger-full-access）→ 读 EXIT → `exit_check` → 飞书私聊回报。需判断的 FAIL / 拍板才 webhook 叫 Jarvis。
5. **端到端干跑**：测试单 `om_close_loop_test_20261110145005`（【闭环测试】，kind/next=自检，BRIEF 在 `tests/CLOSE_LOOP/`，不碰真实素材/CONFIG/K2B）。Codex session `01a1c438-b048-7282-97b0-d15e38f5de8d`，约 91s 写出 PASS EXIT；hello.txt sha256=`ce3a579a70e130968a3b98ace9a65c261f471a71f72a74a2d32429112268f3e5`。飞书回报 `feishu_code=0`，message_id=`om_x100b601fa15d5888b053da4872ba9a4`。未另发其它飞书消息，未成功叫醒 Jarvis。

第一次试跑（14:38:52）误把任务编号写成 `K2_002P01` 而 BRIEF 在 `tests/CLOSE_LOOP/`，intake **正确拒绝**（`cross_task_brief`）。当时流水线曾 POST Jarvis webhook，HTTP 401，未送达；无飞书消息。随后只改测试单任务编号为 `CLOSE_LOOP`，未放宽跨任务校验。

## 【验·未验】

| 项 | 结论 |
|---|---|
| 现场核监听并拉起 | 【验】pid=479，已连 `wss://msg-frontier.feishu.cn`，14:51 仍有事件 |
| 用户级自拉起已安装 | 【验】crontab + 两个 schtasks；watch5 上次结果 0 |
| 开机/WSL 重启后自动拉起 | 【未验】onlogon 尚未实际触发 |
| 四插件 v3.1 + 离线单测 | 【验】14/14 OK |
| 收单→派公司 PC Codex→EXIT→飞书回报 | 【验】本地注入测试单全链路 PASS |
| 【闭环测试】message_id 与 EXIT | 【验】见上 |
| 浩洋本人飞书私聊真单被收下 | 【未验】仍等你发第一张真单 |
| Jarvis webhook 真通 | 【未验】误单 401；PASS 测试按规则未 webhook |
| 高风险确认卡真推 | 【未验】本测试非高风险 |
| 满载 600s×6 / hop>1 | 【未验】本次 r1、hop=1 即成功 |
| 数值阈值 / autoAdvance 四类 / K2B | 未改（禁区遵守） |

## 剩余门禁 / 不做的

- 请浩洋按上面的格式发第一张真单，BRIEF 路径必须含任务编号。
- Jarvis webhook 密钥/URL 未在本阶段排查（禁止读出凭据）；真要叫醒 Jarvis 前需另核 webhook 鉴权（上次 401）。
- 不自动开下一阶段；不动 K2B；不改数值阈值；不扩 autoAdvance；不放通 Codex 沙箱访问 WSL；runner 仍非 danger-full-access；凭据值不进证据正文。
- 高风险单仍先确认卡。

## 监听核法

- 拉起：`bash ~/aal-dispatch/start_ws_intake.sh`（内部 nohup venv python `ws_intake_runner.py`，已设代理）
- 核存活：`test -d /proc/$(cat ~/aal-dispatch/runtime/ws_intake.pid)`；看 `runtime/ws_intake_status.json` 的 `state=running`

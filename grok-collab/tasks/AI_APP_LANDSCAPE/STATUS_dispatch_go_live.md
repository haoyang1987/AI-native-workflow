# STATUS · dispatch_go_live
- 时间：2026-11-06 13:20:25 Asia/Shanghai
- 结果：**PASS（最小能用闭环已上）**；端到端「浩洋发一条被收下」本轮未实测，标【未验】。

## 浩洋怎么用
1. 打开与 bot「浩洋的贾维斯」的**私聊**（chat `oc_760b3871f16e21e7dd67592a5ebfa99c`）。
2. 发固定格式（只认你本人 open_id `ou_8145d794…`，群聊一律拒）：
```
#派单
任务编号: K2_002P01
BRIEF: <该任务 BRIEF 绝对路径，须含 kind:/next:>
改动: <一句话>
优先级: 普通
next: 补件
```
3. `next` 只能是：补件 / Fin复核 / 同BRIEF重渲 / 自检。四类会进自动推进（`K2_002P01.enabled=true`）；**没有真活就不空跑/不回放**。
4. 若改动/next 命中「部署 / 解冻CONFIG/改数值 / 开新阶段 / 真实上传提交发布 / 删除 / 花钱 / 对外发消息」→ **先推飞书确认卡**，你点确认后才派。
5. 缺字段/含糊/BRIEF 不存在/跨任务 → 不派，落盘并拟转 Jarvis 拆单（不猜着派）。

## 【验·未验】
| 项 | 结论 |
|---|---|
| 长连接真连并常驻 | 【验】pid=550，`connected to wss://msg-frontier.feishu.cn` |
| 发送真通道 | 【验】feishu_code=0，message_id=`om_x100b61e27dc3a0a0ce73a3327cee308`（【联调/上线核验】私聊） |
| rules 四类 + enabled | 【验】autoAdvance 精确四类；K2_002P01.enabled=true；maxParallel=3；forbid numeric_threshold |
| 企业自建应用 | 【验】长连接仅支持自建；WS 已连上；应用名提示「浩洋的贾维斯」 |
| 发送 scope | 【验】由真发成功反推（send-as-bot 或等价） |
| WSL 长连接出网 | 【验】已连 msg-frontier.feishu.cn |
| 端到端收到浩洋私聊 | 【未验】本轮未让你发测试单；发一条即可验证 |

## 监听
- 拉起：`nohup ~/aal-dispatch/.venv/bin/python ~/dispatcher/feishu/ws_intake_runner.py`
- 核存活：`test -d /proc/$(cat ~/aal-dispatch/runtime/ws_intake.pid)`；看 `runtime/ws_intake_status.json` state=running

## 剩余门禁 / 不做的
- 开发者后台若未把事件/回调订为「使用长连接」并发布，收不到（当前已能连上，说明至少一侧可用）。
- 不自动开下一阶段；不动 K2B；不改数值阈值；secrets 不进证据正文。

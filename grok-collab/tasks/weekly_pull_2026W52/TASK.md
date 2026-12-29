# AI 素材周循环 2026-W52

组:
taskboard:
等拍板自:
飞书 message_id:

- 任务号：`weekly_pull_2026W52`
- 启动：2026-12-28 10:05（Asia/Shanghai）例程「AI 素材周循环」
- 依据：main `76bb831` 的 `workflow/weekly-runbook.md`「周一：抓数和周报」；抓数规则 `workflow/data/weekly-pull.md`
- 上周窗口：2026-12-21 00:00 至 2026-12-27 24:00（Asia/Shanghai），ISO 周 `2026-W52`
- 执行机：公司 PC BJQJPC-0853。AdClaw CLI 0.3.17 已登录（whoami ok，employee haoyang.zhao）。家里 PC 不派。
- K1 包体范围：待补。`project/K1` 的 `PROJECT.md` 写明包体和数据范围不设默认值，每次运行单独确认，不默认合并。本轮没有浩洋指定的包体。
- 状态：已派公司 PC Codex，2026-12-28 10:12（Asia/Shanghai）启动
- 目录：`D:\orca\playable-studio\weekly_pull_2026W52\`
- 启动记录：runner_pid=66828，codex_pid=74056，session id `01a2ba6b-5133-7ae1-bc1b-576d0ec779c0`
- HEADER：model gpt-6.3-astra，reasoning effort ultra，Codex v0.177.4
- 锁：RUNNING.lock state=running，hop=1
- 下一步：等完成通知后核对周报文件、query.md 行数和是否截断、待回填数量，再汇总给浩洋。不发飞书。
- 三个项目分支目前没有 `pulls/`、`weekly/`；`ledger.csv` 只有表头。

- 结束：2026-12-28 10:28（Asia/Shanghai）
- 结果：ASK。三份周报已提交并推送：K1 `project/K1` `a8a3ba6`（包体范围待补，未查询）；K2 `project/K2` `81b1e20`（原始明细 4,199 行，未截断）；K3 `project/K3` `631ea57`（本地标签筛选 0 行，远端未查询）。
- 交付：公司 PC `D:\orca\playable-studio\weekly_pull_2026W52\STATUS.md`，以及 `K1/weekly/2026-W52.md`、`K2/weekly/2026-W52.md`、`K3/weekly/2026-W52.md`。
- 待浩洋看：① 指定本周 K1 包体范围（Global、当前军团包、历史军团包、PC 或其他明确包体）；② 若本周有已上线或仍在观察的 K3 素材，确认正式方向标签和可按标签取数的来源。
- K2 缺口（供看周报时注意，不是本轮 ASK 的两项）：12 月 27 日缺成本记录，前端排名只用 23–26 日；Facebook 扩展视图未授权，3 秒播放率留空；67 个素材 ID 均未匹配到方向标签，暂不判输赢。
- 状态：等待浩洋确认（ASK）。完成通知已核对本轮 EXIT.txt（result=ASK）。

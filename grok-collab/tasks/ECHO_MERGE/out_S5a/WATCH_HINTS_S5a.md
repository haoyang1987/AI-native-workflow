# WATCH_HINTS · ECHO_MERGE S5a（整站设计稿·页面跳转图谱）
写于 2026-11-04 23:48 Asia/Shanghai（Web前端开发岗）

## 运行信息
- 机器：家里 PC Haoyang（machineId bf0da956-5960-4ecc-9262-e5ad29506691），PC 侧 shell 是 PowerShell，跑脚本用 `& 'C:\Program Files\Git\bin\bash.exe' <脚本>`。
- 目录：C:\Users\Admin\Documents\Codex\echo_s5a_design\（Git Bash /c/Users/Admin/Documents/Codex/echo_s5a_design/）
- wrapper PID 9738（Windows 40820）；codex PID 9797；session 01a1a73d-dbe0-7803-9ddf-bfaba007c4e4
- 启动参数：codex exec --disable memories --disable hooks -m gpt-6-astra -c model_reasoning_effort=max -c service_tier=default（无 priority/fast），新会话
- 硬超时 150 分钟；满载同档 600s × 36 重试；HEADER 23:47:06。

## EXIT 路径
- runner EXIT：`<dir>/runner/EXIT_runner_echo_S5a.flag`（首行 `PASS echo_S5a …` 或 `FAIL echo_S5a <原因> …`；末行 zip_sha256）
- Codex EXIT：`<dir>/out_S5a/EXIT_ECHO_MERGE_S5a.flag`（首行 `S5a PASS`，evidence 行带 sha256）
- 交付：`<dir>/out_S5a/FLOW_MAP_S5a.png`（宽 ≥2400）＋ 可选 FLOW_MAP_S5a.html ＋ flow_map.json（节点/边清单）
- 打包：`<dir>/box_sync_echo_S5a.zip`（先写 flag 再打包，不含 in/）
- 日志：runner/logs/echo_S5a.runner.log、codex_echo_S5a.err.log、gate_full_echo_S5a.log、skills_watch_echo_S5a.log

## 拉回步骤（EXIT 出现后）
1. PC：`cat runner/EXIT_runner_echo_S5a.flag`，记下 zip_sha256。
2. 用 CopyToBox 把 `C:\Users\Admin\Documents\Codex\echo_s5a_design\box_sync_echo_S5a.zip` 拷到 box `/workspace/tasks/ECHO_MERGE/out_S5a/`。
3. box：`sha256sum box_sync_echo_S5a.zip` 对 zip_sha256；`unzip -o box_sync_echo_S5a.zip -d extracted/`。
4. 抽查：FLOW_MAP_S5a.png 宽度、flow_map.json 节点/边条数、任抽 1 条 evidence 重算 SHA、STATUS 中文可读。
5. 删 box `RUNNING_S5a.lock`（改名 .bak_finished_<结论>），TASK.md 记结果；把图谱给浩洋确认（由父端/ Jarvis 发，不在此自动发）。

## 异常门
- 25 分钟 Skill 门：HEADER 后 25 分钟内三个 skill 没加载齐（或先出 png/html）→ runner 自杀会话，EXIT FAIL `SKILL_NOT_LOADED_EARLY`。看 skills_watch_echo_S5a.log。
- HEADER 模型/推理不符 → FAIL MODEL_HEADER_MISMATCH。
- 满载：runner.log 出现 `RETRYABLE capacity #n/36`，自动同档 10 分钟重试；满 6 轮（约 1 小时）未起 → 报 Jarvis 换机同档（§6.2），停旧 runner 再改锁。
- 收尾门（gate_s5a.py full）：EXIT 首行/evidence SHA+mtime、图谱宽 ≥2400、11 个必需节点、typing_active/wordcard_before 三尺寸缩略、edges ≥15 且有按钮名、无孤立节点、DESIGN_NOTES/STATUS 中文与「Skill 使用表」、三 skill 加载记录、会话里无 `Codex/echo_merge` 路径、in/SHA256SUMS 不变。任一不过 → FAIL，不得宣称完成。
- 出现 ASK_S5a.json → box 锁改 state=waiting_ask，一对一报 Jarvis。
- 心跳：PC RUNNING.lock heartbeat 90 分钟不动且进程不在 → 残留，STATUS 记一笔后再处理；不偷偷重启。
- 绝对不碰：echo_merge（S4，wrapper 20900 / codex 3984）、K2B v0.2.11（35472）、ai_board_s2。

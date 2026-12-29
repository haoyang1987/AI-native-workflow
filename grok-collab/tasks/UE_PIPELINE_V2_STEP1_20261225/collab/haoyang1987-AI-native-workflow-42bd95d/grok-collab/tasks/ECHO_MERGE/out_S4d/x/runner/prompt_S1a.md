你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 S1a 实现；档位 gpt-6-astra / reasoning max / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：C:\\Users\\Admin\\Documents\\Codex\\echo_merge\\（Git Bash 下 /c/Users/Admin/Documents/Codex/echo_merge/）

1. 先读（只读这些，不读 TASK 历史）：`inputs/_rules/AGENTS.md` 的 §6、`inputs/_rules/codex-dispatch.SKILL.md`、`BRIEF_ECHO_MERGE_S1.md`、`CODEX_TASK_ECHO_MERGE_S1.md`。大文件（v3 html 约 840KB、jpg）只读需要的部分。
2. 本会话**只做 S1a**：任务书 §3 A1–A6，`node --test` 全过即收尾；不截图、不出最终包、不做 S1b（S1b 另开 gpt-6.1-sol max 新会话）。
3. runner 已做：preflight 核 BRIEF/任务书/TASK.md 与 §7 输入清单 SHA（见 `runner/EXPECTED_SHA.txt`、`runner/logs/preflight_echo_S1a.log`），写了 `RUNNING.lock`（本会话的锁，由 runner 持有、每 10 分钟刷心跳，**不要改或删**）。
4. 收尾必须：
   - 写 `EXIT_ECHO_MERGE_S1.flag`：首行 `S1a PASS|S1a FAIL|S1a PART`，其后每行 `门名=PASS|FAIL 证据路径`（至少：单测 node --test，及 A1–A6 各项）。只有全过才写 S1a PASS。
   - 写 `STATUS_ECHO_MERGE_S1.md`（中文 UTF-8，按任务书 §6 模板，S1b 才有的栏写「S1b 补」）。
   - 更新 BRIEF 的「当前一步/下一步/已知软注」三栏（BRIEF 保持 ≤8KB，不追加流水账）。
   - 单测请放 `tests/*.test.mjs`；runner 收尾会再跑 `node --test` 复核，并重核 `runner/INPUTS_SHA256SUMS.txt`（`inputs/` 不得改）。
5. 环境事实：node v24.16.0；codex-cli 0.163.0；S1a 不需要也不要安装依赖（零依赖实现；Playwright 留给 S1b）。Mac 上已有部分进度（`src/core/scheduler.mjs`、`src/core/bank.mjs`、`src/vendor/ts-fsrs-5.3.1.mjs`），可继续完成，勿推倒重来除非接口不对。
6. 禁止：改 `inputs/**`；部署、账号、扩词库、外链、商业真题；commit/push/上传/发布/发消息（C14）；不在会话里 sleep/轮询。单会话约 1.5h / 150 次调用内收尾，未完写 `S1a PART` + STATUS + BRIEF 三栏后退出。

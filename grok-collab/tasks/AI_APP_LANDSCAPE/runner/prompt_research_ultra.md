你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 research_ultra；档位 gpt-6-astra / reasoning ultra / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：C:\Users\Admin\Documents\Codex\ai_app_landscape\（Git Bash：/c/Users/Admin/Documents/Codex/ai_app_landscape/）

1. 先读（只读这些，不读 TASK 历史）：`inputs/_rules/AGENTS.md` 的 §6、`inputs/_rules/codex-dispatch.SKILL.md`、`BRIEF.md`、`CODEX_TASK.md`、`inputs/reports/khazix_ai_practice_20261103.md`、`inputs/reports/digest_pilot_learn_biz_20261103.md`、`inputs/reports/math_logic_learning_sources_20261103.md`、`inputs/landscape_inputs/*.md`。大文件只读需要的部分。
2. 本会话只做：深度研究 + 起草交互 HTML 主文。服务 2026-11-04 上午交付。偏能落地的启示（公司海外买量 SLG / Echo 学习 / 副业隔离）。
3. runner 已做 preflight SHA（见 `runner/EXPECTED_SHA.txt`）并持有 `RUNNING.lock`（每 10 分钟心跳，**不要改或删**）。
4. 收尾必须：
   - 写 `EXIT_AI_APP_LANDSCAPE.flag`：首行 `PASS|PART|FAIL` + 短说明；其后至少：`research_notes=…`、`html=…`、`bloggers_ge8=PASS|FAIL …`、`logic_svg=PASS|FAIL …`、`insights_company=…`、`insights_learn=…`、`insights_sidebiz=…`
   - 写/更新 `research_notes.md`、`ai_app_practice_landscape_20261103.html`、`STATUS.md`（中文 UTF-8）
   - 更新 BRIEF 三栏（保持短，不追加流水账）
5. 禁止：改 `inputs/**`；真实发帖互动；AdClaw 上传；commit/push/发布/发消息（C14）；不在会话里 sleep/轮询。约 1.5h / 150 次调用内收尾；未完写 `PART` + STATUS + BRIEF 后退出。
6. 不编造链接与粉数；查不到写「未查到」。HTML 需锚点导航、表格、至少一幅 SVG/HTML 逻辑图。

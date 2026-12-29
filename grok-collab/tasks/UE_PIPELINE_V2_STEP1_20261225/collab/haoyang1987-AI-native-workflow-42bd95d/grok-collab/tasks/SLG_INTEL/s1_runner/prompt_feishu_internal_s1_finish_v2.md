# prompt · S1 段 C（同一会话续，runner s1b）

runner 已换成 `run_feishu_internal_s1b.ps1`（Jarvis 加了四条 B 段硬门禁），并在沙箱外跑完段 B。现在只做 BRIEF「段 C」：

1. 读 `PULL_DONE_s1.json`（含 gates、violations、redactions、runs、gate_log、raw_sha_after_redaction）、`feishu_internal\evidence\pull_run1.json`/`pull_run2.json`、`evidence\s1\runner_precheck.json`、`evidence\s1\lark_gate_commands.log`、`evidence\s1\RAW_SHA256_after_redaction.txt`。raw 的 SHA 以 RAW_SHA256_after_redaction 为准（runner 先打码后算 SHA）；若与脚本 MANIFEST 不一致，写明原因。
2. 状态：precheck 不过、有 violations、或发生过打码 → 只能写 PARTIAL（或 NEEDS_LOGIN / FAIL），不得写 PASS。全部门禁 ok、已核群拉到、run2 新增为 0 → 可 PASS。
3. 写 `STATUS_feishu_internal_s1.md`（中文 UTF-8）、`EXIT_feishu_internal_s1.flag`、`CODEX_RESULT_s1.txt`（首行一致）。格式按 BRIEF「EXIT 与 STATUS」，EXIT 里另外必须写清三节：
   - 「实际执行的命令清单」：照 lark_gate_commands.log 列（已去 id，含被拒的调用及原因）；
   - 「各群拉到多少条」：群名、chat_简名、count_new/count_total、时间范围、raw 路径+sha；
   - 「拉不到的群及原因」：未核/搜不到/无权限/被门禁拒绝，各自原因。
   - 另列四条门禁 G1–G4 各自结果，以及 ask 清单（拉取身份是谁、哪些群拉不到）。
4. 12 分钟内完成。不调用 lark-cli，不重跑拉取，不读平台登录态文件或目录，不装计划任务，不开 S2，不发消息。写完即停。

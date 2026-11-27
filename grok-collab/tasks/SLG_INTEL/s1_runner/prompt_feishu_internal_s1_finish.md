# prompt · S1 段 C（同一会话续）

runner 已在沙箱外跑完段 B。现在只做 BRIEF「段 C」：读 `PULL_DONE_s1.json`、`feishu_internal\evidence\pull_run1.json`、`pull_run2.json` 与 `evidence\s1\` 下 runner 日志；核 run2 各群新增为 0、`raw\MANIFEST.sha256` 与 raw 文件 SHA 一致、日志里没有凭据。然后写 `STATUS_feishu_internal_s1.md`（中文 UTF-8，含 ask 清单：拉取身份是谁、哪些群搜不到/无权限）、`EXIT_feishu_internal_s1.flag`、`CODEX_RESULT_s1.txt`（首行一致），格式按 BRIEF「EXIT 与 STATUS」，状态取 PASS|PARTIAL|FAIL|NEEDS_LOGIN。12 分钟内完成，不再调用 lark-cli，不重跑拉取，不装计划任务，不开 S2，写完即停。

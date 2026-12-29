# BRIEF/prompt 模板补句（2026-11-05 Jarvis 定②）
- Codex flag 必须用真实换行写多行：首行 `<阶段> PASS|FAIL`，其后每行一条 `evidence=… sha256=…`；不得写字面 `\n`（S5b-2b 因此 exit_first_line FAIL）。

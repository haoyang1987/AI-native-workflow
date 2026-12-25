# 素材台账字段

`ledger.csv` 一条素材文件一行，放在项目分支根目录，累积维护。

| 字段 | 含义 | 谁、什么时候填 |
|---|---|---|
| `internal_id` | 内部编号，见[编号规则](../workflow/data/material-matching.md#内部编号) | Codex，出片时 |
| `short_code` | 短码 `AI-<项目>-<四位流水号>` | Codex，出片时 |
| `project` | K1 / K2 / K3 | Codex |
| `line` | WEB / UE | Codex |
| `label_name` | 方向标签 | 抄自创意单 |
| `card_id` | 创意单号 | 抄自创意单 |
| `template_id` | 模板号，例 `T-WEB-gate-runner`；新建模板阶段也填 | Codex，出片时 |
| `template_version` | 模板版本 | Codex，出片时 |
| `params_sha` | 本条用的参数文件 SHA-256 | Codex，出片时自动 |
| `type` | A 视频 / P 试玩 | Codex |
| `ratio` | 9x16 / 4x5 / 1x1 | Codex |
| `duration_s` | 时长，精确到 0.1 秒 | Codex，出片时自动 |
| `language` | EN / ZH 等，无字幕留空 | Codex |
| `file_name` | 提交的文件名 | Codex |
| `file_md5` | 文件 MD5 | Codex，出片时自动 |
| `produced_at` | 出片日期 | Codex |
| `qc_tech` | 技术检查：pass / fail | Codex |
| `qc_expr` | 表达检查：pass / fail / pending | 人工复核后 |
| `status` | 待提交 / 已提交 / 待回填 / 已回填 / 已上线 / 弃用 | 每一步更新 |
| `submitted_at` | 浩洋提交叫号的日期 | 提交后 |
| `material_number` | 正式作品编号 | 回填时 |
| `material_id` | 正式变体编号 | 回填时 |
| `match_method` | free_field / fields / frames / manual | 回填时 |
| `ua_live_at` | 首次上线日期 | 抓数时 |
| `verdict` | 赢 / 输 / 数据不够 / 测试无效 | 周报后 |
| `notes` | 备注；回填纠错时写旧值、新值和原因 | 随时 |

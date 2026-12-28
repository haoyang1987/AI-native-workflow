# UE 使用记录（ue-usage-logs）

这个分支只存团队成员用 UE 流程做素材时留下的使用记录，用来每周汇总卡点、常用资产和新踩的坑，再决定 skill 怎么改。它和 `main` 没有共同历史，不放代码和业务文件。

## 目录结构

```text
usage-logs/<member_alias>/<YYYY-MM-DD>_<asset_id>.json
```

- 每人一个子目录，`member_alias` 是成员自己定的简短代号。
- 文件名用日期加素材编号，例如 `usage-logs/member-a/2026-12-29_K2-20261229-01.json`。
- 各人只写自己的目录，多人同时提交不会互相覆盖。
- 记录由 skill `ue-material` 里的 `sync_usage_log.py` 生成并提交，不用手工填表。

## 脱敏硬约束

本仓库是公开的。记录里绝不写入：

- 公司内网域名或 URL；
- NAS、Share Creators 等内部存放路径；
- 真实 IP；
- 密钥、token、密码；
- 未公开的业务投放金额；
- 内部原表链接。

只存脱敏后的流程卡点、资产类别和编号、轮次、耗时、通过或返工结果和经验总结。`sync_usage_log.py` 写入前会自动检查，发现上述内容就拒绝写入。

## 字段说明

| 字段 | 含义 |
| --- | --- |
| `member_alias` | 制作人代号 |
| `date` | 记录日期，`YYYY-MM-DD` |
| `project` | `K1` / `K2` / `K3` |
| `asset_id` | 素材编号，叫号前用内部编号，如 `K2-20261229-01` |
| `stage_reached` | 做到哪一步：`spec_card` / `schematic` / `layout` / `final` / `audio` / `sizes` / `delivered` |
| `assets_used` | 用到的资产，只写类型和编号，如 `{"type": "scene", "id": "K-SCN-0002"}` |
| `rounds` | 各步跑了几轮，如 `{"schematic": 1, "layout": 2, "final": 1}` |
| `duration_minutes` | 制作耗时（分钟） |
| `qc_summary` | 自动检查和 AI 看片的简要结果 |
| `outcome` | `pass` 通过 / `rework` 返工 / `dropped` 放弃 |
| `blockers` | 卡在哪里、人工改了什么 |
| `lesson_learned` | 一条经验或坑 |
| `skill_version` | 制作时用的 skill 版本 |

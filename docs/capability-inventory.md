# 能力验收快照

验收日期：2026-09-02。

## 已验证可运行

- AdClaw CLI `0.3.17`：登录状态有效；账号已发布 Skill 14 个；本机受管当前 Skill 14 个。
- 14 个 AdClaw Skill 的 `SKILL.md` 名称与目录一致，Codex/Claude 受管链接均指向 AdClaw 当前版本目录。
- Ignis CLI `0.12.3`：`whoami`、`doctor`、`skills` 均成功；当前可发现 34 个平台 Skill。
- GitHub：目标私有仓库管理权限与认证推送链路已验证。

## 已安装但未端到端验证

- `personal-material-learning-loop`：结构和指令可验证；尚未用 K1/K2/neo 的真实数据完整跑一轮。
- Ignis 素材生成：CLI/账号/Skill 发现已验证；本次未产生计费素材，也未验证下载、人工 QC 与投放承接。
- AdClaw 各业务 Skill：同步、名称和链接已验证；未逐个执行真实业务查询。
- `adclaw-material-push`：已同步，但任何素材推送均未执行。

## 尚未安装或配置

- K1、K2、neo 到 AdClaw 已登记项目的映射：保持为空，首次数据运行前人工确认。
- 自动投放、自动预算变更与自动发布连接：未配置。
- 跨项目经验自动晋升：刻意不安装；只允许人工确认后合并。

## 受管 AdClaw Skill 清单

1. `adclaw-aggclaw`
2. `adclaw-campaign-naming`
3. `adclaw-funplus-data-query`
4. `adclaw-game-basic-info`
5. `adclaw-gameplay-analysis`
6. `adclaw-material-evolution`
7. `adclaw-material-inventory`
8. `adclaw-material-push`
9. `adclaw-material-understanding`
10. `adclaw-mcp-gateway`
11. `adclaw-metric-fluctuation-analysis`
12. `adclaw-query-pc-data`
13. `adclaw-query-remote-data`
14. `adclaw-sensortower-intelligence`


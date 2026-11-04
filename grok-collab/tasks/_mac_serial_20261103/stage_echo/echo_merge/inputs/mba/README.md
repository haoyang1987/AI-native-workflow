# 家庭版 MBA 学习站（本地 PWA）

当前版本补充了：
- `fsrs.js`：无依赖、可测试的 FSRS-compatible 卡片调度核心（稳定性、难度、到期时间、重学/复习状态）。
- `question-bank.schema.json`：真实题库导入契约，要求题目来源、许可证和权利核验字段；仓库仍不内置未授权商业真题。
- `word-card.svg`：离线可用的漫画式 `retain` 单词卡示例。

启动：`python3 -m http.server 8787 --directory mba_family_pwa`

说明：题库内容仍需导入自有或已获授权资料；当前页面的示例题还不是完整考试题库。后续可把答题事件接入 `schedule()` 并迁移到 IndexedDB。

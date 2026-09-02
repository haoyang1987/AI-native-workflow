# 项目上下文

- `project_key`: `REPLACE_ME`
- `branch`: `project/REPLACE_ME`
- `adclaw_project`: `null`
- `status`: `mapping_required`

## 隔离规则

- 本分支只承载当前项目的事实、Session、运行记录和结论。
- `adclaw_project` 未映射前可以做不依赖项目身份的准备，不得猜测数据视图或执行项目数据查询。
- 一次运行使用一个显式 Ignis Session；所有 Session/Turn/File/Canvas ID 写入对应 `runs/<run-id>/run.md`。
- 外部写操作和可能计费的生成在每次执行前取得人工批准。

## 当前项目事实

首次运行时由人工补充；未知项保留为未知，不用推断填充。


# FIX 变更清单

从 `src_original/` 完整复制到 `src_fixed/`，改动 5 个既有文件，新增 1 个预检文件。原副本的其余 32 个文件与修复副本逐字节一致。文件级前后哈希见 [scope.json](evidence/scope.json)。

| 副本中的文件 | 变更 |
|---|---|
| [src/worker.js](src_fixed/src/worker.js) | 阅读 API 新增 `featured=prefer` 和 `track` 查询，保留既有 `featured=1` 的严格含义。收藏筛选也在查询限量前执行。热点 SQL 先统一时间、截窗，再按选题和原作者统计。录入时校验协议、去除跟踪参数、兼容旧记录；新线索及其关联记录在一笔 D1 批次内写入。新增 HTTP 入口统一验签。 |
| [public/index.html](src_fixed/public/index.html) | 默认精选回退时说明原因。阅读卡片与热点行显示赛道，可切换赛道并叠加当前页搜索。卡片翻译已知状态，历史原链也做协议检查。快速切换筛选时忽略先发后到的旧列表响应。 |
| [scripts/deploy.sh](src_fixed/scripts/deploy.sh) | 先运行只读预检，把已核对的配置绑定给 Worker。单次部署后检查匿名 302 的目的地。删除动态拼改域名配置、Access 创建和失败时解绑域名的分支。 |
| [scripts/access_preflight.py](src_fixed/scripts/access_preflight.py) | 新增。读取指定应用、账户的团队域和应用绑定的全部策略页，确认应用身份、生产域、受众与个人邮箱策略。如遇额外放行或绕过策略，预检失败。 |
| [wrangler.jsonc](src_fixed/wrangler.jsonc) | 显式声明原生产自定义域，静态资源设置 `run_worker_first`，确保首页先经过验签。 |
| [package.json](src_fixed/package.json) | `npm run deploy` 统一进入同一预检脚本。 |

没有数据库迁移。已有线索的原始 URL、主键、赛道、精选标记及状态含义均无需改写。证据用例只在内存 SQLite 中构造数据。

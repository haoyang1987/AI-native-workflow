# FIX 本地验证

**结果为 PASS。** 使用源码中的实际 Worker、页面脚本和 SQL 完成离线检查。未运行 `deploy.sh`，未连接线上数据库，未访问 Cloudflare 或小红书。

| 检查 | 实测结果 |
|---|---|
| 默认精选及筛选交互 | 用填充记录中的 28 个标题和两条赛道建内存行，`featured` 全为 0。从默认精选渲染 28 张卡，点击两条赛道分别为 13、15 张，切回全部恢复 28 张，库中精选数仍为 0。设置一条排在普通列表前 30 条以外的精选后，仅显示该条。数据库为空时呈现真实空态。测试调用真实查询及页面脚本，用 DOM 替身触发交互。[阅读记录](evidence/reading-result.txt) |
| 状态与历史链接 | 已知状态显示中文，未知状态显示「状态待核对」。填充记录提供了市场趋势的三个实际状态码；自身优势的测试码按记录中的中文含义构造，未读线上枚举。卡片仅为绝对 HTTP(S) 原链生成链接。[阅读记录](evidence/reading-result.txt) |
| 协议与去重 | 在已验签的 Worker 入口，向 `/intake` 和 `/api/intake` 分别提交非 HTTP(S) 或非绝对地址，包括 `javascript:` 和 `data:`，均返回 400，SQL 调用数不变。合法 HTTP 与 HTTPS 地址均可入内存库。小红书分享参数变化后返回相同 `clue_id`，不同短码和搜索词仍可区分。旧链接、并发提交和事务失败后重试均通过。[录入与验签记录](evidence/access-intake.txt) |
| 热点窗口 | 固定时钟，同一测试选题 48 小时窗得到 6 位原作者、后半窗首次出现 3 位、互动增量合计 55；7 天窗分别为 6、5、85。起点与中点纳入各自窗口，截止点及未来观测排除。覆盖重复作者、转载、空作者、时区偏移、窗口外旧互动与赛道过滤后再取前 50 名。[热点记录](evidence/trends.txt) |
| Worker 登录校验 | 使用仅在内存存在的临时密钥签名，替换网络公钥响应。合法凭证进入首页资源与 API；无凭证或签名、受众、邮箱、有效期等不符时返回 401。配置或公钥不可用时返回 503。拒绝路径没有读写数据库或返回页面。[录入与验签记录](evidence/access-intake.txt) |
| 部署顺序和失败路径 | `bash -n` 只解析脚本。静态断言核对预检在唯一一次 Wrangler 部署之前、原域名固定、静态页先走 Worker、无 D1 写入和解绑命令。另在空环境中给 Python 预检函数注入 12 组本地响应，验证个人邮箱放行、第二页额外放行或绕过、应用不符、配置缺失等分支。[静态检查](evidence/deploy_static.txt) · [预检用例](evidence/deploy_preflight_test.txt) |
| 原副本与改动范围 | 原 Worker、HTML、部署脚本的 SHA-256 均匹配 BRIEF。原副本 37 个文件，修复副本 38 个，32 个文件内容完全一致，所有差异均在变更清单内。[差异哈希](evidence/scope.json) |

## 离线复验

在本任务目录使用 Node 24 和 Python 3 运行。命令中的部署脚本仅由静态检查工具交给 `bash -n` 做语法解析。

```sh
node --check src_fixed/src/worker.js
node --disable-warning=ExperimentalWarning evidence/reading-check.mjs
node --disable-warning=ExperimentalWarning evidence/trends.mjs
node --disable-warning=ExperimentalWarning evidence/access-intake.mjs
python3 -B evidence/deploy_static_check.py
env -i /usr/bin/python3 -B evidence/deploy_preflight_test.py
```

真实 Access 元数据及权限、邮箱 OTP 登录、实际域名绑定和线上 28 条的浏览器呈现，均待总控决定是否进入部署验收阶段。

# BRIEF · 个人选题台 · 按 Antigravity 评审修改副本

## 目标一句话
按 Antigravity 对个人选题台的评审，修改个人选题台源码副本，修掉已确认的缺陷。本阶段不部署，不改线上 D1。

## 课题定位与完整目标
个人选题台是浩洋的个人副业选题页面，地址 https://topics.haoyang-lab.org ，Cloudflare Worker 加 D1，登录只放行他的个人邮箱。它和公司业务总控、Obsidian 分开。19:56 他定了两条赛道：看市面上的趋势情况，以及从自身优势出发看有什么赛道可以做。20:02 线上已写入 28 条公开线索，市场趋势 13 条、自身优势 15 条。20:27 他要求按照评审报告和 Codex 的反馈修改，修改任务派给 Codex。Codex 那份反馈只评了业务总控，个人选题台以 Antigravity 报告和配套方案为准。

## 最终要达成的目标
交出一份改好的个人选题台副本。已有线索时，默认打开的「精选」不应因为没有标精选而空白。两条赛道能在页面上看出来。评审指出的链接协议、热点时间窗口和部署脚本风险得到修正。改完后由总控核对，再决定是否部署。线上现版和已写入的 28 条在本阶段保持不动。

## 当前版本
- 源码副本：`src_original/`
- worker.js SHA-256 `a5422eab2ef3aee16771cf8eba335c69a8c169d1d72574155b9f5b6faf49ffb1`
- public/index.html SHA-256 `a8dd9271222d1a20cfc4e3ac69e53db0a9d3e41c0fe0d3de8edc97e8c9de86ef`
- scripts/deploy.sh SHA-256 `da9cb2238611334a5d1cb575b04534e6b6b3bd52191a5e0a25f1ef3e9725b8a5`
- 评审原文在 `reviews/`：`workbench_review_report_20261211.md`、`workbench_optimized_scheme_v3.md`
- 评审看的是填充前的交接包，所以把库写成空库。现在线上已有 28 条，不要按空库去补演示数据。

## 本阶段要改的
把 `src_original/` 复制到 `src_fixed/` 再改，保留原副本。

1. 默认「精选」：28 条的 featured 都是 0，默认页会是空的。已有线索但没有精选标记时，默认阅读路径要能看到这些线索，不要空白。不要为了显示而改线上数据。
2. 页面显示赛道。库里 `topics.track` 已是「市场趋势」或「自身优势」。卡片上显示赛道，并允许按这两条筛选。不要改成别的赛道名。
3. 卡片上的英文状态码改成中文说明，例如单条线索、未归组、趋势未确认、优势方向待确认。
4. `normalizeUrl` 只允许 http 和 https，拒绝 `javascript:`、`data:` 等其他协议。
5. 热点榜查询若没有限制观测时间，补上窗口过滤，避免窗口外的旧观测进入 48 小时或 7 天榜。`authors_half` 若口径不符合「后半窗才首次出现的独立作者」，按这个意思修正。
6. 修改 `scripts/deploy.sh`，使再次运行不会解绑已有生产域名，并避免先绑域名、后建登录保护。不要执行这个脚本。
7. 若 Worker 能在不改 Access 策略、不换域名、不轮换令牌的前提下校验登录凭证，就加上；做不到就在 STATUS 写明缺什么，不要猜一个会导致登录后打不开的配置。
8. 小红书链接去重若因分享参数失败，去掉常见分享参数后再判断是否同一条。不要登录小红书。

方案里的小红书选题工坊、阶段流转、Service Token 快捷投喂、令牌拆分轮换，不在本阶段做。

## 冻结项与禁改项
- 不部署，不运行 deploy.sh，不改线上 Worker、域名、Access 或 D1。
- 不改子域名 `topics.haoyang-lab.org`。
- 不轮换、不打印 Cloudflare 令牌或其他凭据。
- 不写入公司素材、账号、内网、飞书、DataLens、SLG 创意库或 Obsidian 笔记。
- 不新增演示数据，不删除或改写已有 28 条的含义。
- 不把业务总控的代码或数据拷进本目录。

## 硬门与验收
- 写出 `src_fixed/` 下修改后的源码。
- 写出 `STATUS.md`，简体中文，逐项写改了什么、没改什么及原因。
- 写出 `CHANGES.md`。
- 自检记录写入 `VERIFY.md`：说明默认精选在 featured 全为 0 时如何显示已有线索，赛道如何显示，非 http(s) 链接如何被拒绝。能本地跑的检查就跑，不能连线上库。
- 写出 `EXIT_FIX.json`：`result` 为 PASS 或 FAIL，`stage` 为 `FIX`，`session` 为本次会话 id，`evidence` 每项含 `check`、`path`、`sha256`。`check` 至少覆盖 `STATUS.md`、`CHANGES.md`、`VERIFY.md`。

## 当前一步与下一步
当前一步：只改副本并自检，不部署。
下一步：总控核对后，再决定是否部署。

## 已知软注
- hop=1。满载不降级。
- 业务总控由公司 PC 上的另一次 Codex 修改，本会话不要处理。

## 截止时间
2026-12-11 22:30 Asia/Shanghai。若 HEADER_OK 更晚，按 HEADER_OK 后 1.5 小时。

# BRIEF · K2_REF_LIBRARY · LIBAPP_S1（hop=1）

## 目标一句话
在 Mac 上用 Codex 完成新版创意库「新界面 + 页内嵌视频原型 + 数据迁移验证」，为后续在内网机 10.83.30.27 独立部署做准备；本阶段不改旧库、不切线上入口、不在远端部署。

## 当前版本与包/CONFIG 锁 SHA
- 内容底稿（唯一数据源，不得用示例顶替）：`inputs/k2_ref_library_v8_3_2.html` sha256=`bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7`（1,107,127 B）。须对账：方向卡 64、视频卡 207、日报 40、研究卡 4；导出索引 186 张（87–93 共 21 张仍为已知未进导出缺口，要保留缺口事实，不得编造补齐）。
- 核对材料：`inputs/PRESERVATION.md` `0f56b377e5746cda0633078a069568489e933bd5c1702b18ab1874df0832ca13`；`inputs/VALIDATION.json` `c87e09a44d74dbcd111c1901ca97f0d2fae65771abc35ee358a078e5ca068270`；剪法参考 `inputs/w6_clip_method_20261123.html` `cf5d7bf97a2c881057b0975e965dd4696d23981c93c8e9dc69afa5ddecd5fd99`。
- 主机只读结论：`inputs/HOST_CHECK_20261123_10833027.md` `fc31f36b093e2d3b7f16db597e7b7d6285527c3d5171a881abba9239135cea20`。目标机是 10.83.30.27（hostname `ip-10-83-30-27`），不是 10.83.28.41，也不是别名 `koa-adclaw`（该别名仍指向 28.41）。
- 规则快照：`rules/AGENTS_s6.md` `ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b`（主本 `/workspace/tasks/_rules/AGENTS.md` `9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6` 的 §6）；`rules/TRIAL_excerpt.md` `d90bbcf06a28c00da8c920dd154b94435c7838f80a9de480a90e2df382cc962a`（主本 `aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7` 的 §1/§5/§7）。只读 AGENTS §6 + 本 BRIEF + 所用 skill；不读 TASK 全史。

## 冻结项与禁改项
- 不改 v8.3.2 底稿 HTML、不下线现网创意库、不切入口、不覆盖 10.83.30.27 上 8090 工作台及任何既有目录/持久卷（含 `/srv/koa-workflow-console`、`/home/haoyang.zhao/koa-workflow-console`、`/home/ubuntu`）。
- 本阶段不在 10.83.30.27 创建目录、不 SSH 写入、不安装、不加 docker/sudo 组、不改 ACL/防火墙/SSH 配置、不重启或停止他人服务。账号现无 docker/sudo，后续部署优先用户级进程；本阶段只在本工作目录产出。
- 仅内网方案；禁止公网隧道、Cloudflare、把内网受限资源外传到第三方。秘密/私钥/密码/.env 不写入仓库、BRIEF、日志、聊天。
- 不发群、不发飞书、不上传第三方、不碰 K2_006/K2_007 与公司 PC Blender、不碰市场或其他在跑 Codex 会话。不 resume 旧会话。不满载不降级；满 6 轮仍未起则停并写 STATUS，不要改去公司 PC。
- 本阶段不把示例数据当作库内容。不得伪造可播视频，不抓 cookie 绕过限制。

## 硬门与验收
交付合格标准（原型可验收，非正式上线）：
1. 新界面预览可在本目录本地打开（桌面+窄屏）；视觉优先、缩略图网格、筛选搜索清楚、少文字，专业素材灵感库风格。
2. 数据从上述 HTML 迁出并写入独立 SQLite（文字/标签/视频 URL/来源/剪法/日报），条数与关键字段对账通过；原始 ID 与来源链接可追溯。
3. 真实视频样本能在页内预览：优先原生 video 或合法嵌入播放器；按需加载、禁止全部自动播放；支持播放/暂停/放大。页面链接不得冒充媒体直链。来源禁止嵌入、需鉴权或链接过期时，明确显示原因并保留原链接后备，不得伪造成功播放。
4. 写明后续部署产物准备（独立用户目录建议 `/home/haoyang.zhao/k2-ref-library-app`、独立 SQLite、独立空闲端口建议避开已占用 22/5002/8090/8093-8099/9002/18090/18190/39203，候选 8788，以部署阶段再核为准）、用户级启动/重启策略，以及回滚：只停新进程、只删新目录，8090 与旧库保持原样。
必须检查项：内容数量/字段对账报告；至少若干真实来源样本的页内播放记录（成功或失败原因+原链接）；筛选搜索与移动端窄屏截图或录证；数据持久化（重启预览进程后数据仍在）；设计说明中如实写出实际调用的 skill（有则调用，不能假称；无 Figma 文件或 Figma MCP 不可用时，用已有 `prototype`/`UI.md` 做原创设计，不因此卡住）。
可选改进项：更深的 Figma 视觉稿（仅当 Figma 工具可用且不必用户另交文件）；播放体验打磨。
谁能决定：本阶段程序门由 runner 校验 EXIT；Jarvis 抽查；界面与页内预览是否过关由浩洋看预览决定。部署到 10.83.30.27 不在本阶段，另阶段执行（t1250u 已记录部署授权，但仍须本阶段预览过关后再做）。

## 浩洋最新原话（仍生效）
- t1250u 14:44（北京时间）：「那就用这个机器部署吧，然后用codex的figma和其他UI设计skill重新设计下前端页面，最好能把视频做成预览内嵌的形式，这样不用跳转就能直接在页面里看」
- t1249u 14:37：新机器就是 10.83.30.27；「这里部署的东西应该都是我自己弄的」只作线索，不视为可覆盖现有服务。

## 当前一步与下一步
- 当前一步：LIBAPP_S1 新界面+内嵌视频原型与数据迁移验证；在本段目录产出可验收预览与部署产物，写 EXIT。
- 下一步（本阶段不做）：预览过关后，用用户级方式在 10.83.30.27 独立部署，不覆盖 8090。

## 已知软注
- Mac 已安装 Codex 官方 Figma 插件技能（`figma-generate-design` / `figma-create-new-file` / `figma-use` / `figma-design-to-code` 等），但依赖已连接的 Figma 集成，且常需设计系统或文件 URL；本次用户未提供 Figma 文件。先核会话里 Figma 工具是否可用，可用且不必另要文件再调用；否则明确记录「Figma 未实际使用」并改用已有 `~/.codex/skills/prototype`（含 UI.md）做原创设计。不要安装来路不明技能。
- 当前登录 10.83.30.27 的 `haoyang.zhao` 无 docker/sudo；Docker 容器清单本轮未能核清。

## 截止时间
本阶段收口最晚 = HEADER_OK 起 90 分钟（Asia/Shanghai）。runner 把 HEADER_OK 写入 STATUS。父端按该时刻建唯一截止核收。未写死钟点，避免启动延迟造成空档。

## 产物与 EXIT
工作根即本段目录。预览与代码写在 `out/`（如 `out/preview/`、`out/app/`、`out/data/*.sqlite`、`out/DESIGN_NOTES.md`、`out/MIGRATION_VERIFY.md`）。EXIT 写 `EXIT_LIBAPP_S1.json`：result、session、stage=`LIBAPP_S1`，evidence 每项 path+sha256。STATUS 中文 UTF-8。hop=1。

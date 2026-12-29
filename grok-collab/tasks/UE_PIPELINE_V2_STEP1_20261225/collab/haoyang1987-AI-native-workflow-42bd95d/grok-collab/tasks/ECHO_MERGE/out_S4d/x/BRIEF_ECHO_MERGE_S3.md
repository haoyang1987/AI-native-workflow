# BRIEF · ECHO_MERGE S3「精读阅读理解最小样张」
> 写于 2026-11-04 06:10 Asia/Shanghai｜Web 按 TASK 夜间口径 + Jarvis「S2 PASS→立刻 S3」起草稿｜执行机：家里 PC Haoyang｜档 gpt-6-astra max / default（禁 priority）｜新会话

## 冻结 / 底座（S2 PASS）
- 单文件：`dist/ECHO_MERGE_S2_v0.1.html` SHA256 `06047e5cd63266590547bc04e599e4a38c556d3771c0df56f9eb2ff6465762fb`
- site build.sha256：`89069ca73056af2d25c4aef8e3590ad92d3b784f094e7612f399c59b9492dda1`
- zip：`/workspace/tasks/ECHO_MERGE/out_S2/box_sync_echo_S2.zip` sha256 `3699184db238afe60cc6c6ae22347b230fea3213fd36a4cdee1d5108953ab8f7`
- session S2：`01a1a345-0533-7c31-9207-e56b99b67eed`
- 单文件或本地可开，**无外链**；不部署、不推远程、不建账号。

## 本阶段只做（精读最小样张）
1. **精读阅读理解模块**（独立入口，不替换漫画词卡/题库/中译英）：
   - ≥1 篇英文短文或演讲节选（公版 / CC 含 NC / 明确个人非商用 / 原创改写）
   - 侧栏考点：词 / 语法 / 可套用句式（可点读 speechSynthesis，禁外链 CDN）
   - 文后理解题（选择题即可）；重点词/句写入 ts-fsrs（kind 自定，schema 兼容 v2）
2. **STATUS** 写清每篇 `source` + `license`；schema 字段填实。
3. 竖屏截图：开篇全文、侧栏展开、文后题、进度/复习相关至少各 1；单测过；外链 0。

## 禁止
改无关仓库；真实上传/发布；外链资源；扒无授权商业真题/盗版站；打断公司 PC 上 FunPlus 任务（K2B 等）。

## 停止 / 交付
- 缺授权材料 → 记事实并用公版/原创改写顶上，不停工等浩洋。
- 交付：可开路径 + 全包 SHA + 竖屏截图 + 篇数/题量清单 + STATUS（中文 UTF-8）。
- EXIT：`EXIT_ECHO_MERGE_S3.flag`（首行 `S3 PASS|S3 FAIL`）；产物建议 `dist/ECHO_MERGE_S3_v0.1.html`。
- 一对一报 Jarvis，不空刷群、不部署。

## 当前一步 / 下一步 / 软注
- 当前：S3 已完成本地精读最小样张：`#reading` 独立入口、1 篇原创改写短文（3 段）、侧栏 4 词/2 语法/3 句式、2 道理解题；词句与理解题已建 `reading:*` ts-fsrs 卡片；单文件 `dist/ECHO_MERGE_S3_v0.1.html`，截图与自证在 `shots/s3_*.png`、`shots/s3_shots.json`、`shots/s3_delta.json`。
- 下一步：读取 `STATUS_ECHO_MERGE_S3.md`、`EXIT_ECHO_MERGE_S3.flag` 与 `SHA256SUMS.txt` 做两阶段抽查；通过后再候选交付，仍不部署、不推远程。
- 软注：本轮截图使用本机 Chrome 390×844、deviceScaleFactor=3；`s3_02_sidebar.png` 为侧栏元素长图，便于同时核对词/语法/句式。浏览器是否实际有英文 voice 仍取决于本机语音包，当前只把 `speechSynthesis.speak` 调用作为自动化证据。

## 非商用选材规则（浩洋 23:23）
1. 优先公版 / CC（含 NC）/ 作者允许个人非商用 / 官方公开样题。
2. 禁止无授权商业考研·MBA 真题原文与盗版站扒文。
3. STATUS 与 schema 均写明 source + license；个人自用非商用。

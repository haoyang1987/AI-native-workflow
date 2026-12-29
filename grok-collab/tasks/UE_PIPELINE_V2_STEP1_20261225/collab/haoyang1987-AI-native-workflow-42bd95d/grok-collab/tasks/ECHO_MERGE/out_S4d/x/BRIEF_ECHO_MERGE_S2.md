# BRIEF · ECHO_MERGE S2「可体验扩库」（开跑版，底座已填）
> 写于 2026-11-03 23:20 Asia/Shanghai｜Web 按 Jarvis/浩洋口径预写｜执行机：家里 PC Haoyang｜档 gpt-6-astra max / default（禁 priority）｜新会话

## 冻结 / 底座
- S1b 底座（2026-11-04 05:10 开跑填）：
  - 单文件：`dist/ECHO_MERGE_S1_v0.1.html`（文件 SHA256 `c682a4b45f17cd835b66ce167e03c53306c0c1e38ce16965ac7fa0897c4a310e`）
  - build SHA（`dist/site/build.sha256` 内容）：`012b649f07bec0562a32a72e97dd5dae5024ae1df4eecb90543b3dff2c4a7c5a`
  - zip：`/workspace/tasks/ECHO_MERGE/out_S1/box_sync_echo_S1b.zip`（sha256 `f472ba7967fc42f40e6a5c848992d00d663e3d83c019ae4f1bbcb32e13020258`）
  - session S1b：`01a1a267-bcdc-73d3-bce8-f05016f305d9`
- 单文件或本地可开，**无外链**；不部署、不推远程、不建账号。

## 本阶段只做（四条并列）
1. **扩词库**：eng-echo / 合法考研词表并进 schema v2；kaoyan + mba 两册都有可练词；再做 1–2 个场景页（可复用 v3 模板换场景/词）。气泡展示：**英文 + 音标 + 中文（可带词性）**；点击气泡 `speechSynthesis` 发音。参考 `/workspace/echo/refs/xhs_comic_vocab_ref_unit31.png`。
2. **扩题库**：数学、逻辑各约 ≥20 题可完整体验一轮；来源仅原创或已授权；MBA sample 与 schema 不一致的迁到 v2。不够用原创模拟题顶上，STATUS 写明来源。**禁止爬商业真题/盗版试卷。**
3. **气泡发音**：如上，禁外链音频 CDN。
4. **中译英打句**（独立模块，入口可放「练习」）：中文提示（可配图）→ 用户打英文 → 对错反馈 + 尽量简单成分/语法提示；点读可用 speechSynthesis。先做 1 个小课包 **≥20 句**；可参考 Earthworm/句乐部开源思路自建，**禁止扒商业课包原文**。答对/答错写入 ts-fsrs 复习（句子卡 kind 自定，schema 兼容 v2）。

## 禁止
改无关仓库；真实上传/发布；外链资源；打断其他机器上的 FunPlus 任务。

## 停止 / 交付
- SHA 不对或缺授权材料 → 记事实并用原创顶上，不停工等浩洋。
- 交付：可开路径 + 全包 SHA + 竖屏截图 + 词量/题量/句数清单 + STATUS（中文 UTF-8，来源写清）。
- EXIT 文件名开跑时定；一对一报 Jarvis，不空刷群。

## 当前一步 / 下一步 / 软注
- 当前：S2 已完成自证并写入 `S2 PASS`；单文件 `dist/ECHO_MERGE_S2_v0.1.html`、站点 `dist/site/`、五张 `shots/s2_*.png` 与 `SHA256SUMS.txt` 已生成。
- 下一步：父端读取本轮 STATUS/EXIT/SHA 后决定是否进入 S3 精读；本会话不启动 S3。
- 软注：本轮未部署、未上传、未推远程、未改 `inputs/**` 或 `RUNNING.lock`；build SHA 以 `dist/site/build.sha256` 当前内容为准。

## 非商用选材规则（浩洋 23:23）
1. 优先公版 / CC（含 NC）/ 作者允许个人非商用 / 官方公开样题。
2. 禁止无授权商业考研·MBA 真题原文与盗版站扒文。
3. STATUS 与 schema 均写明 source + license；个人自用非商用。

## 数学/逻辑（Jarvis 拍板 23:26）
选材：OpenMat + ultimate-aptitude + ASDiv（入库前核 LICENSE 原文；MathGames/真题库客户端不用）。
学法：短题刷 + 错题进 ts-fsrs + 限时小卷 + 步骤反馈。
目标：≥20 数学 + ≥20 逻辑；STATUS 写 source+license。
备忘：RESEARCH_math_logic_oss_20261103.md。

## Jarvis 短名单补强（并 RESEARCH）
选材：ultimate-aptitude + OpenMat + ASDiv；逻辑不足再抽 lsat-reasoning（CC BY）合法子集。
形态：五选一+短解析(+错因)；充分性固定 A–E；S2 先无图文字题。
禁：LogiCola 嵌代码、OCR 整卷官方/管综 PDF、盗版真题站。
优先 fork ultimate-aptitude。详 /workspace/echo/reports/math_logic_learning_sources_20261103.md。

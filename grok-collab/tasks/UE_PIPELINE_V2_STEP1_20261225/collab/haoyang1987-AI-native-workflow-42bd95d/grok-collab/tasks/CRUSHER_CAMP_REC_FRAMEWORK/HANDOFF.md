# 交回：轰鸣营地调整方案材料（Gemini 提请 + 重置卡核对）

时间：2026-12-02 17:59 Asia/Shanghai  
本步已完成材料准备，**没有**启动 Gemini 界面，**没有**派 Codex 实现会话，**没有**改游戏源文件。

## 差距要点

现状包 SHA256 `5e5c4f7d7fccd66ff8388d5882086aa8506a5177682674c99cd43d673c3bfcc0`（762584 字节，2026-12-02 16:55:34 Asia/Shanghai）已复核，标题为《轰鸣营地 · Crusher Camp》。

已对齐：可操作一局（非定时动画）；摇杆随触点浮现、不固定位置，键盘可并列使用，玩家始终有完整摇杆。用户认可的初始手感应作为保留项。

主要缺口：无输入轨迹记录、无同一套操作的重播、无演示及「操作即接管」、无 9:16 干净录屏入口/导出。画面按窗口全屏自适应。工程状态仍写着「无任何试玩广告元素」，与「套入可录制玩法素材的 demo 框架」不一致；套入的应是可重播、可接管、可干净录屏的验证能力，而不是买量广告收口。

美术只宜少量提层（层次、材质光影、关键物可读性）。现包已有装甲条和车上英雄等元素，虽与 12-01 的项目状态表述不一致，但应以用户认可的 16:55 包为准，不要擅自拆掉。

全文见 `FRAMEWORK_GAP.md`。给后续 Codex 技术方案的实现备忘（变步长、自制碰撞、不要整份搬工坊、不要现在建通用编辑器）只写在差距文档第 3.4 节，未写入 Gemini 提请。

## 重置卡结论

两机 Codex 均已 `Logged in using ChatGPT`（Mac 包装 CLI 0.169.0，models 缓存 client 0.171.0；公司 PC 实际二进制 0.171.0-alpha.13.2，须用完整路径，默认 PATH 里的 `codex` 不可用）。

**当前剩余张数与到期日查不到，不能猜。** 本地只有 2026-09-16 的两条重置历史，以及 2026-09-03 的礼物提示灯，没有「仍可用 / 到期日」。用量页快照也没有正文。为避免开会话或误兑，未执行 `/usage`，也未改登录、未消费额度。

建议在跑 Gemini 之后、派 6.2 astra ultra 之前，由制作线或浩洋在桌面「设置 > 用量与账单」或网页用量设置抄下可用卡、到期时间和当前额度；仅在覆盖额度低于 80% 且卡即将过期时再手动兑换。详见 `CODEX_RESET_CARD.md`。

## 文稿路径与 SHA256

计算命令：`sha256sum`，时间 2026-12-02 17:59 Asia/Shanghai。本交回文件在写入下列哈希后会再算一次，以同目录 `SHA256SUMS.txt` 为准。

- 框架差距要点：`/workspace/tasks/CRUSHER_CAMP_REC_FRAMEWORK/FRAMEWORK_GAP.md`  
  SHA256 `7bfd53bd0e9dc40eb81c6f25c480a618aaa4a24786211bf5902df8ea4376c186`
- Gemini 提请稿（可直接粘贴分隔线以下正文）：`/workspace/tasks/CRUSHER_CAMP_REC_FRAMEWORK/GEMINI_PROMPT.md`  
  SHA256 `ab43bf4db65c515ce1e4b78af1e7a96a2d3297c861cbc6659a44498814908415`
- 重置卡核对：`/workspace/tasks/CRUSHER_CAMP_REC_FRAMEWORK/CODEX_RESET_CARD.md`  
  SHA256 `940d5b633649030fded44053333867017a9cb16c310ca26e03114fdd04e858ec`
- 本交回：`/workspace/tasks/CRUSHER_CAMP_REC_FRAMEWORK/HANDOFF.md`（自身哈希见 `SHA256SUMS.txt`）

`_src_readonly/` 仅为本次只读核对的拷贝，不是对外交付物，也不要当源工程路径写进 Gemini 方案。

## 建议的下一步

1. 用当时最高档 Gemini，粘贴 `GEMINI_PROMPT.md` 分隔线以下全文，出调整方案（只保留「做成什么样」；若稿中出现实现路径、引擎或现成工程路径，制作线删掉后再用）。
2. 方案收妥后，**另开** Codex 会话、档位 6.2 astra ultra、优先公司 PC，只写并冻结技术说明，不要让写方案的同一会话接着改代码。BRIEF 须写上课题定位与最终做成什么样。
3. 技术说明冻结后，再另开实现会话（工作流默认与 Antigravity 同步，中间稿不互看）。实现同样优先公司 PC、6.2 astra ultra。
4. 开 Codex 前先在用量页核对重置卡到期日；本步不自动兑换。

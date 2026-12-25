# K2_007P01 试玩 demo 任务卡（工作流 v3）

- 编号：K2_007P01（试玩；视频线 K2_007A01 上色仍分开推进，互不同步改动）
- 组：K2　owner：可玩素材
- 开卡：2026-12-01 15:48 Asia/Shanghai，依据浩洋 t1641u
- 课题定位：做成网页版的原型玩法验证，并要能支持把验证过的原型录成素材视频
- 当前一步：Codex 实现已交回可运行正式包，Jarvis 已独立抽查并只发浩洋一次；官方 EXIT=FAIL（根目录 STATUS 时间戳，不影响先交包）。等浩洋实拖，不要重发。Antigravity 官方界面材料已准备，但 Mac 屏幕锁定，尚未确认能开新 project，未开工、未冒报。Gemini 效果评审未做，尚未定稿
- 冻结 CONFIG：技术方案已冻结，见同目录 `FREEZE_TECH_PLAN_007P01.md` 与 `TECH_PLAN_007P01.md` SHA256 `919ffd39dc4a3f78bd92d48324010075a43d7b061b6596f67b54d7f58acfdcc1`（37818）。尚无实现用 CONFIG 包或正式包；不得把 006 冻结值或视频线灰模数值直接写成试玩 CONFIG

## 浩洋原话（本线）

- 2026-12-01 15:48 Asia/Shanghai（本私聊 t1641u）：「算了，006这个得完全重做，和我想要的效果差太多了，这个任务归档吧，我们用新的流程来做007吧，Gemini出创意案，codex来做技术方案，让antigravity和codex同步做执行，之后让Gemini做独立评审，codex档位还是选6.2 astra ultra，对录屏等需求的要求一样，同步参考研发提供的skill和编辑器。」

## 流程（v3）

1. Gemini 出创意案（只写做成什么样，不写技术方案）
2. 另开 Codex 会话写并冻结技术方案，档位 `gpt-6.2-astra` / ultra / default
3. 技术方案冻结后，Antigravity（Mac，官方入口、新 project）与 Codex（公司 PC，新会话，同一档位）按同一份说明同步实现，中间稿不互看
4. Gemini 对两边做独立效果评审
5. 正式包交 Jarvis 抽查后只发浩洋一次；定稿须浩洋实拖

全文见 `/workspace/tasks/_rules/PLAYABLE_DEMO_WORKFLOW.md`（v3）。解冻或改数值须浩洋批。

## 参考（只读）

- 原片：`/workspace/tasks/K2_REPLICA_INBOX/1614_20260917-150825.mp4`，SHA256 `2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f`（14079332）
- 创意拆解：`/workspace/tasks/K2_REPLICA_INBOX/creative/CREATIVE_breakdown_v0.md`，SHA256 `34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b`（2224）
- 题材事实（拆解，不是已冻试玩契约）：小队后撤射击，+1/+2/+3/x2 加人门与武器图标叠兵，尸潮压迫，多臂巨怪 Boss 回血变异，团灭后 CTA。K2 包装假设为沿街后撤、叠兵、骷髅潮、巨型骷髅 Boss。
- 视频线已通过的灰模全片可作布局与节奏参考，不是要把试玩做成定时重放原片。视频线单独推进，改动不同步到本线。
- 浩洋对 007 视频的观感原话，可供创意案转写为可玩反馈，但不是已冻数值：前排被消灭、后排继续前压，不能整群倒退；怪不要超过主角，还要有围攻主角的效果。
- 同步参考研发 skill 与编辑器，详见工作流 v3 §4。
- 不要把 006 铁球拆墙的玩法、冻结坐标或已归档实现当成本条起点。不 resume 已归档任务的会话。2026-12-07 规则去重后，已归档试玩的状态与限制以各任务卡为准，不再写入规则层。

## Jarvis 落笔（2026-12-01 16:13 Asia/Shanghai）

创意策划已交回 Gemini 007 试玩创意案。Jarvis 核 SHA 后正式落笔，不改整理稿效果方向，不自行冻结任何数值，不开技术方案，不启动 Antigravity 或 Codex 实现。

- 整理稿：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v3_007_playable/CREATIVE_PLAN.md`，SHA256 `7b75bc6a91fb7966cd6c6919eb7d429ee0c016bdfef3013f8aacb570b5463cb1`（20469 字节，7888 字）
- 原文：`gemini_evidence/GEMINI_RAW.txt`，SHA256 `b8b6275d26f64934c4f3f7bb2b5b1f2fc3ec4e7f9780bc656f570d4ff92573cb`（19804 字节，7211 字）
- 提交与档位记录：`gemini_evidence/GEMINI_METADATA.txt`，SHA256 `27f3c34837f3e86ccb82ae26f0b3c83bc0808180cfe191197d1f7e86618bfae9`（2209 字节）
- prompt：`GEMINI_INPUT.txt`（目录根下，不在 gemini_evidence/），SHA256 `608fb64ee565ec1cdff65ebc37c54320fda4363f9db3904ebc424042449f07a9`（6592 字节）
- BRIEF 未改：`BRIEF_GEMINI_CREATIVE_007P01.md`，SHA256 `53e21727f66e627dba24fa42a7026dc6bae6871bef1011d7556a8274ff7089f3`（2957 字节）
- 对话：官方网页新对话 https://gemini.google.com/app/a0e206287eec10ec 。界面实际选用「更深入的分析 / 4 Neon」+ 思维「高 / 超级详尽」。更高一档「代码和复杂工作 / 4 Carbon」有锁，未点升级。Gemini 稿末自称 Paid tier、无降档，以界面为准：这是当时解锁的最高档，不是默默降档。只粘贴纯文字 prompt，公司原片和灰模都未上传。

效果方向与第七章十条画面验收一并收下，作为后续技术方案须对齐的做成什么样（仍不是已冻 CONFIG）：可亲手操作的一局（可接管、同操作可重播、换皮不改玩法）；开场单人后撤开枪过门一变二；叠兵与火力正反馈后进入尸潮拉锯；前排被消灭后排仍前压，活怪不超过主角防线且有围攻，左右两侧都朝主角冲；Boss 回血并可见变异后团灭，再接行动号召（不是胜利结算）；画面严格 9:16、干净无壳，相机为高位斜俯视跟拍。

### 第八节建议数值（全部未冻，须浩洋批准后才能进入技术方案）

以下均不是已冻契约，不得自行写入技术方案或 CONFIG：

- 街道可通行横向宽度 8m～10m；两侧人行道与立面各约 2m～3m；英雄身高基准 1.0x（约 1.7m～1.8m），不要沿用 006 尺度；普通骷髅 0.9x～1.0x；巨型多臂 Boss 身高 3.2x～4.0x，双臂展开约占街面宽度 45%～60%；相机斜俯视约 48°～55°，英雄位于画面纵向偏下 28%～35%。
- 开场 2s～4s 内完成一变二；单局建议 30s～45s；团灭至行动号召建议留 1.0s～1.5s 停顿。
- 初始 1 人，首门建议 +1；中后段可结合 +3、+5、×2。同屏小队实体上限建议 24～36 人（超额是否改用叠层计数或精锐合体一并待批）。这一档明显高于参考原片约 1→7 人、门更少的规模，须单独确认要不要收。
- 沿途建议 5～7 组节点，其中 1～2 处武器图标升级。左右抉择门、「正负门」须单独批准，不默认纳入（参考循环是加人门与武器图标，没有要求负门）。
- 压境阶段骷髅潮同屏建议 35～70 只。
- Boss 在 25%～35% 血线回涨到 75%～90%，同时可见变异；正常发育路线高概率团灭。极高操作是否允许翻盘，待浩洋确认。
- 录屏分辨率与帧率（如 720×1280 / 1080×1920、30 或 60fps）仍未解冻，不作为当前交包硬门。

## 数值批准（2026-12-01 16:21 Asia/Shanghai）

浩洋就第八节建议数值回答「按这版建议数值进技术方案」。已批范围与「不纳入」项见同目录 `BRIEF_TECH_PLAN_007P01.md`，SHA256 `2e7949a4f8272b65e6b2730f5bb43c2c948a87920d3cd5054f9dcfb0a16bb199`（8126 字节）。要点：已批区间可写入方案并在区间内选定具体值，不得超出；左右抉择门、「正负门」、超额叠层/精锐合体、极高操作翻盘均不纳入；录屏分辨率与帧率仍未解冻，不作为当前交包硬门。本会话只写技术方案，冻结由 Jarvis 抽查后落笔。未冻结前不启动 Antigravity 或 Codex 实现。

## HEADER_OK 与截止例程（2026-12-01 16:36 Asia/Shanghai 由 Jarvis 独立核后落笔）

盒上 `HEADER_TECH_PLAN_007P01.json` SHA256 `a565afaa6c33c76a86c50dde3e59e7b43b6cd760a9ea9f4d7bc2c8ca666bdfc4`（4890）已复核：会话 `01a230bd-481b-7c31-83c9-cdb574cbe753`（新会话，LAUNCH 无 `--resume` / priority / danger-full-access / bypass），档位 `gpt-6.2-astra` / ultra / default，`--ignore-user-config`，sandbox workspace-write + elevated，公司 PC BJQJPC-0853，工作目录 `C:\Users\Administrator\Documents\Codex\2026-12-01\007_tech_plan_007p01`，runner PID 27760，codex PID 35912。BRIEF / 创意案 / TASK 当时哈希未改。一次性截止例程 id `007`（007技术方案截止），2026-12-01 18:04 Asia/Shanghai，deliverTo 为空，只 WakeParent 交回 Jarvis，不发给浩洋。未冻结前不启动实现。

## 技术方案冻结（2026-12-01 17:02:21 Asia/Shanghai 由 Jarvis 抽查后落笔）

盒上方案、STATUS、EXIT 哈希已复算，与官方 EXIT 一致。EXIT=PASS，会话 `01a230bd-481b-7c31-83c9-cdb574cbe753` 已退出。BRIEF 与创意案原件未改。抽查结论见 `FREEZE_TECH_PLAN_007P01.md` SHA256 `74175674bd3d0eeb3e5ca3f5a056b4e1a132b1b58ff8ab867f37379d426327dc`（2069）。选定值均在已批区间，不纳入项已排除，已批栈无换栈，§3.2 须钉死项已写出。录屏分辨率与帧率仍未解冻。一次性截止例程 `007` 已暂停（EXIT 已提前交回并冻结；本回合非用户发起，不能删除，18:04 不必再跑）。

## 实现 BRIEF 与派工（2026-12-01 22:12 Asia/Shanghai 由 Jarvis 落笔）

实现 BRIEF：`BRIEF_IMPL_007P01.md` SHA256 `b2bfb68fe53a6b7820f4c1f4efe43e64daed214cdc61196d32d334ddc4faaf90`（8192 字节，65 行）。冻结方案、FREEZE、创意案与规则层哈希未改。禁止 resume `01a230bd-481b-7c31-83c9-cdb574cbe753`。

已派可玩素材在公司 PC 开 6.2 astra ultra 新会话实现可运行正式包。HEADER_OK 后由 Jarvis 建约 90 分钟一次性截止例程（deliverTo 为空）。Antigravity 按同一份冻结说明在 Mac 官方入口另开新项目，中间稿不互看；不得上传未公开公司原片、灰模或未发布 K2 资产。有可运行正式包先交 Jarvis，由 Jarvis 只发浩洋一次。FAIL/ASK 不自动重开。

## 实现 HEADER_OK 与截止例程（2026-12-01 22:22 Asia/Shanghai 由 Jarvis 独立核后落笔）

盒上 `HEADER_IMPL_CODEX_007P01.json` SHA256 `f33b6283d415efdee6a86a62cbefb62e69dd537869bf233f2b7eeba5b89c3fca`（4964）、`LAUNCH_IMPL_CODEX_007P01.json` SHA256 `7b76df9a53253ca2b3399e62a3393b5a1fe2fe9eaaead743ed21bc03a1811d3e`（2922）已复核：会话 `01a231fb-04e5-7392-9b71-48b5ebe79d30`（全新会话，不是 `01a230bd-481b-7c31-83c9-cdb574cbe753`；LAUNCH 无 `--resume` / priority / danger-full-access / bypass），档位 `gpt-6.2-astra` / ultra / default（rollout 亦 default），`priority_open=false`，`--ignore-user-config`，sandbox workspace-write + elevated，公司 PC BJQJPC-0853，工作目录 `C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01`，runner PID 51216，codex PID 55320。BRIEF SHA 仍为 `b2bfb68fe53a6b7820f4c1f4efe43e64daed214cdc61196d32d334ddc4faaf90`（未改）。一次性截止例程 id `007-2`（007实现截止），2026-12-01 23:51 Asia/Shanghai，timing exact，deliverTo 为空，只 WakeParent 交回 Jarvis，不发给浩洋。FAIL/ASK 不自动重开。技术方案截止例程 `007` 仍为已暂停。Antigravity 官方新项目尚未启动。

## Codex 实现交包（2026-12-01 22:48 Asia/Shanghai 由 Jarvis 独立抽查后落笔）

官方 EXIT=`FAIL`，会话 `01a231fb-04e5-7392-9b71-48b5ebe79d30` 已退出，锁 `state=exited` / `result=FAIL`（未删）。FAIL 原因是机上工作目录根 `STATUS_IMPL_CODEX_007P01.md` 仍为 runner 在 HEADER_OK 之前写入的开局草稿，mtime 无法过 PASS；完整 STATUS 另存并由盒上根目录 `STATUS_IMPL_CODEX_007P01.md` 同步为完整稿。这不影响先交可运行正式包，也不等于实机已验、效果已收口或已定稿。未自动重开。

正式包：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v3_007_playable/K2_007P01_v1.0.html`，SHA256 `2a2c46c3052961fab9c17b0f77aa67e371e0a3ac934894b7ff688372384ce49e`（2839806）。离线单文件 HTML，无外链脚本。盒上抽查：冻结选定值已写入包内（街宽 9 / 两侧各 2.5、入镜宽 14、英雄 1.75、普通骷髅 1.6625、Boss 6.3 / 展臂 4.86、相机 52°、领队脚底 0.32、同屏上限 30、尸潮目标 48、Boss 10000→3000 回至 8200、CTA 延迟 72 tick、后撤 2 m/s、步长 1/60）；七节点为 N1 z=6 +1、N2 z=12 +3、N3 z=18 武器I、N4 z=24 +5、N5 z=34 ×2、N6 z=40 武器II、N7 z=48 ×2，横向仅 ±0.5 m 偏移，无左右抉择门或正负门。§11 五份证据哈希与报告一致，`compare.json` 52 项 expected/actual 全部一致。BRIEF / FREEZE / 方案 / 创意案哈希未改。独立真人实玩 0 局；未出 §10 MP4（不作交包硬门）。

EXIT SHA256 `5885e1d35f8f71058bd03c43b52531ca8158f4251833b6096485fa6df28f7ff7`（3303），keys 仅 result/session/stage/evidence。完整 STATUS SHA256 `6dda779866b97a6aefb97fd6b0f63ff721ac034d66bd2b7c85612f3fd316b827`（8101）。截止例程 `007-2` 已暂停（reason=watch_finished）。同一份包只由 Jarvis 发给浩洋一次，可玩素材不得再发。

## Antigravity 材料准备（2026-12-02 08:06 Asia/Shanghai 由 Jarvis 落笔）

Mac 已连接，屏幕锁定（`CGSSessionScreenIsLocked=1`，约 12.3 小时无输入）。官方 Gemini 应用已安装并在运行（`/Applications/Gemini.app` 1.150.3.1601），但无法在锁定屏幕下确认能切换到 Antigravity 并开成新 project。按既定规则未用 `agy` CLI 或脚本驱动界面替代官方入口，也未叫醒浩洋解锁。未冒报启动。

已准备官方界面可粘贴 BRIEF 与只读材料（不含 Codex 正式包、实现中间稿、原片、灰模或未发布 K2 资产）：
- 盒上 `BRIEF_IMPL_ANTIGRAVITY_007P01.md` SHA256 `b2f121f54435a9efd1e211d64468827dbde642973d93d0d7bf88d01cb8020bb9`（8435）
- 盒上 `START_IMPL_ANTIGRAVITY_007P01.md` SHA256 `c59bf0e0e21f9bc4089f183a50ad93282c59dc4084f2e9991374772adf2fa3ee`（2037）
- Mac 目录 `/Users/zhaohaoyang/Documents/Antigravity/K2_007P01_impl/`
冻结方案 / FREEZE / 创意案哈希未改。待屏幕解锁后先确认官方入口可用再开工。

## 下一步

等浩洋实拖已交付的 Codex 正式包，不要重发、不要催。Antigravity 待 Mac 屏幕解锁后，先在官方 Gemini 界面确认能切换到 Antigravity 并开新 project，再粘贴 BRIEF 开工；资格或界面拒绝则停步记录原文。两边都有可对照结果后再交 Gemini 独立效果评审。FAIL 不自动重开。

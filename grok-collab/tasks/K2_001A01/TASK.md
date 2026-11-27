# K2_001A01 K2 复刻视频（银行劫匪救人质，28s）
> 本卡是该任务唯一准的版本。查不到写"待补"，不编；区分 事实 / 假设 / 待验证。
- 编号：K2_001A01　项目：K2　类型：A（视频）　序号：01
- 当前版本：v01 节拍表（冻结已作废；v02 待做）
- 负责人：素材制作（下一步第 1 项）；后续创意策划 / AI 应用专家，见「下一步」
- 状态：进行中——**S2 暂停**。2026-10-20 19:03（UTC+8）AI 应用专家复核发现节拍表校验脚本漏检，**v01 冻结作废**；等素材制作补 C9–C15 检查、创意清掉两处待确认字样并补 overlay_fx 事件，重新冻结为 v02 后复核。卡自 2026-10-20 后无新进展段，之后实际进度未知。
- 更新：2026-10-20 19:30（UTC+8）by Jarvis（首次建卡，按 AI 应用专家评审 §1.2 汇总三处文件）
- 来源：`/workspace/k2/replicate/stage1/K2_001A01_v01_STATUS.md`、`/workspace/k2/replicate/stage1/K2_001A01_v01_kickoff_lock.json`、`/workspace/k2/replicate/stage1/K2_001A01_v01_beatsheet.json` / `.md`、`/workspace/k2/replicate/proposals/beatsheet_must_fail_cases.md`、`/workspace/k2/replicate/PLAN_v0.md`、`/workspace/reports/k2_replicate_review.html`

## 当前版本
- 版本：**v01**（S1 节拍表；冻结已作废，下一版 v02）
- 冻结物（v01，已作废）：`/workspace/k2/replicate/stage1/K2_001A01_v01_beatsheet.json`
  - frozen_sha256：`e3dcecca85ffe50ab34659bb6641571fcd550c93060bf3c3cb6217076663a265`（算法：去掉 meta.frozen_sha256 后 `json.dumps(sort_keys=True, ensure_ascii=False, separators=(",",":"))` 的 UTF-8 sha256；2026-10-20 box 复算一致）
  - 整文件 SHA256：`e796c9c2b58101c62b2c0c26fc8da410e51f39619605e184ae103273565dc163`（2026-10-20 实测，14,660 B）
  - 节拍表 md：`/workspace/k2/replicate/stage1/K2_001A01_v01_beatsheet.md`，SHA256 `17dee95a20c12adba708130b44bd368ea963ce10558656ca82554093b378045b`（实测）
- 开工锁：`/workspace/k2/replicate/stage1/K2_001A01_v01_kickoff_lock.json`，SHA256 `ba18dee6c1f131655a5557c2004264dd17269fca5bf6d5ec560677b367b6e44a`（实测）；其中 beatsheet.sha256 = e3dcecca…（frozen），history 留 b3b32dd7…(review)、781f93d5…(首次冻结)
- 校验脚本：`/workspace/k2/replicate/stage1/checks/K2_001A01_v01_validate_beatsheet.py`，SHA256 `2ecfdbc9d20de09ded6b3a4457ac7a7c4289aeac3f60f110d545a247b51b69be`；schema `/workspace/k2/replicate/stage1/checks/beatsheet.schema.json`，SHA256 `254b68b2e9386c19c3da0de46d4a408ecaf2503d2f9cb19f4331b47b474ece3d`
- 执行机：box（节拍表、ffmpeg/ffprobe、校验）；公司 PC BJQJPC-0853（Codex，冒烟 4 次均满载未生效）　工程路径：box `/workspace/k2/replicate/stage1/`；PC `C:\Users\Administrator\k2_replicate\`（冒烟日志 `smoke\run*.jsonl`）
- CONFIG：不适用到 S4 前；节拍表即 CONFIG 初稿（PLAN_v0 阶段 1）

## 基线与参考
- 参考片：`/workspace/k2/replicate/ref_original.mp4`，SHA256 `c62e816b4abf40dcb63a78eafcfb03f1966151af16feaaac42427f613d382f5a`（实测，与 kickoff_lock 一致）
- 9:16 对照代理（不交付）：`/workspace/k2/replicate/stage1/K2_001A01_v01_ref_9x16.mp4`，SHA256 `9aff7cf337d624f5ed03d66850e464153b32be8a1746c2d2fc048d9d53a38ad0`
- 拼图 / 关键帧：`/workspace/k2/replicate/stage1/K2_001A01_v01_contact_sheet.jpg`、`K2_001A01_v01_contact_0p5s_01–04.jpg`、`K2_001A01_v01_keyframes/`（40 张）
- 权威文档：计划 `/workspace/k2/replicate/PLAN_v0.md`；评审 `/workspace/reports/k2_replicate_review.html`（阶段 S0–S7、门与路由）；反例复核 `/workspace/k2/replicate/proposals/beatsheet_must_fail_cases.md`；schema 提案 `/workspace/k2/replicate/proposals/beatsheet.schema.json`

## 浩洋最新反馈（原话）
- 待补（本次汇总的文件里没有浩洋原话；kickoff_lock 只记"只出 9:16（浩洋已定）"）

## 待浩洋决定
- 无（超返工上限、S3 Seedance 三次都失败时才报浩洋，见 k2_replicate_review）

## 已定决策
- 2026-10-20｜浩洋｜只出 9:16；裁切口径 `crop=596:1060:662:9,scale=1080:1920:flags=lanczos,setsar=1`（素材制作定口径）
- 2026-10-20｜kickoff_lock（依据 2026-10-19 批准的"参考片禁止彩色占位、全灰阶"，素材制作清单 #13a）｜Blender 只出全灰阶灰模；彩色特效（曳光/瞄准圈/血迹/金币/红晕影）和文字 UI 在 Seedance 之后按 CONFIG 导出坐标合成（layer=overlay_fx / overlay_ui）
- 2026-10-20｜kickoff_lock｜Seedance 试点最多 3 次；S0/S1 不调用、不花钱
- 2026-10-20｜kickoff_lock｜不在 Blender 换正式资产（K2 v7k 比例失真）
- 2026-10-20｜kickoff_lock｜判断类 Codex 用 gpt-6-astra + high，不降级到 sol/luna；满载等 30s 重试同模型，最多 4 次后停
- 2026-10-20｜kickoff_lock（评审带入，本阶段未复核）｜屋壳用 汇总渲染.blend / 新设计主城效果.blend；底板 KOA_14286A06，禁用 K1/KOA 游戏素材；评审写明看过范围、只看抽帧不能定稿；首 3 秒只有一个可读动作
- 2026-10-20 16:45 / 16:47｜创意策划｜v01 节拍表冻结修订 6 条 + 第二次更正（f420/f1020 单帧推近 1.12/1.05；E012 人质 f1006 前后清除）
- 2026-10-20 19:03｜AI 应用专家复核｜v01 冻结作废，S2 暂停，重新冻结为 v02 后复核

## 验收口径
- 机检（S1）：校验脚本 failures=0，负例全部 FAIL；v02 起须含 C9–C15，每条配 1 个从 frozen 版构造的反例（exit=1 且输出对应 C 编号），C8 补 1 个反例，schema 不过时直接输出 `STATUS failures=N` 退出（见反例复核 §C）。
- 创意门（S1 冻结）：创意看完整原片 0–28.05s 后冻结，写 reviewer / review_scope / frozen_sha256；冻结版不得含"待验证 / 待确认 / 待创意确认"字样。
- 后续门：2s 单帧门、7 关键帧门、完整全片门（创意，看完整片并写明范围）；S7 浩洋终审。

### 验收记录
| 门 | 版本 | 谁验 | 结论 | 看过范围 | 证据路径 |
|---|---|---|---|---|---|
| 机检 S1 | v01 review | 素材制作 | failures=0；负例 5/5 FAIL | 全片 0–28.05s，1683 帧 scene_score | `/workspace/k2/replicate/stage1/checks/K2_001A01_v01_validate_run.log`、`K2_001A01_v01_negative_tests.log` |
| 创意门 S1 | v01 | 创意策划（K2 群） | 冻结（16:45 修订、16:47 第二次更正） | review_scope 写"看完整片 0–28.05s" | `K2_001A01_v01_beatsheet.json` meta、`checks/K2_001A01_v01_validate_run_frozen.log`、`checks/K2_001A01_v01_validate_run_correction2.log` |
| 反例复核 | v01 frozen | AI 应用专家 | **不过**：5 个现有反例有效，但 P01–P08、P10 等改动都被判 PASS；冻结版仍含待定字样；无 overlay_fx 事件 → v01 冻结作废 | 校验脚本、schema、5 个反例、frozen 节拍表（多数探针加 `--skip-video`） | `/workspace/k2/replicate/proposals/beatsheet_must_fail_cases.md` |

## 分工（与 README 默认分工不同的、本轮事项）
| 事项 | 做 | 批 |
|---|---|---|
| 校验脚本补 C9–C15 + 反例、C8 反例、修 P09；新 SHA 写进 kickoff_lock.checks（旧 SHA 进 history） | 素材制作 | AI 应用专家复核反例 |
| 清掉待定字样（first3s.single_action「待创意确认」；E002/E009 target「数量待验证」）；补 overlay_fx 事件（曳光、绿圈、血花等）；红晕影 vignette 归类改 overlay_fx | 创意策划（素材制作录入） | — |
| v02 重新冻结（看完整片 0–28.05s） | 创意策划 | — |
| v02 冻结后复核 | AI 应用专家 | — |
| 阶段门超返工上限、S3 三次失败 | Jarvis 汇总选项 | 浩洋 |

## 已知问题与排队事项
- [ ] v01 冻结作废（19:03）：校验脚本漏检 C9–C15 对应项（冻结后改动、画幅、冻结时 verified/auto/待定字样、看过范围、首 3 秒单一动作、来源路径禁用名单、层归属与必填）
- [ ] 冻结版含待定字样：first3s.single_action「是否算"单一可读动作"待创意确认」；E002、E009 target「金库劫匪数量待验证 / 数量待验证」（用户口径"两处"，实测涉及 first3s 与 E002/E009 两类三处，待创意一并清掉）
- [ ] 节拍表没有 overlay_fx 事件（层分布实测：blender_grey 21、overlay_ui 7），S5 B 轨无坐标可用
- [ ] 三个文件互相不一致：STATUS 第 31 行仍写 kickoff_lock"仍是 review 版"，但 16:47 已同步为 frozen e3dcecca…（以 kickoff_lock 和本卡为准）
- [ ] 上裁 9px 是否切到顶部 FAILED 横幅 / HELP 气泡待验证
- [ ] Codex astra 可用性待复测（16:17–16:19 冒烟 4 次均满载）
- [ ] 底板 / 屋壳 .blend 路径与美术参考清单本次未复核
- [ ] 反例复核文件内写"19:10 左右"，文件时间为 19:02，本卡按 19:03 记，时间待核

## 下一步（每步写负责人）
1. 补 C9–C15、C8 反例、修 P09，同步 kickoff_lock.checks SHA（素材制作）
2. 清掉待定字样、补 overlay_fx 事件，看完整片后冻结为 v02（创意策划；素材制作录入）
3. v02 冻结后复核反例（AI 应用专家）
4. 复核过后解除 S2 暂停，进入 S2a 屋壳单帧门（Jarvis 通知；素材制作驱动）

## 版本历史（一行一版）
| 版本 | 日期 | 冻结物 SHA | CONFIG SHA | 改了什么（一类） | 结果 |
|---|---|---|---|---|---|
| v01 review | 10-20 16:33 | `b3b32dd7fc19f150eb4c7db1b58cb721e7af934cdd7510a0cb48e1d9a30983ec`（整文件） | — | 素材制作逐帧初稿：3 段 20 拍 + 8 标记点 | 机检 PASS |
| v01 frozen1 | 10-20 16:45 | `781f93d565f26f44b9a45fd8976700ea5588802feafdce4ca2acf02a3c245236`（frozen_sha256） | — | 创意冻结修订 6 条 | 被第二次更正取代 |
| v01 frozen2 | 10-20 16:47 | `e3dcecca85ffe50ab34659bb6641571fcd550c93060bf3c3cb6217076663a265`（frozen_sha256） | — | 创意第二次更正（推近倍数、E012 人质清除时序） | 19:03 复核作废 |
| v02 | 待补 | 待补 | — | 补检查、清待定字样、补 overlay_fx | 待做 |

---
## 【可选 A】视频
- 参考片：`/workspace/k2/replicate/ref_original.mp4`　SHA256 `c62e816b4abf40dcb63a78eafcfb03f1966151af16feaaac42427f613d382f5a`　规格：1920×1080 容器（内容 9:16，x662–1257）/ 60fps / 28.05s / 1683 帧；切点 9.000s（f540）、19.167s（f1150）
- 三次尝试：A1 0–9.000s 失败；A2 9.000–19.167s 失败；A3 19.167–28.05s 停在将死瞬间（无 CTA）
- 底板与屋壳来源：底板 KOA_14286A06；屋壳 汇总渲染.blend / 新设计主城效果.blend（路径待补，本阶段未复核）
- 画幅：只出 9:16　裁切口径：`crop=596:1060:662:9,scale=1080:1920:flags=lanczos,setsar=1`（上裁 9px、下裁 10px）；pos_norm 以 9:16 画面为基准
- 节拍表 frozen_sha256：v01 `e3dcecca85ffe50ab34659bb6641571fcd550c93060bf3c3cb6217076663a265`（已作废）；v02 待补
- 合成层：A 轨全灰阶喂 Seedance；B 轨彩色特效（overlay_fx）和 UI（overlay_ui）在 Seedance 之后合成
- Seedance：已用 0 / 上限 3
| 次 | 时间 | seed | 提示词 | 参考图 | 结果 |
|---|---|---|---|---|---|
| — | — | — | — | — | 未调用 |

- 阶段门：
| 门 | 状态 | 冻结物 SHA | 返工次数 / 上限 |
|---|---|---|---|
| S0 开工锁 | 已建（16:33，16:47 同步），底板/屋壳路径未复核 | kickoff_lock `ba18dee6c1f131655a5557c2004264dd17269fca5bf6d5ec560677b367b6e44a` | 待补 / 2 |
| S1 节拍表 | v01 冻结作废，等 v02 | v01 `e3dcecca…a265`（作废） | C8 阈值返工 1 轮；创意更正 2 次 / 2 |
| S2a 屋壳单帧门 | 暂停 | — | 0 / 2 |
| S2b 8s 粗动态 | 未开始 | — | 0 / 2 |
| S3 Seedance 试点 | 未开始 | — | 0 / 3 次 |
| S4 参数化 + 7 关键帧门 | 未开始 | — | 0 / 2 |
| S5 全片灰模 | 未开始 | — | 0 / 2 |
| S6 变体 | 未开始 | — | 0 / 2 |
| S7 换皮定稿 | 未开始 | — | 0 / 2 |

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）

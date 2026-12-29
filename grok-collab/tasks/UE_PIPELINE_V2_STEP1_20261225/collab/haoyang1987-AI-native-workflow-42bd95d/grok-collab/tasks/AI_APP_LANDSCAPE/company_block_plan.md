# 公司块推进单 · AI 赋能海外买量 SLG 发行（四个薄 Skill + 试玩 Stop hook）

- 起草：2026-11-04 10:40 Asia/Shanghai｜AI 应用专家岗执行器｜状态：草案，待浩洋拍板；Jarvis 落笔
- 依据：浩洋 11-04 10:29「一块一块推，公司>学习>副业，先公司块」；报告 `/workspace/echo/reports/ai_app_practice_landscape_20261103.html`；补料 `/workspace/echo/reports/ai_app_landscape_inputs/from_ai_expert.md`（§3.10、§5.1、附录）
- 标记：【事实】有本地文件或官方页为证｜【假设】推断｜【待验证】需实测/待补

## 0. 结论（先看这里）
1. **只新建 1 个：`competitor-store-watch`，作本周试点**（UX 主跑，只用商店公开页，不依赖任何登录态，前置卡点最少）。
2. **`biz-digest-slg` 不另起一套**：它就是 `digest_pilot_learn_biz_20261103.md` 的业务桶。把该试点业务桶改由 UX 主跑、改名沿用 `biz-digest-slg`，学习桶留在原试点；排在第 2 个推。
3. **`playable-slg-hook` 不新建**：并入现有 `phaser-playable-release`（步骤 3–5 加三项硬门：CTA 可点、音频策略、bot 进硬门），用 runner 门脚本实现；Stop hook 只是辅助层。
4. **`creative-brief-from-refs` 先不做**：和 `参考视频复刻`（skill-1792494206363，GitHub 方案的「反推策划案」段）及 `layout-first` 重叠；等 store-watch 产出稳定的竞品素材变化后，再决定是否做成它的下游。
5. Stop hook【事实】Codex CLI 官方支持 `Stop` 事件；但我们 K2B runner 用 `--disable hooks` 会把它整体关掉，所以**硬门以 runner 门脚本为准**（不靠 hook），hook 只在非 K2B 任务上试点。

## 1. 前置条件（三个现有卡点｜来源：UX 岗 11-04 群内报告）
> 现在不单独催登录，随本推进单一起交浩洋拍。

| # | 卡点【事实，UX 报】 | 影响哪项 | 拉不到时的降级做法 |
|---|---|---|---|
| P1 | 小红书需浩洋在 Jarvis 私聊登录后才能搜 | `biz-digest-slg` 信源 B2（素材形态/钩子灵感） | B2 本周停用；业务桶先跑 AIHOT + X 公开页 + 商店公开页 + newsletter RSS；日报里写一行「小红书：未登录，未采」，不拿别的源冒充 |
| P2 | UX Insights 在 PC Chrome 的单点登录已过期，站内数据拉不到，需浩洋重新登录 | `competitor-store-watch` 的站内竞品/榜单读数；`biz-digest-slg` 竞品读数维度 D3 | store-watch 只用 Google Play / App Store 公开页（版本、更新说明、截图区、评分）；需站内数据的字段写「需登录态·未取」，不估值 |
| P3 | 浩洋 AdClaw 账号无 KOA 投放数据权限（403） | 两项里「竞品素材读数 / 投放表现」字段 | 只用 AGG 和公开页；KOA 投放数据字段一律写「无权限（403）·待补」，不推测投放量或效果 |

## 2. 四个 Skill 一览
| Skill | 目的 | 触发 | 谁用 | 执行者（AGENTS §4.2/§6） | 合并建议 | 优先级 |
|---|---|---|---|---|---|---|
| `competitor-store-watch` | 盯 SLG 竞品商店页变化（版本/卖点/截图/素材封面） | 每周定时 + 手动 | **UX 主跑**；创意策划、UA、素材制作看 | 采集交 PC Codex（runner 一次跑完写 EXIT）；UX 只编排、收结果 | **新建**（现在没有同类 skill） | ① 试点 |
| `biz-digest-slg` | 业务桶日报：AI 赋能海外买量 SLG 的可行动情报 | 定时早/晚报 + 手动补跑 | **UX 主跑**；浩洋、Jarvis 看 | 同上（digest 试点 §6.1 的 collect/filter/report 三段） | **并入**现有 digest 试点业务桶，只改负责人和名字 | ② |
| `playable-slg-hook` | 试玩发行验收：end card/CTA、音频、包体 | 每出一个试玩包 | Web 前端（派活）、创意策划（静音门）、Jarvis | Codex + runner 门脚本 | **并入 `phaser-playable-release`**，不新建 | ③（和 Stop hook 一起） |
| `creative-brief-from-refs` | 参考素材 → 创意 brief | 人工 @ | 创意策划、素材制作 | Codex 出稿 | 和 `参考视频复刻`/`layout-first` 重叠，**先不做** | 搁置 |

【事实】报告对四项的原文定位：补料附录表（`from_ai_expert.md` L338–341）——digest 定时早报、只读推浩洋；store-watch 定时/手动、公开页抓取；brief 人工 @、对外投放前人批；playable hook 出包时由家里 PC Codex 跑、上传广告平台前人批。补料 §3.10 L191：playable-slg-hook「只补发行验收：end card、静音规范、包体上限」。
【事实】现有 skill：`/home/box/agent-data/workflows/` 下 5 个（phaser-playable-release、codex-dispatch、blender-greybox-delivery 为指针，正文在 `/workspace/tasks/_rules/skills/`；cpp；参考复刻）。没有任何一个覆盖竞品商店监控。

## 3. `competitor-store-watch`（UX 主跑｜试点）
**① 信源**
| 信源 | 类型 | 登录态 | 谁的机器跑 |
|---|---|---|---|
| Google Play 竞品详情页（版本号、更新日期、What's new、截图/视频区、评分） | 公开页 | 否 | PC Codex（家里还是公司 PC 见【需浩洋决定】#2） |
| App Store 竞品详情页（同上 + 版本历史） | 公开页 | 否 | 同上 |
| AGG（竞品素材读数） | 已授权站 | 【待验证】是否需登录 | 同上；拉不到写「未取」 |
| UX Insights 站内数据 | 内部站 | **要**（SSO 已过期，P2） | 登录恢复前不用 |
| AdClaw KOA 投放数据 | 内部站 | **无权限**（P3） | 不用 |

**竞品清单流程（不在本单里列竞品）**：UX 从飞书总看板参考库和各话题群已有记录抽初稿 → 每条附来源（消息/文档链接）→ 缺的标「待补」不自编 → 浩洋增删定稿 → 存 `config/competitors.json`。字段：`name`、`package_id`（GP）、`app_store_id`、`gp_url`、`as_url`、`source`（出处链接）、`added_by`、`status`（定稿/待补）、`note`。

**② 频率（Asia/Shanghai）**：试点周每周一 09:30 一次 + 手动补跑；商店页更新慢，稳定后再看要不要加到周四。与 digest 早报（08:00–08:30）、晚报错峰。
**③ 筛选口径**：只报「有变化」的条目；变化须能映射到素材/试玩/UA/竞品洞察之一（可行动性硬筛同 §4③）。拒收：仅评分小数波动、纯 bug 修复更新说明、非 SLG 竞品。
**④ 交付**：`<PC 目录>/store_watch/reports/store_watch_YYYYMMDD.md`（PC 目录随机器拍板）+ 快照 `snapshots/<package_id>/YYYYMMDD.json`（用于下周 diff）。每条字段：竞品名｜商店｜变化类型（版本/文案/截图/视频/评分）｜旧→新｜【事实】（页面原文摘录）｜【假设】（对我们的含义）｜【待验证】｜证据链接（商店页 URL + 快照路径）｜下一步（交给谁：创意/UA/素材）。TopN：每周变化 Top 10，无变化写「本周无变化」。推给：UX 汇总后一对一报 Jarvis；有 S 级再由 Jarvis 决定是否给浩洋/创意（遵 AGENTS §5.1，不发群）。
**验收**：连续 2 次产出；每条有快照证据；0 条编造链接；创意或 UA 至少采纳 1 条「下一步」。
**成本/风险**：PC Codex 一次短会话/周（6.1 sol/terra max，规则清楚活，§6.1 第 3 条）；商店页改版导致选择器失效 → EXIT FAIL 写原因，不硬凑；控频，每页每周 1 次。

## 4. `biz-digest-slg`（UX 主跑｜第 2 个推）
> 不重写方案：信源、打分、分级、去重全部沿用 `/workspace/echo/reports/digest_pilot_learn_biz_20261103.md` §3–§6。下面只写差异和对齐点。

**① 信源**（沿用试点 §3.1，不只小红书）
| 信源 | 类型 | 登录态 | 机器 | 本周 |
|---|---|---|---|---|
| B1 AIHOT | API/RSS | 否 | PC Codex | 开 |
| B2 小红书 | 登录态浏览 | **要**（P1） | 家里 PC Chrome | 登录前停 |
| B3 X | 公开页/API | 公开可扫 | PC Codex | 开 |
| B4 微博 | 公开页 | 多数否 | PC Codex | P1，可后开 |
| B5 竞品商店公开页 | 公开页 | 否 | — | **改由 store-watch 产出，digest 只引用其周报，不重复抓** |
| B6 Sensor Tower/data.ai/AppGrowing 公开博客；UX Insights/AGG | 公开页/内部站 | 公开否；站内要（P2） | PC | 公开页开，站内待登录 |
| B7 行业 newsletter | RSS | 否 | PC Codex | 开（订阅列表待 D1 填，不编） |
| B8 GitHub Trending | API | 否 | PC Codex | 开 |

**② 频率（Asia/Shanghai）**：早报 08:00–08:30（Top 8–12）；晚报 20:00–20:30（补丁 3–5，可短）；深夜档不开（控量）。沿用试点 §6.2。
**③ 筛选口径**：锚点 = 用 AI 赋能海外买量 SLG 发行与团队——素材 / 试玩 / 投放 UA / 竞品洞察 / 内部 agent 协作。
- 硬筛（必中其一，否则丢）：海外 UA/投放测试；SLG 机制/素材；素材形态/试玩；竞品或品类读数；发行团队 AI/agent 协作（可落到本机 Skill/流水线）。
- **可行动性硬筛**：写不出一句具体「下一步」（改哪个素材/试玩机制、哪个测试设计、对标哪个竞品、抄哪个 Skill）就不进正文。
- 分级（沿用试点 §4.3–4.4，五维 D1–D5 各 0–2）：**S** ≥8 且 D1 或 D4=2（置顶+负责人）；**A** 6–7（主列表）；**B** 4–5（折叠）；**C** <4 或仅热度（不进正文）。热度只作参考，不单独定 S。
- 拒收示例：大模型八卦/融资新闻；国内短视频带货；非 SLG 品类买量案例且无可迁移点；「AI 写作变现」；情绪鸡汤；无链接或链接未核实又无法标注的转述。
**④ 交付**：`C:\Users\Admin\Documents\Codex\digest_pilot\reports\digest_YYYYMMDD_biz.md`（试点 §7 目录；若改机器则随之改）。条目字段：标题｜源｜证据链接（无则写「未核实」）｜级｜五维简表｜【事实】｜【假设】｜【待验证】｜下一步｜建议负责人（创意/UA/素材/Web/Jarvis）｜是否需登录态。推给：UX 读报一对一转 Jarvis，Jarvis 私聊浩洋（不发群）。
**与原试点的分工**：原试点业务桶 → 本 skill；学习桶留原试点（公司块之外）；B5 竞品交给 store-watch；内部飞书梳理仍走原例程，不重复。
**验收**：试点 §8 D3 标准（完整可读 Markdown、S/A 均有下一步）；D6 统计误杀。
**风险**：跑偏成泛 AI → 硬筛 + 「下一步」空话即降 C；平台风控 → 每源每日有限次、只读、不互动。

**拍板前 UX 不开新例程**（两项都一样）：只准备清单、配置草稿和手动跑一次样张；定时例程待浩洋拍板后由 Jarvis 落笔再开。

## 5. 先后顺序与理由
1. **store-watch（本周）**：零登录依赖、纯新增、产出可直接喂创意/UA；风险最低。
2. **biz-digest-slg（下周，或卡点解除后）**：方案已有，只差三项拍板（关键词、例程时间、aihot skill）+ P1/P2 登录。
3. **试玩硬门 + Stop hook（方案先行，改动等拍板）**：价值高但要动 PC runner 模板，且和 K2B 的 hooks 对比冲突（见 §7）。
4. **creative-brief-from-refs**：搁置，复评点 = store-watch 跑满 2 周。

## 6. 试点 store-watch：第一周做法
| 日（Asia/Shanghai） | 做什么 | 谁 | 产物 |
|---|---|---|---|
| 11-04 / 11-05 | 抽竞品清单初稿（附来源、缺项标待补） | UX | `competitors.json` 草稿 → 交浩洋增删 |
| 定稿后次日 | 写 BRIEF（≤150 行）+ 派 PC Codex 抓首份快照（基线，不出 diff） | UX 编排，Jarvis 写 BRIEF | `snapshots/` + EXIT_store_watch.flag |
| 下周一 09:30 | 手动跑第二次，出首份 diff 周报 | UX→Codex | `store_watch_YYYYMMDD.md` |
| 周报后 | 创意/UA 标「采纳/不采纳」 | 创意策划、UA | 周报回写一栏 |
**怎么算成**：EXIT=PASS 两次；周报每条有快照证据和商店链接；0 编造；至少 1 条下一步被采纳。不成：选择器反复失效或 0 条有效变化 → 改为双周一次或停。

## 7. 试玩 Stop hook 方案（只出方案，不动仓库）
**现状【事实】**：硬门已在 runner 门脚本里，Codex 退出后由 runner 跑——例 `/workspace/tasks/INC_B_VID01/runner_incb024_gate/run_incb024_gate.ps1`：`npm test` → cfg_diff → GATE（dist SHA 锁、`le_2MB`、版本串、内嵌 CONFIG SHA、外链正则计数=0、CONFIG 锁、受保护旧包 SHA 监视）→ 硬门不过写 `EXIT FAIL`；硬门过但软项缺（截图含 `V4_cta.png`、`bot_runs.json` guard/fleet 各≥1、STATUS、box_sync manifest SHA）写 `EXIT DONE`；全过写 `EXIT PASS`。K2 线同构：`/workspace/tasks/K2_002P01/runner_k2002_v37/run_k2002_v37.ps1`（L155 `$hard`）。流程规范在 `/workspace/tasks/_rules/skills/phaser-playable-release/SKILL.md` 步骤 3–6c。
**缺口【事实】**：① CTA 只查截图存在，没查「可点并触发跳转」；② 没有音频策略检查（注意：我们的「静音门」= 创意不开声音看画面能否读懂，PLAYABLE_COMMON_RULES_v1.1 §6，**不是**音频静音；两者要分开）；③ bot 在软项里，结果为 DONE 而不是 FAIL；④ 包体上限写死 2MB，未按 v1.1 §6.1 分档（Meta 单 HTML ≤2MB、ZIP ≤5MB、演示包 ≤6MB/上限 8MB）。

**硬门项（以 phaser-playable-release 为准，补齐后）**
| 门 | 判定 | 来源 |
|---|---|---|
| 构建 + acc | `npm test` 退出码 0；acc 全 PASS；控制台 0 报错 | 步骤 3 |
| 版本/CONFIG | 版本串含编号+版本；CONFIG SHA == 锁值；旧版本串计数 0 | 步骤 1/3 |
| bot | EXIT=PASS，局数齐，到 CTA 时长有值 | 步骤 4（**改为硬门**） |
| 包体 | 按 BRIEF 写的档位判（2/5/6/8MB）；超档 FAIL | 步骤 5 + v1.1 §6.1 |
| 外链 | 外部请求 0 | 步骤 5 |
| end card / CTA | CTA 节点存在；headless 点击后触发渠道接口（FbPlayableAd / mraid.open 等）的桩被调用 | 新增；渠道接口以当轮渠道文档为准【待验证】 |
| 音频策略 | 首次用户交互前不出声；有音频则有静音开关 | 新增【待验证】各渠道是否强制，以渠道文档为准 |
| 证据 | STATUS 每个 PASS 有本轮证据路径；包 SHA 与截图来源一致 | 6c |

**实现路线**
- **第 1 层（主，hook 无关）**：把各任务 runner 里重复的 GATE 段抽成一个共用门脚本（建议名 `playable_gate.ps1`，参数从 BRIEF 读：档位、渠道、CONFIG 锁），runner 收尾**必跑**；只有 runner 能写 EXIT；**Codex 写的 STATUS 不得写 DONE/PASS 结论，只写证据路径**，结论只认 EXIT 文件。
- **第 2 层（辅，Codex Stop hook）**【事实，官方】Codex 支持 `Stop` 事件，可写在 `~/.codex/hooks.json`、`~/.codex/config.toml` 的 `[hooks]`、或项目 `<repo>/.codex/hooks.json`/`config.toml`；hook 从 stdin 拿 `stop_hook_active`、`last_assistant_message`，返回 `{"decision":"block","reason":"…"}`（或 exit 2）会让 Codex **接着干**（不是拒绝回合）；非托管 hook 要先审查信任（按 hash，改了要重新信任），一次性自动化可用 `--dangerously-bypass-hook-trust`；项目级 hook 只在项目 `.codex/` 受信任时加载；`[features] hooks=false` 关掉全部 hook。出处：https://developers.openai.com/codex/hooks （同文 https://learn.chatgpt.com/docs/hooks ）；第三方汇总 https://aftergradient.com/guides/codex-hooks （注明适用 CLI 0.166.0）。
  - 用法：项目 `.codex/hooks.json` 挂 `Stop` → 跑快门（npm test、包体、外链、STATUS 无结论字样）→ 不过且 `stop_hook_active=false` 时 block 让它修一轮；`stop_hook_active=true` 就放行，交给第 1 层判 FAIL（防死循环、防烧额度）。windows 用 `commandWindows`。
  - 【待验证】① PC 上 `codex-cli 0.165.0-alpha.1.2`（10-31 记录，`/workspace/ai_review_20261030/ab_20261031.md`）的 `codex exec` 非交互模式是否触发 `Stop`；② exec 下信任流程是否必须加 bypass 参数。核实前不依赖第 2 层。
- **和 10-31 K2B 对比的冲突【事实】**：K2B v0.2.5 runner 的 `codex exec` 带 `--disable memories --disable hooks`（等于 `features.hooks=false`），且已带进 `/workspace/_k2b_v026/runner/run_k2b_v0_2_6.tpl.ps1`、`/workspace/_k2b_v027/runner/run_k2b_v0_2_7.tpl.ps1`；`/workspace/reports/codex_usage_compare_20261031.html` 记「AB 无实验跑次、未做数值对比、保留 disable」。**处理**：K2B 线不加 Stop hook、不动其 disable，硬门照常靠第 1 层（不受影响）；第 2 层只在非 K2B 的试玩任务（如 INC_B 下一版）试；要不要结束 K2B 对比由浩洋定（#3）。不改全局 `config.toml`。
- **必 FAIL 样本（门脚本上线前逐个过，任何一个判 PASS 即不上线）**：① 源码塞 TS 语法错 → 构建 FAIL；② 包体 = 档位上限 +1 字节；③ 注入 `<script src="https://…">`；④ 删掉 CTA 节点 / CTA 点击不调渠道接口；⑤ 开局自动播放音频；⑥ `bot_runs.json` 缺 guard 或 fleet，或 bot EXIT FAIL；⑦ CONFIG 改 1 个值未批；⑧ dist SHA 等于上一版（旧包冒充）；⑨ STATUS 自写「PASS」但无 EXIT。对照：已过包 INC_B v0.2.4（`/workspace/tasks/INC_B_VID01/gate_v0_2_4/pack_manifest.json`，gate=PASS）必须仍判 PASS（CTA/音频两项新门除外，按实测补记）。
- **影响范围**：只影响新开的试玩 runner（复制模板后生效）；在跑和已交创意/等实拖的包不回溯；不碰 CPP、Blender、视频线。两阶段审查只用于这次「门脚本 + 模板」改动（高风险多文件），之后单包出包照旧。
- **回滚**：删项目 `.codex/hooks.json` 或该 runner 加 `--disable hooks` 即关第 2 层；门脚本带版本号，回退到上一版 runner 内联 GATE 即可；不动全局配置，无残留。

## 8. 守规则
- 不整仓接入外部 skill 仓（gamedev-skills、anthropics/skills 等）；只学做法、不复制原文（浩洋 10-30 22:33，`/workspace/tasks/_rules/README.md` §9-8）。
- 重活交 Codex，Grok 岗位只编排（AGENTS §4.2）；runner 代替轮询、一会话一阶段、档位按 §6.1 第 3 条、priority 不开。
- 新 skill / 改 `phaser-playable-release` / 改 runner 模板 / 改其他岗位流程：浩洋拍板，Jarvis 落笔（AGENTS §0、README §4）；本单不改任何仓库或 skill。
- 对外上传/投放仍需浩洋明确授权（C14）。

## 【需浩洋决定】（≤4）
1. 试点顺序：先 `competitor-store-watch`（UX 主跑，公开页）→ 再 `biz-digest-slg`（并入原 digest 业务桶）；`playable-slg-hook` 并入 `phaser-playable-release`；`creative-brief-from-refs` 搁置。同意否？
2. 两项采集跑在哪台机器：家里 PC（digest 试点原定，个人号登录态）还是公司 PC（公司竞品工作，和 FunPlus 隔离口径更一致）？
3. 试玩硬门：同意先做第 1 层门脚本（补 CTA 可点、音频策略、bot 进硬门、包体按档）？K2B 的 `--disable hooks` 对比是收尾恢复，还是继续保留、Stop hook 只在非 K2B 任务试？
4. 三个登录/权限卡点（小红书登录、UX Insights 重新登录、AdClaw KOA 权限）是否现在处理；不处理就按 §1 降级做法跑。

# 试玩广告视频生产线：参考理解 → Blender 灰模 → Seedance 成片工作流 v1.1

> **用途**：团队共用的第二条生产线。第一条线负责可交互试玩网页原型；本线负责从投放参考视频提取“可验证的体验意图”，用 Blender 锁定玩法因果与镜头，再用 Seedance（团队内部也称 see dance）替换/增强美术表现，最后合成可投放视频。
>
> **核心原则**：参考片只提供证据和表达线索，不直接当作玩法事实；确定性内容由脚本、Blender 或合成层锁定，生成模型只做被允许的表现增强。
>
> **适用版本**：12–15 秒竖屏试玩广告首轮。默认 1080×1920、30 fps；如目标渠道另有要求，以 `project_contract.json` 为准。
>
> **现有基线**：沿用 `blender_seedance_gameplay_workflow_v1.md`、`blender_seedance_skill_v1.md`、`rea_koa_blender_scene_contract.md`。本文件补足参考视频理解、脚本化、团队交接、资产替换和可复盘执行层；不修改既有试玩网站。

> **v1.1（2026-10-27）**：对齐团队实战铁律与评估报告 P0/P1；新增真灰模、布局示意图先行、Seedance 次数上限、#23 连看、H.264/T_END、岗位路由、执行卡、MCP 最小安装和两线交接约束。

---

## 1. 产线边界与成功定义

### 1.1 两条线的边界

| 维度 | 试玩网页原型线（Line A） | 视频素材生产线（Line B，本文件） |
|---|---|---|
| 目的 | 验证可操作性、数值、路线、胜负和交互 | 验证首秒钩子、动作因果、镜头节奏和美术表现 |
| 真相来源 | 可运行 HTML/JS、配置、运行日志 | `reference_breakdown.json`、`scene_contract.json`、渲染底片与 QA |
| 确定性层 | 浏览器运行时 | Blender 场景、动画、相机、UI/字幕合成 |
| 生成模型职责 | 不参与核心逻辑 | 仅在白名单内增强动作细节、光效、氛围、材质；不能改玩法状态 |
| 主要产出 | 可试玩 URL/zip、配置、QA 报告 | `greybox.mp4`、Seedance 变体、合成成片、QA 与日志 |
| 不应混入 | 影视特效取代可玩验证 | 未验证的后台数值、模型自编玩法、参考片受保护资产 |

两条线可以共享：项目 ID、对象语义、原创资产库、颜色/字体令牌、素材命名、事件时间码和复盘结论。不能共享未经验证的“看起来像有”的玩法结论。

### 1.2 完成定义

一次迭代只有同时满足以下条件才算完成：

1. 参考视频被保存为可追溯版本，并有来源/授权状态、SHA-256、时长、帧率和分辨率。
2. 每个镜头至少记录可见的目标/危机、输入或动作、状态变化、结果和时间码；不可见项标为 `unknown`，不脑补后台逻辑。
3. `scene_contract.json` 冻结了时长、画幅、相机轴线、对象数量/方向、关键事件、结果状态以及 Seedance 的允许/禁止改变。
4. Blender 能稳定输出一份无生成模型依赖的基准灰模；灰模在静音、小屏和首秒检查下仍读得懂。
5. Seedance 变体不改变拓扑、物体数量、方向、关键状态、文字数字或 CTA；失败样本保留并记录原因。
6. 通过最终 QA 后导出可投放编码、首帧/缩略图、字幕/音频版本和完整日志；下一人能仅凭文件契约复跑。

---

## 2. 角色、工具和证据等级

### 2.1 工具分工

| 工具/能力 | 适合做什么 | 不应做什么 | 交付物 |
|---|---|---|---|
| ChatGPT（对话/文件分析） | 建立分析框架、读时间码/关键帧、生成脚本草案、审阅冲突、整理 QA | 把猜测写成事实；绕过登录/付费墙/DRM；替代人工逐帧复核 | `reference_notes.md`、脚本草案、问题清单 |
| AdClaw/Citedy skill（若当前账号/环境已授权） | 视频/网页/音频摄取、摘要、脚本协作和营销内容整理 | 把它当成原生镜头分析器；把模型标签当最终事实；上传未授权素材 | `analysis/raw/adclaw_*.json`、摘要、命令日志 |
| 专用视频解析层（Gemini CLI / TwelveLabs / Azure/GCP Video Intelligence / 本地 ffmpeg+ASR） | 镜头切分、关键帧、时间码、转写、对象/动作候选、结构化 shot JSON | 把推断的景别/镜头运动当传感器真值；忽略快切和音画不同步 | `analysis/raw/video_*.json`、关键帧、SRT、命令日志 |
| 公开网络资料 | 查官方产品页、公开访谈、工具经验、编码/镜头常识 | 用二手文章证明参考片后台玩法；复制受保护资产；无来源地引用经验 | `sources.md`、经验规则（标注来源/日期） |
| Blender + Codex | 搭代理几何、状态机、关键帧、镜头、灯光、遮罩/深度，确定性渲染 | 先做漂亮特效再确认玩法；把未知逻辑伪装成实现 | `scene_master.blend`、`scene_contract.json`、渲染层 |
| Seedance/see dance | 替换或增强材质、角色外观、烟尘、火花、氛围、连续动作质感 | 改路线/拓扑/数量/方向/胜负/UI/数值/镜头轴 | `variants/vNN_*.mp4`、提示词与版本记录 |
| 剪辑/合成 | 旁白、字幕、音效、CTA、渠道编码、首帧和结尾版式 | 通过剪辑掩盖因果错误；随意重定时导致事件错位 | `edit_timeline.json`、master/渠道版 |

### 2.2 证据等级（REA）

每个结论使用下列标签，文件、脚本和评审都保留标签：

- **O（Observed）**：画面或音频直接可见/可听，并有精确时间码或帧号。
- **I（Inferred）**：由重复行为、镜头语法或公开资料合理推断，但参考片没有直接证明。
- **H（Hypothesis）**：为原创改造或待验证假设，必须进入原型/灰模测试，不能写成“参考片功能”。

证据表达例：`00:03.200–00:04.100，开关图标从左变右（O）；列车因此进入安全轨（I）；用户是否可自由选择方向（H，需原型验证）`。

### 2.3 岗位与执行路由

| 岗位 | 责任边界 |
|---|---|
| 创意 | 冻结体验承诺、节拍和肉眼门；确认每分镜布局示意图已批。 |
| 素材制作 | 写任务卡、驱动 Codex、执行 Seedance、发送 H.264 附件、独立复跑机检。 |
| Web | 维护试玩线网页原型与运行入口，回传 URL/zip、版本和日志。 |
| 产品 | 定义目标、成功口径、间距/胜率阈值和渠道约束。 |
| UX | 审核操作可读性、镜头动线、手机静音和小屏理解。 |
| UA | 提供吸量与渠道建议，不改玩法状态、对象数量或胜负逻辑。 |
| AI 应用专家 | 审核模型边界、反例和机检结果，推动失败样本留档。 |
| Jarvis | 守门禁、发卡和回执，不代替素材制作或浩洋定稿。 |
| 浩洋 | 拍板布局与关键门，完成本机完整连看和整局实拖定稿。 |

路由固定为：重活（Blender 搭场景、渲染、批量处理）交公司 PC `BJQJPC-0853` 或指定 Mac 上的 Codex，Blender 5.2；Grok 只协调和写卡。判断、评估和门禁使用最强模型+高推理；模型满载时每 10 分钟重试同一模型，不降级。改参数、重渲、出变体尽量一条命令完成，不把模型当作无边界人工操作员。

---

## 3. 端到端阶段与门禁

### 总流程

```text
P0 项目卡
  ↓ G0 资料可用/授权可追溯
P1 参考入库与代理
  ↓ G1 元数据完整
P2 ChatGPT + adclaw + 人工证据化理解
  ↓ G2 每个关键结论有时间码或明确标 H
P3 叙事/脚本/镜头表
  ↓ G3 1s 危机、3s 操作、8s 结果可读
P4 原创改造与场景契约
  ↓ G4 Blender/Seedance 边界冻结
P5 Codex 控制 Blender 灰模
  ↓ G5 灰模静音可读且可复跑
P6 Seedance 资产替换/表现变体
  ↓ G6 无状态漂移、无文字重绘
P7 合成、编码与投放 QA
  ↓ G7 渠道规格、证据、日志、回滚包齐全
P8 复盘与入库
```

### 3.1 P0 项目卡（`project_contract.json`）

先写目标，不先调用模型：

```json
{
  "project_id": "REA-KOA-001-A",
  "line": "video_production",
  "reference_id": "KOA_12933A05",
  "objective": "首秒展示危机，3秒内看懂操作，8秒内看到可见结果",
  "audience_channel": ["portrait_playable_ad"],
  "target_duration_sec": 12,
  "fps": 30,
  "canvas": "1080x1920",
  "originality_requirements": ["原创角色/场景/界面", "不复制原片 Logo、台词、音乐和受保护布局"],
  "owner": "待填写",
  "reviewers": ["待填写"],
  "status": "draft"
}
```

**G0**：负责人、目标渠道、原始素材来源/授权状态、截止时间和评审人必须有值；未知就停止，不进入生成。进入脚本或渲染前，必须为每个分镜交付一张布局示意图，至少标出建筑/设施/角色站位、来怪或兵线方向、镜头动线和安全区；浩洋批过后才能进入 P5，缺图或未批不算交付。

### 3.2 P1 参考入库与代理

1. 原片只读保存到 `source/`；不覆盖原始文件。
2. 记录 `source_manifest.json`：URI/发布者/访问日期/授权、SHA-256、时长、帧率、分辨率、编码、音频轨、版本号。
3. 用 ffmpeg 或等价工具生成低码率代理和音频转写副本，保留与原片相同的时间基；抽帧不重编码原件。
4. 任何来自网页或团队分享的经验写入 `sources.md`，包含 URL、作者/组织、发布日期、访问日期、支持的具体规则和不确定性。
5. 授权不清时，只做内部观察和时间码索引；不下载受限内容、不绕过登录/DRM，不把参考片的 UI、人物、台词、音乐或代码带入成片。

**G1**：元数据齐全且代理能回放；若视频损坏，列出精确错误并停止后续阶段。

推荐目录：

```text
<project_id>/
  project_contract.json
  source/source_manifest.json
  source/original.ext
  source/proxy.mp4
  analysis/raw/
  analysis/keyframes/
  analysis/reference_breakdown.json
  analysis/reference_notes.md
  analysis/sources.md
```

### 3.3 P2 参考视频理解（ChatGPT + adclaw + 人工）

#### A. 先做工具健康检查

```bash
adclaw --version
adclaw skills               # 先确认当前安装版本是否真的提供视频相关 skill
# 不要假设存在 `adclaw video inspect`：当前公开 AdClaw CLI 的核心命令不保证带原生视频拆解子命令。
# 若环境安装了视频 skill，必须以 `adclaw skills` / skill 文档中的实际入口为准。
```

命令和实际输出写入 `analysis/adclaw_runs.jsonl`。不同环境的命令名/端点可能不同，禁止猜测参数；先以 `--help` 或 skill 文档为准。AdClaw 不可用或没有视频 skill 时，用 Gemini CLI/TwelveLabs/Azure/GCP Video Intelligence，或本地 ffmpeg + ASR + 多模态视觉分析继续，但需记录模型、版本、采样率并增加人工复核。

#### B. 机器候选分析

可按能力分层请求（全部是候选，不是最终结论）：

- 镜头边界、黑帧、变速和可能的转场。
- 每 0.25–0.5 秒关键帧、镜头中心/主体框、OCR 候选、ASR 候选。
- 角色/物件/障碍/交互按钮的连续跟踪 ID。
- 动作候选：出现、接近、点击/拖动、碰撞、转向、获胜/失败、CTA。
- 镜头候选：景别、俯视/平视、推拉摇移、屏幕轴线和构图锚点。

输出保存原始结果，不直接覆盖人工字段：`analysis/raw/adclaw_<run_id>.json`。

#### C. ChatGPT 结构化观察

把代理、关键帧联系表和机器候选交给 ChatGPT，使用固定提问顺序：

1. 只写直接可见事实（O），每条带时间码/帧号。
2. 把因果链写为“状态前 → 可见动作/输入 → 可见反馈 → 状态后”；看不见的后台逻辑写 `unknown`。
3. 将每条动作分为 Blender 必须锁定、Seedance 可增强、仅参考表现三类。
4. 标出受保护资产/相似度风险和需要原创化的部分。
5. 输出不超过 3 个可测试假设，列出验证方式。

#### D. 人工逐帧复核

剪辑/玩法负责人回放全部镜头，重点复核：镜头切点、首次危机、首次操作、状态切换、结果反馈、CTA 开始/结束、文字和数字。机器与人工冲突时以原片逐帧观察为准，并保留冲突记录。

**G2**：关键镜头每项都能回放；任何无证据的“功能结论”必须标 I/H。输出：

- `reference_breakdown.json`
- `reference_notes.md`
- `keyframes/contact_sheet.jpg`
- `analysis/questions.md`

最小 `reference_breakdown.json` 结构：

```json
{
  "reference_id": "KOA_12933A05",
  "source_version": "sha256:...",
  "confidence_legend": {"O":"直接观察", "I":"推断", "H":"假设"},
  "shots": [{
    "shot_id": "s01",
    "tc_in": "00:00.000",
    "tc_out": "00:03.400",
    "purpose": "hook|goal|conflict|operation|result|cta",
    "objects": [{"id":"obj_01","kind":"actor|target|hazard|ui","role":"..."}],
    "actions": [{"id":"act_01","verb":"...","t_start":0.0,"t_end":1.0,"confidence":"O"}],
    "causality": [{"cause":"...","state_before":"...","event":"...","state_after":"...","evidence_tc":"00:01.200","confidence":"I"}],
    "camera": {"shot_size":"...","motion":"...","axis_lock_required":true},
    "replication": {"blender_lock":[],"seedance_allowed":[],"reference_only":[],"forbidden_to_copy":[]}
  }],
  "gameplay_contract": {"goal":"...","win_condition":"...","loss_condition":"unknown","unknowns":[]}
}
```

### 3.4 P3 从观察到素材脚本与镜头表

脚本不是台词稿，而是“每个时间点要让用户读到什么”的可执行合同。先写体验承诺，再写画面：

```text
承诺：玩家在 3 秒内把唯一危机转成一个可见选择，并在 8 秒内看到选择带来的结果。
```

#### 镜头表模板（`script/shot_list.csv` 或 `.md`）

| Shot | TC | 时长 | 目的 | 必须看见 | 动作/输入 | 结果 | 镜头/构图 | 字幕/音效 | 来源证据 | O/I/H |
|---|---:|---:|---|---|---|---|---|---|---|---|
| s01 | 0.0–1.2 | 1.2s | Hook | 危机对象、冲突点 | 无/倒计时 | 威胁逼近 | 主体占画面 60% | 低频/提示 | 00:00.300 | O |
| s02 | 1.2–3.6 | 2.4s | Operation | 可点击对象 | 点击/拖动/切换 | 状态开始改变 | 轴线不跳 | 点击声 | 00:02.100 | I |
| s03 | 3.6–8.5 | 4.9s | Result | 安全/胜利状态 | 连续运动 | 近失误/获救 | 受控推近 | 冲击音 | 00:06.000 | H |
| s04 | 8.5–12.0 | 3.5s | CTA | 产品名、按钮 | 无 | 下载/继续 | 版式锁定 | CTA | — | H |
```

脚本阶段必须同时给出：

- **节奏预算**：首秒 hook；≤3 秒首次可执行操作；≤8 秒结果；CTA 至少 1.5 秒。
- **对象预算**：首轮不超过 1 个主要危机、1 个主要交互、1 个结果锚点；复杂度超出需单独评审。
- **镜头预算**：固定主镜头 + 最多一次推近或一次切镜；镜头轴线、焦距/正交比例、主体屏幕占比写入契约。
- **音画预算**：音效只强化已可见事件，不承担玩法说明；静音版本必须成立。
- **原创化动作**：替换角色、地图、UI、颜色、文字、Logo、音乐和可识别镜头组合，保留抽象“输入→动作→结果”体验意图。

**G3**：非项目成员只看脚本/联系表，能回答“危险是什么、我做什么、结果是什么”。不能回答则回退到 P2。

**布局示意图门**：P3 结束时每个分镜必须有独立布局示意图（站位、来怪/兵线、镜头动线）；示意图的 SHA 写入执行卡，浩洋批复后才可渲染。布局中若出现站台或队列候选位，必须标出补位事件和触发检查；若本条素材没有此类对象，明确记为 `N/A`。

### 3.5 P4 原创改造与 `scene_contract.json`

把脚本中的确定性信息写入 Blender 契约；把效果增强白名单和硬禁止项写死：

```json
{
  "scene_id": "REA-KOA-001-A_s01_v01",
  "source_ref": "KOA_12933A05",
  "timeline": {"duration_sec": 12, "fps": 30, "canvas": "1080x1920", "frame_start": 1, "frame_end": 360},
  "camera": {
    "type": "fixed_plus_push_in",
    "axis_locked": true,
    "lens_or_ortho": 42,
    "framing_anchor": "conflict_point",
    "keyframes": [{"t":0,"transform":"..."},{"t":3.2,"transform":"..."}]
  },
  "objects": [
    {"id":"actor_a","role":"threat","count":1,"direction":"top_to_bottom","asset_slot":"char_threat"},
    {"id":"target_b","role":"player_target","count":1,"direction":"bottom_to_top","asset_slot":"char_target"},
    {"id":"interact_01","role":"switch","count":1,"states":["left","right"],"asset_slot":"ui_switch"}
  ],
  "events": [
    {"id":"e01","t":0.0,"type":"conflict_visible"},
    {"id":"e02","t":3.4,"type":"input_visible","state_after":"right"},
    {"id":"e03","t":8.0,"type":"result_visible","result":"near_miss_success"}
  ],
  "layers": ["plate_main", "depth", "motion", "mask_actor_a", "mask_target_b", "mask_interact_01"],
  "seedance_allowed_changes": ["material", "texture", "secondary_motion", "steam", "sparks", "dust", "lighting", "subtle_camera_shake"],
  "seedance_forbidden_changes": ["object_count", "object_identity", "topology", "route", "motion_direction", "event_time", "state_transition", "win_loss_result", "ui_text", "numbers", "cta", "camera_axis", "new_interactive_object"],
  "acceptance_checks": {"hook_sec":1.0,"operation_sec":3.0,"result_sec":8.0,"min_score":8,"hard_fail_if_causal_zero":true}
}
```

**G4**：契约通过 JSON schema/脚本校验；对象 ID、资产槽位、事件时间、输出层和 Seedance 禁止项都已冻结。冻结后改动必须增加版本号，不覆盖已通过的结果。

### 3.6 P5 Codex 控制 Blender：场景、比例、镜头、运镜

#### 场景构建顺序

1. 建立单位和坐标约定（例如 1 Blender Unit = 1 m）；记录角色高度、建筑门高、道路/轨道宽度和相机视锥。
2. 只用代理几何搭场景：地面/主路、建筑体块、障碍、角色胶囊/低模、交互物、结果锚点。
3. 先锁屏幕构图和相机轴，再写运动路径；用 `scene_contract.json` 的事件时间驱动关键帧。
4. 通过命名集合和资产槽位隔离对象：`COL_ENV`、`COL_ACTORS`、`COL_INTERACT`、`COL_UI_ANCHORS`、`COL_FX`。
5. 每次只改一个变量组（镜头、节奏、路径、比例、灯光）；生成 `patch_<timestamp>.py`，保留 diff。
6. 先渲染关键帧和低分辨率预览，再渲染全片；不在同一轮同时改几何、镜头和时序。

#### 真灰模硬规则与 P5 子门

- 灰模不是“把贴图调灰”：所有可见 mesh 必须卸掉或禁用材质贴图，使用无贴图灰阶 Principled 材质（例如 Base Color `RGB=0.42`）。禁止 `ImageTexture`、贴图去色、在 Blender 中换正式皮或彩色材质。
- 机检必须通过：场景内 `ImageTexture` 节点数 `=0`；喂给 Seedance 的 A 轨全片饱和度接近 0；彩色身份、UI、数字和 CTA 只允许在合成 B 轨叠加。
- 灰模允许灰阶运动提示（怪群、攻击闪白、曳光/速度线）帮助读懂动作，但不改变对象身份、数量、路线、方向和状态。
- 失败回退：出现乱贴图或正式皮混入时，淘汰该版，从最近通过的无贴图灰模重做，不能以“把颜色调灰”交差。

按以下子门逐步推进，每门最多返工 2 轮；超过上限必须记录原因、保留失败样本并上报浩洋：

1. **2s 单帧门**：确认站位、间距、来怪/兵线和镜头动线可读，布局示意图 SHA 与渲染帧一致。
2. **8s 粗动态门（可选）**：只验证主要运动、攻击/碰撞提示和因果方向，不做正式皮肤。
3. **全片灰模门**：验证完整时序、静音、小屏、关键帧联系表和 A/B 轨分层；通过后才进入 G5/Seedance。

#### Codex 执行契约

- 输入：`scene_contract.json`、场景索引（对象 ID/集合/Action）、目标补丁。
- 输出：更新后的 `.blend`、`plate_main.mp4`、深度/遮罩层、联系表、`runtime_runs.jsonl`。
- 幂等：相同 `scene_contract` + 相同补丁重复执行，输出对象数、关键帧和 hash 应一致。
- 错误：Blender 渲染失败只自动重试一次；再次失败保留日志，转人工检查，不宣称完成。
- 缓存：未改动镜头和层直接复用；只重算受影响的帧/层。

#### 比例与镜头验收

- 主体在移动端缩略图仍有清晰轮廓，危机点不被 UI/字幕遮挡。
- 角色、建筑、道路/轨道之间的相对比例符合契约；不以近景透视假装规模。
- 事件时间以帧号为准，不使用“看起来差不多”的手动拖动。
- 相机轴线、运动方向、焦距/正交比例、推近量在 `shot_spec` 中可读并能回放。

**G5**：灰模 `greybox.mp4` 通过上述子门、真灰模机检、静音、小屏和关键帧联系表；生成 `qa/greybox_review.json`，记录 `ImageTexture` 检查、A 轨饱和度、布局图 SHA 和返工次数。只有 G5 通过才允许调用 Seedance。

### 3.7 P6 Seedance/see dance 资产替换与表现增强

#### 输入包

```text
seedance/
  plate_main.mp4
  plate_depth.exr
  mask_*.png
  keyframe_contact_sheet.jpg
  scene_contract.json
  prompt_fixed.md
  asset_manifest.json
```

`asset_manifest.json` 为每个资产槽位提供：`asset_id`、版本、来源/授权、目标对象、锚点、期望比例、材质/风格、可变范围、禁止变化。

#### 两种模式

1. **资产替换（优先）**：保持 Blender 运动、相机、时序和遮罩，替换角色/建筑/道具的外观；优先使用带参考图/透明底/分层输入的工作流。
2. **表现变体**：保持资产身份和状态，增强烟尘、火花、速度线、灯光、轻微镜头震动。先用 8s 片段做试点；每段 Seedance 最多 3 次，每次只改一个变量，计数写入执行卡。第 3 次仍不过就停止并上报浩洋，保留失败样本，改走缩小白名单、缩短分段或传统合成。

硬门禁：不得在 Blender 中换正式资产、正式贴图或正式皮肤作为 Seedance 失败的兜底；Blender 只保留通过的无贴图灰模和确定性运动。

#### 固定提示词模板

```text
保持输入视频的场景布局、对象数量与身份、运动路径、运动方向、事件时间、镜头轴线、画幅和文字数字完全一致。
仅将 [asset_slot] 替换为 [asset_description]，并在允许范围内增强 [fx_fields]。
不要新增或删除物体，不改变路线/拓扑，不改变交互状态、胜负结果、UI、字幕、CTA、数字或镜头构图。
```

负面约束至少包括：`topology drift`、`object duplication`、`direction reversal`、`timing drift`、`UI/text redraw`、`camera axis jump`、`new interactive object`、`identity drift`。

#### 资产替换验收

- 将灰模和替换版按相同时间码叠加，比较对象质心、轮廓、遮罩交并比、事件帧和相机边界。
- 允许的像素差只发生在资产/表现层；核心遮罩差异超过项目阈值即淘汰。
- 任何文字/数字/CTA 由合成层重新叠加，不让生成模型重绘。
- 生成模型输出不具备确定性时，保留 seed、模型版本、参考图 hash、提示词和失败样本；不得覆盖基准版。

**G6**：至少一个变体通过玩法/稳定性门禁；每段计数不得超过 3。否则回退到灰模，缩小允许变化范围或改为传统合成，并把次数用尽情况上报浩洋。

### 3.8 P7 合成、编码、投放 QA

合成顺序：灰模/替换底片 → UI/字幕/数字（矢量或原生层）→ 音效/旁白 → CTA → 渠道编码。每一步输出独立版本，不在最终文件上“就地覆盖”。

推荐 `edit_timeline.json`：

```json
{
  "fps": 30,
  "duration_sec": 12,
  "tracks": [
    {"kind":"video","source":"seedance/variants/v01.mp4","tc_in":0,"tc_out":8.5},
    {"kind":"ui","source":"ui/cta.svg","tc_in":8.5,"tc_out":12.0},
    {"kind":"audio","source":"audio/sfx_mix_v01.wav","tc_in":0,"tc_out":12.0}
  ],
  "cta": {"start_sec": 8.5, "min_hold_sec": 1.5},
  "exports": ["master_prores.mov", "channel_h264.mp4", "mute_h264.mp4", "thumbnail.png"]
}
```

交付硬门：素材制作必须把手机可播的 H.264 附件（`channel_h264.mp4`）发给浩洋并在群聊中 @浩洋，不能只给盒内路径。若有 endcard/压暗轨，机检必须满足 `CTA 起点 <= T_END <= 片长`，并通过 `C_NO_EARLY_DIM` 与 `C_ENDCARD_T_END`；CTA 前不得提前全画幅压暗。H.264、T_END 检查结果写入 `qa/qa_review.json`。

**G7 QA 清单**：

- **因果**：1 秒看见危机；3 秒看见操作；8 秒看见结果；静音仍能理解；没有必须依赖旁白的后台逻辑。
- **稳定**：对象数量/身份/方向/路线/相机轴/事件时序无漂移；无闪烁、穿模、瞬移、重复物、随机文字。
- **版式**：竖屏安全区、字幕/CTA 不被刘海或平台控件遮挡；首帧不是空场；CTA ≥1.5 秒。
- **编码**：分辨率、fps、码率、色彩、音频采样率和文件大小符合渠道；可正常解码；master 与渠道版 hash/版本可追溯。
- **原创/合规**：未带入未授权 Logo、角色、音乐、台词、UI 或地图布局；来源与资产授权记录齐全。
- **#23 连看**：创意必须连续播放完整片并在 `qa_review.json` 写明看过范围（例如 `0–27.0s` 一次不停播）；抽帧/联系表只用于机检和机械项，不作定稿依据。浩洋必须在本机连看终审。

建议 `qa/qa_review.json` 采用 0–2 分制（满分 10）：因果清晰、镜头节奏、视觉稳定、移动端可读、投放合规。任一因果项为 0 或有硬禁止项，直接淘汰；总分低于 8 不投放。

### 3.9 P8 复盘与入库

复盘只回答：

1. 哪个阶段失败，证据是什么？
2. 是输入/参数/工具/人审/授权哪个原因？
3. 下一轮只改哪 1–3 个参数或规则？
4. 哪个规则应固化到 skill，哪个只是本案例特例？

把通过案例复制到团队素材库，把失败样本和失败提示词一并保留；不把失败变体删除后假装从未发生。

---

## 4. 文件树与跨阶段文件契约

```text
<project_id>/
  project_contract.json
  source/
    source_manifest.json
    original.ext
    proxy.mp4
  analysis/
    raw/adclaw_<run_id>.json
    keyframes/frame_*.png
    keyframes/contact_sheet.jpg
    reference_breakdown.json
    reference_notes.md
    questions.md
    sources.md
  script/
    concept_brief.md
    shot_list.csv
    script_v01.md
    script_review.md
  scene/
    scene_contract.json
    scene_master.blend
    patches/patch_<timestamp>.py
    scene_index.json
  greybox/
    plate_main.mp4
    plate_depth.exr
    mask_<object>.png
    keyframe_contact_sheet.jpg
    greybox_review.json
  seedance/
    asset_manifest.json
    prompt_fixed.md
    prompts/v01.md
    variants/v01.mp4
    variants/v02.mp4
    variant_index.json
  edit/
    edit_timeline.json
    ui/
    audio/
    master_prores.mov
    channel_h264.mp4
    mute_h264.mp4
    thumbnail.png
  qa/
    qa_review.json
    frame_diff/
    review_notes.md
  logs/
    adclaw_runs.jsonl
    codex_runs.jsonl
    seedance_runs.jsonl
    export_runs.jsonl
    review.md
  handoff/
    video_to_playable_handoff.md
    playable_to_video_handoff.md
```

### 4.1 阶段交接最小字段

| 交接 | 必填字段 |
|---|---|
| 参考 → 脚本 | `reference_id`、版本 hash、镜头 TC、对象/动作、O/I/H、授权风险、未知项 |
| 脚本 → Blender | 体验承诺、镜头表、事件帧、相机/比例、对象角色、状态机、原创化清单 |
| Blender → Seedance | `scene_contract` 版本、底片 hash、遮罩/深度、资产槽位、允许/禁止变化、灰模 QA |
| Seedance → 合成 | 变体 ID、模型/seed/提示词、输入 hash、结果 hash、失败/稳定性检查、可用音画范围 |
| 视频 → 试玩原型线 | 玩家目标、输入→结果、对象语义、数值/成本假设、首 3 秒节奏、已证实/待验证标记 |
| 试玩原型线 → 视频 | 可运行行为、真实事件时间、成功/失败条件、可录制状态、原型截图/录屏、与脚本的偏差 |

---

## 5. 日志、复跑和 token 节省

### 5.1 统一 JSONL 日志

每次 CLI/Codex/Seedance/导出调用一行，不把长文本塞进聊天：

```json
{"ts":"2026-10-26T16:00:00Z","stage":"blockout","project_id":"REA-KOA-001-A","input_hash":"sha256:...","contract_version":"scene-0.1","command":"make_greybox.py --shot s01","output":["greybox/plate_main.mp4"],"status":"ok","elapsed_sec":42,"token_note":"read scene_index + contract only","next_action":"qa_greybox"}
```

字段：`ts`、`stage`、`input_hash`、`output`、`status(ok|retry|fail|blocked)`、`elapsed_sec`、`token_note`、`next_action`、`error_code`（如有）。日志不得包含 token、密码、私钥或未脱敏个人信息。

### 5.2 Token/算力规则

1. 首次只读取契约、场景索引和相关镜头，不反复扫描整个 `.blend` 或完整视频。
2. 先做低分辨率/关键帧验证，再做全片；变更只重算受影响镜头和层。
3. ChatGPT 先看联系表和结构化候选，再点查原片；避免多轮重复上传同一代理。
4. adclaw 输出原始 JSON 归档，后续只读取摘要/指定 shot；长 ASR/OCR 不直接粘进会话。
5. Seedance 固定提示词前缀和负面约束，只替换变体字段；不为每个变体重新解释背景。
6. 每轮最多 1 个结构变量 + 1 个表现变量；失败时先缩小白名单，不同时换镜头、资产和节奏。
7. 缓存输入 hash、模型版本和中间层；失败重试必须说明改变了什么。
8. 评审输出用表格/JSON，复盘只留结论和可执行下一步。

### 5.3 回滚策略

任何一阶段失败都保留最近一次通过版本：

- Blender 失败：回到最近 `scene_master.blend` + 已通过关键帧。
- Seedance 改玩法：淘汰变体，不覆盖灰模/基准版；必要时改用传统材质/合成。
- 合成失败：回退到最近通过的 `edit_timeline.json`，重新导出，不修改源层。
- 证据/授权不清：停止对外使用，只保留内部观察包。

---

## 6. 第一条试玩原型线的交接方式

### 6.1 从视频线交给原型线

视频线只把**已证实的体验结构**交给 Line A，文件固定为 `handoff/video_to_playable_handoff.md`：

```text
- project/reference/shot 版本
- 目标/危机/输入/结果的最小因果
- 可验证的对象和状态机
- 数值仅写“假设/待验证”，不得从参考片猜出
- 首 3 秒和结果时限
- 需要原型确认的 H 项
- 画面资产/镜头可复用与不可复用清单
```

Line A 用可运行原型验证：操作是否真的存在、成本/奖励是否成立、敌人节奏/建筑/主路等实际布局是否符合目标体验。通过后回传事件时间和录屏，视频线再更新 `scene_contract`；若原型否定了参考片推断，保留原结论为 I/H，不篡改证据。

### 6.2 从原型线交给视频线

原型线至少提供，文件固定为 `handoff/playable_to_video_handoff.md`：

- 可录制的成功/失败状态和触发步骤。
- 真实事件时间（帧/秒）、对象 ID、路线/拓扑、数值和 UI 状态。
- 可用资产槽位或灰模替代物，以及禁止改变的行为。
- 试玩 URL/zip、运行日志、QA 报告和版本 hash。

视频线据此可将“表现参考”升级为“已在原型验证”的玩法片段；未验证的结果仍不得写进成片承诺。

两条线必须共享同一个 `project_id` 和 `object_id` 词典；交接文件写清对象角色、方向、路线/拓扑、状态和证据级别，不得在另一条线重新发明同名对象。试玩线的 `blender_blockout` 或其他灰模技能，必须遵守本文件 P5 的无贴图灰阶、`ImageTexture=0`、A/B 轨分层和子门顺序。

---

## 7. 当前 REA-KOA 案例的执行卡（不改既有试玩站）

### 已知

- 本地已有 `reference_intake_KOA_12933A05.md`、`rea_koa_blender_scene_contract.md` 和 `REA_reference_breakdown_reverse_plan_v1.md`。
- KOA 源视频的可访问文件/链接在当前工作区仍未确认；因此不能虚构时间码或直接制作“还原成片”。
- 本地已有 `greybox_rail_switch.blend`、`greybox_a.mp4`（360×640、30 fps、6 秒）和 `neo_rail_switch_seedance_shot_spec.json`，可作为 Blender/Seedance 技术样板，不应伪装成 KOA 参考片结论。

### 执行卡（每条素材一份）

- [ ] 执行机：`BJQJPC-0853` / 指定 Mac；Blender 5.2；运行记录已写入 `logs/`。
- [ ] 每个分镜布局示意图已浩洋批复；布局图 SHA：`________________`。
- [ ] P5 子门：2s 单帧 □；8s 粗动态（可选）□；全片灰模 □；每门返工次数：`____`。
- [ ] 真灰模机检：`ImageTexture=0` □；A 轨饱和度≈0 □；彩色仅 B 轨 □。
- [ ] Seedance 次数：`____/3`；用尽是否上报浩洋：是 □ 否 □；失败样本已保留 □。
- [ ] #23 创意完整连看范围：`____–____s`；抽帧仅机械检查 □；浩洋本机终审 □。
- [ ] 已发送手机可播 H.264 附件并 @浩洋 □；不能只给路径 □。
- [ ] `T_END >= CTA`、`C_NO_EARLY_DIM`、`C_ENDCARD_T_END` 机检通过 □ / N/A □。
- [ ] 站台/队列候选位补位事件与机检已记录 □ / 本条无此对象，记 `N/A` □。

阻塞项：`____________________________________________________________`
可并行项（不越过门禁）：`________________________________________________`。

### 下一轮顺序

1. **补齐源素材**：拿到授权源视频；生成 `source_manifest.json` 和代理。
2. **REA/人工拆解**：按 P2 输出 O/I/H 证据和联系表；若只有截图/网页，先标缺失视频证据。
3. **脚本反推**：完成 12 秒首版镜头表，确保危机/操作/结果/CTA 节奏。
4. **原创化契约**：把参考抽象成原创目标、角色、主路/建筑/障碍、镜头和状态机，冻结 `scene_contract.json`。
5. **Blender 灰模**：先做代理几何和确定性事件；通过静音/小屏 QA 后再调用 Seedance。
6. **资产替换**：为每个槽位提供指定原创资产；保持镜头、比例、时序、遮罩和 UI 不变，生成 2–3 个变体。
7. **合成与复盘**：输出 master/渠道版/静音版/首帧、QA、日志；把“参考表现”和“原型已验证玩法”分开标记。

### 当前阻塞处理

如果源视频仍不可访问，不等待模型猜测：先完成工具健康检查、文件契约和 Blender 灰模模板；阻塞原因写入 `logs/*.jsonl`，状态为 `blocked`，并列出需要用户提供的精确文件/链接/授权信息。

---

## 8. 团队执行模板

### 每日/每轮开始

- [ ] 项目 ID、目标渠道、时长、fps、画幅和 owner 已确认。
- [ ] 原片/资产来源与授权状态已记录，hash 可回读。
- [ ] 本轮只选一个镜头/一个体验承诺/一个结构变量。
- [ ] 上一版本和回滚点已标记。

### 评审时只问五件事

1. 1 秒内能看见什么危机？
2. 3 秒内能看见什么操作，是否真的可执行？
3. 8 秒内能看见什么结果，结果是否由操作导致？
4. 生成模型是否改变了任何禁止项？
5. 在手机静音、小屏和无上下文情况下，用户是否仍会理解并愿意点击？

### 产线完成后的摘要

```text
项目/镜头：
参考版本与证据覆盖率：
通过版本：
淘汰版本及原因：
因果/稳定/投放 QA 得分：
总耗时与主要 token/算力消耗：
下一轮只改的 1–3 项：
是否更新 skill 规则：是/否（原因）
```

---

## 附录 C：Codex ↔ Blender MCP 最小安装（可选路径）

只在 P5 需要视口回传或截图自检时启用；脚本+`scene_contract.json` 仍是确定性主线。

1. 在执行机安装 `uv`，以 `uvx mcp-for-blender` 启动 MCP；Windows 使用 `cmd /c uvx mcp-for-blender` wrapper，避免把 shell 细节写进任务卡。
2. Blender 5.2 启用对应插件，Codex `tool_timeout_sec=600`；同一时间只连接一个 Blender MCP 客户端，不并行抢同一端口。
3. 每次只改一个变量组：`inspect → patch_*.py → 视口/关键帧截图 → 机检`；截图按分步结果自检比例、布局、灰模材质和镜头轴，再进入下一门。
4. 输入只读 `scene_contract`、`scene_index` 和目标补丁；输出补丁、截图、运行日志和回滚点。MCP 不绕过 `ImageTexture=0` 或 P5 子门。

参考：<https://www.mcp-for-blender.com/docs/codex-plugin>、<https://www.runoob.com/ai-agent/ai-3d-blender.html>。未读取的社区帖子不作为步骤或事实来源。

## 附录 D：K2 母场景 MVP（试点中）

该方案只作为可选试点，不把一座整城焊死为所有素材的底板：

- 母库和派生 shot 工程使用无贴图灰阶模块，`ImageTexture=0`；模块比例来自屋壳源，比例变更走母库版本。
- P0 声明是否启用 `K2_master_scene`；不匹配时允许零搭例外。P3–P4 只在 `scene_contract` 引用模块 ID/槽位，P5 用 `link/实例化` 摆站位、路径和相机；单条任务不改母库网格。
- P6 仍只吃本条 A 轨灰模，Seedance 不直接读取母库文件。灰阶怪/攻击提示可在 shot 工程增加，不回写母库默认层。
- 试点指标写入任务卡：从布局批过到 #23 通过的日历天数、2s/全片灰模返工轮数、几何/站位返工占比、母库复用模块数、Seedance 次数（应 ≤3）。两条试点未降低天数与返工时，冻结扩库并回到“每条零搭+复用屋壳资产”。

---

## 9. 版本与变更记录

- **v1.0（2026-10-26）**：合并既有 Blender + Seedance 工作流、REA 证据化拆解、脚本/镜头表、场景契约、资产替换、Codex 执行、QA、日志、token 节省和两条线交接；以 KOA-REA 当前源素材阻塞为案例入口。
- **v1.1（2026-10-27）**：对齐团队实战铁律与评估报告 P0/P1；补齐真灰模机检、布局示意图先行、P5 子门、Seedance ≤3、#23 连看、H.264/T_END、岗位与 Codex 路由、执行卡、MCP 最小安装、K2 母场景试点和统一 handoff 文件名。


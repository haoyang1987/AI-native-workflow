# COLOR_R1 第 1 段画幅写法策略 · 2026-12-05 Asia/Shanghai

范围：只解「Seedance/Ignis 对 4:5 的合法等价写法」。不放宽交付门（仍须 720×900 4:5 或同比例更高清晰度，尽量 30fps）。本文件写成时未向 Mac 提交生成、未启 Codex runner、未建例程、未发飞书/群、未叫醒岗位 bot、未付费试探。

## 1. 已核实失败（不重查）

- 2026-12-01 14:56 Mac / Ignis 0.12.3 / `haoyang.zhao@funplus.com`：`any2video` + `models=[ultra-seedance-2-omni]` + `aspect_ratio=4:5` + `width=720` + `height=900` + `duration=15` + `return_last_frame=true`。
- turn `turn_3c5f6d66-7955-4adb-bdc1-aa2b6d5c4aaf` 于 14:57:34 completed，artifacts 空。额度已过；参数校验失败。
- 接口原文：`the parameter ratio specified in the request is not valid for model -seedance-2-0 in r2v; received: "4:5"`（请求 omni/any2video，报错归到 `-seedance-2-0 in r2v`）。
- 证据：`logs/DEADLINE_AUDIT_20261201_1637.md` SHA `8b00941d268a8a45cd8a82c1a1d04e257bc305a1d2394242ae31884c8305c1cc`；result/wait SHA `d127c6f1d885c4eeb56a87e80d101c416e9f98f53c6bdefeec47fab98a548c0e`；ask JSON SHA `fcc632cdfce6f5e4af4b8c48b1e4e511813e154c8a28604b51772df56558de5a`。
- 更早 adaptive（未传 width/height、走 generate-seedance）出过 834×1112 @24fps（3:4），已否决；与官方 720p `3:4` 像素表一致。不得当 last_frame / 拼全片 / 裁成 4:5。
- 底片 SHA `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a`，720×900 4:5 @30fps。

## 2. 官方与本地证据：4:5 不在 2.0 枚举里

| 来源 | 结论 |
|---|---|
| 火山方舟「创建视频生成任务 API」ratio 可选值（WebSearch/BytePlus 镜像综述；本机 curl 到 docs 正文里 `4:5` 出现次数=0） | `16:9` / `4:3` / `1:1` / `3:4` / `9:16` / `21:9` / `adaptive`。**无 4:5**。URL：https://docs.volcengine.com/docs/ark/create-video-generation-task-api ；英文镜像 https://ai.byteplus.com/ark/region:ap-southeast-1/docs/create-video-generation-task-api |
| 同文档 720p 像素表 | `3:4` → **834×1112**（与否决片一致）；`9:16` → 720×1280。**无 720×900 行** |
| Seedance 2.5 视频编辑 / 延长 | ratio **默认且仅** `adaptive`；输出宽高比**自动与待编辑/待延长源视频一致**，不可另设具体比例（同 Ark / BytePlus 文档） |
| 第三方网关卡（Makernice / FreeModel 等） | 2.0 比例列表同样不含 4:5；r2v 子集常更窄。仅作旁证，不以付费探测为准 |
| 盒上 ignis-cli `references/generation.md` | 要求先 `ignis philosophy` / `--models` 读契约；**禁止付费试探能力**。本轮未在 Mac 调 philosophy（禁止为确认入口触锁屏） |
| 盒上 `/workspace/neo/seedance_greybox_guidelines.md` L18 | 已记官方可选值同上，无 4:5 |

## 3. 历史成功怎么写比例（NEO，非 4:5 源）

| 案例 | 写法 | 成片 | 含义 |
|---|---|---|---|
| NEO v01/v02 | `omni-video-swap` + `ultra-seedance-2-omni`（源为 9:16/1080×1920） | 720×1280 | 源比例本身在枚举内（9:16）；**不能**证明 4:5 源在 2.0 r2v 可显式写出 |
| NEO v03 | 直调 `seedance-2-5`，`aspect_ratio=9:16`，`duration=26`（非编辑） | 720×1280 | 显式合法枚举值 |
| NEO v04 | 技能 `game-ad-character-swap-fl45og`：`model=seedance-2-5`，`duration=-1`，**不传 aspect_ratio** | 720×1280 | 编辑任务锁源比例；技能明文：硬塞 aspect_ratio 会 400 `unknown field: 'aspect_ratio' for model seedance-2-5`。路径：`/workspace/neo/b10/v19a/seedance_v04/` |

说明：任务简述里的「NEO 7:20」在盒上未找到单独的 `7:20` 比例成功案例；可核对的成功比例写法是 **9:16 枚举** 与 **2.5 编辑不传 aspect_ratio 锁源**。若「7:20」另有所指，Jarvis 可再定点补。

## 4. 假设逐条裁定

| 假设 | 裁定 | 依据 |
|---|---|---|
| 只传 width/height=720/900，不传 aspect_ratio | **假设，把握低** | 官方像素表无 720×900；2.0 r2v 校验字段是 ratio 枚举。无成功样本；禁止付费试探。不作为首选 |
| 用 `720:900` / `0.8` / 其它别名顶 `4:5` | **假设，把握极低** | 枚举无这些字符串；已有失败就是字面 `"4:5"` 被拒。别名更像再撞校验 |
| 继续 `ultra-seedance-2-omni` + `adaptive`（指望跟底片 4:5） | **已否决路径** | 本课题已出 834×1112；与 720p `3:4` 表一致。Jarvis 已否决「adaptive+像素当首选」 |
| 改路由：Seedance **2.5 视频编辑**，`duration=-1`，**省略 aspect_ratio/width/height**，以 4:5 底片段为唯一编辑母版 | **推荐首选（文档+NEO 旁证，尚未对本 4:5 底片实跑）** | Ark：2.5 编辑仅 adaptive 且锁源比例；NEO v04 在 9:16 源上验证「不传 aspect_ratio → 成片跟源」。COLOR_R1 源恰是 4:5，这是目前唯一有文档说能保住非枚举比例的路线 |
| 仍走 any2video/`ultra-seedance-2-omni` 但改 type 避开 r2v | **假设** | 报错已证明当前 omni 换皮被送进 `-seedance-2-0 in r2v`。无盒上证据表明 2.0 另有「任意像素」出口；且 2.0 编辑仍允许指定枚举比例，adaptive 对非枚举源会落到最近枚举（本课题即 3:4） |

## 5. 推荐写法（按把握排序）

### R1（推荐第一写法）— Seedance 2.5 编辑锁源 4:5

- **路由**：不要再强制 `POST unified-utils` `type=any2video` `models=[ultra-seedance-2-omni]` + `aspect_ratio=4:5`。
- **改为**：Ignis 上按 NEO v04 / `game-ad-character-swap-fl45og` 的编辑契约调用 `seedance-2-5`（返回 model_id 常见为 `ultra-seedance-2-5-omni`）：
  - `duration: -1`（跟随源时长；本段源 12.000s，落在 1.8–30.2s）
  - **不传** `aspect_ratio` / `width` / `height`
  - `file_ids` 顺序：源段视频 + 三张参考图（复用既有 `tQBD6Q.mp4` / `8RKBLo.png` / `GKOIy2.png` / `tAPVHj.png`，以 Mac 现场仍有效为准）
  - prompt 明确「以 @Video1 为唯一编辑母版，只做正式皮替换；保持镜头/布局/运动；禁止文字 UI」
- **交付核收不变**：成片须 probe 为 720×900（或同比更高，如 1080×1350），尽量 30fps；若实际是 3:4/9:16 → FAIL，不裁、不拼、不开后三段。
- **风险**：
  - BRIEF/前两轮 ask 点名了 2.0 omni + any2video；改 2.5 编辑是**路由变更**，须 Jarvis 收口批准后再提交（**不是**解冻「允许 3:4 交付」——交付门仍 4:5）。
  - 2.5 成片 fps 在 NEO 上多为 24；30fps 不保证。
  - 官方说「锁源比例」，未保证像素恰好 720×900（可能同比缩放）；核收以实测宽高比为准。
  - 本晚**未**在 Mac 跑 `ignis philosophy seedance-2-5` / `--models` 复核当前账号可见模型表。
- **仍缺证据（不能今晚验证）**：对本课题 720×900 底片实跑一次 2.5 编辑后的真实 W×H/fps；Ignis 0.12.3 当前 philosophy 卡是否与 Ark 一致。

### R2 — 若 Jarvis 禁止换 2.5：停在 ASK，不要再烧 2.0+字面 4:5

- 同一份 `aspect_ratio=4:5` any2video 已失败；再发只会重复计费前校验失败或同样空产物。
- 在 2.0 r2v 内**没有**已证实的「等于 4:5」枚举别名；adaptive 已证明掉到 3:4。
- 此时若仍坚持只用 2.0 且不许换路由，则相对交付门是**硬阻塞**，只能等浩洋解冻 CONFIG/画幅策略（选项③一类）——Jarvis 已否决今晚问他。

### R3 — 不推荐今晚尝试

- 只传 width/height、别名比例、adaptive+事后裁切、放宽 3:4 再合成层处理。

## 6. 是否必须等浩洋解冻才能继续？

- **若采用 R1（2.5 编辑锁源，交付门仍 4:5）**：**不必**叫醒浩洋解冻；只需 Jarvis 批准路由变更后，再叫醒素材制作/Mac 提交。
- **若坚持 2.0 any2video 显式 4:5 或 adaptive**：相对现行 4:5 交付门，**是硬阻塞**；解冻/改门才有出路，今晚不问浩洋。
- 选项③（允许 3:4 再合成）= 解冻类，本轮不做。

## 7. 盒锁与草稿

- `color_r1/RUNNING.lock.json` 已由 queued 改记为 FAIL/ASK（拒 4:5）；备份 `RUNNING.lock.json.bak_20261205_queued_stale` SHA `fd012b902b6f3eca35b42eb4ada8b7fa76eb6c60dec3aeb2a27cf9f8bc4dce53`。
- 下一份 **未提交** ask 草稿：`logs/DRAFT_ask_seg01_seedance25_edit_lock_source_20261205.json`（仅草稿；Jarvis 收口前不得 `ignis ask`）。

## 8. 给 Jarvis 的一句话

第一写法：用 Seedance 2.5 视频编辑（`duration=-1`、不传 aspect_ratio）锁住 4:5 底片；不要再向 2.0 r2v 发送 `"4:5"`。批准前不要提交。

# TASK_GATE_incb023 · INC_B_P01 v0.2.3 硬门（acc+bot+创意静音截图）

> 写于 2026-10-31（Asia/Shanghai）。工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_3\`；runner：`C:\Users\Administrator\inc_b_v0_2_3_gate\`。
> 改包已 PASS（`EXIT_incb023_build.flag`）。本阶段**禁止改源码 / config.ts / 重建不同 SHA 的包**。

## 0. 锁定

| 项 | 值 |
|---|---|
| 包 | `dist\INC_B_P01_v0.2.3.html` |
| dist SHA | `BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`（906454B）**必须保持** |
| CONFIG | `src\config.ts` = `C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E` **禁止改** |
| 旧包 v0.2.2 | `C68DB8B6…` 只读保护 |
| EXIT | runner 写 `EXIT_incb023_gate.flag`（你不要自写） |

## 1. 硬规则

1. 只写本工程 `shots_v0_2_3\`、`STATUS_INC_B_P01_v0.2.3.md`、`box_sync_manifest.json`，以及采图/bot 用临时脚本（可放 `_tmp_gate_*`）。**不要改** `src\**`、`tools\*.mjs`、`config.ts`。
2. 不要动其它工程/进程；不要 commit / 推远程 / 真实上传发布。
3. 不要自建 zip、不要拷 box（runner 收尾打包）。
4. 采图必须来自**本锁死包**；关掉 debug overlay / `__WOS1.state` JSON。
5. ≤45s 见截车：只记事实，禁止偷改 CONFIG/节奏。

## 2. 本阶段任务

### 2.1 npm test / acc
- `npm test` 全 PASS；不改源码。

### 2.2 bot 跑局
- 写 `shots_v0_2_3\bot_runs.json`
- 至少 choice=guard≥1 且 choice=fleet≥1
- 事实列：`firstInterceptSec` / `orderToCtaSec` / `le45_first_intercept`

### 2.3 创意静音截图（720×1280）→ `shots_v0_2_3\`
1. `V1_cam_follow_ambush.png` — 跟镜到截车点
2. `V2a_ambush_1.png` — 可 `truckIntercepted` 截车起点（急停/红✕可读）
3. `V2b_ambush_2.png` — **必须** `banditGrab`（或等价扛箱帧）：劫风贴车已挂箱
4. `V2c_ambush_3.png` — **必须** `boxOffTruck` 或订单箱数/图标已减
5. `V3_defense_entry.png` — defenseStart：须见「⚠ 防守 Ns」+ ≥1 交战可读；勿被红✕主导
6. `V4_cta.png` — CTA
7. `shots_log.json` + `bot_runs.json`

**禁止**再采 `truckIntercepted+0/140/360ms` 的 ✕/飞字衰减三连作为 V2a/b/c。V2a/b/c SHA 必须互异。

### 2.4 STATUS
更新 `STATUS_INC_B_P01_v0.2.3.md`（简体中文 UTF-8）：包/CONFIG SHA（dist 以 `BBB39D9A…EFEF4…` 为准，勿写错 EE）、acc、bot、外链0、≤2MB、截图清单与事件名、实测。**不宣称可交创意、不发卡**。

### 2.5 manifest
`box_sync_manifest.json`：`{"files":[{"src":"...","box":"...","sha256":"...","bytes":N},...]}`  
box：包→`/workspace/playable/wos1/INC_B_P01_v0.2.3.html`；STATUS→同目录 STATUS；图/json→`/workspace/playable/wos1/shots_INC_B_v0.2.3/<名>`。

## 3. 成功
dist SHA 仍 BBB39D9A…；CONFIG 仍 C8ACDEC0…；npm test PASS；bot 含 guard+fleet；六图齐且 V2 采样口径合规；manifest 对象形。runner 写 EXIT 并打 zip。

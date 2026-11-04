# TASK_GATE_incb024 · INC_B_P01 v0.2.4 硬门（acc+bot+创意静音截图）

> 写于 2026-11-02（Asia/Shanghai）。工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_4\`；runner：`C:\Users\Administrator\inc_b_v0_2_4_gate\`。
> 改包已 PASS（`EXIT_incb024_build.flag`）。本阶段**禁止改源码 / config.ts / 重建不同 SHA 的包**。

## 0. 锁定

| 项 | 值 |
|---|---|
| 包 | `dist\INC_B_P01_v0.2.4.html` |
| dist SHA | `3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D`（912043B）**必须保持** |
| CONFIG | `src\config.ts` = `C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E` **禁止改** |
| 旧包 v0.2.3 | `BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099` 只读保护 |
| EXIT | runner 写 `EXIT_incb024_gate.flag`（你不要自写） |

## 1. 硬规则

1. 只写本工程 `shots_v0_2_4\`、`STATUS_INC_B_P01_v0.2.4.md`、`box_sync_manifest.json`，以及采图/bot 用临时脚本（可放 `_tmp_gate_*`）。**不要改** `src\**`、`tools\*.mjs`、`config.ts`。
2. 不要动其它工程/进程；不要 commit / 推远程 / 真实上传发布；不要启 K2。
3. 不要自建 zip、不要拷 box（runner 收尾打包）。
4. 采图必须来自**本锁死包**；关掉 debug overlay / `__WOS1.state` JSON。
5. ≤45s 见截车：只记事实，禁止偷改 CONFIG/节奏。

## 2. 本阶段任务

### 2.1 npm test / acc
- `npm test` 全 PASS；不改源码。

### 2.2 bot 跑局
- 写 `shots_v0_2_4\bot_runs.json`
- 至少 choice=guard≥1 且 choice=fleet≥1
- 事实列：`firstInterceptSec` / `orderToCtaSec` / `le45_first_intercept`

### 2.3 创意静音截图（720×1280）→ `shots_v0_2_4\`
相对 v0.2.3 新增 E0–E2：
1. `E0_open_truck.png` — 0–3s 开局见停靠货车
2. `E1_kitchen_truck.png` — ≤20s 厨环中车仍可认
3. `E2_load_pulse.png` — orderShown/装货时 pulse 或 📦装货标签可读
4. `V1_cam_follow_ambush.png` — 跟镜到截车点
5. `V2a_ambush_1.png` — 可 `truckIntercepted` 截车起点（急停/红✕可读）
6. `V2b_ambush_2.png` — **必须** `banditGrab`（或等价扛箱帧）：劫风贴车已挂箱
7. `V2c_ambush_3.png` — **必须** `boxOffTruck` 或订单箱数/图标已减
8. `V3_defense_entry.png` — defenseStart：须见「⚠ 防守 Ns」+ ≥1 交战可读；勿被红✕主导
9. `V4_cta.png` — CTA
10. `shots_log.json` + `bot_runs.json`

**禁止**再采 `truckIntercepted+0/140/360ms` 的 ✕/飞字衰减三连作为 V2a/b/c。V2a/b/c SHA 必须互异。

### 2.4 STATUS
更新 `STATUS_INC_B_P01_v0.2.4.md`（简体中文 UTF-8）：包/CONFIG SHA（dist 以 `3DB69019…` 为准）、acc、bot、外链0、≤2MB、E0–E2+V1–V4 清单与事件名、实测。时长按「相对开局」「相对出单」两列报（首出单/首截/到 CTA）。**不宣称可交创意、不发卡**。

### 2.5 manifest
`box_sync_manifest.json`：`{"files":[{"src":"...","box":"...","sha256":"...","bytes":N},...]}`  
box：包→`/workspace/playable/wos1/INC_B_P01_v0.2.4.html`；STATUS→`/workspace/tasks/INC_B_VID01/STATUS_INC_B_P01_v0.2.4.md` 与/或 playable 侧；图/json→`/workspace/playable/wos1/shots_INC_B_v0.2.4/<名>`。

## 3. 成功
dist SHA 仍 3DB69019…；CONFIG 仍 C8ACDEC0…；npm test PASS；bot 含 guard+fleet；E0–E2+V1–V4 齐且 V2 采样口径合规；manifest 对象形。runner 写 EXIT 并打 zip。

# TASK_GATE_incb022 · INC_B_P01 v0.2.2 硬门（acc+bot+创意静音截图）

> 写于 2026-10-31（Asia/Shanghai）。工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_2\`；本 runner：`C:\Users\Administrator\inc_b_v0_2_2_gate\`。
> 改包已 PASS（`EXIT_incb022_build.flag`）。本阶段**禁止改源码 / config.ts / 重建不同 SHA 的包**。

## 0. 锁定

| 项 | 值 |
|---|---|
| 包 | `dist\INC_B_P01_v0.2.2.html` |
| dist SHA | `C68DB8B6239E7ECB5025DC228619FB4B63C08C8AD06C291DCD4F0F3DE55E5948`（905163B）**必须保持** |
| CONFIG | `src\config.ts` = `C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E` **禁止改** |
| 旧包 v0.2.1 | `D1D7B4A5…` / CONFIG `A92B1D3B…` 只读保护 |
| EXIT | runner 写 `EXIT_incb022_gate.flag`（你不要自写） |

## 1. 硬规则

1. 只写本工程 `shots_v0_2_2\`、`STATUS_INC_B_P01_v0.2.2.md`、`box_sync_manifest.json`，以及采图/bot 用临时脚本（可放 `_tmp_gate_*`）。**不要改** `src\**`、`tools\*.mjs`、`config.ts`。
2. 不要动其它工程/进程；不要 commit / 推远程 / 真实上传发布。
3. 不要自建 zip、不要拷 box（runner 收尾打包；Web 岗可再同步）。
4. 采图必须来自**本锁死包**运行时（file:// 或本地静态）；关掉 `__WOS1.state()` / JSON 调试叠加。
5. ≤45s 见截车：只记事实列，**禁止**偷改节奏/CONFIG 凑数。

## 2. 本阶段任务

### 2.1 npm test / acc
- 直接 `npm test`，全 PASS；不改源码。

### 2.2 bot 跑局（本会话一次跑完）
- 写 `shots_v0_2_2\bot_runs.json`
- 每局事实列至少含：`firstInterceptSec`（或等价）、`orderToCtaSec`、`le45_first_intercept`（是否 ≤45s 见首次截车）
- 至少 1 局到达首次截车；达不到 45s 目标只记实测，不偷改

### 2.3 创意静音截图（720×1280）
固定文件名，写入 `shots_v0_2_2\`：

1. `V1_follow_to_ambush.png` — 跟镜到截车点 ≥1
2. `V2a_intercept_1.png` / `V2b_intercept_2.png` / `V2c_intercept_3.png` — 截车三连拍，三张 SHA 互异；急停抖 / 红✕ / −$30 飞字 / 短红闪跨帧可读
3. `V3_defense_entry.png` — 短防入口可读 ≥1
4. `shots_log.json`

### 2.4 STATUS
更新 `STATUS_INC_B_P01_v0.2.2.md`（简体中文 UTF-8）：包/CONFIG SHA、acc、bot、外链 0、≤2MB、截图清单、首次截车实测；每个 PASS 挂证据路径。本阶段**不宣称可交创意、不发卡**。

### 2.5 manifest
`box_sync_manifest.json` 必须是：

```json
{"files":[{"src":"<PC绝对路径>","box":"<box路径>","sha256":"...","bytes":N},...]}
```

box 目标：包 → `/workspace/playable/wos1/INC_B_P01_v0.2.2.html`；STATUS → `/workspace/playable/wos1/STATUS_INC_B_P01_v0.2.2.md`；图/json → `/workspace/playable/wos1/shots_INC_B_v0.2.2/<名>`。

## 3. 成功

dist SHA 仍为 C68DB8B6…；CONFIG 仍为 C8ACDEC0…；npm test PASS；bot_runs 含截车事实列；五类截图齐且 V2a/b/c 互异；manifest 对象形。runner 核过硬门后写 EXIT 并打 zip。

# 006「裂巷救援」评审交付说明（REVIEW_HANDOFF.md）

本轮试验严格依据 `EFFECT_BRIEF.md` 完成：由总控制定方案并写入 `PLAN.md`，在新建子目录 `rift_alley_rescue/` 中分三阶段调用本机 `/Users/zhaohaoyang/.local/bin/codex`（`gpt-6.2-astra` / `ultra` / `default`，`workspace-write` 沙箱，新开会话，未改全局配置）完成实现与物理调优。

---

## 1. 如何本地启动与评审试玩

```bash
cd /Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial/rift_alley_rescue
npm run dev
```

浏览器打开 `http://localhost:5173`（或先 `npm run build` 后运行 `npm run preview` 打开 `http://localhost:4173`）。

### 操作与评审功能入口
- **手动操控**：`WASD` / 方向键 或画布左下角虚拟摇杆移动；`E` / `Space` / 右下角按钮在非地贴区域为挥球加速，在地贴停稳后为确认升级。
- **侧边控制栏（位于 9:16 画布外侧）**：
  - `模式: 手动 / 自动玩`：切换纯输入脚本自动玩；自动玩期间按任意方向键或拖动摇杆即**无缝切回手动接管**，不重置进度。
  - `重播本局`：用固定步长操作日志从头走同一套物理重播整局。
  - `开始/停止 9:16 录屏`：调用 `canvas.captureStream(60)` + `MediaRecorder` 录制纯净 9:16 WebM 视频并自动下载。
  - `导出操作日志`：下载 JSON 格式的固定步长输入帧（RLE 压缩）与关键事件日志。
  - `重新开始`：重置整局。
- **浏览器控制台调试核验入口**：
  - `window.__GAME_DEBUG__.getScaleReport()`：返回全部实体的实时 3D 包围盒与 Rapier 碰撞体高度/半径/质量核验结果。
  - `window.__GAME_DEBUG__.getState()`：返回当前资源、升级、破墙、击杀、难民与路过未扣费计数。

---

## 2. 已达到的效果与实测结果

以下结果均基于当前构建产物（`tsc --noEmit && vite build` 零报错通过，耗时 `860ms`）以及真实 `@dimforge/rapier3d-compat` 3D 物理全链路实跑验证：

### 2.1 空间比例与目标数值（1 Three.js 单位 = 1.0 米）
- **英雄站立高度（含头发）**：`1.97 m`（碰撞胶囊体实测 `1.97000 m`，未为迁就建筑缩小角色）。
- **链球有效长度**：`2.16 m`（运动学手锚到球心的 Rapier `RopeJoint` 上限 `2.16 m`）。
- **铁球三档半径与恒定质量**：小 `0.34 m` → 中 `0.425 m` → 大 `0.51 m`，三档质量实测恒为 `2.80 kg`；升级时视觉网格与 Rapier 球形碰撞体同步重建放大，并开启 CCD 防穿墙。
- **12 段可破房间墙**：3 房间 × 4 段 = `12` 段，全部可打爆，12 段墙底 `0.00 m`、顶 `2.40 m`（视觉顶与 Rapier 碰撞顶一致）；画面内无“看起来能破却打不动”的假墙。
- **基地建筑高度参照**：
  - 仓棚：0 级屋顶主上沿 `3.00 m` → 1 级 `3.42 m` → 2 级 `3.84 m`（每级可见升高 `+0.42 m`）。
  - 牌楼：`2.94 m`；仓棚旁无碰撞街屋：`2.56 m` 与 `2.74 m`（仅视觉参照，无碰撞体）。

### 2.2 两条核心循环、防路过误扣与难民救援
- **真实物理触发**：破墙/碎家具要求铁球与目标发生真实 Rapier 碰撞且球速 `≥ 1.35 m/s`；击杀骷髅要求真实碰撞且球速 `≥ 1.25 m/s`。骷髅为实体轻推阻挡与击杀目标，无玩家血条，触碰不死亡不掉包。
- **双循环数值闭环**：
  - 升球：6 骷髅 × 6 金币 = 全图 `36` 币；左地贴 `10` 币升中球、`12` 币升大球（共 `22` 币）。
  - 建仓棚：12 墙 × 3 砖 = 全图 `36` 砖（墙碎略微爆散，靠近拾取堆在背上）；右地贴 `8` 砖升 1 级（上限 `8→12`）、`12` 砖升 2 级（上限 `12→16`）。
- **防路过误扣验证**：满资源（12 金币、8 砖）连续高速穿过左右两块地贴但不停稳确认，实测 `padWalkBysWithoutSpend = 2`，金币保持 `12`、砖块保持 `8`、等级保持 `0`，零误扣。仅当英雄位于地贴内、水平速度 `< 0.75 m/s` 且收到确认键上升沿时才结算升级。
- **纯输入自动玩完整通关实测**（仅输出 `{ moveX, moveZ, confirm }`，无任何脚本改状态）：
  - 总耗时 `6080` ticks（`101.33` 秒），达成 `victory = true`。
  - 节奏节点实测：
    - `tick 1334`：救回第 1 名难民；`tick 1497`：演示路过投币地贴不误扣；`tick 1623`：停稳确认升中球（花 10 币）；`tick 1783`：停稳确认升 1 级仓棚（花 8 砖，上限 8→12）。
    - `tick 3652`：救回第 2 名难民；`tick 3787`：停稳确认升满大球（花 12 币，R=0.51m）；`tick 3922`：停稳确认升满 2 级仓棚（花 12 砖，上限 12→16）。
    - `tick 6080`：携带满级大球打通第三间并救回第 3 名难民，达成通关（破墙 `12/12`、碎家具 `7/7`、击杀骷髅 `6/6`、拾取金币 `36/36`、拾取砖块 `31`、救出难民 `3/3`）。
- **确定性重播验证**：使用留存的 `artifacts/gameplay_log.json`（`1640` 段 RLE 输入帧、`109` 条事件）从头重播，最终 `tick`、破墙、击杀、升球、建仓棚、难民救援与通关结果与原局完全一致（`replayExactMatch = true`）。

---

## 3. 尚未完成 / 需在真实桌面浏览器复核的项目

1. **真实桌面 GPU 浏览器目测与 9:16 视频成片**：
   - 受自动化执行环境的 macOS 沙箱 MachPort 限制，无法在后台拉起无头 Chromium，因此本轮未通过脚本离线落盘 `.webm` 视频文件，也未由人工在桌面显卡浏览器中实际目测画面构图、材质光照与手感。
   - 请评审者在桌面浏览器启动 `npm run dev` 后，直接点击右侧「开始 9:16 录屏」并开启「自动玩」或手玩，即可导出纯净 9:16 `.webm` 视频；操作日志已预先生成并留存于 `rift_alley_rescue/artifacts/gameplay_log.json`。
2. **美术资产占位**：
   - 按边界要求，英雄、骷髅、难民、仓棚、牌楼与街屋均使用精确比例的程序化几何构建，未引入任何外部或公司模型。
3. **本机打包与投放**：
   - 按要求未做任何出包投放或当作通过实拖处理，等待评审意见。

---

## 4. 关键文件路径

- 方案与计划：`/Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial/PLAN.md`
- 评审交付说明：`/Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial/REVIEW_HANDOFF.md`
- 独立实现目录：`/Users/zhaohaoyang/Documents/Codex/2026-11-27/006_gemini_codex_trial/rift_alley_rescue/`
  - 入口与页面：`index.html`、`src/main.ts`、`src/style.css`、`src/Controls.ts`
  - 核心配置与布局：`src/config.ts`、`src/game/Layout.ts`
  - Rapier 3D 物理引擎：`src/physics/PhysicsWorld.ts`
  - Three.js 场景与程序模型：`src/world/SceneBuilder.ts`、`src/world/Models.ts`、`src/world/Settlement.ts`、`src/world/Chain.ts`、`src/world/Art.ts`、`src/camera/FollowCamera.ts`
  - 双循环与核心系统：`src/game/GameEngine.ts`、`src/game/PadController.ts`、`src/game/RefugeeSystem.ts`、`src/game/AutoplayAgent.ts`、`src/game/InputLog.ts`
  - 已验证的完整通关操作日志：`rift_alley_rescue/artifacts/gameplay_log.json`

# INC_B_P01 v0.2.4 状态草稿

日期：2026-11-02（Asia/Shanghai）
阶段：display-only build

## 结果

- 目标包已由 `npm run build` 生成：`dist/INC_B_P01_v0.2.4.html`
- 包大小：`912043` bytes（小于 2 MiB）
- 包 SHA256：`3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D`
- `npm test`：`PASS`，failures `0`
- 本会话未写 `EXIT_incb024_build.flag`；由 runner 按约定写入。

## CONFIG 锁证明

- `src/config.ts` SHA256：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`
- 与任务锁定值一致；本轮未修改 `src/config.ts`，未改变 CONFIG 坐标、数量、血量、时间、区域、站点或相机基线数值。

## 三项显示改动

1. **S0 开局货车常驻**：`v12Boot()` 在建场后调用 `v12SetDeliveryVisible(true)`；货车继续使用 `CONFIG.incB.deliveryZone`，停靠位置数值未改。
2. **开场短 sweep**：启动时调用 `v12BeginOpeningSweep()`，显示层使用 2.0 秒路径扫过停靠货车与 `shortBelt_chuanSongDai`，最后平滑回到英雄；触摸摇杆按下调用 `v12SkipOpeningSweep()`，可立即跳过。
3. **订单/装货可读反馈**：`orderShown` 与每次 `autoLoad` 触发 `v12PulseDeliveryTruck(...)`；货车 pulse 环每帧更新；装货期间货车上方显示高对比 `📦 装货中 x/y` 标签，便于一眼识别箱子装载进度。

## 硬保持

- raid follow-cam 逻辑保留。
- `banditGrab` / `boxOffTruck` 扛箱三连链路保留。
- `⚠ 防守` 防守入口与计时 HUD 保留。
- 未修改 `tools/*.mjs`、runner、历史任务、旧包或外部发布内容；未 zip、未 bot 长跑、未拷贝到 box。

## 验证边界

`npm test` 覆盖构建产物、CONFIG identity、包大小/版本、外链与动态加载等静态门；本会话未执行截图 bot 或长时交互跑局。

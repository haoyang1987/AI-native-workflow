# STATUS · K2_002P01 v3.7 击退改包

- 阶段：改包、构建、自测与截图已完成；本阶段不交创意、不发卡、不上传、不提交、不发布。
- 执行机：BJQJPC-0853；工程：`C:\Users\Administrator\playable_k2\k2_phaser_v3_7`。
- 底座：v3.6.9.2；底座 CONFIG SHA256：`69BF31D887E9F8EE81B4D29BB4406D87F77A301ABB2537F20D6FB4BFC96EC190`。

## 产物

- 包：`dist\K2_002P01_v3.7.html`
- 包 SHA256：`690CDDE98426E3A992C39BB82A7B8F03C653AFBA25DFE214605C88EA55025F79`
- 包字节：`1909289`
- 版本串：`K2_002P01 v3.7 (CONFIG 60AD5D62)`；`main.ts`、`index.html`、`meta` 均一致；未发现完整旧版本串 `K2_002P01 v3.6.9.2`。
- 新 CONFIG：`src\config.ts`
- 新 CONFIG SHA256（全长）：`60AD5D62CC195D0172C614B6A8611C414773A8A3CECAB79A4064C4916B72F4A2`
- 新 CONFIG 字节：`8572`
- 新 CONFIG 与底座 SHA 不同；未覆盖旧包或旧工程。

## CONFIG 增量

仅新增顶层 `knockback`，值为：

```text
knockback: {
  dist: { grunt: 16, heavy: 8, boss: 0 },
  duration: 0.10,
  cooldown: 0.12,
  interruptAttack: false,
  flashWhite: 0.08,
  sources: ['soldier','mg','cannon']
}
```

`cfg_diff_k2002_v37.cjs` 结果：`pass=true`、`changed=[]`、`removed=[]`、仅新增 `knockback.*`；报告：`C:\Users\Administrator\k2_002_v3_7\cfg_diff_k2002_v37.json`。

## 实现要点

- `soldier`、`mg`、`cannon` 的伤害命中统一进入击退处理；英雄当前没有直伤调用，因此未把 `hero` 并入 sources。
- 方向使用“来源 → 怪”的归一化向量；grunt 16、heavy 8、boss 0。
- `duration=0.10` 用缓出位移，完成后清零；同怪 `cooldown=0.12` 内不叠加；位移带屏内夹断，避免被推飞出屏。
- `interruptAttack=false` 保留正在进行的攻击/DPS，只改变位置；未新增飘字或连续抖动。
- 命中反馈为 `flashWhite=0.08` 的白闪和 `hitAge<1/45` 的一帧压扁弹回。

## 硬门与运行自测

- `npm test`：通过（`tsc --noEmit`，退出码 0）。
- `npm run build`：通过（退出码 0，使用 `K2_OUT=K2_002P01_v3.7.html`）。
- 真实 `file://` 浏览器 smoke：通过，`boot/version/configHasKnockback/size/noPageErrors/noExternal/Phaser_CANVAS` 全部为真；画布 720×1280，2D Canvas，未创建 WebGL；运行时外链请求 0。
- 当前包运行时击退：`mg_fire` 命中状态出现 `knockT=0.017`、`knockMax=4`；士兵流程命中状态出现 `knockT=0.017`，约 0.15 秒后 `knockT=null` 恢复追击。
- 运行自测证据：`smoke_v3_7.json`；页面错误、控制台错误和外链请求数组均为空。

## 禁改自证

`cfg_diff` 已逐项验证移速、血量、波次、地贴、扩圈、金币、布局、`wall.y`、`fixedCam`、`vis.*`、射程、费用以及其它 CONFIG 均未改变；本轮未改美术资产或绘制层。

## 静音可读结论

当前真实流程截图能读出“贴怪命中 → 白闪/压扁 → 向来源反方向退开 → 继续追击”；现有三帧机枪连射证据显示为分段位移，未形成高频连续抖动。该结论只记录本地运行与截图证据，不替代后续创意硬门。

## 截图清单

以下截图均为真实 `file://` 流程，尺寸 720×1280：

- `shots_v3_7\K2_002P01_v3.7_soldier_live_before.png`：`?shot=3s`，t≈8.20，士兵贴怪、首次命中前。
- `shots_v3_7\K2_002P01_v3.7_soldier_live_hit.png`：同流程 t≈8.41，士兵命中、`knockT=0.017`、白闪与压扁可见。
- `shots_v3_7\K2_002P01_v3.7_soldier_live_after.png`：同流程 t≈8.56，击退结束后恢复追击。
- `shots_v3_7\K2_002P01_v3.7_mg_live_probe.png`：`?shot=mg_fire`，t≈5.12，机枪命中、`knockT=0.017`。
- `shots_v3_7\K2_002P01_v3.7_mg_push_1.png`、`_mg_push_2.png`、`_mg_push_3.png`：既有真实机枪三次分段推移组；`shots_log.json` 的 `mgGroupedHits=true`，事件 t≈5.05/5.24/5.50。
- `shots_v3_7\shots_log.json`：截图计数、状态、页面错误与外链检查记录。

完成时间：2026-11-02 08:34:24 +08:00
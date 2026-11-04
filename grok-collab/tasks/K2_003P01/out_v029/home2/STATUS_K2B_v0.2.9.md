# K2_003P01_K2B v0.2.9 状态

## 版本与产物

- 版本：K2_003P01_K2B v0.2.9。
- dist：`dist\K2_003P01_K2B_v0.2.9.html`，922501 字节。
- dist SHA256：`88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1`。
- CONFIG：`src\config.ts`。
- CONFIG SHA256：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`。

## 本轮变更

- `tools\test_v12.mjs` 仅涉及版本字符串：6 处 `v0.2.6` 替换为 `v0.2.9`；当前文件 SHA256 为 `2E769890D4D10378ED1A8D0B1554CDECD880E71148366AF55B587DFEA7974F61`。
- 本会话开始核对时该文件已经处于上述目标 SHA，因此没有重复写入；未修改断言、换行、`src\**`、`tools_k2b_v029\**` 或其他锁定范围。

## npm test

- 执行：`npm test`（本轮仅执行一次）。
- 结果：退出码 0，测试脚本报告 `status: PASS`、`failures: 0`。
- 构建输出再次核对为 922501 字节，dist SHA 与上方锁定值一致；CONFIG SHA 与上方锁定值一致。

## 上一轮 runner 结果，本轮 runner 硬门重跑后以 EXIT 为准

- shots：33/33，PASS。
- acc_new：33/33，PASS。
- bot：guard 5/5、cutter 5/5，PASS。
- acc_base：上一轮摘要为 37/40（3 个旧包缺失）；`preflight_acc_base_home2.json` 记录恢复后的 41/41，PASS。
- CTA：`cta_slow` 为已知 gap（guard 平均 179.7s、cutter 平均 182.6s）；仅记录 gap，本轮未调数值。
- 本会话未运行 runner 硬门；最终门禁结论以 runner 的 EXIT 为准，不在此处虚构最终 PASS。

## 事实

- `npm test` 本轮退出码为 0。
- dist、CONFIG、`tools\test_v12.mjs` 的 SHA 与本阶段要求一致。
- 未改游戏代码；本阶段只涉及测试脚本版本字符串状态核对。

## 假设

- `preflight_acc_base_home2.json` 是本轮 runner 启动前提供的恢复后 acc_base 证据；最终硬门仍由 runner EXIT 判定。
- runner 将使用当前已核对的 dist，不需要本会话重复运行 shots、acc 或 bot。

## 待验证

- runner 完成后的最终 EXIT/hard gate 状态。
- `cta_slow` 后端速度 gap 是否在后续阶段改善；本阶段不处理。
## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）

| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |
|---|---|---|---|---|---|---|
| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | 197.64 | 195.08 | - | - |
| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | 212.97 | 204.81 | - | - |
| v0.2.4 对照（同脚本） | PC | 1 | 180.2 | 181.0 | 0.7 | 0.7 |
| v0.2.9 本包 | PC | 1 | 179.3 | 181.1 | 1.0 | 1.1 |

【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。
【推断】v0.2.4 同包 PAR=1 两线均值 180.6s，对比 box PAR=3 的 208.9s 与 v0.2.2 的 196.4s：介于两者之间 → 并发与显示时长可能都有贡献（待验证）。
【推断】v0.2.9 与 v0.2.4 同机同 PAR 差值：guard -0.8s，cutter 0.1s（显示层改动对 CTA 的影响）。

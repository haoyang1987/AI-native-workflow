# INC_B_P01 v0.2 规则补全布局示意图

本轮只出图，不改包、不交新包。复用了 ref_shots 中的真实 540x960 截图作为底图，统一输出 720x1280；四格图每格 360x640。中文字体为 C:\Windows\Fonts\msyh.ttc，底图压暗约 30% 后叠加标注。

原包只读参考路径 C:\Users\Administrator\incb_p01_v0_1_3\ 在本机不存在，无法安全建立工作副本并运行 shots_v013.mjs 做真实 THREE 相机 project。本轮已记录该尝试结果，使用任务给定的 near/far 线性映射：全局图使用 far，近景四格使用 near；图上角注“位置为线性推算，误差约 ±60px”，layout_manifest.json 逐点记录 world→screen、method=linear 与底图来源。

本轮相对 r1 的改动：
- 全局图拆成单点小标签和引线，移除覆盖地图中央的两个大黑框；两个投币地贴都画出绿框本体和“雇护卫 $100 / 升车队 $100”。
- 所有 emoji 改为普通文字或自绘图形，订单 HUD 使用“箱 1/4”。
- raid 和 loop 四格补齐 (a)~(d) 标题与右上时间角标；(a) 劫匪箭头从屏幕右边缘水平指向车辆；(c)(d) 逃跑线文字完整显示。
- loop (c) 左右两半分别写清雇护卫与升车队效果，护卫改为黄色小人；(d) 标出“新商路”分叉和“范围环 1.0→1.35”。

需要产品注意：
- 近景线性映射下劫匪出生点与 z=-9.6 逃跑线在屏幕右侧或屏外，图中用右边缘箭头/红虚线表示。
- u_fleet (21.5,-8.2) 在近景中贴近右侧边缘；请确认不压到围栏 x≈29.3 段或顾客离场路径。
- roadEnd/cashFly (58.0,0.7) 的近景 y 坐标会落在画布底部外侧，现金飞回在闭环图中用虚线箭头示意。
- 全局线性映射的范围环中心相对 R1 实际环中心约有 62px 视觉偏差，属于示意图误差。

## 输出 SHA256

- out/INC_B_P01_v0.2_layout_global.png：f9044a46c0ae9cf8196245dcb8fa8f2898c4662a4afe76e2a086c0373a6bd09d
- out/INC_B_P01_v0.2_beat_raid.png：711389535647617591edefc7068d21ee0c166ae30937c78b1dbae9ed5bb0ca5c
- out/INC_B_P01_v0.2_beat_loop.png：c8da5435f5d3ffc455b0d51bf094cbc51c3c3b3a1cd88db382221f0af1dea982

原包 ref/INC_B_P01_v0.1.3.html SHA256：044CCF9B3C38DF32815F6895BCDF99E8D090F3182591D7D3F5D86FBA3129CA2D。

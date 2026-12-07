# BRIEF 补记 · COLOR_R1 第 1 段改走 Seedance 2.5 编辑锁源

日期：2026-12-05 Asia/Shanghai  
授权：承接 2026-11-30 t1599s7391「可以开上色」；本补记是 Jarvis 对画幅写法的路由变更，**不改交付门、不解冻 CONFIG**。

## Jarvis 决定

采用 `RATIO_STRATEGY_20261205.md` 的 R1：第 1 段改用 Seedance 2.5 视频编辑锁源，交付仍须 720×900（4:5）或同比例更高清晰度，尽量 30fps。

不要再发 `any2video` + `ultra-seedance-2-omni` + 字面 `aspect_ratio=4:5`。不要把 `adaptive` 当首选。不要放宽为 3:4，不要裁切或拼接已否决片。

原 BRIEF 第 6 点里的「9:16」与 720×900 不一致，以 4:5 / 720×900（或同比例更高）为准。

## 提交写法（待 Mac 可在不叫醒浩洋的情况下再交）

- 机台仍只限 Mac + 已登录 Ignis CLI；不用公司 PC、不用家里电脑。
- `model=seedance-2-5`（或平台返回的 `ultra-seedance-2-5-omni` 编辑入口）
- `duration=-1`（跟随源时长）
- **不传** `aspect_ratio` / `width` / `height`
- 以 4:5 底片第 1 段为唯一编辑母版；file_ids 顺序保持 `[tQBD6Q.mp4, 8RKBLo.png, GKOIy2.png, tAPVHj.png]`
- 未提交草稿：`color_r1/logs/DRAFT_ask_seg01_seedance25_edit_lock_source_20261205.json`
- 核收：成片须为 4:5（720×900 或同比更高）。若实出 3:4/9:16 → FAIL，不裁、不拼、不开后三段，不新开 COLOR_R2。
- 过程不发给浩洋。FAIL/ASK 交回 Jarvis，不要自行再开下一轮。

## 策略与锁

- 策略：`color_r1/logs/RATIO_STRATEGY_20261205.md`
- 盒锁已改记 FAIL/ASK（拒 4:5），提交前再按派活规则上新锁。

# INC_B_VID01 BRIEF（Inc-B 商路订单+中段被截）
提炼自 TASK.md（2026-10-31 10:31），冲突以 TASK.md 为准

## 1. 目标
开局即见停靠货车（S0 常驻 + 短扫镜 + 装货脉冲）；不动 CONFIG；保留 v0.2.3 劫车跟镜/扛箱/⚠防守。静音 E0/E1/E2 + 回归 V1–V3。

## 2. 当前版本
- 版本：**INC_B_P01 v0.2.4**（显示层：开局见货车；底座 v0.2.3；CONFIG 锁死 C8ACDEC0…）
- 详见：`BRIEF_INC_B_v0.2.4.md`（上一版 `BRIEF_INC_B_v0.2.3.md` 保留）
- 底座包：`/workspace/playable/wos1/INC_B_P01_v0.2.3.html` SHA `BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`（906454B）
- CONFIG 锁：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`
- 规格：`/workspace/playable/wos1/inc_b_v0_2/INC_B_P01_v0.2_rules_spec.html`（`6d2523e9…`）
- PC 工程（启机时）：`C:\Users\Administrator\playable_k2\inc_b_v0_2_4\`（自 v0.2.3 复制）
- runner（启机时）：`C:\Users\Administrator\inc_b_v0_2_4\`
- 目标包：`dist\INC_B_P01_v0.2.4.html` → 同步 box `/workspace/playable/wos1/INC_B_P01_v0.2.4.html`

## 3. 冻结与禁改
- Jarvis 2026-11-01 18:01 拍板：v0.2.4 纯显示层（开局见货车）；**CONFIG 锁死 C8ACDEC0… 禁止改值**
- 不动 portions / revealAfter / raid·defense·shop·cta 数值；不回退 v0.2.3 跟镜+扛箱+⚠防守
- 不摆块、不做视频/灰模；不改 K2；不真实上传/发布
- 纯表现参数留代码常量（Jarvis 定）

## 4. 硬门与验收
- acc / `npm test` 全 PASS；单文件、外链 0、≤2MB 档写明；包 SHA ≠ v0.2.1、≠ 预构建
- bot EXIT 硬门 PASS（runner 一次跑完写 EXIT）；显示层需胜率回归对照时按 BRIEF
- 创意静音门（本版）：跟镜→截车三连拍→短防入口可读；过后再报 Jarvis 发卡
- STATUS 中文 UTF-8；每个 PASS 挂本轮证据路径

## 5. 浩洋最新原话（仍生效）
- 2026-11-01 17:58 实拖 v0.2.3：「这个我在第一轮还是没看到货车相关的内容啊」
- 2026-10-31 10:23 实拖 v0.2.1：「劫车的部分还是完全没有体验到」（v0.2.3 已补显示）
- 2026-10-31 10:31：批 Inc-B v0.2.2 **A+B1**（已落地；CONFIG 现锁 C8ACDEC0…）

## 6. 当前一步 / 下一步
- 底座 v0.2.3 硬门+创意静音已过；浩洋 11-01 17:58 实拖不过（首轮未见货车）→ 开 v0.2.4 显示层
- ~~**当前一步（2026-11-01 18:05 Asia/Shanghai）**：**已排队等 K2 释机**；BRIEF=`BRIEF_INC_B_v0.2.4.md`；未上 INC 锁、未启 runner
  - 挡机：`K2_002P01/RUNNING.lock` session=`k2002_v37_build`；PC 另有 KOA 走廊 Codex 活着
- 下一步（释机后）：上锁 `incb024_build` → 复制工程 → 启 runner → EXIT → 硬门 → 父端交创意静音；本岗不交创意/不发卡/不发群~~
- **【作废 2026-11-03 19:00 Jarvis 定】Inc-B v0.2.4 补跑（guard 到 CTA）不跑**：v0.2.4 实拖没过，已由 v0.2.5 取代；不上 `incb024_build` 锁、不启 runner。现行见 `BRIEF_INC_B_v0.2.5.md`。


## 7. 本版改动清单（v0.2.4 显示层三点）
1. S0 即 `v12SetDeliveryVisible(true)`；车停 deliveryZone idle
2. 开场短扫镜 1.5–2.5s 扫过停靠货车/商路带再缓回英雄（点摇杆可跳过）
3. orderShown/装货时货车脉冲高亮；装货店外上箱可读
（v0.2.2 A+B1 / v0.2.3 扛箱+⚠防守已落地，本版不得回退）

## 8. 已知软注
- 商店段 HUD 偶见 ✕ 0/4 不挡门
- 短防压力弱本版不动
- v0.2.1 到 CTA ~126–130s；本版以 ≤45s 见截车为主目标

## 9. 需要时查 TASK.md
- 「2026-10-31 10:31 浩洋批｜v0.2.2 选 A+B1」
- 「2026-10-31 10:24 创意改法｜开 v0.2.2」
- 「2026-10-29 产品｜v0.2 规则补全」§不动项（除本次 portions）

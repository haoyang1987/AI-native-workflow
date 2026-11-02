# TASK_CODEX_v0_2_4 — INC_B_P01 v0.2.4 改包（显示层：开局见货车；本会话唯一阶段）

> 写于 2026-11-02 Asia/Shanghai。Web 执行端。工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_4\`（自 v0.2.3 robocopy）。runner：`C:\Users\Administrator\inc_b_v0_2_4\`。
> 授权：浩洋实拖不过（开局不见货车）→ Jarvis/父端开 v0.2.4 显示层修；**CONFIG 锁死不变**。本会话只做改包→构建→EXIT_incb024_build；**不做 bot 长跑、不 zip、不拷 box**。

## 0. 授权与基线

- 基线包 SHA：`BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`（v0.2.3，906454B）
- **CONFIG 锁**：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E` — 结束时必须 **仍等于** 此 SHA
- 目标包：`dist\INC_B_P01_v0.2.4.html`（tools 已由 Web 改好输出名/版本串）
- 只读：本 TASK_CODEX + `RULES_AGENTS_S6.md` + `prompt_incb024.txt`；不读 TASK.md 全文

## 1. 浩洋实拖不过（必须修）

- 2026-11-01 17:58：「这个我在第一轮还是没看到货车相关的内容啊」
- 假设：货车默认 visible=false，至 orderShown 才显；厨环镜头下车易出画

## 2. 改动清单（只做显示层，**不进 CONFIG**）

1. **开局常驻停靠货车**：S0 即 `v12SetDeliveryVisible(true)`；车停 `deliveryZone` idle（坐标仍走 CONFIG，不改数值）。
2. **开场短扫镜 1.5–2.5s**：扫过停靠货车/商路带再缓回英雄；点摇杆可跳过。
3. **orderShown/装货脉冲**：货车脉冲高亮；装货时店外上箱一眼可读。

## 3. 必须保留（不得回退 v0.2.3 软门）

- 劫车跟镜 + 扛箱三连拍（banditGrab / boxOffTruck）+ 「⚠ 防守」入口
- 不动：raid/defense/跟镜/扛箱/⚠防守 已过部分

## 4. 禁改项

- **禁止改** `src\config.ts` 任何字节（含 portions / revealAfter / raid·defense·shop·cta 等一切数值）
- 禁止改 tools\*.mjs、refs_*、docs、_keep_*、_cand_*、本任务书、runner 脚本
- 禁止碰其它工程（含 `inc_b_v0_2_3` / `_2_2` / `_2_1` / `_2`）与其它 runner
- 禁止 commit/推远程/上传发布；禁止 zip/bot 长跑/拷 box；禁止覆盖旧包

## 5. 本会话流程

1. 实现 §2 显示层三点
2. `npm run build` → `dist\INC_B_P01_v0.2.4.html`
3. `npm test` 必须 PASS
4. 写 `STATUS_INC_B_P01_v0.2.4.md` 草稿（简体中文 UTF-8）：CONFIG SHA 未变证明、三点改动、保留 V1–V3 说明
5. 退出；**不要**自写 EXIT（runner 写 `EXIT_incb024_build.flag`）

## 6. 停止条件

- 发现必须改 CONFIG → **停**，STATUS 写「待浩洋批」，勿偷改
- 满载由 runner 同档重试；本会话不做截图 bot / 创意静音 / 发卡

## 7. 硬门（runner GATE）

- npm test PASS；包存在、≤2MB、版本串 `INC_B_P01 v0.2.4`、外链 0、嵌入 CONFIG SHA 与文件一致
- 包 SHA ≠ BBB39D9A…、≠ 预构建、≠ 旧版包
- CONFIG SHA **==** C8ACDEC0…；cfg identity diff PASS

# 评审尝试说明：Gemini Neon 评审业务总控工作台拆分改版 · 2026-12-11

整理时间：2026-12-11 19:37 再打包时（Asia/Shanghai）。

## 结论

**Gemini Neon 没有产出评审原文。** 包内没有 `GEMINI_NEON_REVIEW.md`。线上拆分版没有因为评审而改动。

## 评审要求

- 浩洋 18:30：「改完之后放到orca上用Gemini neon 最高档再评审一下样式和架构，包括数据」。
- 评审只出意见，不按评审改线上。评审委托原文见同目录 `REVIEW_BRIEF.md`。

## 档位

- Orca 模型目录列出 `gemini-4-neon` 的 efforts 含 xhigh。
- 实际用 xhigh 启动被拒绝，返回：`Agent antigravity model gemini-4-neon does not support effort xhigh.`
- 实际可启动的档位是 High，后续尝试都用 `--model gemini-4-neon --effort high`，终端抬头显示「Gemini 4 Neon (High)」。

## 账号

- 使用个人账号 zhaohaoyang1987@gmail.com 。

## 失败原文

每次尝试都在资格校验处停下：

```
⚠ Eligibility Check
Eligibility check failed: Your current account is not eligible for Antigravity, because it is not currently available in your location.
```

## 各次尝试

1. **18:41 前后（Mac Orca）**：改版副本已放到评审目录（Mac 镜像 `/Users/zhaohaoyang/orca-reviews/total-workbench-review-20261211/`，公司 PC `D:\orca\total-workbench-review-20261211\`）。Mac Orca 用上述个人账号拉起 Gemini 4 Neon (High)，评审委托发出后即资格校验失败。当时公司 PC 侧 Antigravity 账号为未登录状态。详见同目录 `GEMINI_NEON_REVIEW_STATUS_1841.md`（当时的状态记录，只覆盖到 18:42）。
2. **19:07 之后（公司 PC）**：浩洋 19:07 说「我在PC上改了网络代理，再试试」。
3. **19:17 之后（公司 PC，Clash 改新加坡）**：浩洋 19:17 说「用clash的规则把orca和antigravity的线路改到新加坡节点试试」。
   - 公司 PC 后来已登录该个人账号。
   - Clash 进程规则把 `Orca.exe`、`orca-sidecar.exe`、`orca-terminal-host.exe`、`agy.exe` 指到新加坡组，当前节点「新加坡-PRO-SG1-流量倍率:1」。
   - 连接核对：`agy.exe` 访问 daily-cloudcode-pa.googleapis.com、aicode.googleapis.com 走该新加坡节点；`Orca.exe` 也有连接走新加坡。
   - 改完后新开一个 Neon High 会话，仍然资格校验失败。
4. **19:26（Mac 再测）**：浩洋 19:26 问「Mac上能用么」。
   - Mac 直连出口：Cloudflare loc=US。
   - `agy --model gemini-4-neon --effort high` 仍返回同一资格失败。
   - Mac 上 Clash Verge 装着但没在运行。没有改 Mac 代理。

## 当前状态

- 没有 `GEMINI_NEON_REVIEW.md`，没有任何 Gemini Neon 评审意见。
- 线上拆分版（index SHA-256 `aa0a074b…2b0e`，server SHA-256 `3c1f5f16…d98a`）未因评审改动。
- 没有换其他模型冒充 Neon 最高档。

本说明不含任何 Clash secret、令牌或密钥。

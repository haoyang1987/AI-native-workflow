# Codex 预存重置卡 / 额度过期核对

核对时间：2026-12-02 17:59 Asia/Shanghai  
原则：只读查询，未改登录，未开新会话，未执行 `/usage` 兑换，未消费额度。

## 结论（先看这里）

**未能从本机只读缓存得到「当前还剩几张预存重置卡、每张何时到期」的活数据，不能猜，也不能把旧缓存写成当前余额。**

用户说「Codex 还有马上要过期的重置卡」，与 OpenAI 官方所说的预存重置次数（banked reset，俗称重置卡）相符：这是可留待手动使用的一次性用量刷新，到期未用即作废且不补发。官方说明见 [Codex 重置的运作方式](https://help.openai.com/zh-hans-cn/articles/20001498-how-resets-work-in-codex)（页面显示约 15 小时内有更新）。

要看到当前张数和到期时间，只能打开账户用量页（或在 CLI 会话里用 `/usage` 查看、且不要点兑换）。本次为避免开新会话、误兑重置或消耗额度，没有走这两条会动手的路径。

## 已核实的登录与档位环境

| 机器 | 登录 | 本地 CLI | 说明 |
|---|---|---|---|
| 浩洋 Mac（HaoyangMacBook Pro） | `codex login status`：Logged in using ChatGPT | `~/.local/bin/codex` 为 npm 包装，`--version` 报 `codex-cli 0.169.0`；`~/.codex/models_cache.json` 的 `client_version` 为 `0.171.0`（缓存 mtime 2026-12-02 17:53:35 Asia/Shanghai） | 桌面应用存在 `ChatGPT.app` / Codex 相关应用。模型清单缓存里可见 `gpt-6.2-astra`、`gpt-6.2-sol` 等，**这只证明模型名单能取到，不代表额度或重置卡余额** |
| 公司 PC（BJQJPC-0853） | 同上：Logged in using ChatGPT | `C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\05cc0fd428644ef6\codex.exe`，`--version` 报 `codex-cli 0.171.0-alpha.13.2` | 该机 `Documents\Codex\bin` 下当前没有可执行的 `codex.exe`；实际可用的是上述 OpenAI 安装目录及 `~\.codex\.sandbox-bin\codex.exe`（版本同为 0.171.0-alpha.13.2）。PATH 里虽有 `Documents\Codex\bin`，直接打 `codex` 会找不到命令，派活时须用完整路径 |

两机都已登录 ChatGPT，账号侧缓存能对上同一 ChatGPT 用户/工作区标识；**登录成功 ≠ 已读到重置卡余额**。

当前这一步的 CLI 没有独立的 `codex usage` 子命令；官方入口是：桌面应用「设置 > 用量与账单」，网页「用量设置」，或在 CLI 交互会话中输入 `/usage`。第三方说明还提到 `/status` 可看用量，但本机 `codex --help` 未列出 usage/status 查询子命令，故未试用，以免意外进入交互会话。

## 本地缓存里能看到什么、不能看成什么

只读查看了两机 `~/.codex/.codex-global-state.sqlite` 中与用量/重置相关的键，以及 Mac 上 models 缓存。没有读取 `auth.json`，也没有用凭据去打账户接口。

1. **Mac 键 `codex-rate-limit-reset-history`**  
   两条历史事件，时间换算为 Asia/Shanghai：
   - 2026-09-16 13:56:43
   - 2026-09-16 14:39:40  
   这是约两个半月前的重置相关记录，字段只有发生时间与会话标识，**没有「仍可用 / 到期日 / 剩余张数」**。按官方说明，历史里的「已收到」也不等于当前仍可用。不能据此推断现在还有没有卡、何时过期。

2. **Mac 键 `gift-credits-home-beacon-state`**  
   仅有界面提示状态：上次展示 2026-09-03 15:46:16 Asia/Shanghai，展示次数 2。这是礼物积分/提示灯，不是重置卡余额。

3. **`sidebar-usage-snapshot-attempts-v1`**  
   Mac 记录到 2026-12-02 曾尝试拉过 Codex 用量侧栏快照；公司 PC 侧同键停在 2026-11-30。键里只有「尝试过」，**没有快照正文（剩余百分比、重置卡张数或到期日）**。

4. **公司 PC 的全局状态里没有 `codex-rate-limit-reset-history` 或礼物积分灯键。** 因此 PC 侧比 Mac 更缺历史线索，同样没有当前余额。

5. 未在只读缓存中找到可引用的「当前 5 小时 / 每周 / 每月额度剩余百分比」或「下次常规恢复时间」。models 缓存只有模型名单与上下文窗口，没有额度字段。

## 缺口与建议（给制作线，不自动兑换）

- **缺口**：当前还剩几张预存重置卡、每张到期日（含时区）、覆盖的是哪些额度、现在 5 小时/周额度还剩多少——这些必须从用量页或 `/usage` 的只读查看结果里抄下来，本地缓存补不上。
- 建议由浩洋或制作线在派 Codex 6.2 astra ultra 之前，在 ChatGPT / Codex 桌面应用打开「设置 > 用量与账单」，或打开网页用量设置，抄下：可用重置次数、每张到期时间、当前主额度剩余。不要在额度仍高于 80% 时兑换（官方：覆盖额度都剩 80% 及以上时会提示「目前无需重置」，卡会继续留着直到用掉或过期）。若确认有即将过期的卡，且对应额度已低于 80%，再在开技术方案或实现会话前手动兑换；本次未代为兑换。
- 不要为了「查一下」就让助手自动使用重置；如需以后仅手动使用，可在桌面应用中关闭「允许助手使用重置」。
- 派 6.2 astra ultra 时优先公司 PC，与既定试玩 demo 工作流一致。公司 PC 上请用上面的完整可执行文件路径启动，不要假设 `codex` 已在默认 PATH。

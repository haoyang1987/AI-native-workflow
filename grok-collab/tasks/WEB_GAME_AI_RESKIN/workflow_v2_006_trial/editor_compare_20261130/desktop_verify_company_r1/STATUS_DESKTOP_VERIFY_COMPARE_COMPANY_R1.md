# 006 编辑器对照包 · 公司 PC 桌面核验 r1

- 时间：2026-11-30 17:06–17:08 Asia/Shanghai（UTC+8）
- 机器：公司 PC BJQJPC-0853（WIN-GBFB1H6D049），machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`。未用家里电脑，未改到 Mac，未开 Codex，未解锁 LogonUI，未轮询。
- 对照包文件名：`006_editor_compare_playable.zip`
- 对照包 SHA256（必须）：`69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5`
- 大小：11,160,974 字节
- 17:08:24 只读复算：工作副本与官方 zip 仍均为上述 SHA 与字节数，未改写、未删除。未使用 EFFECT_3 `08b70208…`、盒上 Mac 另包 `351a1a2d…`、`de60ea68…`、`fedc7782…`。
- 工作目录：`C:\Users\Administrator\Documents\Codex\2026-11-30\006_editor_compare`
- 本轮只走工作副本 + 临时回环：`python -B serve.py --port 18176`（无 `--open`）。未用 8606，未用 18066。未改启动器，未写入官方 zip，未改 CONFIG。
- 盒上证据只写：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/editor_compare_20261130/desktop_verify_company_r1/`。未写入 `implement_v1_3_effect_3/`，未覆盖 `STATUS_EDITOR_COMPARE.md`、LEVEL_PLAN、GAPS、官方 zip、`evidence_from_pc.tar`、`_mac_repack_src`。

## PLAY_RESULT=NOT_RUN

本轮不是桌面鼠标实拖，也不是本轮验收用的 CDP 探针收口。公司 PC 上 `capture_r1/PLAY_RESULT.txt` 为 `NOT_RUN`，`SEQUENCE_RESULT.txt` 为 `NOT_RUN_SCREENSAVER`。

停手原因（2026-11-30 17:06:00 Asia/Shanghai）：

- `SPI_GETSCREENSAVERRUNNING=1`
- `OpenInputDesktop` 名称=`Screen-saver`（本 token 线程桌面仍为 `Default`）
- `LogonUI=0`（不是锁屏 LogonUI，但屏保已接管输入桌面）
- `GetForegroundWindow=0`
- 按预检规则：真实桌面已被屏保覆盖、窗口对用户不可见时立刻停。没有硬抢，没有解锁，没有关闭或点掉屏保，没有轮询等待屏保结束。

16:57 Asia/Shanghai 预检当时查了 `LogonUI=0`、未见全屏游戏、主屏仍是 Grok Bot 对话窗（hwnd 262426），并据此启动了对照包工作副本回环与独立 profile 核验 Chrome。该预检未查 `SPI_GETSCREENSAVERRUNNING`。17:04:55 输入探针已确认输入桌面为 `Screen-saver`；`SetCursorPos` 失败（光标仍 0,0）、`SendInput` 返回 0 / `lastError=5`（ACCESS_DENIED）、`SetForegroundWindow=False`。17:06 复核屏保仍在运行。因此不能把当时的核验窗当作「已解锁真实桌面上用户可见」，不能做桌面鼠标实拖，也不把 CDP 截图或 PrintWindow 当验收证据。

本 token 无法 SendInput、无法真实桌面鼠标。未启动一次性 /IT 计划任务去点屏保或注入鼠标（避免硬抢或变相解锁）。

## 停手时画面（描述，不作验收）

- 本轮核验 Chrome 标题「裂巷救援 · 群岛工坊 - Google Chrome」，已最大化铺主屏（rect −8,−8,2568,1400，zoomed=True，hwnd 24970990）。这是本轮用对照包工作副本在 18176 上打开的核验窗，不是浩洋本人在 8606 上实拖 006，也未见其他对照包游戏窗占用 8606。
- 启动后页面 `Page.captureScreenshot`（`01_cdp_after_launch.png`，约 17:00）显示「裂巷救援」9:16 竖屏游玩画面加右侧说明栏（目标文案含「砸开牌楼后的裂墙」），红格角色在场地内，左下摇杆、右下甩链键可见。这是 CDP 页面截图，不是桌面鼠标实拖证据，也不能证明屏保覆盖下用户看得见该窗。
- Grok Bot 窗仍在（hwnd 262426，rect 1273,0,2567,1399）。PrintWindow 仍是与 Jarvis 的对话，不是游戏。该 PrintWindow 同样不能证明用户当时看得见。
- 「设置」残留窗仍在；飞书、战网、用户 Chrome（含最小化的《魔兽世界无限》攻略页，不是正在运行的全屏游戏）、Gemini、NewBeeBox、ChatGPT 均最小化。
- 任务栏 PrintWindow 时钟为 17:06，2026/11/30。PrintWindow / CDP 静帧在屏保下不能当实拖证据。

## 三条验收（必须用原话；本轮均为无法判断）

1. 转圈时角色身体要跟着动，不能只有铁链在甩。一眼能看出是人在带链转；只靠手臂、躯干不转不算过。转圈不得挤到左侧长凳。——**无法判断**。未做桌面鼠标实拖，也未在用户可见桌面上做本轮验收探针。不设转角度数门；不以「完整链弧 / 绕身一周才算过」为门。冻结布局没有「左侧长凳」独立 ID，本包用 `A-table`（−2.10，−5.30 m）作对照物，这是推定，本轮无新的用户可见画面可对历史镜头。
2. 握把发力甩开，有份量。——**无法判断**。
3. 沿用已批双门砸开 B-front（Z=−9.00 m，南面 −8.79 m），并从同一破口进房。K2_SKIN 全程可见。砸墙速度门 4 m/s、冲量门 1.15 Ns 不得默改。目标墙不是牌楼口 A-front。——**无法判断**。本轮未改 CONFIG、未改启动器、未改官方 zip，双门未被本轮默改，但也没有可见的砸墙与进房过程可判。

## 与 EFFECT_3 的对照

- 16:45 那轮 EFFECT_3 证据全部保留在 `implement_v1_3_effect_3/desktop_verify_company_r1/`，本轮未改写、未删除、未把新 STATUS 覆盖进去。下午 STATUS `aff81745…` 与上午 sidecar `.1040_lock` `587a4a17…` 未动。
- 按 Jarvis 已核口径：那轮机位文件 `from_pc/capture_r1_1645/stills/PLAY_RESULT.txt` 仍是 `NOT_RUN`，`SEQUENCE_RESULT.txt` 才是 `SEQUENCE_OK`。那是 CDP CSS 坐标探针（多数 inputPath=cdp_mouse_left，绕圈两步是 none），录屏来自 `Page.captureScreenshot`，不是人在桌面用鼠标实拖。探针跑完 ≠ 手拖收口。本文件不改写那份已核 STATUS，也不把任何一轮写成 `PLAY_RESULT=RAN` 的手拖收口，也不把验收条目标成已手拖打满。
- 本轮对照包未取得三条验收的用户可见桌面结论，不能与 EFFECT_3 做同场景成立/不成立对照。不得把 EFFECT_3 官方 EXIT=PASS、离屏片段或 16:45 那轮写成对照包已实拖。

## 输入路径说明

本轮停在屏保门，没有验收操作。本 token 仍无法 SendInput。若以后在已解锁、无屏保、用户可见的窗口里继续核验同一对照包：优先桌面鼠标实拖；若仍无法真实桌面鼠标，必须如实写「CDP 探针」，`PLAY_RESULT` 不得写成手拖 RAN。

## 要改的点

1. 下一轮预检必须查 `SPI_GETSCREENSAVERRUNNING` 与输入桌面名称，不能只看 `LogonUI=0`。屏保运行即停，不要硬抢。
2. 等屏保结束、桌面重新对用户可见后，再在公司 PC 上对同一官方对照包（SHA `69445d92…`，11,160,974 字节）做核验；优先桌面鼠标实拖。
3. 不要把启动后的 CDP 截图或 PrintWindow 当作实拖或三条验收结论。
4. 对照包验收只写上述三条原话，不要套 EFFECT_3 的四点表。

## 清理

17:08:19–17:08:24 Asia/Shanghai 已关闭本轮核验 Chrome（独立 profile `chrome_profile_compare_r1`，主进程 63880）与 18176 回环（python 64472，`serve.py --port 18176`）。18176 已不通。未动用户窗口：Grok Bot（pid 20436）、飞书（pid 11556）、战网（pid 38484）及用户 Chrome。未创建需删除的一次性计划任务。一律未删文件。未改 CONFIG，未改共享 TASK，未 resume 禁名单，未 resume `01a22b44`，未给浩洋发消息，未空试 AdClaw，未碰 007 目录。

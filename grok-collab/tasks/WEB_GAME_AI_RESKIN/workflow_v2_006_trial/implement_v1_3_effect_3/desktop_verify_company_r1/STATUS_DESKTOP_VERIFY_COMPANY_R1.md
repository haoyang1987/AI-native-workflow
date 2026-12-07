# STATUS_DESKTOP_VERIFY_COMPANY_R1

时间均为 Asia/Shanghai（UTC+8）。
用词：障碍物一律「左侧长凳」（凳=U+51F3）。验收原话：转圈时角色身体要跟着动，不能只有铁链在甩（甩=U+7529）；转圈不得挤到左侧长凳。冻结布局无「左侧长凳」独立 ID，本包用 A-table（−2.10，−5.30 m）作对照物。

## 结论

- 机位：公司 PC `WIN-GBFB1H6D049`（仅此台）。未改包，未写官方 zip，只用工作副本 + 临时回环。
- `PLAY_RESULT=RAN`。四点探针 15/15 均派出并在画面内落下 pointerdown。`PLAY_RESULT=RAN` 不等于四点打满。
- 本轮四点（只认本轮实拖画面，不把离线链弧写成已手拖打满）：
  - 点 1 **不成立**：摇杆绕圈时身体有转向，并非只有铁链在甩；但人从内院中央走到并挤在左侧长凳上（对照物 A-table，−2.10，−5.30 m）。见 `07_spin_before.png` / `07_spin_mid.png` / `07_spin_after.png`。画布运动 33.123%（r10 同位置绕圈为 5.357%，本轮位移更大）。点 1 是本轮收口，此项失败即点 1 不能判过。
  - 点 2 **成立**：牌坊处可见挥链（`04_swing_paifang_mid.png`），随后向北走进内院（`05a_walk3_after.png`，运动 50.978%）。未回退。
  - 点 3 **成立**：目标墙是 `B-front` 不是 `A-front`。砸墙前向北顶墙几乎不动（`05b_walk4_after.png`，运动 0.576%）；smash1/smash2 后同一路线向北走进女子/骷髅房（`10_breach_walk_after.png` / `11_room_nudge_after.png`，破墙后向北运动 51.423%）。未回退。
  - 点 4 **成立**：从开场到破墙进房，主角始终是可见的 v0.2 K2 红格子皮肤。未回退。
- 未给浩洋发消息，未自建例程，未开 Codex，未动 007。官方 zip、10:22 / 10:35 / r11 / 08:19、以及 10:39 预检目录均未覆盖。

## 上午 10:40 锁屏停手（已另存，未改其 SHA）

10:40:11 Security 4800 锁屏，当时未派发手拖，`PLAY_RESULT=NOT_RUN`。原 STATUS 另存为 `STATUS_DESKTOP_VERIFY_COMPANY_R1.md.1040_lock`（SHA `587a4a17e7c0bcc93e17eb4635548484b6526d337814dec126b72d773dddcf64` 4788），内容未改。11:23:05 Security 4801 已解锁。本文件记录解锁后这一轮。

## 16:42 只读预检（新子目录 `precheck_1642`）

- 16:42:42 `LogonUI_count=0`，`wow_procs=0`，无全屏游戏。session console Active。idle 约 3053 秒，不当许可，也不当停手理由。
- 仍是上午同一扇 Grok Bot 对话窗：进程 `Grok Bot.exe`，hwnd `262426`，pid `20436`，矩形 `1273,0,2567,1399`。左半还有空闲的「设置」窗；飞书 / 战网 / 用户 Chrome 为最小化。CopyFromScreen 仍失败，PrintWindow 合成主屏图 SHA `d38575ee…` 429349。
- 按 10:30 裁定：仍是这扇对话窗，取前台并把核验窗铺到主屏是已授权情形，不是硬抢。

## 实拖经过

工作副本 zip 始终 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9` 6339129，与官方副本相同，未回写官方路径。回环 `serve.py --port 18066 --no-open`（pid 16732）。核验 Chrome 158 独立配置 `chrome_profile_company_r1`，CDP 9222。16:44:56 页面 `ready=yes`，`hasFocus=true`，`hidden=false`，`vis=visible`。

16:45:02 起 12 fps CDP 录屏，16:45:04–16:49:41 按 r10 同序做 15 步 CSS 坐标手拖（walk / swing / 摇杆绕圈 / 右侧 swing_spin），全部 `PROBE_OK`，`SEQUENCE_OK`。录屏 `desktop_play_company_r1.mp4`：2218 帧，12 fps，1280×720，约 3 分 05 秒，SHA `b638fabb3afce8afaf5d1e0023168433b78896f07eb094a92ed98689dc0eac8d` 3434978。本 token 无 GDI 截屏，录屏与静帧来自页面合成（`Page.captureScreenshot`），窗已最大化铺在主屏。

16:51:37 只关闭本轮核验 Chrome 与回环 pid 16732。Grok Bot、飞书、战网、用户 Chrome 仍在。工作副本哈希未变。

## 受保护文件（抽查，本轮未改）

- 官方 EFFECT_3 zip：`08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9` 6339129
- 10:35 STATUS：`ced8ec6023570cc7f9e3da0e9a00a833bf1eed457d66f4c39d5373169dc97edd` 2940
- 10:35 precheck.log：`ccf47aef239f6cbec6dc219ed8d2477204edfed67a9255edb2e0a552d6b768eb` 4105
- 10:35 / 10:22 窗口清单：`6971747794ff84d8406919d88a9564bcc2f1234bd7041640a1f97f08ac30313b` 2264
- 上午锁屏 STATUS 另存：`587a4a17e7c0bcc93e17eb4635548484b6526d337814dec126b72d773dddcf64` 4788

证据目录：盒上 `implement_v1_3_effect_3/desktop_verify_company_r1/`（本 STATUS、`EVIDENCE_SHA256.txt`、`desktop_play_company_r1.mp4`、`stills_1645/`、`from_pc/precheck_1642/`、`from_pc/capture_r1_1645/`、`from_pc/precheck_1039/`）。

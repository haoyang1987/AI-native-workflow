# 研发「原片白盒 · 群岛工坊」编辑器：可复用结论

- 评审时间：2026-11-27 18:46（Asia/Shanghai）
- 原件（只读，未改）：`/home/box/agent-data/agents/c3dbd4df-4e36-4f95-996f-05911cae36b3/attachments/b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301.html`
- SHA256：`b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301`（与文件名一致）
- 分析副本：`/workspace/tasks/WEB_GAME_AI_RESKIN/rd_whitebox_editor_review/whitebox_editor.html`（内容哈希相同）
- 约 7.30 MB、9036 行、单文件 HTML，无外部 `<script src>`；内联打包了两份 Three.js r187（MIT，Copyright 2010-2026）。页头：`<html lang="zh-CN" data-scenario="whitebox" data-template="whitebox-v3">`，`<title>原片白盒 · 群岛工坊</title>`。品牌文案是「群岛工坊 / 关卡编辑器」。

本轮只做只读拆解。不改附件，不启长期服务，不外传该文件，不出包，不动 v0.5 改砖线，不主张「我们去建一套通用编辑器」，不给实现补丁。

---

## 1. 这是什么

这是研发做**产品原型 demo** 时搭的「关卡工坊」：在二维海图上摆岛、摆物件、编玩法步骤，再进三维试玩。同一份 HTML 里塞了多条互不相同的 scenario，用 URL 或模板切换，不是单一 006 切片工具。

**「群岛工坊」**：外壳产品名，即这套编辑器 UI（资料库 / 二维海图 / 玩法流程 / 检视器 / 关卡文件）。

**「原片白盒」**：默认打开的模板。把一条已有成片（界面写明 `20261125-155428.mp4`，播放地址是 `/reference.mp4`，**本 HTML 未内嵌该视频**）拆成 36.2 秒、7 个镜头段落，用程序几何在 Three.js 里复现构图、体量和剪辑节奏；可「按原片演示」或「接管当前段」。关卡备注原文：`依据视频画面推定的相对空间与镜头值；不是原游戏工程或正式数值。` 关卡名：`移动城堡 · 白盒节奏优化 v3`。

**「白盒」在这里的含义**：可交互的程序白模 / 节奏与构图验证，不是最终美术，也不是已批准的 006 物理切片。守城模板自己写「可交互白模 · 第一轮 / 构图与手感验证 / 非最终美术」。

### 支持的 scenario / template

启动分叉在文件末尾（约 L9025）：

```text
E6 = URLSearchParams(location.search).get("scenario") || document.documentElement.dataset.scenario
E6 === "siege" ? (MM(), EC) : (kE(), j6)
```

- `?scenario=siege`：整页替换成「火力压制 · 定点守城」，走独立草稿前缀，不再用群岛工坊主 UI。
- 否则进入群岛工坊。合法 scenario：`forest`、`forest-skins`、`march`、`whitebox`（`Bc` 白名单）。`location.hash === "#files"` 时不自动带入 scenario。
- 模板工厂 `FD()` / `Mm()` 以及模板按钮文案：

| 键 | 关卡名 | 文档形态 |
|---|---|---|
| `whitebox` / `whitebox-v3` | 移动城堡 · 白盒节奏优化 v3 | `scenario:"whitebox"` + 内嵌 CastleCore `level`（version 2） |
| `march` | 晨湾远征 · 双桥河谷 | `scenario:"march"` 的工坊 v1 文档 |
| `forest` | 林湾夺塔 | 工坊 v1 |
| `forest-skins` | 林湾夺塔 · 换肤试玩 | 林湾夺塔 + 预置皮肤字段 |
| `bay`（默认，`N4()`） | 双湾夺塔 | 工坊 v1 |
| `voyage` | 群岛远征 | 工坊 v1 |
| `blank` | 未命名海域 | 空岛空物件空步骤 |
| `siege` | 火力压制 · 守住城门 | 独立 v1 siege 文档，不经 `FD()` |

`inspect` 查询参数会挂调试钩子：`window.workbench = { doc, run, selection, advance, project, select, gameProject }`。

### 文档数据模型与存取

工坊主文档由 `Rm()` 校验，**`version === 1`**：

- `name`，`start`（出生点，含可选 `skin` / `gunSkin` / `trackSkin` / `moveSpeed` 等）
- `islands[]`：`id, name, points[]`，可选 `skin`
- `objects[]`：`id, kind, team, angle, name, x, z`，可选皮肤与行军字段
- `steps[]`：`id, title, action, targets[], mode`（`any`|`all`），`effect`，`effectTarget`，`count`，`part`（`legs`|`gun`|`armor`），可选 `waveSize`
- 可选 `skinAssets[]`、`scenario`、`marchSettings`、`marchRevision`、`whitebox`

上限 `lt = { ...Tt, objects:160, islands:50, vertices:160, steps:100 }`，地图半幅 `Tt = Object.freeze({x:96, z:64})`，与按钮「查看全部 192 × 128 格」对应（格点即世界单位，不是 8 m 贴图格子）。`tileMeters:8` 只出现在地表皮肤表 `Yd` 里，是贴图缩放。

物件种类 `Ba`：灯塔、岸防炮、主堡、船坞、补给箱、矿场、农田、伐木场、刷兵点、航点、步兵营门、建设空地、岩脊、松林。阵营 `fM`：蓝/红/紫/中立；`march` 另加绿方。海岛玩法动作 `mm` 与行军动作 `Uh`（吞并、退回、投递、改装、招募、收割……）不是同一张表，由 `dm(doc)` 按 scenario 切换。

白盒不是另存一套岛图，而是适配器 `ys()` 把当前镜头段落投影成工坊文档：一块占位海岛 `wb-ground`、路线点/树林/农田/敌群/城门变成 `objects`（带 `wb:{key,index}`），步骤则是七个 `action:"reach"` 的章节名。试玩不走工坊三维，而走 iframe 里的 CastleCore 原运行时。

**保存 / 打开 / 导出：**

- 本机草稿：`gm()`，默认前缀 `archipelago-level-editor.v1.`，键为 `doc.{id}`，值为 `{date, revision, doc}`；另有 `active` / `active.{scenario}` 指针。保存冲突则另开新 id（返回「已另存冲突副本」）。守城用同一套 `gm("siege", {prefix:"archipelago-siege-editor.v1.", validate:Mc})`。白盒 iframe 内另用 `localStorage["castle-whitebox-v3"]` 存 CastleCore JSON。
- 自定义 GLB / 地表：`indexedDB` 库名 `archipelago-model-skins`，store `models`；id 形态 `model-{sha256}` / `ground-{sha256}`；单件上限 16 MB（`wh`），单关总上限 96 MB（`bh`）。
- 「导出当前关卡」：白盒导出的是 `whitebox.level`（CastleCore v2 JSON）；其它关卡走 `em(we)`，把 `skinAssets[].data` 写成 base64 后下载 `{name}.json`。导入走 `fileInput`，若 `EM(n)` 判定为 version 2 章节关卡则 `Mm(n)` 包成白盒文档，再 `tm()` 把模型写回 IndexedDB 并删掉 JSON 里的 `data`。
- **导出物是关卡 JSON（及可选内嵌模型），不是可玩包、不是时间轴工程、默认也不是视频。** 唯有行军试玩另有「录制演示」导出 WebM（见下），那是屏幕录像，不是关卡格式。

---

## 2. 运行时架构

**渲染：** 只有 Three.js（r187，打了两份：工坊主包 + 白盒 iframe 的 `NM` srcdoc）。没有 Rapier / cannon-es / ammo / havok / oimo / matter。全文件 `Rapier`/`rapier` 出现 0 次；唯一的 `CANNON` 是武器文案 `CANNON TOWER`。碰撞与移动是自写的圆/胶囊检测、导航网格或岸线寻路、简单推进积分。

**没有**行为树、也没有与 006 同类的「输入日志可精确重播」通用层。各 scenario 的时间步和输入模型不一致，必须分开看。

### 2.1 原片白盒（CastleCore，iframe `NM`，由 `wM()` 托管）

关键对象：`CASTLE_LEVEL`（默认关卡）、`CastleCore = {Game, clone, validate, rng, dist}`、`Game` 实例在 iframe 里叫 `et`。

- 构造默认 `mode='demo'`，`state='ready'`，`logs[]`。`log()` 记 `{clock, chapter, type, ...}`。
- `update(dt)`：把 dt 夹到 0.25 后按 **1/60** 子步进 `step(s)`。`seek(time)` 同样用 1/60 把 demo 推到目标时刻。
- 外层 `requestAnimationFrame(ld)` 再按 `1/60`（`0.016666...`）调用 `et.update`；渲染是 `hn.render(et, ...)`，与逻辑分离。暂停或打开「白盒参数」对话框时不推进逻辑。
- **同一套输入 API，演示和接管都走它：**
  - `moveTo(p)`：点地目标
  - `setMove(x,z)`：摇杆 / WASD（会按镜头方位角旋转）
  - `pulse()`：空格范围爆发
- demo 在 `step()` 里自己调用 `moveTo(pathPosition(local+.12))`，并按章节 `skills[]` 时间戳 `pulse()`。点「接管当前段」：`et.mode="manual"`，`setMove(0,0)`，暂停对照视频。再操作仍是上述三个 API。
- 对照视频 `#sourceVideo[src=/reference.mp4]`：demo 播放时每隔 0.25 s 若 `|video.currentTime - et.clock| > 0.22` 就拉回 `et.clock`。本单文件里没有这部 mp4，单独打开 HTML 对照是空的。
- 父子通信：`postMessage`，`whitebox-load` / `whitebox-ready` / `whitebox-back`，目标 `"*"`。

这是「手玩与脚本同一输入、可接管、固定步长、可按时间轴定位」最接近 006 口径的一块。但它**没有**把每次输入打成可重放的 tick 日志；demo 靠的是关卡里写死的 `path`/`skills`，不是录下来的操作。碰撞也不是 Rapier。

### 2.2 群岛海图试玩（`forest` / `bay` / `voyage` 等，`Vj()`，画布 `#gameCanvas`）

- 逻辑对象由 `vj(doc)` 创建，步进 `YD(run, dt)` → 子步 `$4(run, n)`，子步上限 **0.05 s**。rAF 送入的帧间隔被夹在 **0–0.12 s**。这是变步长，不是 1/60 累加器，也没有输入轨迹。
- 输入是指令，不是连续轴：`Cj(run, {type:"move",x,z} | {type:"use",id})`。点击画布 `pick` 后发令；侧栏按钮同样走 `use`。文案：「点目标下令，或点海面和陆地移动。」
- 画面 `h.render(run, dt)` 与逻辑分开。机位：`reference`（参考机位 · 方形）/ `classic`（原机位 · 自适应宽度）。
- `advance(seconds)`（上限 300 s，按 0.1 s 切片）是给 `window.workbench.advance` 用的快进，不是重播。
- 玩家移动靠导航 `nav.waypoint` / `nearestOpen`，对象生命值在 `H4` 表里，不是刚体物理。

`function ge(q, G=1/60)` 出现在约 L9024，是这段三维场景刷新的默认 dt，不能据此说海图逻辑已固定 1/60。

### 2.3 晨湾远征（`march`，`$Z()` / `iZ()` / `eZ()`，`#marchZone`）

- 状态 `eZ(doc)`：`auto:false`，`order`，`trail`，`hero`，`roads`（`om(doc)` 岸线+石桥），`history[]`。
- 逻辑 `iZ(state, dt)`。rAF 把帧间隔夹到 0.18 s 后，再按 **`1/30`（`0.0333...`）** 子步进，不是 1/60。
- 「自动演示」切换 `state.auto`。`auto==true` 时由当前步骤 `Ut(state)` 自动选最近资源 / 下指令（`Yo()`）。
- **点地即接管：** 指针抬起先 `D()`（`auto=false`），再 `Yo(state, picked, id)` 写入 `order`。自动与手玩共用 `iZ` + `Yo`，但自动策略写在模拟函数内部，不是独立输入流。
- 「录制演示」`VZ()`：另开 1280×720 的 2D canvas，`captureStream(30)` + `MediaRecorder`（vp9/vp8/webm，7.5 Mbps），把三维画布连同 HUD 文字（关卡名、耐久、军团、金币、时间）画进去，下载 `晨湾远征_完整脚本实机.webm`（`marchRevision>=3` 时改名为 `晨湾远征_双桥河谷实机.webm`）。这是**有包装的屏幕录像**，不是输入重播，也不是 9:16 干净画面。

### 2.4 定点守城（`siege`，`MM()` 换页）

这是四条线里，和「统一输入 + 固定步进 + 可重播 + 9:16」最像的一条。

- 固定步长 **`Lu = 1/120`**。循环 `AM`：`qh += frameDt`（帧间隔上限 0.06），`while (qh >= Lu) { 若在重播则按 tick 灌入记录；aJ(ht); qh -= Lu }`。渲染 `Fo.render(ht, {guide, reticle})` 在步进之外。
- 输入 `Xm(state, held, {x,z})`：瞄准点 + 是否按住开火。按下时 `Zc()` 把 `phase` 从 `ready` 推到 `running`，并设 `takenControl=true`。支援炮是自动的（文案：「主炮由你控制 / 副火力自动支援」）。
- 记录：非暂停、非清洁视图、非重播时，`iD()` 把 `{tick, held, x:aim.x, z:aim.z}` 推进 `Dm`。一局 `won`/`lost` 且有操作后，`gM()` 写成 `bs = {trace, config, result, ticks}`。「重播上次操作」`hl(true)` 把 `qn=bs`，按 `trace[i].tick <= ht.tick` 调用同一 `Xm`。切皮肤 `Uo()` 改 `skins` 后可对同一段操作重播对照。
- 舞台标注「9:16 · 固定机位」。`oD(true)` 给 `body` 加上 `sg-clean`，进入「录制视图」（藏编辑壳，留战场）。这是给外部录屏用的干净构图，文件里没有再包一层 MediaRecorder。
- 调试：`window.siegeDebug = {state, config, enemies, recording, project}`。
- 仍是自写积分：敌军沿入口直线走向城门，撞门扣 `hp`；不是 Rapier。种子 `seed` 只用于刷兵落点抖动。

---

## 3. 编辑器逻辑

**怎么搭场景：** 二维 canvas `#map`，工具 `select` / `island`（画岸线节点）/ `start`（出生点）/ `pan`。快捷键 V/I/H，撤销重做。图层列表 `#layers`，物件板 `#palette`（「选择物件，再点地图放置」）。「模型占地」切换实机俯视轮廓与编辑符号。

**怎么改参数：** 右侧 `#inspector`。白盒模式下检视器改的是投影出来的运行坐标（`ys` 回写 `whitebox.level` 的 path/forest/boss 等）；海图/行军改的是工坊文档字段。白盒 iframe 内还有「白盒参数」对话框：镜头高度/俯角、齐射箭数、移速，以及整份 JSON 的读取/应用并重播。

**预制件 / 库：** 内置模板见 §1；换肤是内置皮肤名（如 `brass-boiler`、`timber`、`frost`、`twin-stack`）加上用户导入的 GLB。不是通用预制件市场。行军还带 `marchSettings`（昼夜、相机高度/尺寸、航点显示）和物件上的 `moveSpeed`、`attackRange`、`hideInPlay` 等。

**能否跑原型：** 能。要点「试玩关卡」走 `jE()`：白盒打开 iframe 原运行时；`march` 打开 `#marchZone`；其它打开 `#playZone`。试玩前 `KD()` → 白盒用 `Wh()`，其它用 `Gh()`（缺步骤、目标类型不匹配、资源顺序不够、行军出生点不在陆地/桥面、目标不可达等），失败则弹出「试玩前检查」，条目可跳回对应步骤。

**导出物：** 关卡 JSON（见 §1）。行军可选 WebM 演示录像。守城可在清洁视图下用系统录屏。没有出包流程，没有 006 那种「手玩与脚本同一套固定 DT 的证据包」。

---

## 4. 和 006「裂巷救援」线对照

006 已批：Three.js + Rapier；真正可操作而不是定时动画；视觉与物理分离；手玩和脚本同一输入与物理、能接管、固定步长 DT=1/60、可重播；可录 9:16 干净画面。本岗先做扎实垂直切片，不急建通用编辑器。不把 Phaser 产品试玩主线套回来。公司原片/模型/内部工程不得默认外传。

### 能用（借鉴机制，不是搬工程）

1. **守城的输入轨迹 + 固定步进 + 同局重播 + 换皮对照。** `Dm`/`bs`/`Xm`/`aJ`/`Lu=1/120`、「重播上次操作」、`sg-clean` 9:16。这是文件里唯一把「操作」当成可回放数据的实现。借鉴时步长应对齐我们已批的 1/60，物理应对齐 Rapier，不要连它的直线推进一起搬。
2. **白盒 CastleCore 的「同一 API、demo 自己调用、可接管、1/60、seek 靠步进、逻辑/渲染分离、带 clock 的 logs」。** 适合用来想「脚本和手玩如何共用输入」。不要把它的 `path` 关键帧当成 006 的重播方案，也不要引入 `/reference.mp4` 同步作为制作门禁。
3. **文档校验 + 试玩前检查 + 本机草稿修订。** `Rm`/`Bu`/`Mc`/`Gh`/`Wh`/`OD`，以及 `gm()` 的 revision 冲突另存。对「关卡/配置是否可跑」有用；检查项要按 006 规则重写，不能直接用海岛资源链或七段原片约束。
4. **`?inspect` + `window.workbench`。** 只读暴露 `doc` / 当前 run / 选中项 / `advance` / 投影，便于父端或评审在不改关卡的情况下核对。可作制作线的调试约定，不是玩法功能。
5. **关卡 JSON 与运行时分离。** 编辑器产出数据，试玩读克隆后的文档（`wo(we)` / `structuredClone`）。导出前白盒只出逻辑关卡，不把工坊外壳包进去。
6. **视觉与逻辑分函数。** 各条线都是 `update/step` 后再 `render`。这一点与 006「视觉与物理分离」同方向，但他们的「逻辑」仍是自写运动，不是物理世界。

### 慎用（只适合研发产品原型，搬过来会冲边界）

1. **整份「群岛工坊」本身。** 多 scenario、海图编辑、步骤图、换肤库、模板墙，已经是通用关卡编辑器。这与「先做垂直切片、不急建通用编辑器」直接冲突。本轮不要以它为壳去扩 006。
2. **海图试玩的变步长（0–0.12，子步 0.05）和点选指令模型。** 没有输入日志，不能承担「可重播」门禁。
3. **行军的 `auto` 内嵌 AI + 1/30 子步 + MediaRecorder 叠加 HUD。** 「自动演示」能跑完原型，但不是脚本输入回放；录像也不是 9:16 干净画面。不要用这种录像代替 006 的重播证据。
4. **自写碰撞/寻路（`Vh`/`Mi`/`om`/`canMove` 等）替换 Rapier。** 技术栈已批，不能倒回去。
5. **白盒 iframe `srcdoc=NM` 再打一份 Three.js、`postMessage` 目标 `"*"`、依赖同目录 `/reference.mp4`。** 作为原片对照原型可以理解，不适合当 006 制作运行时结构。
6. **把 Phaser 产品试玩主线的流程、组件或出包习惯套到这条 Three.js 线上。** 此文件也与 Phaser 无关，两边都不要混。

### 不要照搬 / 风险

- **版权与内部资产：** 内嵌两份 Three.js（MIT，可保留许可声明后使用引擎本身，但不等于可以外传整个工坊）。默认关卡、程序场景、约 1.1 MB 的材质/模型数据（约 L4406）以及约 3.5 MB 的 L8965 资源块，都是公司原型内容。「原片」文件名和路径写在页面里，视频不在本 HTML 中，但对照流程依赖它。JSON 导出可带用户导入的 GLB（base64）。**不要把该 HTML、关卡 JSON、IndexedDB 模型或原片上传到任何外部 AI，也不要当公开素材转发。**
- 未发现 API 密钥、私钥或 `sk-` 一类凭据。检索到的 `AIza`/`AKIA` 片段位于 L4406 打包数据中，是误命中，不是 Google/AWS 密钥。
- 不要把「能在浏览器里试玩模板」写成 006 已能玩或可出包。
- 不要和 Gemini 试验线、v0.5 改砖线混用这套关卡或运行时。

---

## 5. 明确建议（现在用什么、不用什么、本轮不要开始做什么）

**现在可以用的（只作为机制参考，写进制作口径，而不是改这份 HTML 或开新编辑器）：**

- 守城那种「输入事件带 tick、固定累加器、同一 `step` 重放、换外观对照、9:16 清洁视图」。
- 白盒那种「脚本与手玩调用同一 `moveTo`/`setMove`/`pulse`，能接管，1/60，seek 用步进，日志带 clock」。
- 关卡/配置的 schema 校验、试玩前静态检查、本机草稿与 JSON 导出、可选的 inspect 钩子。

**不要用的：**

- 把群岛工坊当 006 的制作壳或通用编辑器来继续搭。
- 用他们的自写物理替换 Rapier。
- 用变步长海图试玩或行军 1/30 + 屏幕录像，充当「可重播 / 干净 9:16」证据。
- 把原片 mp4、内置关卡、导入模型或本文件送出公司或送给外部模型。

**本轮不要开始做的：**

- 不要实现、移植或「先抄一个最小工坊」。
- 不要出包、不要启 T-2、不要动 v0.5 改砖线、不要把这份东西接到 Gemini 试验线上。
- 不要在 006 里加海图编辑、多模板墙、换肤库或 iframe 原片对照作为本轮范围。

若以后要把「可借鉴的机制」写进试玩 demo 工作流，应写成对已批栈的约束（统一输入、1/60、可接管、tick 轨迹可重播、9:16 干净画面、文档校验），而不是「接入群岛工坊」或「开工通用编辑器」。

---

## 核过的关键字符串 / 模块名

`data-scenario="whitebox"`，`data-template="whitebox-v3"`，`原片白盒 · 群岛工坊`，`群岛工坊`，`CASTLE_LEVEL`，`CastleCore`，`Game`，`update`/`step`/`seek`/`start`，`moveTo`，`setMove`，`pulse`，`mode==='demo'|'manual'`，`pathPosition`，`NM`（白盒整页 srcdoc），`wM`，`whitebox-load`/`whitebox-ready`/`whitebox-back`，`ys`，`Mm`，`Wh`，`uD`，`#whiteboxZone`，`#sourceVideo`，`/reference.mp4`，`20261125-155428.mp4`，`castle-whitebox-v3`

`gm`，`Rm`，`Bu`，`FD`，`N4`，`w4`，`yD`，`gj`，`Ba`，`mm`，`Uh`，`Yp`，`_p`，`lt`，`Tt`，`Gh`，`KD`，`OD`，`jE`，`vu`，`em`，`tm`，`rM`，`cM`，`archipelago-level-editor.v1.`，`archipelago-model-skins`

`Vj`，`vj`，`YD`，`$4`，`Cj`，`#playZone`，`#gameCanvas`，`cameraProfile`，`window.workbench`，`advance`，`gameProject`

`$Z`，`eZ`，`iZ`，`Yo`，`Ut`，`auto`，`#marchZone`，`mDemo`，`VZ`，`MediaRecorder`，`captureStream(30)`

`MM`，`Vm`，`Mc`，`Lu`，`$m`，`aJ`，`Xm`，`Zc`，`iD`，`gM`，`hl`，`oD`，`AM`，`bs`/`Dm`/`qn`，`sg-clean`，`window.siegeDebug`，`archipelago-siege-editor.v1.`

检索为 0（作为负证据）：`Rapier`，`rapier`，`cannon-es`，`ammo.js`，`havok`，`behaviorTree`，`行为树`，`replayExact`，`showSaveFilePicker`。`1/60` 出现在 CastleCore 与个别渲染默认值；守城是 `1/120`；行军子步是 `1/30`。

只读本目录 `rules/AGENTS_s6.md`、`rules/K2.md`、`rules/codex-dispatch.md`、`BRIEF.md` 及 `raw/K2_ASSET_INTAKE.md`、`raw/ASSET_SOURCES.json`；不要通读无关 TASK 全史。本轮 `hop=1`，严格按 `BRIEF.md` 完成阶段 `K2_SKIN`（006 v0.2 K2资产皮肤试装）。

## 底座与只读输入
- `out/` 已从 v0.1 底座（`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/out`，`index.html` SHA-256 `e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822`）独立复制。**严禁写回或修改 v0.1 目录**，全部修改与产出留在本目录 `out/` 与 `evidence/`。
- `raw/k2_assets/` 为已从公司 PC `D:\K2_AssetLib\` 复制并核对 SHA 的只读最小资产（详细清单见 `raw/ASSET_SOURCES.json` 与 `raw/K2_ASSET_INTAKE.md`，严禁修改）：
  - 主角最小组：`SKL-0052_zhujiao_Rig_mesh.fbx`、`npc_man_01_d.png`、`ANM-0088_hero_run.fbx`、`ANM-0089_hero_idle.fbx`（另附 `CHR-0001_zhujiao_Rig.fbx` 仅供骨架差异对照备用）。
  - 幸存者最小组：`CHR-0074_hero_civilian_1.fbx`、`CHR-0074_hero_civilian_1_d.png`。
  - 可选骷髅参考：`SKL-0044_kulou_mesh.fbx`、`TEX-0319_kulou_d.png`、`ANM-0045_kulou_idle.fbx`、`ANM-0039_kulou_walk.fbx`（仅在不新增玩法/碰撞前提下可选，非必须）。

## 冻结项与红线
- **物理与规则绝对冻结为 v0.1**：不得修改 `sim.js` 中的尺寸、碰撞、链条长度/节数（`LINK_COUNT=4`、`LINK_LENGTH=0.27`）、`makeHand`、冲量门槛或 `bot.js` 规则；不得偷偷加长链条。
- 严禁上传公司资产至 Gemini 或任何外部 AI；严禁触碰旧 006/007 工程、全局配置或凭据；严禁购买/发布/AI换皮生图；严禁拆 GB 级场景或新增 UE 批量导出；禁止使用授权不明的 UndeadPack / Polygon 包。

## 本阶段核心工作
1. **本地 FBX → glTF 转换**：在本机（Mac 已有 `/Applications/Blender.app/Contents/MacOS/Blender`，`--background --factory-startup`，若沙盒限制家目录写入可设 `HOME=/tmp`）将英雄与幸存者最小组 FBX + PNG 转为精简 `glTF/glb` 放入 `out/assets/k2/`。实核坐标单位、朝向、脚底原点（`y=0`）、UV 与贴图完整性、骨骼动作匹配，记录来源、许可证说明与产出文件体积。
2. **渲染层与「原版 / K2角色试装」切换**：
   - 在 `out/` 基于 Three.js `GLTFLoader` 真实加载转换后的 K2 英雄与幸存者模型并绑定贴图（绝不用几何涂色冒充）；原版程序几何保留并可实时切换，切换不改物理状态与当局进度，资源加载失败时安全退回原版并提示。
   - 英雄脚底、比例、朝向、右手/链锚对齐物理 `makeHand()`；用跑/待机驱动对应移动状态，禁止用持枪攻击动画冒充甩链；对右臂/右手做合理程序姿态或骨骼旋转覆盖以牵引链锚，对齐局限如实写明不隐藏穿帮。
   - 砖墙、家具（木柜）、链球与街景暂用程序几何（允许微调纯视觉材质协调），页面 UI 与中文说明明确标注「**K2角色试装，环境暂用程序几何**」；墙片与木柜碎片物理保持 v0.1。
   - 产出可本地运行包（含 `assets/` 与 `node serve.mjs` 本地服务及中文说明、便携 zip `out/WEB_GAME_AI_RESKIN_006_v0.2.zip`）。
3. **浏览器实测与对照证据（不可只以加载器存在代替完成）**：
   - 复用或扩展 `out/tests/`（先核现有 `tests/browser.mjs` 的浏览器/FFmpeg 用法），实测 K2 皮肤下的手动、AutoBot、同种子重播、清洁视图 WebM 录制；确认视频确实包含新 K2 皮肤画面并可解码。
   - 生成并保存：原版 vs K2 对照截图、K2 完整救援闭环视频/抽帧、与 v0.1 同输入下碰撞主事件（破墙/碎柜/救援）一致性对比日志、资产名单与 GLB/纹理体积表。

## 收口交付
- `STATUS.md`（简体中文 UTF-8 无 BOM，含产物清单/SHA、资产来源与体积表、浏览器实测结果、对齐与环境暂用程序几何说明、未验证/缺口项）。
- `EXIT_K2_SKIN.json`（含 `result` 为 `PASS`/`PARTIAL`/`FAIL`、`session`、`stage` 为 `"K2_SKIN"`、`evidence` 列表每项含 `check`、`path`、`sha256` 64 位小写，以及剩余问题说明）。
- 注意把控时间，在 90 分钟截止前完成全部实测并落盘 `EXIT_K2_SKIN.json` 与 `STATUS.md`。

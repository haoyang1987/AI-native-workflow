# K2_SCN01 v2 状态

结论：**通过**。v2 soft-poly 夸张比例模块库、同布局拼装场景与灰阶全景已生成并完成本地校验；模块数 43/43，failures=0。

## 交付物

- 模块库：`C:\Users\Administrator\k2_scn01\v2\K2_SCN01_modules_v2.blend`
- 模块清单：`C:\Users\Administrator\k2_scn01\v2\module_checklist_v2.json`
- 拼装场景：`C:\Users\Administrator\k2_scn01\v2\K2_SCN01_ash_studio_assembled_v2.blend`
- 全景 PNG：`C:\Users\Administrator\k2_scn01\v2\K2_SCN01_ash_studio_grey_panorama_v2.png`

## 模块与布局检查

- `MODULES` Collection 中独立 Mesh = 43；名称与 CSV 43 名逐项精确匹配；缺失=0，额外=0。
- 拼装实例 = 297；R1/R2/R1a、E1/E2/B1、W1–W4、街道、来怪四向、建筑 10×14m、1m 网格均沿用 v1 坐标。
- 相机沿用 v1 斜 45° 俯视去顶构图：位置 `(24,-24,22)`，镜头 48mm，目标 `(6,7,0)`。

## 相对 v1 的 soft-poly 比例改动

- 墙厚：直墙和隔墙统一到约 `0.50m`，相对 v1 `0.30m` 约 `1.67x`；墙体与墙角加入 `0.09m` Bevel，保留矮墙可见室内。
- 门窗：门洞净宽约 `1.50m`、净高约 `2.20m`；窗洞约 `1.55×1.35m`；门框/窗框厚度提高到约 `0.22–0.32m`，双开门扇厚约 `0.12m`，较 v1 更大更凸。
- 家具：桌板、桌腿、柜体、沙发扶手/靠背、椅座等统一采用约 `1.4–2.0x` 的厚块比例；桌腿约 `0.18m`，减少细长杆件，并对硬边使用 `0.05–0.14m` Bevel。
- 圆角：墙角、门窗框、柜体、桌椅、沙发、车体、货柜和路缘均应用 Bevel；破墙洞缘使用圆钝块体，碎块改为 7 个较大椭球体。
- 户外：树冠改为多球 blob（冠径约 `1.15x`），树干半径约 `0.22m` 且更短粗；灌木球状放大；轿车、货柜、路灯和栅栏采用敦实体块，路灯杆径约 `1.6x`。

## 渲染与验证

- 渲染：Blender 5.2.1，`BLENDER_EEVEE`，1920×1080，100%，PNG/RGB，三盏 Area 灯，世界灰背景，未加载贴图。
- 灰阶抽样：PNG 为 RGB 1920×1080；缩略抽样最大通道差 4，符合全灰阶目标。
- 校验结果：`C:\Users\Administrator\k2_scn01\v2\validation_v2.json`，`ok=true`，`failures_count=0`。
- 构建日志：`C:\Users\Administrator\k2_scn01\v2\logs\blender_build_modules.log`
- 渲染日志：`C:\Users\Administrator\k2_scn01\v2\logs\blender_render_panorama.log`
- 校验日志：`C:\Users\Administrator\k2_scn01\v2\logs\blender_verify_v2.log`

## 已知问题

- Blender 后台日志出现 OpenImageIO 临时 thumbnail 路径写入提示；模块库、拼装 blend、PNG 均已成功保存，且自动校验通过。
- 仅完成本地灰模与渲染验证；未进行贴图、视频、分镜、上传或发布。


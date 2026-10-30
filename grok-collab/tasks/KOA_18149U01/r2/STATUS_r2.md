# KOA_18149U01 双轨灰模 r2 状态

- Session ID: `01a18ad3-e225-7761-9463-78d9b6f2aa44`
- 目标边界：G5；未使用 Seedance。
- 生成时间：2026-10-30（Asia/Shanghai）

## 步骤结果

- r1 穿插审计：`r2/qa/r1_penetration_frames.csv`、`r1_tight_frames.csv`、`r1_penetration_summary.json`；使用 Blender 5.2 evaluated depsgraph、BVHTree、0.10m 胶囊采样逐帧扫描。
- 路径规划：`r2/scripts/plan_paths.py`、`r2/qa/paths.json`，四张 1800×1000 俯视叠加图已生成。
- r2 场景：`r2/scene/r2_track1_A.blend`、`r2_track1_B.blend`、`r2_track2_A.blend`、`r2_track2_B.blend`，四段均 1280×720、30fps，A=300帧、B=360帧。
- 渲染与编码：四段 PNG 序列已完成，H.264 MP4 已生成；两轨拼接均 22.000s，接缝目标为 10.000s。

## r1 统计

- 全部：hit_frames=846，total_hits=3580，tight_rows=3752，floor_penetrations=1131。
- track1：hit_frames=186，total_hits=358，tight_frames=364，floor_penetrations=1131。
- track2：hit_frames=660，total_hits=3222，tight_frames=3388，floor_penetrations=0。

## r2 验收证据

- `r2/qa/r2_collision_check_track1.csv`：A 300 行 + B 360 行，`total_hits=0`，`tight=0`，`floor=0`。
- `r2/qa/r2_collision_check_track2.csv`：A 300 行 + B 360 行，`total_hits=0`，`tight=0`，`floor=0`。
- `r2/qa/r2_collision_summary.json`：两轨两段总命中数均为 0；track2 最小记录余量为 A 1.749653m、B 1.750000m；tight 帧数 0。track1 无障碍候选落入 BVH 粗筛范围，按审计脚本约定记为 999.0m 哨兵值。
- `r2/qa/ground_classification.json`：15 个 track2 道路/场地/slab 对象，均满足世界包围盒 top z ≤ 0.05m 且厚度 ≤ 0.20m；角色根 z=0.10m，floor 穿插为 0。
- `visibility_r2_track*.blend.json`：敌人在清场帧后 `hide_render=true`、`hide_viewport=true`，根 z 保持 0 或 0.10m；没有沉到 z=-2。

## Base SHA

| 文件 | 期望/开始 SHA256 | 结束 SHA256 | bytes |
|---|---|---|---:|
| `base/K2_SCN01_assembled_v3e_r9.blend` | `DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B` | `DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B` | 685956 |
| `base/K2_SCN01_modules_v3e_r9.blend` | `17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399` | `17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399` | 545738 |

## MP4 探针

| 文件 | ffprobe 视频流 |
|---|---|
| `r2\track1\greybox_A.mp4` | `1280,720,30/1,10.000000,300` |
| `r2\track1\greybox_B.mp4` | `1280,720,30/1,12.000000,360` |
| `r2\track1\greybox_spliced.mp4` | `1280,720,30/1,22.000000,660` |
| `r2\track2\greybox_A.mp4` | `1280,720,30/1,10.000000,300` |
| `r2\track2\greybox_B.mp4` | `1280,720,30/1,12.000000,360` |
| `r2\track2\greybox_spliced.mp4` | `1280,720,30/1,22.000000,660` |

## 变更与偏差

- 轨①为满足门洞宽度，复制场景中把 `A_WALL_S1`、`A_WALL_W` 改成带开口的分段墙，并移除冲入入口的单根 `A_FENCE_5`；r1 的 `A_FIRE` hide 动画已清除并在 r2 中永久隐藏。
- 敌人清除改为原地 hide 关键帧；未再使用沉地消失。
- 轨②不回写 base；复制场景仅把道路/场地/slab presentation surfaces 下移到严格 ground rule 可识别的 z 范围，详细对象、顶面与厚度见 `ground_classification.json`。
- 已知偏差：轨② r9 母版的室内墙体/门洞组合存在不可通行的实体段，r2 角色路线采用经审计的南侧道路/建筑前场开放通道，并保留拼接门、Boss 阈值代理物；未宣称穿过未验证的室内实体门洞。
- 未执行 Seedance、外部上传或发布。
## 交付物 SHA256

完整交付清单（SHA256 与 bytes）见 `r2/SHA256SUMS.txt`；本次清单包含 49 个 mp4/png/csv/json/blend/py/md 文件。

- `r2/qa/audit_manifest.json` — `E771AF36140D928E0FF383909894C0E1DFDD5A519D71D7831D8624E7929F3B4D` — 459 bytes
- `r2/qa/cmp_A_labels.json` — `EF45889DE5053A61B6D22E59A431C71ED6B88D0E24A84216BD8DEDF08A30380B` — 50 bytes
- `r2/qa/cmp_B_labels.json` — `CC25F3855591FD5CA998347344D26EC539E2425012F0E4A4151946E6A2E98DA3` — 43 bytes
- `r2/qa/cmp_combined_labels.json` — `1B78D2E15414A37A0D3432C61B4DB84045325B591F22BFB0D078B4C189D257CD` — 102 bytes
- `r2/qa/CMP_r1_vs_r2_track1.png` — `765FC569E64DB453AE553CC4406ABA669B2C613A703431B40324931CD08235FE` — 457498 bytes
- `r2/qa/CMP_r1_vs_r2_track2.png` — `590EF27CE17A19AF599A82B416AC51E69399FFB9FA30F162EB017ACC5F536634` — 797619 bytes
- `r2/qa/collision_frame_report.csv` — `F4B7BD2FD283CA619ADAD07C4D9B90E23F4B929534D14DA72ADDC4E77605C72B` — 50972 bytes
- `r2/qa/ground_classification.json` — `436A368C552CB425010BDF1B9F346AA558766EC059C8705001DAB80FD848DE46` — 3670 bytes
- `r2/qa/path_overlay_track1_A.png` — `8D4B2473809E424CCAC9721EEFBBB850F739D3A4903B5689810AA158E6283A1D` — 21509 bytes
- `r2/qa/path_overlay_track1_B.png` — `04C71F5F777E597F6F3CC31D8547A4645CA18B514664A6521DE1593FC35FACD0` — 18970 bytes
- `r2/qa/path_overlay_track2_A.png` — `3DE7C59BDB173FE36D2E0695CB4E57B78AA41DD056E2842F56C82067625310CB` — 17871 bytes
- `r2/qa/path_overlay_track2_B.png` — `E576057B3835AA51A2FE0D664F6E4194D07AA7CFC19A97CA8EFC1AF2CE8CD194` — 17557 bytes
- `r2/qa/path_plan_track1_A.json` — `5A7B5A164CD625346360633B586EA6BDBB0B45A6A9051701EC0E19B81B53DF61` — 1687 bytes
- `r2/qa/path_plan_track1_B.json` — `01A8188A83AFF21C48FEC2B075ADA889B6705869C0D88281597AB50AF5C0894C` — 1551 bytes
- `r2/qa/path_plan_track2_A.json` — `4747B6DA6876461C00291BEC8B3EE79E65233B8B24FBB1AC4D42F16CC79068CD` — 1658 bytes
- `r2/qa/path_plan_track2_B.json` — `C751842B29919B5D4260C90745EC5BBA7524536092BEF6E64B550647760FB08A` — 1414 bytes
- `r2/qa/paths.json` — `92102732459C43DDF6C3BDDE4739768E3BA24D858B7B00A585558BCC21747DB9` — 13969 bytes
- `r2/qa/r1_penetration_frames.csv` — `B91A63C502C1B13F79E435BB7A92DDCEC3F73495AA75D7702A5ADBAAFCB94FEF` — 224867 bytes
- `r2/qa/r1_penetration_summary.json` — `4E9E72F24EAD320662CA219C55F60D2774BC7C60DCF9919AF0F7368AFC532F1F` — 26430 bytes
- `r2/qa/r1_tight_frames.csv` — `DCED9CB1E6A5D2789A0F4D3A3744BD1D7556A35676D6A761B2C0B19BCE9CD228` — 306018 bytes
- `r2/qa/r2_collision_check_track1.csv` — `A528FAD12872FCB340E54CD461B6A3E1777B3D7F8E985924F1BC5AEEEA0D92A6` — 20353 bytes
- `r2/qa/r2_collision_check_track2.csv` — `5656AE42ED578C42D6E4B6E4142C8206794DFC6C19EA8B8AE11EA0CFEE74683E` — 19033 bytes
- `r2/qa/r2_collision_summary.json` — `735F8F53A94EF7A533CCB8BBE6188F85C0B06B1F331E0E6ED504E60BD2E751B8` — 1146 bytes
- `r2/qa/r2_manifest.json` — `CAC10B081C31F34BCF75EC3BF3400156A5587F1E0D31C8EAF4289EC04245EF8F` — 463 bytes
- `r2/qa/video_probe.json` — `CBC074F15783FA6D82149136A8ECF7517CD8FB43448442CD3DFF35A4FE5D5AA3` — 1369 bytes
- `r2/qa/visibility_r2_track1_A.blend.json` — `CFEE967CE4148B74D9CC8552F13B2E555081A0E233383C29297E787B091D796F` — 729 bytes
- `r2/qa/visibility_r2_track1_B.blend.json` — `CB797C11004DB0F87131A5950832BF30639C72D15DC09701B20AC5CF04AD80EF` — 729 bytes
- `r2/qa/visibility_r2_track2_A.blend.json` — `6A491FC74FF5EDCC015C28426A481D7F85CFFAE7005BF48D84101D89AA83850D` — 737 bytes
- `r2/qa/visibility_r2_track2_B.blend.json` — `AC7926AABB092C5205C8F2291336DA46EDAB6D71F34509664E17854925BDC6A0` — 737 bytes
- `r2/scene/r2_track1_A.blend` — `5F8D64EFDE56E2567C9CB014FD7435B896598324955532693F0BA47F6EA944E8` — 178349 bytes
- `r2/scene/r2_track1_B.blend` — `9E49E28CE8AF30A8C14C7F943C002ED7C9469BF80182F48FEFED0460759BC175` — 165109 bytes
- `r2/scene/r2_track2_A.blend` — `6653F6C3DDB1DDD5FE541B99480536938CF79BE45315F8D7DCAB4FF2DE1B96E1` — 722123 bytes
- `r2/scene/r2_track2_B.blend` — `108B7F91C7C3D28B34D9EEFE1011C27C5E325C32BDDD04F09790412FA1A31C4D` — 727565 bytes
- `r2/scripts/build_r2.py` — `6C7E9DB8EE8C00BAC1CD994FA4D9723AF70C3E1F5ABFA40C10898761C6C2377F` — 14013 bytes
- `r2/scripts/collision_audit.py` — `6ED54725B93BA1BFEBB88BED8ED6565EEA5308EE4AEF40A1516B7761CB0E988B` — 16371 bytes
- `r2/scripts/ground_classification_probe.py` — `37A3E95E068D9B3CB64674B8DD2D31BED88C86F769FCC1C37436C9B7A7E2F5B1` — 1371 bytes
- `r2/scripts/make_cmp.py` — `F710A29A62A952E9E174297D2B4ED2FCFE6A7DA616CBF57E1A3D23141A960535` — 1449 bytes
- `r2/scripts/plan_paths.py` — `6D988B81A5F5301AB99B4CB524B6F570E59DBC798D3E0240AB86B031F2CE4DFE` — 7212 bytes
- `r2/scripts/probe_lamps.py` — `545F5FD13C4624468FE924D2BE2A8BD9FFF40ACDC79F02D45E4AD040A3064F8D` — 542 bytes
- `r2/scripts/render_cmp.py` — `CE01614E15290D80E64CC75A59B9C859189DE47D615F726FD609ED79B9D82F4C` — 1175 bytes
- `r2/scripts/render_r2.py` — `9DB3D0CD1F76B5C5A0D1AE52CC1BC3AD13B769339B0E7B4E175B946863FBBC12` — 961 bytes
- `r2/scripts/visibility_probe.py` — `E983D464208A577CCDD66E4EEC3C6975BB6A484F9F00EFDA6EFF921AA7974D1A` — 830 bytes
- `r2/STATUS_r2.md` — `050496327A0A9960935BEB630F769692AC6F6B6F2CF4E26A56713CF4B34164D5` — 9762 bytes
- `r2/track1/greybox_A.mp4` — `14CF99F96C2FF7A21BCD0B849AA5C177E5F581C46F9C39C1A223476D8BFBB9EB` — 1482731 bytes
- `r2/track1/greybox_B.mp4` — `6860CF568D6B14ECC0C2B5A2537EB885DC7EA9EF4CE5E91F42EE184A39C3D967` — 1375043 bytes
- `r2/track1/greybox_spliced.mp4` — `F64E90290B5E688835513589819A789633E3C3687D7A75710AAFFC6CBAB0618A` — 2857061 bytes
- `r2/track2/greybox_A.mp4` — `73E67EA2E5EC55FFEE6B19D26D5AE84099E52EC5B2F3A74B5D03A92E579C9E21` — 2208553 bytes
- `r2/track2/greybox_B.mp4` — `58BE80C49AE9B5C7A37E0DE150AFC7612547A4E986D9C54CB29C935281590CFC` — 2561756 bytes
- `r2/track2/greybox_spliced.mp4` — `F06A4C7676C66D1AC83429B3C6C65FB7298B8F00304E8516CA49CA6EFBA2C87C` — 4769596 bytes

# K2_006A01 G1_FLAIL_r11 阶段状态

本轮结果为 **ASK**，退出状态为 **waiting_ask**。4.3 转换前后世界矩阵一致性未通过，生产灰盒尚未完成。官方校验记录由 `_runner/validate_exit.ps1` 生成到 `EXIT_G1_FLAIL_r11.validation.json`。

## 当前

- session `01a1e9ba-ed8e-7c61-bb5c-7ab9152f0d58`，hop=1，try=1，gpt-6-astra / ultra / default。
- HEADER_OK 为 2026-11-17 21:39:24，截止为 2026-11-17 23:09:24，时区 Asia/Shanghai。
- 4.1 已完成171对象×270帧世界矩阵采样，共46,170个矩阵。源和初始工作副本 SHA 均为 `16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8`，270个缓存文件逐一核SHA一致。
- 4.2 已完成118 ACTIVE、53 PASSIVE对象的F1–270自动LocRot关键帧，171对象全部退出刚体世界，剩余对象数为0。
- 4.3 矩阵一致性失败。20对象、164帧、371个对象帧样本超出记录的浮点舍入界限 `3.814697265625e-6`。最大矩阵元素差 `0.0049558281898498535`，位于F116、`R6_Shard_CHAIR_OFFICE.003_011`、[0,2]，对应约 `0.3037478236870327°` 姿态差。
- 全部对象的世界平移分量逐帧一致，最大位置差为0 m。原有非LocRot曲线保持一致。
- Skeleton06 保持 X `20.39299964904785`、Y `6.599999904632568`、Z `0.0` m。

## 事实

- 本轮使用现有Blender 5.2.4后台宿主PID 41772，加载r11工作副本，CLI和bpy版本已留证。
- 本轮执行W内严格版 BakeToKeyframes。实现依据Blender 5.2.4自带转换逻辑，扩展全部PASSIVE覆盖，直接使用已采样的既有缓存矩阵，保留270帧键和非LocRot曲线。Wrist_R骨骼父级手柄沿用逐帧已核一致的局部通道。
- 最大误差同时存在于矩阵到LocRot再重建的残差中，已定位到旋转转换阶段。独立数组复核与主端数值一致。
- r10源.blend、EXIT、validation、ASK及母版两文件的收尾SHA与冻结值一致，270个源缓存和W缓存的SHA也一致。r10官方结论继续为ASK。
- 磁盘缓存记录在采样初始is_outdated=true，读取既有缓存后变为false。该标志仅留证；本轮停止依据是实际矩阵偏差。
- 本轮没有执行Free Bake、Bake、重仿真或手工设计轨迹。工作.blend保存了未通过矩阵门的转换结果，原始副本备份位于 `backups\20261117_214548\work\K2_006A01_greybox_g1_flail.blend`。
- 本轮创建了ASK和EXIT，RUNNING.lock由runner持有，状态交由runner收口管理。

## 假设

接近Euler奇异姿态时，分解重建放大了输入矩阵中的微小非正交误差。最坏样本接近XYZ pitch 90°。这一解释得到离线矩阵复核支持，四元数替代转换仍待实测。

## 待验证

墙击F104/F105/F106、英雄与完整授权墙网格重叠、270帧11角色胶囊复测、家具命中与全片落地视觉、9秒成片规格、俯视图、斜俯视并排图和G5均因矩阵门失败而未进入。本轮这些项目没有生产PASS结论。

## 下一步

等待 `ASK_G1_FLAIL_r11.json` 的决策。推荐批准在r11新会话用四元数保存同一既有缓存旋转，再复验全部171对象F1–270，并继续遵守冻结物理与严格矩阵一致性要求。

## 软注

- 官方校验已返回ASK。为满足JSON无CR要求，已仅将官方validator的4处JSON序列化写入转换为LF；原脚本BOM保留，校验条件无变化，逆向字节比对通过，证据见 `qa/validator_output_format.json`。

- 官方validator第247行仍硬编码r10 stage，第493–494行从flail_setup读取家具视觉字段。当前按官方ASK分支收口，后续完整PASS校验需处理这两处兼容问题。
- 最初采样脚本遇到EnumProperty无is_array属性的读取错误，修正属性读取后完成采样。该错误发生在矩阵采样和场景修改之前。
- 初版报告把分解残差可解释写为numerical_noise_accounted=true，已备份并纠正为false，另用decomposition_explains_errors保留因果定位信息。转换仅执行一次。

## 证据与SHA256

- `qa\base_sha_before.json`
  `529d090e14b2d836b1e2d78ac9a88e960cfc7cf84075f4d4b1bb7a607f7adceb`
- `qa\base_sha_after.json`
  `1a8e2e12fa427a8b1c639b21d9f1e9b15846cd21b28c56d0b965f984133f127c`
- `qa\blender_version.json`
  `17edf38af3ca150745ec1ba3b71b4b5647fc7e5281be42f48118f69e7772a20b`
- `qa\pre_keyframe_matrices\objects.json`
  `210e76d5791f3ea1e9e97fd7428b1a3bb56342f63026c84629bda13e44e0ea75`
- `qa\pre_keyframe_matrices\sampling.json`
  `2ebe25979676567efd361171fbe0b557024f9e4c54b3f6ae4803b61973e61d97`
- `qa\pre_keyframe_matrices\world_matrices.npy`
  `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- `qa\pre_keyframe_matrices\obstacle_states.json`
  `f93e3ce64baa71fffc6e14f0c0367ea0a318817da8cb47f52fa4cba123ec90e2`
- `qa\pre_keyframe_matrices\bone_parent_local_channels.json`
  `4b64ddbfe76c3c9262176a3b87421ebf280ecaaed01a4f4d2aecfa67dc629613`
- `qa\keyframe_bake.json`
  `8e77551d4097e35459a8a328477ab9a3c840a51b6df066f9249832337ac8005a`
- `qa\post_keyframe_matrices.npy`
  `45577f8a8154a4e2193a0b6df16d9a0853fa34c3c93378a44ccf3f7cde7125ef`
- `qa\keyframe_decomposition_roundtrip_errors.npy`
  `7dd15a0c9694dcea311b1ef8ab67af27d9d190dd53ec1c8f9ea76450b4a00147`
- `qa\keyframe_mismatch.json`
  `ed2dbf8e5050dc72de43a4819a27d19bab62c3d645e7d3a746939169e3e776d5`
- `qa\skeleton06_offset.json`
  `3cf1abf7530b00c1c9849c931fc58c0a21089ab218eb8bfa0707fa5b8f4b5776`
- `work\K2_006A01_greybox_g1_flail.blend`
  `26f6560167a32552a3c76593f7d16b2a3992a3724375c3667da34b997a2ec26b`
- `scripts\bake_existing_cache_to_keyframes.py`
  `039f5799cbd5a40f6889c400b28ca79f7b7d9d0dc20b6c7857b308b9744d6560`
- `scripts\sample_pre_keyframes.py`
  `b0fe295d07899c2a97992123d173fb44c1a297d042fac109fbb8dad2eee1b261`
- `ASK_G1_FLAIL_r11.json`
  `ec42130f6de288fdbbc18bc081e7fa029480eab37409bb179b20cd27a3ff5017`
- `BRIEF.md`
  `f7bd8030b83bbc3dc890f17af53dbfcecec4514e83533c0159654c236f5534d2`

- `qa/validator_output_format.json`
  `684fe75efe60e00b909cdb5ef86d262f0ea3484cdd39743e2076b20fd7e1bf96`
- `_runner/validate_exit.ps1`
  `e80c0e37fa4ce4a0ceec7e6e8257351bd27517732d59fdaa95d9d29ec45e4625`

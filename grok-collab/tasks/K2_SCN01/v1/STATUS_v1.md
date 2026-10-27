# K2_SCN01 v1 状态

结论：PASS（43 个灰模块、拼装全景与 PNG 均已生成并通过校验）

模块数=43；模块名集合缺失=0；多余=0；纹理问题=0；模块几何失败=0。

渲染设置：Blender 5.2.1 后台模式，EEVEE，1920x1080，RGB PNG，世界深灰，三盏 Area 灯，相机右前上方斜 45° 俯视，去屋顶。
PNG 检查：尺寸 1920x1080，模式 RGB，全灰阶判定 是（最大 RGB 差 3），文件非空。

日志路径：
- logs/blender_build_modules.log
- logs/blender_verify_modules.log
- logs/blender_render_panorama.log

失败计数：0

核心产物 SHA256（小写 hex）：
- K2_SCN01_modules_v1.blend：a4593c8b1208b862c28e00352ac8f5402d3ff226431aba3202bd49a78a06d2ab
- K2_SCN01_ash_studio_assembled_v1.blend：7c2e70989e318549ac1e5d6793c6a2c3a2a7bb144683d10d107adadf3a624a0d
- K2_SCN01_ash_studio_grey_panorama_v1.png：ed65664d51868e5f91b2d4c2aaa4476441a04fcf455e81edae41e56cfbc0ad01
- module_checklist_v1.json：56ebc4b4d10bdf76dd13f08a31b802040d0cc8f611a1f525929bcb0270b8be63

已知问题：Blender 启动日志包含 use_nodes 弃用提示；运行环境还会输出一次非致命的 OpenImageIO 缩略图写入警告。目标 blend、PNG 均已正常写入。

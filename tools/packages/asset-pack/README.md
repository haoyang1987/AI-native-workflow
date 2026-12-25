# K2 角色与街景编译

`k2-asset-pack SOURCE.glb OUTPUT.glb` 输入一个带纹理、单个网格的人形角色。支持 GLB、glTF、FBX 和 Blender 工程；转出的模型须为单一索引三角网格及材质。编译器基于本机 Python 3、NumPy 和 Pillow。转换非 GLB 输入或超过三角面预算时调用 PATH 中的 Blender，macOS 可直接使用 Applications 中的 Blender。

```sh
k2-asset-pack "$K2_SOURCE/hero.glb" tools/packages/asset-pack/dist/hero.glb
k2-asset-pack "$K2_SOURCE/survivor.glb" tools/packages/asset-pack/dist/survivor.glb --tris 2000
node tools/packages/asset-pack/scene-kit.mjs
```

默认检查 3,000 个三角形和 149,999 字节，超限退出码为 1。输出 GLB 旁的 JSON 记录源文件与成品 SHA-256、实际字节、三角面、关节数、动画名和脚底锚点。原样本的英雄保留 56 关节、蒙皮权重、idle 与 run。未带骨架的幸存者按四肢与躯干区域绑定七关节，生成待机和步态。去掉 morph，按每秒最多 12 个采样保留动画关键帧，裁减常量轨。UV/法线/权重量化后嵌入最长边 256 像素的 JPEG；项目可调整纹理尺寸和质量。

使用双脚最低点、脚掌位置和小腿点云推算脚底原点与朝向，绑定姿势统一到 1.75 米、正 Z 方向。朝向歧义会返回错误，可用 `--yaw DEGREES` 指定从源朝向到正 Z 的旋转修正。角色包使用 glTF 标准扩展 `KHR_mesh_quantization`。运行时读取完整骨骼层级，按动作预采样关节矩阵，在 WebGL2 顶点着色器中蒙皮。

`scene-kit.mjs` 从运行时使用的模型构造函数导出墙、六皮砌墙、门、路面、路障、碎屑、建筑、货箱和路灯。输出是带顶点色的 GLB 及每件组件的三角面、字节和 SHA-256 清单。角色、场景导出与包含公司角色的单页包都存放在本地忽略目录。

# 006 v1.3 · K2 原始资产本机盘点

Codex ｜ 2026-11-28（Asia/Shanghai）｜ 仅盘点

根目录 `C:\Users\Administrator\playable_k2\k2_assets_raw\`。递归枚举含隐藏项的磁盘普通文件，扩展名忽略大小写，归档按一个文件计，已有解包副本照计，未去重。顶层 15 个文件，加上 `_unpacked` 的 694 个、`格子衫主角` 的 132 个、`骷髅小兵_01` 的 52 个，共 893 个。

| 实物 | 盘点所见与可用边界 |
|---|---|
| 散装网格与纹理 | 93 FBX，逐项查看路径均为角色或随身配件；0 GLB/glTF。254 PNG（241 张位于“落版帧”，余下在角色类目录），206 TGA 均在角色类目录。未核出可独立接入的仓棚、牌楼、可破砖墙、铺地网格或配套正式纹理。 |
| 角色样本（相对根目录） | `格子衫主角\_unpacked\格子衫主角_绑定动画源文件\格子衫主角\Tex\npc_man_01_d.PNG`；`_unpacked\英雄 (1)\英雄\hero_civilian_1\FBX\hero_civilian_1.fbx`。v1.3 角色绑定仍按 v0.2 试装，详见 [K2 角色说明](BRIEF_K2_SKIN_v02.md)及[已登记的最小角色组](K2_ASSET_INTAKE.md)。 |
| 场景 | 散装有 208 UASSET 与 4 BLEND。例：`_unpacked\塔防场景\买量场景\买量场景.blend` 为 1,755,767,446 字节。`塔防场景.zip` 的目录为 1 BLEND 与 3 JPG。没有拆场景。 |
| UE 归档内的建筑线索 | 只读文件目录：`K2户外探索_UE5.5.rar` 含 1,926 UASSET、30 UMAP；`废土城市Map_UE5.5.rar` 含 531 UASSET、1 UMAP，后者列有 `content/PolygonApocalypse/Meshes/Buildings/SM_Bld_Apartment_01.uasset`。围挡、木和路面也有命名线索。未核其独立导出、材质适配或第三方使用权。 |

可用 `Get-ChildItem -LiteralPath <根目录> -File -Recurse -Force` 重数磁盘文件，`tar.exe -tf <归档路径>` 复核上述三份目录。样本 `废土城市Map_UE5.5.rar` 为 106,983,877 字节，SHA256 `685cef8c337c2af5f050d608f114fa0642cb9e6317381bc753eb9f5db58830e3`。其余归档只计外层文件，未检查内件；此次未转换、试装或验证建筑入包。方案据此保留正式材质覆盖路径，未来只把实际进包且渲染的建筑计为替换。

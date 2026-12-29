# 006「裂巷救援」编辑器对照版

**EDITOR_COMPARE · PASS。** 新包和本阶段证据已齐备。公司 PC 已从解压包运行关卡物理、输入和离屏图形。桌面实拖为 **NOT_RUN**，效果待实拖对照，尚未定稿。

## 包与入口

| 项目 | 交付 |
| --- | --- |
| 可运行包 | `006_editor_compare_playable.zip`，11,160,974 字节，SHA256 `69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5` |
| 本地启动 | 完整解压，进入 `006_editor_compare` 文件夹，双击 `start.cmd`。也可运行 `python serve.py --open`，访问 `http://127.0.0.1:8606/index.html`。需 Python 3，所有资源随包提供。 |
| 编辑、试玩 | 游戏中选「返回工坊」，或打开 `index.html?edit`。在平面图选中并拖动物件，再点「试玩关卡」。默认游戏入口载入包内 `levels/006.json`。 |
| 操作 | 拖左下摇杆走位，拉到外圈边走边甩。按住场景或右下甩链键可原地转圈，松手收势。键盘支持 WASD、方向键和空格。 |
| 制作来源 | 公司 PC BJQJPC-0853，新会话 `01a22b44-58d2-7952-9a11-827d963aff60`。编辑器工作副本 `C:\Users\Administrator\Documents\Codex\2026-11-30\006_editor_compare\whitebox_editor.html`，7,306,285 字节，SHA256 `b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301`。 |
| EFFECT_3 对照原件 | `compare/006_v1.3_effect_3_playable.zip`，6,339,129 字节。交包时复算 SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`，与给定值一致。 |

## 分层验证

| 层级 | 结果 | 本趟依据 |
| --- | --- | --- |
| 能生成 | 已验证 | ZIP 通过 CRC 检查，32 个文件逐项与制作目录相符。解压后的启动服务通过本机 HTTP 返回入口、关卡、模型、贴图和引擎，逐项核对响应字节。[包校验](evidence/package-check.json) |
| 能跑 | 本机离屏已验证，桌面浏览器窗口未验证 | 解压包在 RTX 3060 上用正式相机和 K2 材质完成开局、转身、破墙、进房绘制。合成指针事件经包内摇杆与场景输入处理，GPU 错误为 0。另用测试画布核验工坊原生地图拖动 B-front，运行草稿保存、重开、JSON 往返与试玩分派。[图形运行](evidence/gpu.json) · [工坊核验](evidence/workshop.json) |
| 已在本机实拖 | **NOT_RUN** | 当前进程只读访问 Windows 输入桌面返回错误 5，未取得前台窗口。Chrome 图形子进程启动返回 `0xC0000022`，未向游戏窗口派发鼠标。证据中的操作来自自动输入。[运行环境](evidence/package-check.json) · [浏览器尝试](evidence/smoke.json) |
| 效果是否收口 | **未收口** | 人带链转的可读性、握把发力的份量、穿过破口时的 K2 可见性和左侧长凳附近的手感，仍待桌面实拖与 EFFECT_3 同场景对照。 |
| 是否定稿 | **未定稿** | 本次提交为编辑器对照包。 |

## 实拖验收原话

1. 转圈时角色身体要跟着动，不能只有铁链在甩。一眼能看出是人在带链转；只靠手臂、躯干不转不算过。不设转角度数门。转圈不得挤到左侧长凳。
2. 握把发力甩开，有份量。
3. 沿用已批双门砸开 B-front（Z=−9.00 m），并从同一破口进房。K2_SKIN 全程可见。砸墙速度门 4 m/s 与冲量门 1.15 Ns 不得默改。

## 此包已观测到的行为

- **转圈和避障。** 3.33 秒连续离屏画面记录了按住、身体带链转和松手，100 帧均由本机游戏相机渲染。另一次自动走位贴近 `A-table`，原地转圈前后角色中心保持在 X=−1.196 m、Z=−5.300 m，向右能退出。冻结布局只列木桌，故以该物件核验左侧长凳，指认仍待画面对照。[连续动作片段](evidence/006-grip-motion.mp4) · [转身一](evidence/006-swing-a.png) · [转身二](evidence/006-swing-b.png) · [姿态采样](evidence/k2-poses.json)
- **双门和破口。** 从中轴及左右略偏位置推进，三次均砸开同一 `B-front` 并直行越过原墙。在 GPU 留帧这一趟，一次碰撞速度 18.09 m/s、冲量 0.60 Ns，被拒计。随后两击分别为 6.06 m/s、19.26 Ns 和 7.06 m/s、27.53 Ns，先震裂再破墙，掉落三块唯一砖。进房帧角色中心在 X=0.012 m、Z=−9.948 m。[砸开](evidence/006-b-break.png) · [同一破口进房](evidence/006-b-entry.png) · [接触记录](evidence/gpu.json)
- **完整循环。** 普通输入跑完 12 段墙、6 只骷髅、3 名幸存者归营。36 砖中 20 砖升棚、16 砖入库。36 币中 22 币升球、余 14 币。经过升级地贴继续走不会扣费。相同输入重播得到相同角色与球位置序列、事件和终局资源。[全关结果](evidence/simulation.json) · [输入](evidence/playthrough-input.json) · [事件](evidence/playthrough-events.json)

工坊接入、物理与材质的来源，及还缺的桌面、录屏对照，见[缺口说明](PACKAGE_GAPS_EDITOR_COMPARE.md)。交付与证据的完整哈希见[阶段 EXIT](EXIT_EDITOR_COMPARE.json)。

# NETPUB_GATE_COURSE 全稿 v0.3：源截图 4x 超分补清

日期：2026-11-20（Asia/Shanghai）

## 模型与参数

- 模型：Real-ESRGAN `realesr-general-x4v3`（官方权重，SRVGGNetCompact）
- 权重路径：`/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/work/weights/realesr-general-x4v3.pth`
- 权重大小：4,885,111 字节
- 权重 sha256：`8dc7edb9ac80ccdc30c3a5dca6616509367f05fbc184ad95b731f05bece96292`
- 来源：https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- 推理环境：项目 venv（Python 3.13），`torch 2.15.0+cpu` + `torchvision` + `spandrel 0.4.2`，CPU float32，`torch.set_num_threads(4)`
- 倍率：严格 4x。输出宽高必须是原图的整数 4 倍；不裁切、不补白边，保持原始宽高比与色彩模式（RGB/RGBA）
- 降噪强度：0（未与 WDN 权重混合，避免把小字捻糊）
- 分块：边长超过 256 时用 tile=256、overlap=16 并做重叠融合；较小图整图推理
- RGBA：RGB 通道走超分，alpha 仅 Lanczos 放大，以保留 UI 硬边蒙版
- 输出格式：PNG（`compress_level=6`），不是 JPEG

96 张源图全部完成 4x 超分。原图备份：`S1_FULL_IMG/originals/`；超分结果：`S1_FULL_IMG/upscaled_x4/`（文件名与 PPT 内 `ppt/media/course_src_*.png` 一致）。

## 替换结果

- 课件内 `course_src_*.png` 共 96 张。
- **成功替换进 PPT：92 张**（使用 `upscaled_x4/` 中的超分 PNG）。
- **因文字明显失真而保留原图：4 张**（PPT 内字节与 v0.2 完全一致；超分结果仍保留在 `upscaled_x4/` 与对照图中备查）：
  - `course_src_50.png`：标题「稀有食物盲盒」被超分成类似「10有…」的字形，购买按钮与价签小字也走形。
  - `course_src_69.png`：确认框正文「是否要消耗100个金币进行刷新？」中「消耗 / 剩余」等汉字被改形，问号近似误成「7」；「100」「200/200」数字本身尚在。
  - `course_src_79.png`：启动页主标题「寻龙」「进入游戏」尚可，但底部「健康游戏忠告」法条细字笔画明显幻觉化。
  - `course_src_90.png`：账号/电话等较大字尚可，但「记住密码 / 遇到问题」及本已极糊的健康游戏忠告行被幻构成伪字形。
- **未改任何幻灯片 XML、关系文件、备注、布局、文案或法规口径。** zip 内除上述 92 个媒体文件外，其余条目（含 `image1.png`–`image8.png` 模板装饰图）字节与 v0.2 一致；条目名单与顺序一致。
- **未改第 51 页浮动服务费表待核数字。** 原图差额第 1 行仍为 8460、第 3 行仍为 370（与前两列相减 8560 / 270 不符），按原稿保留，页上原有待核标注仍在。

## 交付文件

源 v0.2 **未被覆盖**（sha256 仍为 `554d55c2b200604c402fad06689dff85639688c3b6efafba8ddc4a3f381f9130`，15,781,647 字节）。

| 文件 | 绝对路径 | 字节 | sha256 |
| --- | --- | ---: | --- |
| 新 PPTX | `/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/NETPUB_GATE_COURSE_full_v0.3.pptx` | 152,781,704 | `66b0013223890e7fd9cd7f069442764fb7e6e39e50b74d0e6cbaa8cd649d64cb` |
| 新 PDF | `/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/NETPUB_GATE_COURSE_full_v0.3.pdf` | 22,594,670 | `08b97602ced47bb71796aed82a2311010d85ef2382df30cde9a84490a9f34c46` |

- PDF 由本机 LibreOffice 25.2.3.2（`impress_pdf_Export`）从 v0.3 PPTX 导出。
- PDF 页数：**87**；页面尺寸：**1919.99 × 1080 pts**（16:9，与 v0.2 PDF 相同）。
- PPTX 体积明显增大（约 15.8MB → 152.8MB）是因为 92 张图变成了 4 倍分辨率的 PNG；这是预期结果，不是又嵌了一遍无关媒体。
- PDF 体积约 22.6MB（v0.2 约 20.4MB）。LibreOffice 导出时会对位图再采样，预览/打印请以 PPTX 中的像素为准。

## 目视质检

对照拼图（左：原图 nearest 放大至 4x；右：超分）均在 `S1_FULL_IMG/compare/`：

| 对照文件 | 结论 |
| --- | --- |
| `compare/compare_course_src_47.png`（第 51 页浮动服务费表） | **通过并替换。** 行列数字均保真：38940 / 47500 / **8460** / 9.8%；2020 / 3000 / 980 / 19.5%；330 / 600 / **370** / 37.4%。表头可读，边缘更清楚。未改待核差额。 |
| `compare/compare_course_src_46.png`（固定服务费表） | **通过并替换。** 低级房 13200 / 12800 / 800 / 400，高级房 3400 / 3000 / 800 / 400，数字与表头保真，格子更锐。 |
| `compare/compare_course_src_3.png` | **通过并替换。** 「经验值奖励」、20%、XP5% 保持正确，边缘更利落；「值」略平滑但不是错字。 |
| `compare/compare_course_src_93.png`（小字忠告） | **通过并替换。** 「适当游戏益脑，沉迷游戏伤身。合理安排时间，享受健康生活」及版本信息保真，「适当」橙框仍在。 |
| `compare/compare_course_src_27.png`（酒吧场景） | **通过并替换。** 场景明显更清；「酒吧」、计时 02:11:44 保真。 |
| `compare/compare_course_src_42.png`（PUBG 海报） | **通过并替换。** PLAYERUNKNOWN'S BATTLEGROUNDS、FREE WEEKEND、JUNE 4TH-8TH、PLAY FOR FREE ON STEAM 保真且更锐。 |
| `compare/compare_course_src_69.png`（确认框） | **未通过，PPT 保留原图。** 源图已偏糊，但正文可辨；超分后关键汉字与问号明显改形。 |
| `compare/compare_course_src_90.png`（登录/忠告细字） | **未通过，PPT 保留原图。** 较大标识尚可，细字与忠告行出现伪字形。 |

另外抽查了多张文字/数字较密的图（如 `88/95/96` 健康忠告与公告、`87` 道具不足与货币数字、`8` 升级百分比与 1700000、`53/52` 砸金蛋文案、`80` 表单等）。除上面列出的 4 张回退外，未见明显把数字或法条用语改成另一个字/数的情况。部分原本就已经看不清的细字，超分后仍然受源分辨率限制，或略带生成感，但不构成「改成错字」的替换否决。

新版页面预览（144 dpi，3840×2160 PNG）在 `S1_FULL_IMG/previews/`：

- `/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/previews/slide_019.png`
- `/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/previews/slide_051.png`
- `/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/previews/slide_054.png`
- `/workspace/tasks/NETPUB_GATE_COURSE/S1_FULL_IMG/previews/slide_084.png`

预览确认：第 19 页「经验值奖励 / 20% / XP5%」正确；第 51 页嵌入表数字与待核差额未改；第 54 页「免费砸金蛋」「花费 10000 游戏币」「确定 / 放弃」正确；第 84 页「健康游戏公告」橙框及四句忠告正文正确。

## 说明与未完成项

- 这是对源课件嵌入截图的补清，**不是**找到了更高清原拍。源图几乎都宽 &lt;800px（多数 &lt;400px），4x 后在 16:9 画布上的有效 PPI 大约提高 4 倍，1080p 下的拉伸会减轻，但把极小的源像素放大后仍不可能达到矢量/重排的锐度。
- 未做配音、字幕或视频；未改 S0 样片、未动参考音频、未覆盖 `S1_FULL/` 已交付的 v0.2。
- 未用 PowerPoint 本机逐页打开核对显示效果（box 上用 LibreOffice 导出 PDF 并抽查了上述预览页）。若在 Microsoft PowerPoint 中打开时个别图片占位有异常，请反馈。

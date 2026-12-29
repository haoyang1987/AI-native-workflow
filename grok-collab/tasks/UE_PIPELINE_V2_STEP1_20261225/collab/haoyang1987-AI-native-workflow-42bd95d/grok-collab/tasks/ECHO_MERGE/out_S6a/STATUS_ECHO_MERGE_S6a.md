结论：进行中

## 已完成步骤

- 已按本阶段范围读取 `in/AGENTS_S6.md`、`in/ECHO_RULES_S6a.md`、`in/BRIEF_ECHO_MERGE_S6_typing.md` 和指定的 S5b-3 风格参考；没有读取其他历史/任务文件，没有联网。
- 已先写入本 STATUS 骨架；后续所有写入均在 `out_S6a/`，没有改 `in/`、`base/`、`runner/` 或正式工程代码。
- 已用 `scripts/draw_s6a.py` 以 Pillow 直接绘制四张 iPad 线框图，使用指定 `C:\Windows\Fonts\msyh.ttc`，没有安装包。
- 已生成 `layout_spec_S6a.json`，并将实际绘制的矩形统一记录为 `[x, y, w, h]`。
- 已生成 `LAYOUT_S6a.html`，四张 PNG 以 `data:image/png;base64` 内嵌；已核对解码后的 PNG 字节与 `shots/` 文件一致。
- 已完成尺寸、键盘上沿、元素集合、默写态隐藏字段、无外链、无 pdf/webp 检查；`runner/gate_s6a.py selftest` 返回 `SELFTEST_RESULT=PASS`。

## 设计与硬约束核对

- 竖屏画布为 `820×1180`，软键盘占位为 `[0,860,820,320]`；横屏画布为 `1180×820`，软键盘占位为 `[0,420,1180,400]`。两种高度都是假设值，图上明确写有「软键盘高度为假设值（含联想栏）」。
- 四张图的释义、发音按钮、输入区、即时对错反馈位、回炉计数、提交/跳过、`Enter 提交 · Tab 跳过` 均在键盘上沿之前；规格校验逐个确认元素下边缘不超过键盘上沿。
- 拼写态显示占位释义、发音按钮、占位音标、首字母和长度下划线格、逐字母红/绿反馈；默写态只给释义和发音，明确标注「默写态不显示音标」「默写态无提示」，输入改为单行整词，反馈放在整词提交后的判定位。
- 错词回炉计数统一示意为「回炉 2 / 本轮剩余 5」。输入区仅显示空格或单个首字母占位，没有目标英文单词的完整拼写；完整答案未写入 PNG、HTML、STATUS 或 `layout_spec_S6a.json`。
- 横屏空间紧，采用左右两栏；顶部已标注「底栏 / 侧栏收起，顶部压缩」，并把题面、输入、反馈和操作压在同一张卡片中。

## TypeWords 借鉴边界

借鉴：拼写到默写的逐级加难、错误词进入回炉队列的交互思路。未借：TypeWords 的代码、文案、词库、图标、样式和任何外部资源；本阶段只做静态布局示意，不做功能小样或正式代码。

## 产物清单与 SHA256

- `shots/s6a_spell_portrait.png`：`4f8bef3f531e4859b2f209e839138b9b707e00d3e2f5e637274714d1ae9960fe`
- `shots/s6a_spell_landscape.png`：`45a342e70c2c105b6b24955305f4e844e12a8b20ecf38e9bc275192cf5141974`
- `shots/s6a_dictation_portrait.png`：`88bc381144b190e6d2a60e91ca26f539ec2f9eb86c060cfb0ccac67337bc064f`
- `shots/s6a_dictation_landscape.png`：`6955904976c402a926b8e2ef764f2088d269508d99b72c1bc5c94b4667bb4e92`
- `LAYOUT_S6a.html`：`4d203650e40d9ddab6cc25c28020fb3c5cd560423428f31df95688ba2178dafd`
- `layout_spec_S6a.json`：`bbf3249e252021fc086801f93aed3e2d07ccc3c66ef98e09b5106dbd51165471`
- `scripts/draw_s6a.py`：`4cf69943b243c072cdc63799932d8907be293cfb8b359f93349c69ced0b7f6da`
- `STATUS_ECHO_MERGE_S6a.md` 与 `EXIT_ECHO_MERGE_S6a.flag` 的最终 SHA 将由收尾 flag 的真实 evidence 行记录。

## 待浩洋确认的问题

暂无阻塞本阶段交付的问题。若进入下一阶段，再确认是否沿用当前占位文案、软键盘灰阶和横屏左右两栏密度。

## gap

本阶段没有真实 iPad 软键盘运行时截图，也没有做功能判定、错词回炉、排期写回或单测；这些属于 BRIEF 指定的下一阶段。软键盘高度、联想栏内容和按键间距是示意假设，需在真实交互阶段按设备实测调整。

结论：PASS

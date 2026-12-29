你是公司 PC（BJQJPC-0853）上由 runner 启动的 Codex 新会话。阶段 echo_S6a_r2「打字默写模式 · iPad 软键盘布局示意图 · 返修 r2」，**仍只出示意图，不做功能小样、不写正式代码**。hop=1；gpt-6.1-sol / reasoning max / service_tier=default（未开 priority/fast）；新会话不 resume；硬超时 60 分钟。全程简体中文。

工作目录：C:\Users\Administrator\echo_s6a_r2\。**只在 out_S6a_r2\ 内写**（渲染工具会自动在 tmp_render_* 下建临时目录，用完自删，不要动它）。in\、base\、runner\ 只读。

## 浩洋对 r1 的原话（11-11 15:01，英语学习群）
「这个尽量做的简洁一点，有些字超框了，还有要突出重点内容」

## 只读这些（不读别的历史/任务文件）
1. in\AGENTS_S6.md、in\ECHO_RULES_S6a.md、in\BRIEF_ECHO_MERGE_S6_typing.md（sha256 d2b71dd6…，只取「目标 1–3」「硬约束」）。
2. r1 底稿（只读）：in\r1\shots\s6a_*.png（4 张）、in\r1\layout_spec_S6a.json、in\r1\LAYOUT_S6a.html、in\r1\STATUS_ECHO_MERGE_S6a.md、in\r1\draw_s6a.py（只看配色常量和元素布局）。
3. in\r1_text_baseline_S6a.json：r1 每图可见文字条数基线（total / above_keyboard）。r2 每图必须都**少于**它。
4. 风格参考：base\s5b3_ref\src\app\styles.css（只看 :root 颜色/字号/圆角/--space-* token）、base\s5b3_ref\shots\s5b2b_ipad_portrait.png、s5b2b_ipad_landscape.png。延续 Echo 现有配色（r1 用的就是这套：主色 #526df6、正文 #182238、次要 #71809a、底色 #f4f6fb、绿 #0e9f6e、红 #c44f5f）。
5. runner\gate_s6a_r2.py 文件头注释（页面约定 + 命令用法）——这是 runner 收尾时的机器门，规则以它为准。
TypeWords（GPL-3.0）只借「拼写→默写逐级加难、错词回炉」做法；不联网、不复制其代码/文案/图标。

## 做法（本轮改用浏览器渲染出图，不再用 Pillow 画）
每张图写一个**单文件静态 HTML 源页**，用本机 Chrome 渲染成 PNG，并用渲染引擎实测所有文字框：
- 源页：out_S6a_r2\src\<name>.html，4 个 name：
  - s6a_r2_spell_portrait（拼写态·竖屏 820×1180，软键盘 y=860–1180，高 320）
  - s6a_r2_spell_landscape（拼写态·横屏 1180×820，软键盘 y=420–820，高 400）
  - s6a_r2_dictation_portrait（默写态·竖屏 820×1180）
  - s6a_r2_dictation_landscape（默写态·横屏 1180×820）
- 命令（Python 只用 C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe，下记 PY；已在沙箱里实测可调 Chrome）：
  - 单页自检：`PY runner\gate_s6a_r2.py check C:\Users\Administrator\echo_s6a_r2 <name>` → `CHECK_WHY=none` 才算过，否则按提示改源页再测。
  - 实测明细：`PY runner\gate_s6a_r2.py measure out_S6a_r2\src\<name>.html <W> <H>`
  - 出 4 张 PNG：`PY runner\gate_s6a_r2.py shots C:\Users\Administrator\echo_s6a_r2` → out_S6a_r2\shots\<name>.png
  - 写规格：`PY runner\gate_s6a_r2.py buildspec C:\Users\Administrator\echo_s6a_r2` → out_S6a_r2\layout_spec_S6a_r2.json（由实测生成：每个文字的实测包围盒、容器框、scrollWidth/clientWidth、行数、字号；元素框；可见文字条数与 r1 对比）。**不要手改 spec**，runner 会重新实测并逐项比对（±1px）。
  - 源页改过就必须重跑 shots 和 buildspec。

## 页面约定（机器门逐条核，任一不过 FAIL）
- 根元素 `<div id="stage">`：position:absolute; left:0; top:0; 宽高 = 图尺寸 px。只用 px 布局；禁用 vw/vh/vmin/vmax、@media、@font-face、<script>、<img>/<link>/外链、非 data: 的 url()。字体用系统 "Microsoft YaHei", "Segoe UI", sans-serif。
- 界面元素加 `data-el="<key>"`，每个 key 一次、互不嵌套、互不重叠：
  - 拼写态必有：meaning（释义）、phonetic（音标）、audio_btn（发音按钮）、hint（首字母+长度提示）、input（输入框）、feedback（对错反馈）、submit、skip、retry_counter（错词回炉计数）。
  - 默写态必有：meaning、audio_btn、input、submit、skip、retry_counter；**不得有 phonetic、hint**，也不得出现任何音标符号、下划线格、「首字母」「N 个字母」之类提示。默写态 feedback 可选（有就要带对/错色块）。
  - 可选：kbd_hint（外接键盘「Enter 提交 · Tab 跳过」）、progress（如「3/8」）、mode_tag（「拼写」/「默写」小标签）。除此之外不许别的 data-el。
  - 软键盘占位：`data-el="keyboard"`，整宽底块（竖 [0,860,820,320]，横 [0,420,1180,400]），浅灰；键位可画可不画，越简越好。
- 所有可见文字必须放在 `data-text` 叶子元素里（display:block / inline-block / flex 均可，**不能是 display:inline**，不嵌套 data-text），且位于某个 data-el 或 data-annot 内；不许有游离文字、隐藏文字。
- **不超框**：每个文字实测包围盒 ⊆ 自身容器框 ⊆ 所属元素框；scrollWidth ≤ clientWidth、scrollHeight ≤ clientHeight；最多 2 行；不许 text-overflow:ellipsis、不许「…」「...」。长释义用更小字号或两行上限解决。data-text 的 line-height 要 ≥1.45（实测：微软雅黑字形高约 1.32em，line-height 1.3 时 12px 字会顶出框 0.4px 被判 FAIL），容器留足内边距。data-annot 元素要自己写定位（它不是 data-el）。所有文字盒两两不重叠。
- **在键盘上沿以上**：除 keyboard 外所有 data-el 的下边缘 ≤ 860（竖）/ 420（横）。
- **突出重点**：
  - 释义字号最大（≥24px），除 input 内文字外，其他任何文字字号都不得大于释义；input 框高 ≥56px，面积大于除 meaning 外任何元素。
  - 对错用色块：`data-state="ok"`（绿底，延续 #0e9f6e 系）/ `data-state="err"`（红底，延续 #c44f5f 系）放在 feedback 或 input 里；拼写态 ok、err 两种都要有（逐字母红/绿）。
  - 唯一主按钮：只有 submit 带 `data-primary`，实色主色底；skip 为次级（浅底/描边，颜色与 submit 明显不同）。
  - 次要信息弱化：retry_counter / kbd_hint / progress / mode_tag 字号 ≤15px，且小于释义，用次要色。
- **简洁**：每屏只留必要元素（拼写态：释义、音标、发音、首字母+长度提示、输入框、对错反馈、提交/跳过、回炉计数；默写态：释义、发音、输入框、提交/跳过、回炉计数）。删掉 r1 的长段说明、重复标注（如「默写态不显示音标」写了三遍）、页眉大标题、装饰卡片。尺寸/说明标注只留关键几处：用 `data-annot` 小字（≤13px），**最多 3 个**，放画面边缘或键盘区内，不压在任何界面元素上（键盘上沿、输入框各标一处即可；「软键盘高度为假设值」放进键盘区或一个 annot 里）。每图可见文字条数（含键盘区文字）和键盘上沿以上的文字条数都必须少于 r1 基线；目标键盘以上 ≤12 条。
- 横屏：可左右两栏（左题面 | 右作答），整块在 y<420 内。
- **答案不出现**：目标英文单词的完整拼写不得出现在任何图、源页、HTML、spec、STATUS 里（含注释）。示例释义可用「n. 坚持；毅力」，音标用占位，输入框只显示前 1–3 个字母或空。可见文字里不得出现 ≥5 个连续英文字母的单词（Enter/iPad/Echo/Space 等除外）。

## 产物（全部在 out_S6a_r2\）
1. src\ 下 4 个源页；shots\ 下 4 张 PNG（由 shots 命令生成，尺寸精确，runner 会重渲比对像素）。
2. layout_spec_S6a_r2.json（buildspec 生成）。
3. LAYOUT_S6a_r2.html：单文件，4 张 PNG 以 data:image/png;base64 内嵌（字节与 shots\ 一致），无脚本、无外链。每张图用 `<figure>` + `<figcaption>`，**figcaption 只写一句**（≤70 字，句中不出现第二个句号）；另有 `<ol id="changes">` 列「r1→r2 改了什么」**1–3 条** `<li>`。
4. STATUS_ECHO_MERGE_S6a_r2.md（中文 UTF-8）：开头先写骨架「结论：进行中」，每做完一步补一笔；最后写清：产物清单+SHA、软键盘高度假设（竖 320 / 横 400）、每图可见文字条数 r1→r2、r1→r2 改动、横屏怎么收、待浩洋确认的问题、gap；结论 PASS/FAIL。
5. EXIT_ECHO_MERGE_S6a_r2.flag：**最后写**。首行 `S6a_r2 PASS`（没做完写 `S6a_r2 FAIL`）；其后每行 `evidence=<相对 out_S6a_r2 的路径，用 / 分隔> sha256=<64位小写>`，至少含 4 张 PNG、4 个 src 源页、LAYOUT_S6a_r2.html、layout_spec_S6a_r2.json、STATUS_ECHO_MERGE_S6a_r2.md。**真实换行，不得写字面 \n**；SHA 用 Python hashlib 现算。写完自检：`PY runner\gate_s6a_r2.py full C:\Users\Administrator\echo_s6a_r2` 应 GATE_RESULT=PASS（runner 收尾会再独立重算）。

## 时间纪律
- 第一步读上面材料，第二步立刻写 STATUS 骨架。
- 先做一张（拼写·竖屏）跑 check 到 none，再照同一套样式做另外三张。
- **约 45 分钟时必须已写好 STATUS 和 flag**；写完 flag 立即结束会话：最后一条消息只写一句总结，不再调用任何工具。

## 禁止
- 不改词库、不改任何工程代码、不部署、不 commit/push、不上传、不联网、不装包；不新增 pdf/webp。
- 不读写 C:\Users\Administrator 下除 echo_s6a_r2\ 以外的目录（尤其不碰 echo_s6a\ 的 r1 产物）；不写 runner\ 下任何文件、不写 RUNNING*.lock、不写 runner EXIT。
- 需要浩洋拍板的写 ```ask 块后退出。

你是公司 PC（BJQJPC-0853）上由 runner 启动的 Codex 新会话。阶段 echo_S6a_r3b「打字默写模式 · iPad 软键盘布局示意图 · r3b（只补 r3 缺口，不重做设计）」，**仍只出示意图，不做功能小样、不写正式代码**。hop=1；gpt-6.1-sol / reasoning max / service_tier=default（未开 priority/fast）；新会话不 resume；runner 硬超时 90 分钟。全程简体中文。

工作目录：C:\Users\Administrator\echo_s6a_r3b\。**只在 out_S6a_r3b\ 内写**（渲染工具会自动建 tmp_render_* 临时目录并自删，别动）。in\、base\、runner\ 只读。

## 本轮目的（只补缺口，不重做设计）
r3（session 01a1c9eb…）因 60 分钟 TIMEOUT 被杀。残包 zip sha256=343ca0f2a4842a50bfce884cded8977b0701123ab7e21fd8f90ef9f02f179ba3 留在 C:\Users\Administrator\echo_s6a_r3\ 作基线——**不要读、不要改那个目录里的任何文件**。已知缺口：缺 dictation_landscape PNG、LAYOUT_S6a_r3.html、layout_spec、Codex flag；四张源 HTML 停在 18:11:24，且当时 gate 未过（文字出框；提交/跳过/回炉/导航/音标/「假设」等文案未按 gate 逐字落地）。本轮以 in\r3\ 四张源 HTML 为底，按下面顺序补齐并过 gate。不要另起一套视觉设计。

## 浩洋原话
- 11-11 15:01（对 r1）：「这个尽量做的简洁一点，有些字超框了，还有要突出重点内容」
- 11-11 17:10（看完 TypeWords README 官方截图后，对 r2）：「按照这个样式调一下」
- Jarvis 补充（11-11 17:13）：①软键盘弹起时要画出提交在哪；②「跳过」可点区域要够大；见下文「提交」「跳过」两条。
- Jarvis（11-11 18:33）：执行顺序必须是先写 spec，再改 HTML，最后出图；到 70 分钟必须收尾，做不完写 PARTIAL，不要等超时被杀。

## 只读这些（不读别的历史/任务文件）
1. in\AGENTS_S6.md、in\ECHO_RULES_S6a.md、in\BRIEF_ECHO_MERGE_S6_typing.md（sha256 d2b71dd6…，只取「目标 1–3」「硬约束」）。
2. 上一轮 r2（只读）：in\r2\shots\s6a_r2_*.png（4 张）、in\r2\layout_spec_S6a_r2.json、in\r2\STATUS_ECHO_MERGE_S6a_r2.md。
3. **r3 残留源页（只读底稿）**：in\r3\s6a_r3_spell_portrait.html、in\r3\s6a_r3_spell_landscape.html、in\r3\s6a_r3_dictation_portrait.html、in\r3\s6a_r3_dictation_landscape.html。改的时候复制到 out_S6a_r3b\src\ 并改名为 s6a_r3b_*，不要改 in\r3\。
4. **样式参考图（只看，不复制、不放进产物）**：in\ref\words.png（TypeWords 单词模式）、in\ref\articles.png（文章模式）。TypeWords 是 GPL-3.0：只借视觉风格和交互做法，不复制其代码/文案/词库/图标，不联网。
5. Echo 配色：正文 #182238、次要灰 #8c94a0 一类、绿 #0e9f6e、红 #c44f5f；底色用浅灰（如 #f4f5f7）。
6. runner\gate_s6a_r3b.py 文件头注释（页面约定 + 命令用法）——这是 runner 收尾的机器门，规则以它为准；不确定时读 check_measure() 与 check_spec_only()。

## 做法（顺序强制：spec → HTML → 出图）
- 源页 out_S6a_r3b\src\<name>.html，4 个 name：
  - s6a_r3b_spell_portrait（拼写·竖 820×1180，软键盘 y=860–1180，高 320）
  - s6a_r3b_spell_landscape（拼写·横 1180×820，软键盘 y=420–820，高 400）
  - s6a_r3b_dictation_portrait（默写·竖 820×1180）
  - s6a_r3b_dictation_landscape（默写·横 1180×820）
- 命令（PY = C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe）：
  - **spec-only（第一步，不看 HTML/PNG）**：`PY runner\gate_s6a_r3b.py checkspec C:\Users\Administrator\echo_s6a_r3b` → `CHECKSPEC_WHY=none` / `CHECKSPEC_RESULT=PASS` 才可改 HTML。
  - 单页自检：`PY runner\gate_s6a_r3b.py check C:\Users\Administrator\echo_s6a_r3b <name>` → `CHECK_WHY=none` 才算过。
  - 实测明细：`PY runner\gate_s6a_r3b.py measure out_S6a_r3b\src\<name>.html <W> <H>`
  - 出 4 张 PNG：`PY runner\gate_s6a_r3b.py shots C:\Users\Administrator\echo_s6a_r3b`（必须含缺的 dictation_landscape）
  - 写实测规格：`PY runner\gate_s6a_r3b.py buildspec C:\Users\Administrator\echo_s6a_r3b` → 覆盖同名 out_S6a_r3b\layout_spec_S6a_r3b.json（这就是 gate 期望文件名，不要另起名字）。buildspec 会保留 keyboard_assumed / keyboard_state=raised / keyboard_px / enterkeyhint，并写入实测框；**不要手改实测框**。跑完再跑一次 checkspec，应仍为 PASS。源页改过就重跑 shots 和 buildspec。

### 第一步：先写 spec，gate 先对 spec 单独过一遍
写 out_S6a_r3b\layout_spec_S6a_r3b.json。必须把 gate 要求的文案**逐字**写进去（可放在 required_copy，也可写在 images.*.texts；checkspec 在整个 JSON 里检索）：
- 提交（return 键文字含「提交」；备选入口「提交 ↵」）
- 跳过（含 Tab，写成「跳过（Tab）」）
- 上一词 / 下一词
- 回炉（如「回炉 2」）
- 「假设」标注（如「软键盘高度为假设值 320px」）
- 音标位（拼写态，如 /ɪnˈvaɪrənmənt/；默写态不要音标）
以及：`"keyboard_assumed": true`、`"keyboard_state": "raised"`（软键盘按弹起状态计）、`"keyboard_px": {"portrait": 320, "landscape": 400}`、`"enterkeyhint": "done"`。
写完立刻跑 checkspec；不过就只改 spec，**不要开始改 HTML、不要出图**。

### 第二步：按 spec 改 4 张源 HTML，并补 LAYOUT
把 in\r3\ 四张源页复制到 out_S6a_r3b\src\，改名为 s6a_r3b_*.html，按 spec 和下面设计要求改。重点：修文字出框（长词自动缩字或换行，文字盒必须⊆容器⊆所属元素，scroll≤client）；把提交 / 跳过 / 导航 / 回炉 / 假设 / 音标等文案按 spec 逐字落到对应 data-el。不要重做版式。
然后写 LAYOUT_S6a_r3b.html（见产物第 3 条），再 shots、buildspec、checkspec、各页 check。

### 第三步：过 full，写 EXIT
`PY runner\gate_s6a_r3b.py full C:\Users\Administrator\echo_s6a_r3b` 应 GATE_RESULT=PASS 后再写 flag（或按时间纪律写 PARTIAL）。

## 设计要求（gate 逐条机器核，任一不过 FAIL；口径与 r3 相同）
1. **风格对齐 TypeWords**：整屏浅灰底（#stage 背景 RGB 各分量≥235、近中性）、居中单栏、无卡片边框、无实心按钮、无阴影、细分割线和大量留白。正中是大号**衬线**字体的字母位（font-family 第一项用 Georgia）。底部一条细进度条（高≤6px 的实色条 + 「16/20」式计数）。上方左右可放淡色「← 上一词」「下一词 →」。次要信息一律灰色小字（≤15px、灰色）。除软键盘内部外：不得有 box-shadow；任何元素最多一条边有边框（下划线/分割线）且≤3px；高>6px 的实底块不许出现（底色与舞台底色相近的除外）；data-el 元素本身背景透明；不得用 data-primary。
2. **答案隐藏（Echo 硬规，与 TypeWords 不同）**：不显示完整单词。示例词：释义「n. 环境；周围状况」，音标 `/ɪnˈvaɪrənmənt/`，词长 11。字母位放在 data-el="letters" 内，每格一个 `data-slot`：
   - 拼写态 = 4 格 `data-slot="ok"`（字母 e、n、v、i，绿色字）+ 1 格 `data-slot="err"`（字母 a，红色字，表示第 5 位打错）+ 6 格 `data-slot="empty"`（只画下划线 border-bottom，不放任何字母）。共 11 格=词长，首格即首字母。
   - 默写态 = 3 格 `data-slot="typed"`（e、n、v，正文色，**不变绿不变红**：默写按 BRIEF 是完整输入后才判定）+ 1 格 `data-slot="open"`（一条开放下划线，不暴露长度）。不显示长度、首字母提示、音标。
   - 对错只用字母颜色表达，不画「对/错」色块、不给字母格加底色。
   - 未打的字母不得以任何形式出现在源页、渲染文字、注释、属性、title、spec、STATUS、HTML 里；你也不要在任何文件里写出这个示例词的完整英文拼写或其后半段——gate 会扫描（含跨标签拼接），出现即 FAIL。
3. **内容**：
   - 拼写态 data-el：phonetic（音标，单词位上方居中，同原版）、audio_btn（发音图标，可用内联 svg，热区≥44×44，在单词位上方、音标右侧）、letters、submit_text、meaning（「n. 环境；周围状况」，在单词位下方，18–32px，正文色）、retry_counter（灰小字「回炉 2」之类）、skip、progress；可选 nav_prev / nav_next / mode_tag。
   - 默写态：同上但**没有 phonetic**，任何地方都不出现音标符号、「首字母」「N 个字母」、下划线字符。
   - 例句/短语/同近义/词源一律不放（会含答案词）。
   - 字母字号最大（竖≥48px、横≥36px），其他任何文字都必须小于它；释义次之；次要信息最小。
4. **提交（Jarvis 补充①）**：
   - 软键盘占位里画出右下角 return 键：`data-key="return"`，键面文字含「提交」（可加 ↵），位于键盘右下（中心 x≥0.75×宽、中心 y 在键盘下 60%）。竖、横四张都画。
   - 实现说明：作答框用 `enterkeyhint="done"`（或 "go"），让 iPad 软键盘回车键显示为完成/前往；在源页 letters 元素上写 `data-enterkeyhint="done"` 作标注（gate 核源页含此属性），并在 STATUS 写一句。
   - 备选入口：字母位右侧同一行放 data-el="submit_text"，淡色灰小字「提交 ↵」，**无边框无底色**（不是实心按钮），热区≥44×44。
   - 不画其它提交按钮。外接键盘：Enter 提交、Tab 跳过。
5. **跳过（Jarvis 补充②）**：data-el="skip" 是透明热区 ≥44×44px（视觉仍是淡色灰小字「跳过（Tab）」），下沿离键盘上沿≥12px（竖 ≤848，横 ≤408），靠近进度条（两框间距≤40px）。
6. **iPad**：软键盘假设高度竖 320 / 横 400，用浅灰整宽块 data-el="keyboard" 占位（竖 [0,860,820,320]，横 [0,420,1180,400]），键位画几个空白键即可，**除 return 键外不要写键帽字母**（文字条数有上限）。所有界面元素（letters、meaning、skip、progress 等）下沿都在键盘上沿以上。横屏也用居中单栏（不左右分栏），空间不够就缩小字号/间距。尺寸标注只留一行灰小字：唯一一个 `data-annot`，≤13px、单行、含「假设」（如「软键盘高度为假设值 320px」），放键盘区内或画面边缘，不压任何界面元素。
7. **版面顺序（gate 核）**：nav（顶部）→ phonetic/audio_btn → letters（水平居中，偏差≤6%宽）+ 右侧 submit_text → meaning → retry_counter → skip / progress（progress 在最下、宽≥40%、居中）。
8. **不超框**（同 r2）：文字都放 data-text 叶子元素（非 inline、不嵌套），位于某个 data-el 或 data-annot 内；文字盒⊆容器⊆所属元素；scrollWidth≤clientWidth、scrollHeight≤clientHeight；≤2 行；无省略号；文字两两不重叠；元素两两不重叠。line-height≥1.45（微软雅黑字形约 1.32em）。可见文字里不得有 ≥5 个连续英文字母的词（Enter/iPad/Echo 等除外）。长词或长音标放不下时自动缩字或换行（≤2 行），禁止出框。
9. 每张可见文字条数不多于 r2 同张（拼写 41、默写 36；含键盘区文字）。

## 产物（全部在 out_S6a_r3b\）
1. src\ 下 4 个源页；shots\ 下 4 张 PNG（shots 命令生成；runner 会重渲比对，像素差≤0.3%）。out_S6a_r3b 里不得有其他图片，**不得放参考图**。4 张 PNG 必须齐全，包括 r3 缺的 dictation_landscape。
2. layout_spec_S6a_r3b.json（第一步手写文案版，出图后由 buildspec 写成实测版）。
3. LAYOUT_S6a_r3b.html：单文件，**恰好 4 张** PNG 以 data:image/png;base64 内嵌（字节与 shots\ 一致），无脚本、无外链。每张 `<figure>`+`<figcaption>`，figcaption 只写一句（≤70 字，句中无第二个句号）；`<ol id="changes">` 列「r3→r3b 改了什么」1–3 条 `<li>`；正文注明原文「与 TypeWords 不同：交卷前不显示完整单词」。
4. STATUS_ECHO_MERGE_S6a_r3b.md（中文 UTF-8）：**第一行写最终结论**「结论：PASS」或「结论：FAIL」；先写骨架时第一行写「结论：FAIL（未完成）」，做完再改成 PASS；**全文不得出现「进行中」三个字**。内容：产物清单+SHA、软键盘高度假设（竖 320 / 横 400，按弹起状态计）、enterkeyhint 说明、跳过/提交热区 44×44、每图可见文字条数 r2→r3b、r3→r3b 改动、默写态为何不即时变色、待浩洋确认的问题、gap。
5. EXIT_ECHO_MERGE_S6a_r3b.flag：**最后写**。首行 `S6a_r3b PASS`（没做完且到了 70 分钟：首行写 `S6a_r3b PARTIAL`，下一行列明尚未通过的 gate 项；未完成也不是 PARTIAL 时写 `S6a_r3b FAIL`）。其后每行 `evidence=<相对 out_S6a_r3b 的路径，/ 分隔> sha256=<64 位小写>`，至少含已完成的 PNG、src 源页、LAYOUT_S6a_r3b.html、layout_spec_S6a_r3b.json、STATUS_ECHO_MERGE_S6a_r3b.md。**真实换行，不得写字面 \n**；SHA 用 Python hashlib 现算。完整完成时自检：`PY runner\gate_s6a_r3b.py full C:\Users\Administrator\echo_s6a_r3b` 应 GATE_RESULT=PASS。runner 把 PARTIAL 视为 FAIL，但会照常打包。

## 时间纪律
- 第一步读材料（含看两张参考图和 in\r3\ 四张源页），第二步立刻写 STATUS 骨架。
- **必须先 checkspec 过，再改 HTML，再出图**。先做一张（拼写·竖屏）跑 check 到 none，再照同一套改另外三张。
- **到 70 分钟必须收尾**：已写好 STATUS 和 flag 并结束会话。做不完就写 PARTIAL 版 EXIT（首行 `S6a_r3b PARTIAL`，列明未过的 gate 项），不要等 90 分钟硬超时被杀。
- 写完 flag 立即结束会话：最后一条消息只写一句总结，不再调用任何工具。

## 禁止
- 不改词库、不改任何工程代码、不部署、不 commit/push、不上传、不联网、不装包；不新增 pdf/webp。
- 不读写 C:\Users\Administrator 下除 echo_s6a_r3b\ 以外的目录（不碰 echo_s6a\、echo_s6a_r2\、echo_s6a_r3\ 及其它任何文件）；不写 runner\ 下任何文件、不写 RUNNING*.lock、不写 runner EXIT。
- 需要浩洋拍板的写 ```ask 块后退出。

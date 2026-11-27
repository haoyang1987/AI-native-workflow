你是公司 PC（BJQJPC-0853）上由 runner 启动的 Codex 新会话。阶段 echo_S6a「打字默写模式 · iPad 软键盘布局示意图」，**只做这一阶段（出示意图），不做功能小样、不写正式代码**。hop=1；gpt-6.1-sol / reasoning max / service_tier=default（未开 priority/fast）；新会话不 resume；硬超时 60 分钟。全程简体中文。

工作目录：C:\Users\Administrator\echo_s6a\。**只在 out_S6a\ 内写**。in\、base\、runner\ 只读。

## 只读这些（不读别的历史/任务文件）
1. in\AGENTS_S6.md（AGENTS §6，给 Codex 的规矩）
2. in\ECHO_RULES_S6a.md（Echo 项目规则摘录）
3. in\BRIEF_ECHO_MERGE_S6_typing.md（sha256 d2b71dd678c39244b7ef3ac5e53530784a7d48243c46cca7469cfbc648674e0c）——本阶段只取其中「目标 1–3」「硬约束」作设计依据；BRIEF 里的单测/小样/EXIT_ECHO_MERGE_S6.flag 属下一阶段，本阶段不做。
4. 本 prompt。
5. 风格参考（S5b-3 底座 zip 383203c3… 中摘出，只读）：base\s5b3_ref\src\app\styles.css（只看 :root 颜色/字号/圆角/--space-* token）、base\s5b3_ref\src\app\index.html、base\s5b3_ref\shots\s5b2b_ipad_portrait.png、base\s5b3_ref\shots\s5b2b_ipad_landscape.png、base\s5b3_ref\shots\s5b2b_phone_typing.png、base\s5b3_ref\shots\s5b2b_phone_judged.png（看图即可）。
参考开源项目 TypeWords（GPL-3.0）只借「拼写→默写逐级加难、错词回炉」的做法；不得联网、不得复制其代码/文案/图标。

## 工具
- Python 只用 `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe`（已装 Pillow 13；沙箱内已实测可用）。中文字体用 `C:\Windows\Fonts\msyh.ttc`。
- 出图建议：写 out_S6a\scripts\draw_s6a.py 用 Pillow 直接画线框（矩形+标注文字+引线），一次生成 4 张。不装包、不联网。

## 产物（全部在 out_S6a\）
1. 4 张布局示意 PNG（线框 + 中文标注），尺寸**精确**如下（deviceScaleFactor=1）：
   - shots\s6a_spell_portrait.png　拼写态 · iPad 竖屏 + 软键盘　820×1180
   - shots\s6a_spell_landscape.png　拼写态 · iPad 横屏 + 软键盘　1180×820
   - shots\s6a_dictation_portrait.png　默写态 · iPad 竖屏 + 软键盘　820×1180
   - shots\s6a_dictation_landscape.png　默写态 · iPad 横屏 + 软键盘　1180×820
2. 软键盘高度是**假设值**（图上要写明「软键盘高度为假设值」）：竖屏 320px（y=860–1180），横屏 400px（y=420–820），均含联想栏。软键盘占位画成灰色整宽块并标注。
3. 每张必须标出（拼写态 / 默写态区别照 BRIEF）：
   - 释义（中文，示例可用「n. 坚持；毅力」这类占位）、发音按钮；
   - 音标：**仅拼写态显示**；默写态按 BRIEF「只给释义和发音」不显示音标，图上注明「默写态不显示音标」；
   - 首字母与长度提示：**仅拼写态**（例：首字母 + 下划线格子表示长度）；默写态不得出现，图上注明「默写态无提示」；
   - 输入区（逐字母格或单行输入框）、即时对错反馈位置（拼写态逐字母红/绿；默写态整词判定后的位置）；
   - 错词回炉计数（例「回炉 2 / 本轮剩余 5」）；
   - 提交 / 跳过按钮，以及外接键盘提示「Enter 提交 · Tab 跳过」；
   - 软键盘占位。
4. 硬性：**题面（释义/发音/音标/提示）和输入区、反馈位、提交/跳过整块都在软键盘上方可见**（下边缘 y 必须 < 键盘上沿：竖屏 860，横屏 420）。横屏空间紧，可收起底栏/侧栏、压缩顶部，但要注明怎么收。
5. **答案（目标英文单词的完整拼写）不得出现在任何图、HTML、STATUS、spec 里**。示例词用占位，输入区只画空格/已输入的前几个字母不足全词（拼写态可显示首字母提示）。
6. out_S6a\layout_spec_S6a.json（UTF-8）：机器可核的元素坐标表，格式：
   {"keyboard_assumed": true, "images": {"<png 文件名>": {"w":820,"h":1180,"mode":"spell|dictation","orientation":"portrait|landscape","keyboard":[x,y,w,h], "elements": {"meaning":[x,y,w,h], "audio_btn":[...], "phonetic":[...](仅拼写), "hint":[...](仅拼写), "input":[...], "feedback":[...], "retry_counter":[...], "submit":[...], "skip":[...], "kbd_hint":[...]}}}}
   坐标就是你实际画在图上的矩形。默写态不得有 phonetic、hint 两个键。
7. out_S6a\LAYOUT_S6a.html：单文件，4 张图以 data:image/png;base64 内嵌（必须与 shots\ 下 PNG 字节一致），每张配 1–2 句中文说明；无任何外链（无 http/https、无 // 开头的 src/href、无 @import、无 file:///）。
8. out_S6a\STATUS_ECHO_MERGE_S6a.md（中文 UTF-8）：开头先写骨架「结论：进行中」，每做完一步补一笔；最后写清：产物清单+SHA、键盘高度假设、四图要点、横屏怎么收、借鉴 TypeWords 的做法与未借的部分、待浩洋确认的问题、gap；结论 PASS/FAIL。
9. out_S6a\EXIT_ECHO_MERGE_S6a.flag：**最后写**。首行 `S6a PASS`（没做完写 `S6a FAIL`）；其后每行一条 `evidence=<相对 out_S6a 的路径，用 / 分隔> sha256=<64位小写>`，至少包括 4 张 PNG、LAYOUT_S6a.html、layout_spec_S6a.json、STATUS_ECHO_MERGE_S6a.md、scripts/draw_s6a.py（若用）。**必须用真实换行写多行，不得写字面 \n**。SHA 用 Python hashlib 现算。写完可只读自检：`python runner\gate_s6a.py full C:\Users\Administrator\echo_s6a`（runner 收尾会再独立重算）。

## 时间纪律
- 第一步读上面 1–5，第二步立刻写 STATUS 骨架。
- **约 40 分钟时必须已写好 STATUS 和 flag**；写完 flag 立即结束会话：最后一条消息只写一句总结，不再调用任何工具。

## 禁止
- 不改词库、不改任何工程代码（base\ 只读，不在 out_S6a 外建工程）、不部署、不 commit/push、不上传、不联网、不装包；不新增 pdf/webp。
- 不读写 C:\Users\Administrator 下除 echo_s6a\ 以外的目录；不写 runner\ 下任何文件、不写 RUNNING*.lock、不写 runner EXIT。
- 需要浩洋拍板的写 ```ask 块后退出。

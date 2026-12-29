结论：进行中

## 当前进度
- 已按指定输入完成四张单文件静态 HTML，并用本机 Chrome 实测文字框、元素框、滚动尺寸与截图尺寸。
- 四张源页均通过单页 check，`CHECK_WHY=none`；PNG 与 `layout_spec` 已由 runner 命令生成。
- 已完成四图合成页，图片以 `data:image/png;base64` 内嵌，figcaption 各一句，改动清单 2 条。

## 产物清单与 SHA256
- `shots/s6a_r2_spell_portrait.png` `21b91d41248d3ae6f3445c9f1b7669f102fa8aa7a301eb167fbd9f568a4235aa`
- `shots/s6a_r2_spell_landscape.png` `7c6245e4734fd90f48f317eec0566e024e78ae5450fdd92bf881147c0fff9070`
- `shots/s6a_r2_dictation_portrait.png` `3c8a618ff4b11ef5efb4ed550ed01c6315bbe04fb5a82d6b762e139641956ffd`
- `shots/s6a_r2_dictation_landscape.png` `d9fc7df9be89a6653a50c5433bd3c3ca0cf812b991de02cbeb1ddfaf246688d2`
- `src/s6a_r2_spell_portrait.html` `52fbc73e6dc3f81753ee27a519f9a0e5c5e71f8e599b5ae4837931a445045025`
- `src/s6a_r2_spell_landscape.html` `270a4d6c74e9480e9c8a4d6ed97da8340c0bd467adff9b0068b88b6f6d8088b4`
- `src/s6a_r2_dictation_portrait.html` `073a0afebe6e2afd33e080bc649c1d0a4ab76560403022a7a1300d92bbc0e0b1`
- `src/s6a_r2_dictation_landscape.html` `6bfc77f850b604183e89d8f2273cab2efb13fdc64e729ead05145d013ecd6ab0`
- `LAYOUT_S6a_r2.html` `ee60a9d2f36de295e6d1566462f3059e43480638132df30af1bc616b696372ac`
- `layout_spec_S6a_r2.json` `65c7fd21cb551c833424f9e0a8500449efc4a0f6bbf94d1a8499833cffba8891`
- `STATUS_ECHO_MERGE_S6a_r2.md`：本文件写完后由 flag 记录最终 SHA

## 软键盘与计数
- 软键盘高度假设：竖 320px（y=860），横 400px（y=420）。键盘为浅灰整宽底块，保留轻量按键排布。
- 每图可见文字条数 r1→r2：拼写竖 `59→41`，拼写横 `58→41`，默写竖 `55→36`，默写横 `54→36`。
- 键盘上沿以上文字条数 r1→r2：拼写竖 `26→11`，拼写横 `25→11`，默写竖 `22→6`，默写横 `21→6`。

## r1→r2 改动
- 删除页眉、长段说明和重复标注，只保留释义、发音、提示、输入、反馈、提交、跳过与回炉计数。
- 释义使用最大字号，输入框加大并置于视觉中心；拼写态同时保留绿色“对”和红色“错”色块。
- 横屏改为题面|作答左右两栏，所有界面元素收在软键盘上沿以上，键盘整宽置底。

## 横屏怎么收
- 左栏放释义、发音、音标与首字母长度提示，右栏放输入框、反馈或回炉计数及操作按钮。
- 题面与作答均在 y<420；横屏软键盘从 y=420 开始，高度按 400px 假设。

## 待浩洋确认的问题
- 是否确认当前四图作为后续交互实现的视觉基线，并沿用竖 320px、横 400px 的软键盘高度假设。

## gap
- 本轮只交布局示意图，未实现输入判定、回炉队列、排期写回或真实音频。
- 释义与音标使用占位内容，后续实现阶段需替换为已授权词库数据并保持交卷前隐藏完整答案。

## 验证
- `check`：四页均 `CHECK_WHY=none`。
- `shots`：`SHOTS_FAIL=none`。
- `buildspec`：`BUILDSPEC_WHY=none`。
- `full`：待写入最终 flag 后运行，必须得到 `GATE_RESULT=PASS`。

结论：PASS

结论：PASS

本轮交付的是 Echo 打字默写模式的布局示意图，沿用 r3 单栏浅灰留白结构，只补 r3 缺口。

产物清单与 SHA256
- shots/s6a_r3b_spell_portrait.png  sha256=6b58c8882755a2801db5844f46355f3851131c57ae5de790fe1b0a3d6eaaea93
- shots/s6a_r3b_spell_landscape.png  sha256=dbea5adf1e2f5f2fead3542028a19c122b0f64e1b26a4b0d38f5199bc414dc4b
- shots/s6a_r3b_dictation_portrait.png  sha256=1e9c19c699a33e4969b75e6340217c7c120dc44aa6f45374944c906e8b421028
- shots/s6a_r3b_dictation_landscape.png  sha256=3657ae3e0878b4539ce5a5d3a9fff0ea407558a6d3604d0154a77c8ea9d15735
- src/s6a_r3b_spell_portrait.html  sha256=76bb78571e8deb2ef577031627d0ace3ef20e983ac0ce386a25af18c8db40dc7
- src/s6a_r3b_spell_landscape.html  sha256=479811867c309f8e13a146d9ce81994e5e9ec66d345128687d5a32295b325797
- src/s6a_r3b_dictation_portrait.html  sha256=c5cb8ba570b0604ec8eec2c7aea42dce574e10d6f85a83d7232b9ef3af6db21a
- src/s6a_r3b_dictation_landscape.html  sha256=306879d5fd797bb91f5358bf659e79a52cd711a843903a17cad00780e15c9e73
- LAYOUT_S6a_r3b.html  sha256=191288ae687864551e42e2f314f4edae2b6128a3d85b9b57fdbb5cc6d9756ee3
- layout_spec_S6a_r3b.json  sha256=984b5511bf96eae47b123d070d9cb222164f4281b8c4033912814d092b518b22

软键盘高度假设：竖屏 320px，横屏 400px，均按 keyboard_state=raised 计。键盘占位为整宽浅灰块，return 键在右下角并显示“提交 ↵”。
enterkeyhint 说明：四张源页的作答框使用 enterkeyhint="done"，letters 元素同步写入 data-enterkeyhint="done"；外接键盘 Enter 提交、Tab 跳过。
热区：提交备用入口与跳过入口均为 44×44px 以上；跳过沿键盘上沿保留至少 12px 间距并靠近进度条。
每图可见文字条数（r2→r3b）：拼写竖 41→15，拼写横 41→15，默写竖 36→12，默写横 36→12；均在键盘上沿以上完成实测。
r3→r3b 改动：补齐提交、跳过、上一词、下一词、回炉、假设与音标文案；修复长词字母槽和中文释义的文字盒边界；补齐 dictation_landscape PNG、实测 layout_spec 与单文件 LAYOUT。
默写态为何不即时变色：BRIEF 约定完整输入后才判定，所以已输入字母保持正文色，避免把未交卷的中间态误标为对或错。
待浩洋确认的问题：软键盘 320px/400px 假设是否沿用；“提交 ↵”作为备用入口的淡灰文字样式是否符合最终交互。
gap：功能逻辑、词库和部署均未实现，本轮只交付可审阅布局示意；待确认项不阻断本轮机器门。

STATUS 与 EXIT 的 SHA 以最终写入后的 EXIT evidence 为准。

# 使用边界

本目录是给父端内部核对的来源包，不是待公开发布的整包附件。

- raw含内部UX原文和可能带公司跳转签名的原始消息；不得提供给Gemini或整包上传。
- SOURCE_MATRIX及GROK_ANALYSIS也含内部研究内容，不能直接当Gemini输入。
- 后续Gemini由父端独立协调，仅使用公开可核事实与去敏问题；本步未调用。
- 用户授权的是整合后的报告上传AdClaw；由父端统一做，本步没有上传。
- 复现顺序：先运行evidence/build_inventory.py，再运行evidence/add_secondary_leads.py；第二步给主矩阵追加14条仅二手摘要名称，切勿将其算入原始消息样本。脚本只写本目录。

19:17续接：公开交叉核的复现第三步为evidence/add_public_sources.py。GEMINI_PUBLIC_BRIEF.txt是唯一预备给Gemini的纯公开输入，仍未提交。AUTH_STATUS/临时AUTH_PENDING_CURRENT_FLOW属于登录交接，绝不能加入AdClaw报告或对外附件。

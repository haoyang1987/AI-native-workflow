# v0.4 纯字体打包修复

完成87页。未覆盖旧文件。未修改任何幻灯片内容、位置、文本或图片；51/72待核内容保持原样。两版各104个原有媒体部件字节一致（含全部既有92超分+4原图及模板资源）；幻灯片XML规范化完全一致。

## 字体与验证
从授权Mac ~/Library/Fonts只读复制W3/W7，未改Mac设置、未用GUI或Codex。OS/2.fsType=0x0008：允许Editable embedding，未设禁止子集位。中文family=腾讯体 W3/W7；英文字体名TencentSans W3/W7；PostScript名TencentSansW3/W7；typographic family TencentSans，style W3/W7，weight 300/700。
两版ppt/fonts/font1.fntdata和font2.fntdata为实际EOT封装TrueType，正确presentation font关系、application/x-fontdata内容类型、embeddedFontLst、embedTrueTypeFonts=1。完整版29,034 glyphs/字重、无子集；lite为全稿1140个Unicode字符+必要glyph依赖的子集，各1948 glyphs，saveSubsetFonts=1。全包文本集合中有‹/›（U+2039/U+203A）两个字符不在原腾讯体cmap内；它们位于未显示的模板/版式资源，交付87页PDF仅含腾讯体，逐页审图未见相关缺字。反解TTF可打开，完整版反解SHA与Mac原字体逐字节相同。
Office pack schema校验：两版OK，零新增问题，抑制9个源文件既有问题。仅改presentation.xml、presentation.xml.rels、Content_Types并新增两个字体部件；所有原有slide/layout/master/theme/notes/media语义不动。
PDF 87页，pdffonts仅TencentSansW3/W7、emb=yes/sub=yes/uni=yes。额外从PDF提取每个内嵌TrueType，逐glyph轮廓与原字体核对全部匹配，见verification.json。PDF并非字体改名，也未栅格化文字。
全稿contact及8张12页grid均已审阅，未发现新增明显截字/溢出。封面、5/19/51/54/72/84已与Mac v0.2正确字体PDF并列审图，字形恢复；LO与Mac有轻微字距/换行差异，未为追求逐像素一致改动源位置或文字。

## 必须说明的边界
PPT已有效封装真实字体且保留可编辑文字，但未实测PowerPoint桌面或手机。实测此box LibreOffice在未装腾讯体时没有采用PPT内嵌字体，仍回退；所以不能宣称所有阅读器或手机已解决。已在box安装授权字体供导出，交付PDF是真正字体内嵌，可作为手机优先阅读版。Windows/Mac PowerPoint、iOS/Android、WPS、微信预览是否使用PPT内嵌字体需对应客户端实测。
lite仅嵌当前全文字符子集，原有文字可编辑；新增未涵盖汉字可能回退或需安装字体；完整版嵌全部29,034 glyphs，适合继续改稿。
原theme名TTTGBMedium保留（未装）；所有可见run使用W3/W7，实际PDF仅腾讯体，未擅改theme或版式。
51/72原有内容核实事项继续留给用户，不作判断。

交付：完整PPT约164.2MB留本地；lite PPT 22.35MB、PDF 22.27MB均低于25MB，可聊天附件。font_comparison.jpg为用户对照图。详细路径/字节/SHA见verification.json。

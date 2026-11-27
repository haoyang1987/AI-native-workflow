from pathlib import Path
import re,html,json,hashlib,subprocess
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/review_exports');S=Path('/workspace/tasks/NETPUB_GATE_COURSE/ref_audio');W=R/'inputs/combined_originals';W.mkdir(parents=True,exist_ok=True)
f=TTFont('CN','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W3.ttf');pdfmetrics.registerFont(f);pdfmetrics.registerFont(TTFont('CNB','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W7.ttf'))
body=ParagraphStyle('body',fontName='CN',fontSize=14,leading=22,wordWrap='CJK',spaceAfter=9,splitLongWords=True)
heading=ParagraphStyle('heading',fontName='CNB',fontSize=16,leading=25,wordWrap='CJK',spaceBefore=10,spaceAfter=12,textColor=colors.HexColor('#164389'))
title=ParagraphStyle('title',fontName='CNB',fontSize=21,leading=29,spaceAfter=16,wordWrap='CJK',textColor=colors.HexColor('#164389'))
sources=[('录音A—首次转写（Jarvis）',S/'TRANSCRIPT_A_verbatim.md'),('录音A—复转原文（Codex R1）',S/'codex_r1/TRANSCRIPT_A_R1.md'),('录音B—首次转写（Jarvis）',S/'TRANSCRIPT_B_verbatim.md'),('录音B—复转原文（Codex R1）',S/'codex_r1/TRANSCRIPT_B_R1.md')]
norm=lambda s:re.sub(r'\s+','',s)
results=[];current=2
for j,(name,src) in enumerate(sources,1):
 raw=src.read_text();before=hashlib.sha256(src.read_bytes()).hexdigest();missing=sorted(c for c in set(raw+name) if not c.isspace() and ord(c) not in f.face.charToGlyph);assert not missing,missing
 out=W/f'section{j}.pdf';doc=SimpleDocTemplate(str(out),pagesize=A4,leftMargin=36,rightMargin=36,topMargin=38,bottomMargin=42,title=name,author='')
 story=[Paragraph(html.escape(name),title)]
 for line in raw.splitlines():
  if line.strip():story.append(Paragraph(html.escape(line),heading if line.startswith('#') else body))
 def footer(c,d,name=name):
  c.setFont('CN',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(36,23,f'{name} · 本节第{d.page}页')
 doc.build(story,onFirstPage=footer,onLaterPages=footer)
 text=subprocess.check_output(['pdftotext','-layout',str(out),'-'],text=True)
 pages=[p for p in text.split('\f') if p.strip()];clean=re.sub(re.escape(name)+r'\s*·\s*本节第\d+页','',text)
 assert norm(clean).startswith(norm(name));assert norm(clean)[len(norm(name)):]==norm(raw),(name,'full source differs')
 assert hashlib.sha256(src.read_bytes()).hexdigest()==before
 results.append({'section':name,'source':str(src),'source_sha256':before,'start_page':current,'end_page':current+len(pages)-1,'pages':len(pages),'exact_text_check':True,'missing_font_glyphs':[]});current+=len(pages)
cover=W/'contents.pdf';story=[Spacer(1,30),Paragraph('两段录音<br/>首次与 Codex 原始转写合订',title),Spacer(1,18),Paragraph('目录',heading)]
for x in results:story.append(Paragraph(f"{html.escape(x['section'])}<br/>第 {x['start_page']}–{x['end_page']} 页",body));story.append(Spacer(1,12))
story += [Spacer(1,12),Paragraph('以下四节分别保留原始文件全文及其自带说明。新增节标题和页脚仅用于区分版本；未合并改写原文，未作人工逐字校正。',body)]
SimpleDocTemplate(str(cover),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=45,bottomMargin=42,title='两段录音首次与Codex原始转写合订').build(story)
assert 'Pages:           1' in subprocess.check_output(['pdfinfo',str(cover)],text=True)
out=R/'两段录音_首次与Codex原始转写合订.pdf';subprocess.run(['pdfunite',str(cover),*[str(W/f'section{i}.pdf') for i in range(1,5)],str(out)],check=True)
# Validate each section again in final merged PDF, ignoring added titles/footers and whitespace.
for (name,src),x in zip(sources,results):
 text=subprocess.check_output(['pdftotext','-f',str(x['start_page']),'-l',str(x['end_page']),'-layout',str(out),'-'],text=True)
 clean=re.sub(re.escape(name)+r'\s*·\s*本节第\d+页','',text)
 assert norm(clean)[len(norm(name)):]==norm(src.read_text()),name
manifest={'pdf':str(out),'bytes':out.stat().st_size,'pages':current-1,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'sections':results,'all_sources_unchanged':True,'all_full_text_exact_ignoring_layout_whitespace':True}
(R/'合订原始转写_核验.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(manifest,ensure_ascii=False,indent=2))

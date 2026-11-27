from pathlib import Path
import re,html,json,hashlib,subprocess
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/review_exports');S=Path('/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/codex_r1');R.mkdir(exist_ok=True)
font=TTFont('CN','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W3.ttf');pdfmetrics.registerFont(font)
pdfmetrics.registerFont(TTFont('CNB','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W7.ttf'))
styles={
 'body':ParagraphStyle('body',fontName='CN',fontSize=14,leading=22,wordWrap='CJK',spaceAfter=9,splitLongWords=True),
 'heading':ParagraphStyle('heading',fontName='CNB',fontSize=16,leading=25,wordWrap='CJK',spaceBefore=10,spaceAfter=12,textColor=colors.HexColor('#164389')),
 'title':ParagraphStyle('title',fontName='CNB',fontSize=21,leading=29,spaceAfter=16,textColor=colors.HexColor('#164389'))}
results=[]
for k in 'AB':
 src=S/f'TRANSCRIPT_{k}_R1.md';raw=src.read_text();before=hashlib.sha256(src.read_bytes()).hexdigest()
 missing=sorted(c for c in set(raw) if not c.isspace() and ord(c) not in font.face.charToGlyph);assert not missing,missing
 out=R/f'录音{k}_原始转写.pdf';title=f'录音{k} · 原始转写 R1'
 doc=SimpleDocTemplate(str(out),pagesize=A4,leftMargin=36,rightMargin=36,topMargin=38,bottomMargin=42,title=title,author='',pageCompression=1)
 story=[Paragraph(title,styles['title'])]
 for line in raw.splitlines():
  if not line.strip():continue
  style=styles['heading'] if line.startswith('#') else styles['body']
  # Preserve the complete source, including original Markdown characters,
  # timestamps, misrecognitions and existing 待核 notes. No READABLE added.
  story.append(Paragraph(html.escape(line),style))
 def footer(c,d,k=k):
  c.setFont('CN',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(36,23,f'录音{k}原始转写R1 · 第{d.page}页')
 doc.build(story,onFirstPage=footer,onLaterPages=footer)
 extracted=subprocess.check_output(['pdftotext','-layout',str(out),'-'],text=True)
 pages=[p for p in extracted.split('\f') if p.strip()]
 cleaned=re.sub(r'录音'+k+r'原始转写R1\s*·\s*第\d+页','',extracted)
 norm=lambda s:re.sub(r'\s+','',s)
 actual=norm(cleaned);prefix=norm(title);assert actual.startswith(prefix)
 actual=actual[len(prefix):];assert actual==norm(raw),(k,'Source text differs from extracted PDF')
 timestamps=re.findall(r'\[\d\d:\d\d\.\d\d–\d\d:\d\d\.\d\d\]',raw)
 assert all(t in cleaned for t in timestamps)
 assert before==hashlib.sha256(src.read_bytes()).hexdigest()
 result={'recording':k,'version':'正式R1带时间戳原始转写（非READABLE）','source':str(src),'source_sha256':before,'pdf':str(out),'pdf_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size,'pages':len(pages),'timestamp_segments':len(timestamps),'full_source_exact_ignoring_whitespace':True,'missing_font_characters':missing,'source_unchanged':True}
 results.append(result)
 print(json.dumps(result,ensure_ascii=False))
(R/'原始转写PDF_完整性核验.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')

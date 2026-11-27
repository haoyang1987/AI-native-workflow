from pathlib import Path
import json,re,html,hashlib,shutil,subprocess
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
r=Path('/workspace/tasks/NETPUB_GATE_COURSE/review_exports');inp=r/'inputs'
s=json.loads((inp/'第三章_逐页讲稿_R7.1.json').read_text())['slides']
pdfmetrics.registerFont(TTFont('Chinese','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W3.ttf'))
pdfmetrics.registerFont(TTFont('ChineseBold','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W7.ttf'))
style=ParagraphStyle('body',fontName='Chinese',fontSize=15,leading=24,wordWrap='CJK',textColor=colors.HexColor('#14243b'),spaceAfter=10,splitLongWords=True)
title=ParagraphStyle('title',fontName='ChineseBold',fontSize=18,leading=24,textColor=colors.HexColor('#034fd8'),spaceAfter=8,wordWrap='CJK')
small=ParagraphStyle('small',fontName='Chinese',fontSize=10,leading=14,textColor=colors.HexColor('#64748b'))
parts=inp/'review_parts';parts.mkdir(exist_ok=True)
page_map=[]
for i,x in enumerate(s,1):
 assert x['standalone_slide_number']==i
 jpg=inp/'R7.1_实渲页图'/f'slide-{i:02d}.jpg';assert jpg.exists()
 p=parts/f'{i:02d}.pdf'
 def header(c,d,i=i,x=x):
  c.setFont('Chinese',9);c.setFillColor(colors.HexColor('#64748b'))
  c.drawString(32,817,'博几率问题把关要点 · 逐页画面与完整讲课文稿 · R7.1')
  c.drawRightString(563,817,f'PPT 第 {i} 页 / 25')
  c.drawString(32,24,f'PPT 第 {i} 页'+(' · 讲稿续页' if d.page>1 else ''))
 doc=SimpleDocTemplate(str(p),pagesize=A4,leftMargin=32,rightMargin=32,topMargin=46,bottomMargin=38,title=f'R7.1 PPT第{i}页与讲稿',author='')
 story=[Paragraph(f'第 {i} 页｜'+html.escape(x['title']),title),Image(str(jpg),width=531,height=531*9/16),Spacer(1,16),Paragraph('对应讲课内容',small),Spacer(1,7)]
 for para in x['spoken_script'].split('\n'):
  if para.strip():story.append(Paragraph(html.escape(para),style))
 doc.build(story,onFirstPage=header,onLaterPages=header)
 # test text preservation per PPT page even if continued
 raw=subprocess.check_output(['pdftotext','-layout',str(p),'-'],text=True)
 norm=lambda t: re.sub(r'\s+','',t)
 assert norm(x['spoken_script']) in norm(raw),(i,'spoken text mismatch')
 info=subprocess.check_output(['pdfinfo',str(p)],text=True)
 count=int(re.search(r'Pages:\s+(\d+)',info).group(1))
 page_map.append({'ppt_page':i,'title':x['title'],'pdf_pages':count,'spoken_script_chars':len(x['spoken_script']),'complete_text_check':True})
out=r/'博几率课件R7.1_逐页画面与讲稿.pdf'
subprocess.run(['pdfunite',*[str(parts/f'{i:02d}.pdf') for i in range(1,26)],str(out)],check=True)
old=Path('/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/codex_r1/参考讲课语音转写_R1.pdf')
trans=r/'两段参考语音转写_易读稿及时间戳R1.pdf';shutil.copy2(old,trans)
assert hashlib.sha256(old.read_bytes()).digest()==hashlib.sha256(trans.read_bytes()).digest()
manifest={'version':'R7.1','ppt_pages':25,'source_ppt_path':'/Users/zhaohaoyang/Documents/Codex/2026-11-19/NETPUB_GATE_COURSE/S4_ALL_IMAGES_VIDEO/表格修订_R7.1/博几率问题把关要点_服务费表格修订版R7.1.pptx','source_ppt_sha256':'e093290ebcf847e3cbed9b71268797cdbb400ecd5cf9e63495fa47e024b9f4c7','source_render_sha256':hashlib.sha256((inp/'R7.1_全稿实渲校样.pdf').read_bytes()).hexdigest(),'source_script_sha256':hashlib.sha256((inp/'第三章_逐页讲稿_R7.1.json').read_bytes()).hexdigest(),'page_map':page_map,'outputs':[]}
for p in [out,trans]:manifest['outputs'].append({'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(r/'审稿PDF核验.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(manifest['outputs'],ensure_ascii=False,indent=2));print('review pdf pages',sum(x['pdf_pages'] for x in page_map),'all scripts exact',True)

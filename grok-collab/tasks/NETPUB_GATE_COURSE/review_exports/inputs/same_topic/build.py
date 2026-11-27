from pathlib import Path
import json,re,html,hashlib,subprocess,math
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,KeepTogether,CondPageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
R=Path('/workspace/tasks/NETPUB_GATE_COURSE/review_exports');W=R/'inputs/same_topic';S=Path('/workspace/tasks/NETPUB_GATE_COURSE/ref_audio')
idx=json.loads((S/'codex_r1/evidence/alignment_index.json').read_text())
f=TTFont('CN','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W3.ttf');pdfmetrics.registerFont(f);pdfmetrics.registerFont(TTFont('CNB','/home/box/.local/share/fonts/netpub-tencent/腾讯体 W7.ttf'))
body=ParagraphStyle('Body',fontName='CN',fontSize=14,leading=22,wordWrap='CJK',spaceAfter=9,splitLongWords=True)
head=ParagraphStyle('Head',fontName='CNB',fontSize=18,leading=27,wordWrap='CJK',spaceAfter=13,textColor=colors.HexColor('#164389'),keepWithNext=True)
label=ParagraphStyle('Label',fontName='CNB',fontSize=14,leading=22,wordWrap='CJK',spaceBefore=10,spaceAfter=8,textColor=colors.HexColor('#164389'),keepWithNext=True)
extra=ParagraphStyle('Extra',fontName='CN',fontSize=11,leading=17,wordWrap='CJK',spaceBefore=5,spaceAfter=5,textColor=colors.HexColor('#64748b'),keepWithNext=True)
pat=re.compile(r'^\[(\d{2}:\d{2}(?:\.\d+)?)\s*[–—-]\s*(\d{2}:\d{2}(?:\.\d+)?)\]\s*(.*)$')
time_re=re.compile(r'\d{1,2}:\d{2}(?:\.\d+)?(?:\s*[–—-]\s*\d{1,2}:\d{2}(?:\.\d+)?)?')
def secs(t):
 a,b=t.split(':');return int(a)*60+float(b)
def striptime(t):
 t=re.sub(r'^\[\d{2}:\d{2}(?:\.\d+)?\s*[–—-]\s*\d{2}:\d{2}(?:\.\d+)?\]\s*','',t)
 return time_re.sub('',t).strip()
norm=lambda s:re.sub(r'\s+','',s)
GROUPS={
'A': [([0],'开场与付费抽取'),([1,2],'棋牌规定与资产回流'),([3],'服务费'),([4],'每局投入上限'),([5],'货币取得与兑换'),([6],'宝箱、钥匙与锤子'),([7,8],'转盘与奖池'),([9,10],'探宝、积分与付费'),([11,12],'拼图兑换与随机结果')],
'B': [([0],'强化与属性变化'),([1,2],'洗炼与鉴定'),([3,4],'打造与套装'),([5],'付费加速培育'),([6],'招募与次数'),([7,8],'定向兑换与直购'),([9],'刷新招募名单'),([10],'刷新商店'),([11],'刷新订单与入口'),([12],'随机对手与掉落'),([13],'副本任务与贡献值'),([14],'镖车与固定增长'),([15],'学习与替换技能'),([16,17],'组合路径与收束')]}
records={};source_records=[];hashes={}
for k in 'AB':
 records[k]={'old':[[] for _ in idx[k]['sections']],'new':[[] for _ in idx[k]['sections']]}
 for ver,rel in [('old',f'TRANSCRIPT_{k}_verbatim.md'),('new',f'codex_r1/TRANSCRIPT_{k}_R1.md')]:
  p=S/rel;raw=p.read_text();hashes[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest();ls=raw.splitlines();pre=[];started=False;section=-1;removed=[];seq=[]
  for lineno,line in enumerate(ls,1):
   if not line.strip():continue
   if ver=='new' and line.startswith('## '):
    section+=1;started=True;removed.append(line);continue
   m=pat.match(line)
   if ver=='old' and m:started=True
   if not started:pre.append(line);continue
   assert not line.startswith('#'),(rel,lineno)
   a=b=None
   if m:
    a,b=secs(m[1]),secs(m[2])
    if ver=='old':
     ss=idx[k]['sections'];overlaps=[max(0,min(b,x['end'])-max(a,x['start'])) for x in ss]
     section=max(range(len(ss)),key=lambda j:overlaps[j]) if b>a else next((j for j,x in enumerate(ss) if x['start']<=a<x['end']),len(ss)-1)
     # Whole old paragraph starts with the hammer payment example and only then turns to the wheel.
     if k=='A' and a==629:section=6
   clean=striptime(line);typ='spoken' if m else 'caution'
   if '【模型幻觉' in line:typ='unmatched'
   rec={'source':rel,'line':lineno,'raw':line,'text':clean,'type':typ,'start':a,'end':b,'section':section}
   records[k][ver][section].append(rec);seq.append(rec)
  if ver=='new':assert section+1==len(idx[k]['sections'])
  source_records.append({'recording':k,'version':ver,'source':str(p),'preamble':pre,'removed_repeated_headings':removed,'body':seq})

units=[]
for k in 'AB':
 for gi,(inds,title) in enumerate(GROUPS[k],1):
  old=[r for j in inds for r in records[k]['old'][j]];new=[r for j in inds for r in records[k]['new'][j]]
  assert old and new
  starts=[idx[k]['sections'][j]['start'] for j in inds]+[r['start'] for r in old+new if r['start'] is not None]
  ends=[idx[k]['sections'][j]['end'] for j in inds]+[r['end'] for r in old+new if r['end'] is not None]
  a=math.floor(min(starts)/10)*10;b=math.ceil(max(ends)/10)*10
  fmt=lambda t:f'{int(t)//60:02d}:{int(t)%60:02d}'
  units.append({'recording':k,'number':gi,'title':title,'heading':f'录音{k} · {gi:02d} {title}｜约{fmt(a)}–{fmt(b)}','range_seconds':[min(starts),max(ends)],'old':old,'new':new})
# No reordering/dropping when grouping whole source paragraphs.
for src in source_records:
 seq=[r for u in units if u['recording']==src['recording'] for r in u[src['version']]]
 assert [r['line'] for r in seq]==[r['line'] for r in src['body']],src['source']

supp='本版补充／另一版未对应（原稿标明的幻觉或越界）'
caution='本版补充／另一版未对应（原稿待核说明）'
labels=['首次转写（Jarvis）','Codex转写（R1）',supp,caution]
class UnitDoc(SimpleDocTemplate):
 def beforePage(self): self.page_versions=[]
 def afterFlowable(self, flowable):
  v=getattr(getattr(flowable,'style',None),'version_label',None)
  if v and v not in self.page_versions:self.page_versions.append(v)
 def afterPage(self):
  self.canv.setFont('CN',9);self.canv.setFillColor(colors.HexColor('#64748b'))
  self.canv.drawString(36,793,'本页：'+'／'.join(self.page_versions))
parts=[];manifest=[]
for no,u in enumerate(units,1):
 p=W/f'unit{no:02d}.pdf';story=[]
 # Topic repeated in page header; only one coarse time range there.
 expected=[]
 for ver,lab in [('old',labels[0]),('new',labels[1])]:
  vlabel=ParagraphStyle('Label'+ver,parent=label);vlabel.version_label=lab
  vbody=ParagraphStyle('Body'+ver,parent=body);vbody.version_label=lab
  story.append(Paragraph(lab,vlabel));expected.append(lab)
  group=[];current=None
  def flush():
   if not group:return
   t=' '.join(r['text'] for r in group)
   missing=[c for c in set(t) if not c.isspace() and ord(c) not in f.face.charToGlyph];assert not missing,missing
   story.append(Paragraph(html.escape(t),vbody));expected.append(t);group.clear()
  for rec in u[ver]:
   typ=rec['type']
   if typ!=current:
    flush()
    if typ!='spoken':
     text=supp if typ=='unmatched' else caution
     story.append(Paragraph(text,extra));expected.append(text)
   group.append(rec);current=typ
  flush()
 def onpage(c,d,u=u):
  c.setFont('CNB',12);c.setFillColor(colors.HexColor('#164389'))
  c.drawString(36,812,u['heading'])
  c.setFont('CN',9);c.setFillColor(colors.HexColor('#64748b'))
  c.drawString(36,23,f'同段双版本对照 · 录音{u["recording"]} · 单元{u["number"]:02d} · 第{d.page}页'+('（续）' if d.page>1 else ''))
 doc=UnitDoc(str(p),pagesize=A4,leftMargin=36,rightMargin=36,topMargin=62,bottomMargin=45,title=u['heading'])
 doc.build(story,onFirstPage=onpage,onLaterPages=onpage)
 txt=subprocess.check_output(['pdftotext','-layout',str(p),'-'],text=True)
 pages=[x for x in txt.split('\f') if x.strip()]
 txt=re.sub(r'本页：[^\n]*','',txt)
 clean=norm(txt)
 clean=clean.replace(norm(u['heading']),'')
 clean=re.sub(r'同段双版本对照·录音[AB]·单元\d+·第\d+页(?:（续）)?','',clean)
 assert clean==norm(''.join(expected)),(u['heading'],'PDF content differs')
 # Every source body retained; only detailed timestamps removed, no invented fusion.
 stripped=clean
 for lab in labels:stripped=stripped.replace(norm(lab),'')
 assert stripped==norm(''.join(r['text'] for r in u['old']+u['new']))
 parts.append(p);manifest.append({'recording':u['recording'],'unit':u['number'],'heading':u['heading'],'range_seconds':u['range_seconds'],'pdf_pages':len(pages),'old_source_lines':[r['line'] for r in u['old']],'new_source_lines':[r['line'] for r in u['new']],'unmatched':[{'source':r['source'],'line':r['line'],'text':r['text']} for r in u['old']+u['new'] if r['type']=='unmatched'],'caution_notes':sum(r['type']=='caution' for r in u['old']+u['new'])})

# Original technical preambles retained once, at the end, not repeated within pairs.
appendix=W/'appendix.pdf';story=[Paragraph('原稿说明',head)]
for src in source_records:
 name=f"录音{src['recording']}—"+('首次转写（Jarvis）' if src['version']=='old' else 'Codex转写（R1）')
 story.append(Paragraph(name,label))
 for line in src['preamble']:story.append(Paragraph(html.escape(line),body))
def appfooter(c,d):
 c.setFont('CN',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(36,23,f'原稿说明 · 第{d.page}页')
SimpleDocTemplate(str(appendix),pagesize=A4,leftMargin=36,rightMargin=36,topMargin=40,bottomMargin=45).build(story,onFirstPage=appfooter,onLaterPages=appfooter)
txt=subprocess.check_output(['pdftotext','-layout',str(appendix),'-'],text=True);apppages=len([p for p in txt.split('\f') if p.strip()])
appclean=re.sub(r'原稿说明\s*·\s*第\d+页','',txt)
for src in source_records:assert norm(''.join(src['preamble'])) in norm(appclean)

# Concise contents and recording separators, not a substantive summary.
front=W/'front.pdf';story=[Paragraph('两段录音<br/>同段双版本对照',head),Paragraph('按录音A、B及话题段落排列。每个单元先列首次转写，再列Codex转写；只移除细分时间戳，未合并改写两版原文。起止时间为两版段落覆盖范围的约数，交界可重叠。',body),Paragraph('原稿自带的待核说明及已标明的模型幻觉保留，并标为本版补充；未作人工逐字校正。四份原稿的技术说明集中在文末。',body),Spacer(1,15)]
current=2
for row in manifest:row['start_page']=current;row['end_page']=current+row['pdf_pages']-1;current+=row['pdf_pages']
for k in 'AB':
 rows=[x for x in manifest if x['recording']==k]
 story.append(Paragraph(f'录音{k}｜第{rows[0]["start_page"]}–{rows[-1]["end_page"]}页 · {len(rows)}个对照单元',label))
 for row in rows:
  tiny=ParagraphStyle('contents'+str(row['start_page']),parent=extra,fontSize=11,leading=16,spaceBefore=0,spaceAfter=2,keepWithNext=False)
  story.append(Paragraph(f'{row["unit"]:02d} {html.escape(row["heading"].split(" ",2)[-1])} …… {row["start_page"]}',tiny))
story.append(Paragraph(f'原稿说明 …… {current}',label))
SimpleDocTemplate(str(front),pagesize=A4,leftMargin=36,rightMargin=36,topMargin=36,bottomMargin=36).build(story)
fi=subprocess.check_output(['pdfinfo',str(front)],text=True);nf=int(re.search(r'Pages:\s*(\d+)',fi).group(1));assert nf==1,nf
out=R/'两段录音_同段双版本对照.pdf';subprocess.run(['pdfunite',str(front),*[str(p) for p in parts],str(appendix),str(out)],check=True)
# Recheck merged pages, which also catches omissions at PDF concatenation boundaries.
for p,row,u in zip(parts,manifest,units):
 a=subprocess.check_output(['pdftotext','-layout',str(p),'-'],text=True)
 b=subprocess.check_output(['pdftotext','-f',str(row['start_page']),'-l',str(row['end_page']),'-layout',str(out),'-'],text=True)
 assert norm(a)==norm(b)
for path,h in hashes.items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h
record={'pdf':str(out),'bytes':out.stat().st_size,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'pages':current+apppages-1,'paired_units':len(units),'units':manifest,'source_sha256':hashes,'appendix_start_page':current,'removed_repeated_source_headings':{x['source']:x['removed_repeated_headings'] for x in source_records},'preambles_moved_to_appendix':{x['source']:x['preamble'] for x in source_records},'all_source_body_text_preserved_in_order_ignoring_removed_timestamps_whitespace':True,'merged_pdf_text_validated':True,'source_files_unchanged':True}
(R/'同段双版本对照_核验.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:record[k] for k in ['pdf','bytes','sha256','pages','paired_units','appendix_start_page']},ensure_ascii=False,indent=2))
for row in manifest:print(row['start_page'],row['end_page'],row['heading'])

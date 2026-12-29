#!/usr/bin/env python3
"""Check the local S1_FULL return contract independently of the authoring process."""
from pathlib import Path
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import argparse, hashlib, json, os, re, sys
from zipfile import ZipFile
from xml.etree import ElementTree as ET

OUT=Path(__file__).resolve().parent
TZ=ZoneInfo('Asia/Shanghai')
PPT='NETPUB_GATE_COURSE_full_v0.2.pptx'
PDF='NETPUB_GATE_COURSE_full_v0.2.pdf'

def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as stream:
  for chunk in iter(lambda:stream.read(1<<20),b''):h.update(chunk)
 return h.hexdigest()

def read(p):return json.loads(p.read_text(encoding='utf-8'))
def require(condition, message):
 if not condition:raise ValueError(message)
def validate():
 flag=OUT/'EXIT_S1_FULL.json';ex=read(flag);head=read(OUT/'evidence/会话与输入.json')
 with (OUT/'runner.jsonl').open(encoding='utf-8') as f:start=json.loads(f.readline())
 require(ex['stage']=='S1_FULL' and ex['session']==start['thread_id']==head['session'],'stage or session mismatch')
 require(start['type']=='thread.started' and head['source']=='exec','independent exec header missing')
 require(ex['result'] in {'PASS','PARTIAL','FAIL'},'invalid result')
 opened=datetime.fromisoformat(head['header_ok']);finished=datetime.fromisoformat(ex['finished_at'])
 require(opened<=finished<=opened+timedelta(minutes=90),'90 minute stage deadline')
 require(len(ex['evidence'])>0,'empty evidence')
 files={}
 for rec in ex['evidence']:
  p=Path(rec['path']);require(p.is_absolute() and p.resolve()==p and OUT in p.parents and p.is_file(),'evidence path '+str(p))
  name=p.relative_to(OUT).as_posix();require(name not in files,'duplicate evidence '+name)
  st=p.stat();require(st.st_size==rec['size'] and rec['size']>0,'wrong byte count '+name)
  require(st.st_mtime_ns==rec['mtime_ns'],'changed mtime '+name)
  require(opened.timestamp()-1<=st.st_mtime<=finished.timestamp()+1,'evidence predates stage or follows flag '+name)
  require(bool(rec['check']) and re.fullmatch(r'[0-9a-f]{64}',rec['sha256']) and digest(p)==rec['sha256'],'wrong SHA '+name)
  files[name]=rec
 if ex['result']=='PASS':
  fixed={PPT,PDF,'STATUS.md','源页映射.md','订正与待核.md','previews/index.html','previews/00_章节总览.jpg','evidence/内容核对.json','evidence/渲染逐页核对.json','evidence/演示包验证.json','evidence/预览入口验证.json','evidence/会话与输入.json','evidence/核验说明.md'}
  require(fixed.issubset(files),'incomplete delivered set')
  for orig in head['inputs']:
   require(orig['sha256_begin']==orig['sha256_end']==orig['sha256_brief']==digest(Path(orig['path'])),'input changed '+orig['name'])
  require(len(head['inputs'])==4,'missing input')
  content=read(OUT/'evidence/内容核对.json');rr=read(OUT/'evidence/渲染逐页核对.json')
  count=content['slides']
  require([x['source_page'] for x in content['per_source']]==list(range(1,72)),'source pages incomplete')
  require([i for x in content['per_source'] for i in x['lecture_pages']]==list(range(1,count+1)),'slide map not total')
  require(not content['missing'] and content['counts']['source_pictures']==96 and content['counts']['first14_notes_and_slides_identical']==14,'source checks failed')
  require(len(rr['pages'])==count and not rr['missing_text'] and not rr['image_flags'] and not any(x['offpage_words'] for x in rr['pages']),'render checks failed')
  require(sum(p['exact_after_space_normalization'] for p in rr['pages'])==sum(p['text_lines'] for p in rr['pages']),'rendered text differs')
  require(all(f'previews/逐页/{i:03}.png' in files for i in range(1,count+1)),'missing per-slide PNG')
  require(len([k for k in files if re.fullmatch(r'previews/0[1-4]_.+\.jpg',k)])==4,'missing chapter previews')
  package=read(OUT/'evidence/演示包验证.json')
  require(package['finalSha256']==files[PPT]['sha256'] and package['firstPartyImport']['passed'] and package['firstPartyImport']['slideCount']==count,'PPTX import failed')
  require(package['packageIntegrity']['status']=='pass' and (OUT/PDF).read_bytes()[:5]==b'%PDF-','invalid package')
  require(set(rr['fonts'])=={'TencentSansW3','TencentSansW7'} and read(OUT/'evidence/预览入口验证.json')['result']=='PASS','font or preview check')
  with ZipFile(OUT/PPT)as z:
   p=ET.fromstring(z.read('ppt/presentation.xml'));ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
   require(len(p.findall('p:sldIdLst/p:sldId',ns))==count,'native package page count')
   size=p.find('p:sldSz',ns);require(int(size.attrib['cx'])*9==int(size.attrib['cy'])*16,'not 16:9')
  require('HEADER_OK'in (OUT/'STATUS.md').read_text() and ex['session'] in (OUT/'STATUS.md').read_text(),'missing Chinese status header')
 return dict(verified=True,result=ex['result'],stage=ex['stage'],session=ex['session'],exit_path=str(flag),exit_sha256=digest(flag),verified_evidence=len(files),verified_bytes=sum(x['size']for x in files.values()),verification='重新读取全部证据，核验阶段路径、实际会话、文件长度、时间和完整 SHA256，并核对输入、页数、映射、原图、备注、字体及渲染检查。',verified_at=datetime.now(TZ).isoformat(timespec='seconds'))

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--receipt',action='store_true');args=ap.parse_args()
 try:
  result=validate()
  if args.receipt:
   tmp=OUT/'RUNNER_VERIFY.json.tmp';tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,OUT/'RUNNER_VERIFY.json')
  print(json.dumps(result,ensure_ascii=False))
 except Exception as err:
  print('FAIL '+str(err),file=sys.stderr);sys.exit(1)

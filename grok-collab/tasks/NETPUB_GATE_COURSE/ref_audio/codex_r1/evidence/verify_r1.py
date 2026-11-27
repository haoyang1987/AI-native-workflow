"""标准库校验。quality 检查原音/内容；receipt 复核已落盘的 EXIT。"""
from datetime import datetime
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

STAGE = Path(__file__).resolve().parents[1]
ROOT = STAGE.parents[1]
E = STAGE / 'evidence'
ZONE = ZoneInfo('Asia/Shanghai')
INPUT_SHA = {
    'ref_audio_A_17m10s_20250605_voicememo.m4a':'a3c66daa3a410cd19b2bfef7ae559467b4e24094bc8a176a003d536f2bbf53f5',
    'ref_audio_B_26m22s_20261119.m4a':'dc24f6a1fddf26bc3dbfa201f8c6916adea5a17c8cc21036f643fd407c7de2d1',
    'TRANSCRIPT_A_verbatim.md':'36b9ddadf9dc415dfa5242e5d398f9d4358c4b13c3bacd8a34916a25ad968ee0',
    'TRANSCRIPT_B_verbatim.md':'477f81d966fe2af5615975800b6e831c489d5e26d4cea06fb01e503da55a1165',
    'TRANSCRIPT_A_paragraphs.md':'1a685f7cdbdeff84de87c834108405841064d69ac975074c0471d026d2a010f9',
    'TRANSCRIPT_B_paragraphs.md':'3249835a00994f49cc93e9a02e9422c301d81d2f116878902b4cccb9990f43b7',
    'LECTURE_REF.md':'3293ef2f6c4b659f0594432a1e9a6011ed1a9eb105f9a7504782c877ad66b6b9',
    'META.md':'d8b3695280fdf012b0627733aefca1c3dffbca7b702aba4787d13c127d4227cd'
}

def digest(path):
    value=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):
            value.update(block)
    return value.hexdigest()

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def save(path,payload):
    temp=path.with_suffix('.new')
    temp.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temp.replace(path)

def now():
    return datetime.now(ZONE).isoformat(timespec='seconds')

def require(ok,message):
    if not ok: raise ValueError(message)

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set(); self.links=[]; self.rows=[]
        self.row_text={}; self.row_sections={}
        self.active_row=None; self.article=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            require(a['id'] not in self.ids,'重复锚点 '+a['id'])
            self.ids.add(a['id'])
        if tag=='article': self.article=a['id']
        if 'data-line' in a:
            self.active_row=a['data-line']
            self.rows.append(self.active_row)
            self.row_text[self.active_row]=''
            self.row_sections[self.active_row]=self.article
        for name in ('href','src'):
            if name in a: self.links.append(a[name])
    def handle_data(self,data):
        if self.active_row is not None: self.row_text[self.active_row]+=data
    def handle_endtag(self,tag):
        if tag=='p': self.active_row=None
        if tag=='article': self.article=None

def quality():
    for name,expected in INPUT_SHA.items():
        require(digest(STAGE.parent/'raw'/name)==expected,'输入变化 '+name)
    check=load(E/'browser_offline.json')
    require(check['result']=='PASS' and check['offline'] and not check['external_http_requests'],'离线浏览器检查')
    index=load(E/'alignment_index.json')
    page=Page()
    h=(STAGE/'COMPARE_AUDIO_R1.html').read_text(encoding='utf-8')
    page.feed(h)
    for link in page.links:
        if link.startswith('#'): require(link[1:] in page.ids,'锚点缺失 '+link)
        else:
            require('://' not in link and (STAGE/link).is_file(),'外部或失效链接 '+link)
    require(len(page.rows)==len(set(page.rows)),'页面条目重复')
    stats={}
    for k in 'AB':
        j=load(E/f'{k}_whisper_window_full.json')
        sample=load(E/f'{k}_whisper_minute.json')
        require(sample['input_duration_s']==60 and sample['segments'] and
                datetime.fromisoformat(sample['finish'])<=datetime.fromisoformat(j['start']),k+' 未先试转')
        require(j['source_sha256']==INPUT_SHA[Path(j['source']).name] and
                j['prompt'] is None and j['decoder']['language']=='zh',k+' 来源或参数')
        require(abs(j['input_duration_s']-index[k]['duration_s'])<.001,k+' 音频时长')
        raw=j['segments']
        require(all(r['end']>=r['start']>=0 and r['text'].strip() for r in raw),k+' 空行或异常时间')
        require(all(a['start']<=b['start'] for a,b in zip(raw,raw[1:])),k+' 乱序')
        require(raw[0]['start']<=5 and raw[-1]['end']>=j['input_duration_s']-15,k+' 头尾覆盖')
        idx=index[k]
        require(idx['sections'][0]['start']==0 and idx['sections'][-1]['end']==j['input_duration_s'],k+' 对照范围')
        require(all(a['end']==b['start'] for a,b in zip(idx['sections'],idx['sections'][1:])),k+' 对照时间断裂')
        old=(STAGE.parent/'raw'/f'TRANSCRIPT_{k}_verbatim.md').read_text(encoding='utf-8')
        old_count=sum(s.startswith('[') for s in old.splitlines())
        near=(STAGE/f'TRANSCRIPT_{k}_R1.md').read_text(encoding='utf-8')
        easy=(STAGE/f'READABLE_{k}_R1.md').read_text(encoding='utf-8')
        require(idx['old_count']==old_count and idx['new_count']==len(raw),k+' 条数')
        expected_ids=[f'{k}-{kind}-{n:03d}' for kind,ct in [('old',old_count),('new',len(raw))] for n in range(1,ct+1)]
        require(all(id_ in page.rows for id_ in expected_ids),k+' 原文条目缺失')
        for variant,txt in [('old',old),('new',near)]:
            for i,line in enumerate((v for v in txt.splitlines() if v.startswith('[') and re.match(r'^\[\d{2}:',v)),1):
                time_label,words=line[1:].split('] ',1)
                key=f'{k}-{variant}-{i:03d}'
                require(page.row_text[key].strip()==(time_label+' '+words).strip(),key+' 时标或文字不一致')
                minute,second=time_label.split('–')[0].split(':')
                origin=60*int(minute)+float(second) if variant=='old' else raw[i-1]['start']
                align=next(g['id'] for g in reversed(idx['sections']) if origin>=g['start'])
                require(page.row_sections[key]==align,key+' 归入错误对照段')
        require(len(re.findall(r'^\[\d+:\d+\.\d+–\d+:\d+\.\d+\]',near,re.M))==len(raw),k+' 底稿条数')
        require(len(re.findall('^## ',easy,re.M))==len(idx['sections']) and '【待核】' in easy,k+' 易读版')
        texts=[h,easy,near]
        require(all('\ufffd' not in t and '\x00' not in t and len(re.findall('[\u3400-\u9fff]',t))>300 for t in texts),k+' UTF-8/中文')
        stats[k]={'audio_duration_s':j['input_duration_s'],'first_model_start_s':raw[0]['start'],
                  'last_model_end_s':raw[-1]['end'],'primary_rows':len(raw),'old_rows':old_count,
                  'comparison_sections':len(idx['sections']),'review_items':sum(len(g['checks']) for g in idx['sections'])}
    result={'result':'PASS','checked_at':now(),'input_sha256_after':INPUT_SHA,
            'recordings':stats,'offline_browser':'browser_offline.json','static_links_checked':len(page.links),
            'all_old_and_new_rows_present_once':True,'old_html_text_and_time_match_original':True,
            'new_html_text_and_time_match_markdown':True,'all_rows_aligned_by_own_start_time':True,'utf8_chinese_text':True}
    save(E/'quality.json',result)
    print(json.dumps(stats,ensure_ascii=False))

def receipt():
    path=STAGE/'EXIT_AUDIO_R1.json'
    r=load(path)
    require(r['stage']=='AUDIO_R1' and r['result'] in {'PASS','PARTIAL','FAIL'},'收口标记')
    header=datetime.fromisoformat(r['header_ok_at'])
    finish=datetime.fromisoformat(r['finished_at'])
    require(header<=finish<=datetime.fromisoformat(r['deadline']),'阶段超时')
    require(header.timestamp()<=path.stat().st_mtime,'旧 EXIT')
    paths=set()
    for item in r['evidence']:
        p=Path(item['path']).resolve(strict=True)
        require(STAGE in p.parents and p not in paths and p.is_file(),'证据路径 '+str(p))
        require(p.stat().st_mtime>=header.timestamp() and p.stat().st_size==item['bytes'],'证据新鲜度或字节数 '+str(p))
        require(re.fullmatch('[a-f0-9]{64}',item['sha256']) is not None and digest(p)==item['sha256'],'证据 SHA '+str(p))
        paths.add(p)
    mandatory=['STATUS.md','COMPARE_AUDIO_R1.html','TRANSCRIPT_A_R1.md','TRANSCRIPT_B_R1.md','READABLE_A_R1.md','READABLE_B_R1.md','evidence/quality.json','evidence/browser_offline.json','evidence/parent_spotcheck.json']
    require(all(STAGE/f in paths for f in mandatory),'缺少交付证据')
    st=(STAGE/'STATUS.md').read_text()
    require(r['session'] in st and all(x in st for x in ['result: '+r['result'],'stage: AUDIO_R1']),'STATUS 不一致')
    require(all(x['sha256'] in st for x in r['evidence'] if Path(x['path']).name!='STATUS.md'),'STATUS SHA 不全')
    proof={'result':'PASS','stage':'AUDIO_R1','session':r['session'],'verified_at':now(),'evidence_count':len(paths),
           'path_hash_bytes_freshness_verified':True,'exit':{'path':str(path),'sha256':digest(path)}}
    save(STAGE/'VERIFY_AUDIO_R1.json',proof)
    print(json.dumps(proof,ensure_ascii=False))

if __name__=='__main__':
    {'quality':quality,'receipt':receipt}[sys.argv[1]]()

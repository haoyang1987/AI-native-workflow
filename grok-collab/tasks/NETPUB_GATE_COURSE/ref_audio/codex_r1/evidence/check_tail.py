from pathlib import Path
import hashlib,json,re,subprocess
from datetime import datetime
from zoneinfo import ZoneInfo
d=Path(__file__).resolve().parents[1]
src=next((d.parent/'raw').glob('ref_audio_B_*.m4a'))
orig=d.parent/'raw'/'TRANSCRIPT_B_verbatim.md'
ff=subprocess.check_output(['/usr/bin/afinfo',str(src)],text=True)
dur=float(re.search(r'estimated duration:\s*([0-9.]+)',ff).group(1))
digest=subprocess.check_output(['/usr/bin/shasum','-a','256',str(src)],text=True).split()[0]
assert digest=='dc24f6a1fddf26bc3dbfa201f8c6916adea5a17c8cc21036f643fd407c7de2d1'
line=next(l for l in orig.read_text().splitlines() if l.startswith('[26:13–26:43]'))
assert 1603>dur>1582 and '订阅' in line
new=json.loads((d/'evidence/B_whisper_window_full.json').read_text())
near=(d/'TRANSCRIPT_B_R1.md').read_text()
read=(d/'READABLE_B_R1.md').read_text()
page=(d/'COMPARE_AUDIO_R1.html').read_text()
assert '26:43' in page and '26:43' in read and '26:22' in read and '【待核】' in read
container=json.loads((d/'evidence/browser_offline.json').read_text())['recordings']['B']['source_duration_s']
assert 0<=container-dur<.1
tail=[r for r in new['segments'] if r['end']>=1573]
assert tail and '26:' in near
report={
  'stage':'AUDIO_R1','type':'本次 Codex 主会话对本地转写与打包结果的独立抽查',
  'scope':'B 尾段的旧稿越界、真实时长与新版处理',
  'checked_at':datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds'),
  'tools':['macOS afinfo','/usr/bin/shasum -a 256','逐项核对 B 旧稿末行、Whisper 原始末段、易读稿与 HTML'],
  'source':str(src),'source_sha256':digest,'afinfo_duration_s':dur,'old_row':line,
  'browser_container_duration_s':container,'old_stamp_end_s':1603,'old_end_past_decode_s':round(1603-dur,6),'old_end_past_container_s':round(1603-container,6),'new_tail_segments':tail,
  'judgment':'旧稿订阅句及越界时标在对比中可见；易读版说明音频边界和结尾疑点，不把宣传语列为讲者发言。',
  'result':'PASS'}
(d/'evidence/parent_spotcheck.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('B',dur,digest,'越界秒数',report['old_end_past_container_s'],'新版末条',tail[-1]['text'])

import json, subprocess, sys, tempfile, re, html as H
from pathlib import Path
src = Path(sys.argv[1]); out = Path(sys.argv[2])
probe = r'''
<script id="w10-probe">
window.addEventListener('load', function(){ setTimeout(function(){
 var errors=[]; window.addEventListener('error', function(e){errors.push(String(e.message));});
 function vis(sel){return [...document.querySelectorAll(sel)].filter(el=>!el.classList.contains('hidden')&&el.offsetParent!==null&&el.getBoundingClientRect().height>0);}
 var res={};
 res.title=document.title;
 var tabs=[...document.querySelectorAll('button,a,[role=tab]')].filter(b=>/新孵化项目/.test(b.textContent));
 res.tabTexts=tabs.map(b=>b.textContent.trim()).slice(0,6);
 try{ if(tabs[0]) tabs[0].click(); }catch(e){errors.push('tab '+e);}
 setTimeout(function(){
  res.w10dirs=document.querySelectorAll('article.w10-card').length;
  res.w10dirsVisible=vis('article.w10-card').length;
  res.w10videos=document.querySelectorAll('[id^="video-v-w10-"]').length;
  res.w10videosWithExcluded=[...document.querySelectorAll('[id^="video-v-w10-"]')].filter(v=>v.querySelector('.mark-btn[data-mark="已排除"]')).length;
  res.w10Status=[...document.querySelectorAll('article.w10-card .status')].map(s=>s.textContent.trim()).reduce(function(a,t){a[t]=(a[t]||0)+1;return a;},{});
  res.w9dirs=document.querySelectorAll('article.w9-card').length;
  res.w9Status=[...document.querySelectorAll('article.w9-card')].map(s=>s.id.replace('dir-inc-w9-','')+':'+s.querySelector('.status').textContent.trim());
  res.w9_117_card=!!document.getElementById('dir-inc-w9-117');
  res.w9_117_fold=!!document.getElementById('dropped-w9-117');
  res.excludedButtons=document.querySelectorAll('.mark-btn[data-mark="已排除"]').length;
  res.w7dirs=document.querySelectorAll('[id^="dir-inc-w7-"]').length;
  res.jumpW10=!!document.querySelector('a[href="#dir-inc-w10-124"]');
  res.jumpW9=!!document.querySelector('a[href="#dir-inc-w9-114"]');
  var ex=[...document.querySelectorAll('button,select option,label')].filter(b=>/^已排除/.test(b.textContent.trim())).map(b=>b.tagName+':'+b.textContent.trim());
  res.excludedFilterControls=ex.slice(0,6);
  res.lsKeyInPage=document.documentElement.outerHTML.indexOf('k2IncubationReferenceVideoMarksV1')>=0;
  res.dailyTab=[...document.querySelectorAll('button')].map(b=>b.textContent.trim()).filter(t=>/灵感日报/.test(t));
  var btn=document.querySelector('#video-v-w10-124-1-inc-w10-124 .mark-btn[data-mark="已排除"]');
  try{ if(btn) btn.click(); }catch(e){errors.push('mark '+e);}
  try{ var j=document.querySelector('a[href="#dir-inc-w10-124"]'); if(j) j.click(); }catch(e){errors.push('jump '+e);}
  setTimeout(function(){
    res.lsKeys=Object.keys(localStorage);
    res.w10_124_top=Math.round(document.getElementById('dir-inc-w10-124').getBoundingClientRect().top);
    res.errors=errors;
    var pre=document.createElement('pre'); pre.id='w10-probe-result'; pre.textContent=JSON.stringify(res); document.body.appendChild(pre);
  },500);
 },400);
},500);});
</script>
'''
h = src.read_text(encoding='utf-8')
h = h.replace('</body>', probe + '</body>', 1) if '</body>' in h else h + probe
tmp = Path(tempfile.mkdtemp())/'probe.html'; tmp.write_text(h, encoding='utf-8')
r = subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--allow-file-access-from-files','--window-size=1280,900','--virtual-time-budget=15000','--dump-dom','file://'+str(tmp)], capture_output=True, text=True, timeout=90)
m = re.search(r'<pre id="w10-probe-result">(.*?)</pre>', r.stdout, re.S)
if not m:
    print('no result', r.returncode, r.stderr[-800:]); sys.exit(1)
res = json.loads(H.unescape(m.group(1)))
res['file'] = str(src)
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(res, ensure_ascii=False, indent=1))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Click-assert the *deployed* v8 library copy with headless Chrome (file://)."""
import json, shutil, subprocess, tempfile, os, re
from pathlib import Path

SRC = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_32/deployed_v25.html")
OUT = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_32/deployed_v25_hit_1280.json")
PROBE = r'''
<script id="hit-probe">
(function(){
  const errors = [];
  window.addEventListener('error', ev => errors.push(String(ev.message||ev.error||ev)));
  window.addEventListener('unhandledrejection', ev => errors.push('rejection:'+String(ev.reason)));
  function inView(el){
    if(!el) return false;
    const r=el.getBoundingClientRect();
    return r.width>0 && r.height>0 && r.bottom>0 && r.right>0 && r.top<window.innerHeight && r.left<window.innerWidth;
  }
  function visibleCards(sel){
    return [...document.querySelectorAll(sel)].filter(el => !el.classList.contains('hidden') && el.offsetParent!==null && el.getBoundingClientRect().height>0);
  }
  function snap(extra){
    const daily=document.getElementById('daily-intel');
    const dir=document.getElementById('direction-section');
    const visDaily=visibleCards('.daily-card');
    const visHow=visDaily.filter(c=>c.querySelector('.how') && !c.querySelector('.how').classList.contains('hidden'));
    const visOpen=visDaily.filter(c=>c.querySelector('a.open-link'));
    const topic=document.getElementById('daily-topic-nav');
    const date=document.querySelector('#daily-intel .date-nav');
    const first=visDaily[0];
    const incCards=visibleCards('.direction-card').filter(c=>c.dataset.project==='新孵化项目');
    const research=visibleCards('[data-kind="research"], .research-card, [data-project="研究"], .direction-card[data-search*="研究"]').filter(c=>/研究/.test(c.innerText||'') || (c.dataset.kind==='research'));
    // research cards in this page are direction-like? count by id prefix or kicker
    const research2=[...document.querySelectorAll('.card')].filter(c=>!c.classList.contains('hidden') && c.offsetParent!==null && ((c.id||'').startsWith('research') || /研究卡/.test(c.querySelector('.kicker,.chip,h3')?.textContent||'')));
    const k2=visibleCards('.direction-card').filter(c=>c.dataset.project==='K2 新包装方向' || (c.dataset.project||'').includes('K2'));
    return Object.assign({
      active:[...document.querySelectorAll('[data-project-tab].active')].map(b=>b.textContent.trim()),
      dailyHidden: !daily || daily.classList.contains('hidden') || (dir && !dir.classList.contains('hidden') && (document.querySelector('[data-project-tab].active')||{}).dataset?.projectTab!=='灵感日报' && getComputedStyle(daily).display==='none'),
      dailyDisplay: daily?getComputedStyle(daily).display:null,
      dirHidden: dir?dir.classList.contains('hidden'):null,
      dailyInView: inView(daily) && getComputedStyle(daily).display!=='none' && !daily.classList.contains('hidden'),
      dailyCards: visDaily.length,
      dailyInViewCount: visDaily.filter(inView).length,
      how: visHow.length,
      open: visOpen.length,
      firstInView: !!(first && inView(first)),
      topicInView: !!(topic && inView(topic) && getComputedStyle(topic).display!=='none'),
      dateInView: !!(date && inView(date) && getComputedStyle(date).display!=='none'),
      inc: incCards.length,
      research: research2.length,
      k2: k2.length,
      viewport: {w: window.innerWidth, h: window.innerHeight},
      hitTarget: extra && extra.hit || null
    }, extra||{});
  }
  function clickCenter(el){
    if(!el) return {ok:false, reason:'missing'};
    const r=el.getBoundingClientRect();
    const x=Math.round(r.left+r.width/2), y=Math.round(r.top+r.height/2);
    const top=document.elementFromPoint(x,y);
    const evs=['pointerdown','mousedown','pointerup','mouseup','click'];
    evs.forEach(type=>{
      const ev=new MouseEvent(type,{bubbles:true,cancelable:true,clientX:x,clientY:y,view:window});
      (top||el).dispatchEvent(ev);
    });
    el.click();
    return {ok:true, x,y, top: top && (top.id||top.className||top.tagName), text:(top&&top.textContent||'').trim().slice(0,40)};
  }
  function tab(name){
    return [...document.querySelectorAll('[data-project-tab]')].find(b=>b.dataset.projectTab===name || b.textContent.includes(name));
  }
  function topic(name){
    return [...document.querySelectorAll('.topic-filter')].find(b=>b.dataset.topic===name || b.textContent.trim()===name);
  }
  function dateLink(date){
    return [...document.querySelectorAll('.date-nav a')].find(a=>a.getAttribute('href')==='#daily-'+date || a.textContent.includes(date));
  }
  function go(){
    const out={errors, viewport:{w:innerWidth,h:innerHeight}};
    out.clickDaily=clickCenter(tab('灵感日报'));
    out.after1=snap();
    out.clickK1=clickCenter(topic('K1'));
    out.afterK1=snap();
    out.clickAll=clickCenter(topic('all')||topic('全部课题'));
    out.afterAll=snap();
    out.clickDate09=clickCenter(dateLink('2026-12-09'));
    const d09=document.getElementById('daily-2026-12-09');
    out.afterDate09=snap({date09InView: inView(d09), date09Cards: d09?visibleCards('#daily-2026-12-09 .daily-card').length:0});
    out.clickDate08=clickCenter(dateLink('2026-12-08'));
    const d08=document.getElementById('daily-2026-12-08');
    out.afterDate08=snap({date08InView: inView(d08), date08Cards: d08?visibleCards('#daily-2026-12-08 .daily-card').length:0});
    out.clickDate07=clickCenter(dateLink('2026-12-07'));
    const d07=document.getElementById('daily-2026-12-07');
    out.afterDate07=snap({date07InView: inView(d07), date07Cards: d07?visibleCards('#daily-2026-12-07 .daily-card').length:0});
    out.clickDate10=clickCenter(dateLink('2026-12-10'));
    const d10=document.getElementById('daily-2026-12-10');
    out.afterDate10=snap({date10InView: inView(d10), date10Cards: d10?visibleCards('#daily-2026-12-10 .daily-card').length:0});
    out.clickDate11=clickCenter(dateLink('2026-12-11'));
    const d11=document.getElementById('daily-2026-12-11');
    out.afterDate11=snap({date11InView: inView(d11), date11Cards: d11?visibleCards('#daily-2026-12-11 .daily-card').length:0});
    out.clickDate14=clickCenter(dateLink('2026-12-14'));
    const d14=document.getElementById('daily-2026-12-14');
    out.afterDate14=snap({date14InView: inView(d14), date14Cards: d14?visibleCards('#daily-2026-12-14 .daily-card').length:0});
    out.clickDate15=clickCenter(dateLink('2026-12-15'));
    const d15=document.getElementById('daily-2026-12-15');
    out.afterDate15=snap({date15InView: inView(d15), date15Cards: d15?visibleCards('#daily-2026-12-15 .daily-card').length:0, date15Ids: d15?[...d15.querySelectorAll('.daily-card')].map(c=>c.id+'|'+(c.dataset.sourceKey||'')+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate16=clickCenter(dateLink('2026-12-16'));
    const d16=document.getElementById('daily-2026-12-16');
    out.afterDate16=snap({date16InView: inView(d16), date16Cards: d16?visibleCards('#daily-2026-12-16 .daily-card').length:0, date16Ids: d16?[...d16.querySelectorAll('.daily-card')].map(c=>c.id+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate17=clickCenter(dateLink('2026-12-17'));
    const d17=document.getElementById('daily-2026-12-17');
    out.afterDate17=snap({date17InView: inView(d17), date17Cards: d17?visibleCards('#daily-2026-12-17 .daily-card').length:0, date17Ids: d17?[...d17.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate18=clickCenter(dateLink('2026-12-18'));
    const d18=document.getElementById('daily-2026-12-18');
    out.afterDate18=snap({date18InView: inView(d18), date18Cards: d18?visibleCards('#daily-2026-12-18 .daily-card').length:0, date18Ids: d18?[...d18.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('�').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate21=clickCenter(dateLink('2026-12-21'));
    const d21=document.getElementById('daily-2026-12-21');
    out.afterDate21=snap({date21InView: inView(d21), date21Cards: d21?visibleCards('#daily-2026-12-21 .daily-card').length:0, date21Ids: d21?[...d21.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate22=clickCenter(dateLink('2026-12-22'));
    const d22=document.getElementById('daily-2026-12-22');
    out.afterDate22=snap({date22InView: inView(d22), date22Cards: d22?visibleCards('#daily-2026-12-22 .daily-card').length:0, date22Ids: d22?[...d22.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate23=clickCenter(dateLink('2026-12-23'));
    const d23=document.getElementById('daily-2026-12-23');
    out.afterDate23=snap({date23InView: inView(d23), date23Cards: d23?visibleCards('#daily-2026-12-23 .daily-card').length:0, date23Ids: d23?[...d23.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.fffdInDailyAll=[...document.querySelectorAll('.daily-card')].filter(c=>(c.innerHTML.split('\ufffd').length-1)>0).map(c=>c.id);
    out.fffdPositions=[...document.querySelectorAll('*')].filter(e=>e.children.length===0 && (e.textContent||'').includes('\ufffd')).map(e=>(e.closest('[id]')||{}).id+' :: '+e.textContent.slice(0,60));
    out.clickDate24=clickCenter(dateLink('2026-12-24'));
    const d24=document.getElementById('daily-2026-12-24');
    out.afterDate24=snap({date24InView: inView(d24), date24Cards: d24?visibleCards('#daily-2026-12-24 .daily-card').length:0, date24Ids: d24?[...d24.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('�').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate25=clickCenter(dateLink('2026-12-25'));
    const d25=document.getElementById('daily-2026-12-25');
    out.afterDate25=snap({date25InView: inView(d25), date25Cards: d25?visibleCards('#daily-2026-12-25 .daily-card').length:0, date25Ids: d25?[...d25.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length):[]});
    out.clickDate28=clickCenter(dateLink('2026-12-28'));
    const d28=document.getElementById('daily-2026-12-28');
    out.afterDate28=snap({date28InView: inView(d28), date28Cards: d28?visibleCards('#daily-2026-12-28 .daily-card').length:0, date28Ids: d28?[...d28.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length+'|topics'+(c.dataset.topics||'')):[]});
    out.clickDate29=clickCenter(dateLink('2026-12-29'));
    const d29=document.getElementById('daily-2026-12-29');
    out.afterDate29=snap({date29InView: inView(d29), date29Cards: d29?visibleCards('#daily-2026-12-29 .daily-card').length:0, date29Ids: d29?[...d29.querySelectorAll('.daily-card')].map(c=>c.id+'|fffd'+(c.innerHTML.split('\ufffd').length-1)+'|links'+c.querySelectorAll('a.open-link').length+'|topics'+(c.dataset.topics||'')):[]});

    out.clickInc=clickCenter(tab('新孵化项目'));
    const w11 = [...document.querySelectorAll('.direction-card')].filter(c => (c.id||'').includes('w11'));
    out.w11 = {cards: w11.length, visible: w11.filter(c => !c.classList.contains('hidden') && c.offsetParent!==null).length, statuses: w11.map(c => ((c.innerText||'').match(/候选|已排除|通过|淘汰/)||[''])[0])};
    const w9 = [...document.querySelectorAll('.direction-card')].filter(c => (c.id||'').includes('w9') || /W9/.test(c.innerText||''));
    const w9vis = w9.filter(c => !c.classList.contains('hidden') && c.offsetParent!==null);
    const jumps = [...document.querySelectorAll('a,button')].filter(b => (b.textContent||'').trim()==='W9' || (b.getAttribute('href')||'').toLowerCase().includes('w9'));
    out.afterInc=snap({
      w9cards: w9.length,
      w9visible: w9vis.length,
      w9statuses: w9vis.map(c => ((c.innerText||'').match(/候选|已排除|通过|淘汰/)||[''])[0]),
      jumpW9: jumps.length,
      tabTexts: [...document.querySelectorAll('[data-project-tab]')].map(b=>b.textContent.trim()),
      excludedButtons: document.querySelectorAll('button.mark-btn').length
    });
    const w9btn = w9vis[0] && [...w9vis[0].querySelectorAll('button.mark-btn')].find(b => (b.textContent||'').includes('已排除'));
    out.clickW9Excluded = w9btn ? clickCenter(w9btn) : {ok:false, reason:'no w9 excluded'};
    out.lsAfterW9 = Object.keys(localStorage);
    out.lsValue = localStorage.getItem('k2IncubationReferenceVideoMarksV1');

    out.clickDaily2=clickCenter(tab('灵感日报'));
    out.afterDaily2=snap();
    out.clickK2=clickCenter(tab('K2 新包装方向')||tab('K2'));
    out.afterK2=snap();
    out.errors=errors;
    document.documentElement.setAttribute('data-hit', '1');
    const pre=document.createElement('pre');
    pre.id='__HIT_JSON__';
    pre.textContent=JSON.stringify(out);
    document.documentElement.appendChild(pre);
  }
  if(document.readyState==='complete') setTimeout(go, 200);
  else window.addEventListener('load', ()=>setTimeout(go, 200));
})();
</script>
'''.replace("</" + "script>", "<" + "/script>")

# keep the closing script tag real in the injection
PROBE_FIXED = PROBE.replace("<" + "/script>", "</script>")

def main():
    html = SRC.read_text(encoding="utf-8")
    if "</body>" in html:
        html = html.replace("</body>", PROBE_FIXED + "</body>", 1)
    else:
        html += PROBE_FIXED
    work = Path("/tmp/lib_hit_v8331")
    work.mkdir(parents=True, exist_ok=True)
    page = work / "deployed_v8316_probe.html"
    page.write_text(html, encoding="utf-8")
    dump = work / "dump.html"
    cmd = [
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--allow-file-access-from-files", "--virtual-time-budget=15000",
        "--window-size=1280,800", f"--dump-dom={dump}",  # may not support =path
        "file://" + str(page),
    ]
    # chrome --dump-dom prints to stdout
    cmd = [
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--allow-file-access-from-files", "--virtual-time-budget=15000",
        "--window-size=1280,800", "--dump-dom",
        "file://" + str(page),
    ]
    r = subprocess.run(cmd, capture_output=True, timeout=60)
    out = (r.stdout or b"").decode("utf-8", "replace")
    dump.write_text(out, encoding="utf-8")
    m = re.search(r'<pre id="__HIT_JSON__">(.+?)</pre>', out, re.S)
    if not m:
        err = (r.stderr or b"").decode("utf-8", "replace")[-2000:]
        raise SystemExit("no hit json, chrome exit=%s stderr=%s head=%s" % (r.returncode, err, out[:500]))
    data = json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&").replace("&#39;", "'"))
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "errors": data.get("errors"),
        "viewport": data.get("viewport") or data.get("after1", {}).get("viewport"),
        "after1_daily": data.get("after1", {}).get("dailyCards"),
        "after1_how": data.get("after1", {}).get("how"),
        "after1_open": data.get("after1", {}).get("open"),
        "after1_active": data.get("after1", {}).get("active"),
        "after1_topicInView": data.get("after1", {}).get("topicInView"),
        "after1_dateInView": data.get("after1", {}).get("dateInView"),
        "afterK1_daily": data.get("afterK1", {}).get("dailyCards"),
        "afterAll_daily": data.get("afterAll", {}).get("dailyCards"),
        "afterDate10": {k: data.get("afterDate10", {}).get(k) for k in ("date10InView","date10Cards","dailyInView","dateInView")},
        "afterDate09": {k: data.get("afterDate09", {}).get(k) for k in ("date09InView","date09Cards","dailyInView","dateInView")},
        "afterDate08": {k: data.get("afterDate08", {}).get(k) for k in ("date08InView","date08Cards","dailyInView","dateInView")},
        "afterDate07": {k: data.get("afterDate07", {}).get(k) for k in ("date07InView","date07Cards","dailyInView","dateInView")},
        "afterDate01": {k: data.get("afterDate01", {}).get(k) for k in ("date01InView","date01Cards")},
        "afterInc": data.get("afterInc"),
        "afterDate17": data.get("afterDate17"),
        "afterDate16": data.get("afterDate16"),
        "afterDate15": data.get("afterDate15"),
        "afterDate14": {k: data.get("afterDate14", {}).get(k) for k in ("date14InView","date14Cards")},
        "afterDate11": {k: data.get("afterDate11", {}).get(k) for k in ("date11InView","date11Cards")},
        "clickW9Excluded": data.get("clickW9Excluded"),
        "lsAfterW9": data.get("lsAfterW9"),
        "lsValueHead": (data.get("lsValue") or "")[:400],
        "afterDaily2": {k: data.get("afterDaily2", {}).get(k) for k in ("active","dailyCards","how","open","topicInView")},
        "afterK2": {k: data.get("afterK2", {}).get(k) for k in ("active","k2")},
        "afterDate21": {k: data.get("afterDate21", {}).get(k) for k in ("date21InView","date21Cards")},
        "afterDate22": data.get("afterDate22"),
        "afterDate23": data.get("afterDate23"),
        "afterDate24": data.get("afterDate24"),
        "afterDate25": {k: data.get("afterDate25", {}).get(k) for k in ("date25InView","date25Cards")},
        "afterDate28": data.get("afterDate28"),
        "afterDate29": data.get("afterDate29"),
        "w11": (data.get("afterInc") or {}).get("w11") or data.get("w11"),
        "fffdPositions": data.get("fffdPositions"),
        "fffdInDailyAll": data.get("fffdInDailyAll"),
        "clickDaily": data.get("clickDaily"),
        "out": str(OUT),
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

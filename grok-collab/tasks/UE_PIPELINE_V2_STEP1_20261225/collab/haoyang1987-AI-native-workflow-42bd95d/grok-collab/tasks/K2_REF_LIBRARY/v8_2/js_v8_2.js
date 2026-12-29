let topicFilter='all';
function refresh(){document.querySelectorAll('[data-kind]').forEach(card=>{const text=(card.dataset.search||card.textContent||'').toLowerCase();const isDaily=card.dataset.kind==='daily'||card.dataset.kind==='daily-day';const projectOk=card.dataset.project===activeProject;const pOk=isDaily?true:(selectedPriority==='all'||card.dataset.priority===selectedPriority);const qOk=!query||text.includes(query);const videoOk=isDaily?true:(card.dataset.kind!=='video'||videoFilter==='all'||(card.dataset.videoStatus||'未选')===videoFilter);const evOk=isDaily?true:(card.dataset.kind==='direction'?(evMatch(card)||[...card.querySelectorAll('.video-card')].some(evMatch)):evMatch(card));const topicOk=!isDaily||topicFilter==='all'||(' '+(card.dataset.topics||'')+' ').includes(' '+topicFilter+' ')||card.dataset.kind==='daily-day';card.classList.toggle('hidden',!(projectOk&&pOk&&qOk&&videoOk&&evOk&&topicOk))});document.querySelectorAll('.tab-only').forEach(el=>el.classList.toggle('hidden',el.dataset.project!==activeProject));if(typeof window._syncDailyDayVisibility==='function')window._syncDailyDayVisibility();}
document.querySelectorAll('.topic-filter').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.topic-filter').forEach(x=>x.classList.remove('active'));b.classList.add('active');topicFilter=b.dataset.topic;refresh()}));
window._syncDailyDayVisibility=function(){document.querySelectorAll('.daily-day').forEach(sec=>{const vis=[...sec.querySelectorAll('.daily-card')].some(c=>!c.classList.contains('hidden'));sec.classList.toggle('hidden',sec.dataset.project!==activeProject||(!vis && (query||topicFilter!=='all')));});};
document.querySelectorAll('#jumpnav [data-jump-project]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const t=document.querySelector('[data-project-tab="'+a.dataset.jumpProject+'"]');if(t)t.click();const el=document.getElementById((a.getAttribute('href')||'').slice(1));if(el)el.scrollIntoView({behavior:'smooth',block:'start'})}));
function enhanceReadability(){
  document.querySelectorAll('article.direction-card, article.research-card').forEach(card=>{
    if(card.querySelector('.card-conclusion')) return;
    const inference=card.querySelector('.inference');
    const hook=[...card.querySelectorAll('p')].find(p=>/买量\/素材钩子|素材钩子/.test(p.textContent||''));
    const links=[...card.querySelectorAll('a[href^="http"]')].filter(a=>/youtube|youtu\.be|store\.steampowered|play\.google|apps\.apple|itch\.io/i.test(a.href));
    const uniq=[]; const seen=new Set();
    for(const a of links){if(seen.has(a.href))continue;seen.add(a.href);uniq.push(a);if(uniq.length>=3)break;}
    const bar=document.createElement('div');
    bar.className='card-conclusion';
    const lab=document.createElement('p'); lab.className='k-label'; lab.textContent='先看结论'; bar.appendChild(lab);
    if(inference){const p=document.createElement('p'); p.className='how'; p.innerHTML=inference.innerHTML; bar.appendChild(p);}
    if(hook){const p=document.createElement('p'); p.className='small'; p.innerHTML=hook.innerHTML; bar.appendChild(p);}
    if(uniq.length){
      const wrap=document.createElement('p'); wrap.className='open-links';
      uniq.forEach((a,i)=>{const b=document.createElement('a'); b.className='open-link'+(i?' secondary':''); b.href=a.href; b.target='_blank'; b.rel='noopener'; const label=(a.textContent||'').replace(/\s+/g,' ').trim(); b.textContent=(i? (label||'打开链接') : '打开视频 / 试玩')+' \u2197'; wrap.appendChild(b);});
      bar.appendChild(wrap);
    }
    const h3=card.querySelector('h3');
    const chips=card.querySelector('.chips');
    const anchor=chips||h3;
    if(anchor&&anchor.parentNode===card){anchor.after(bar);} else if(card.children[1]){card.insertBefore(bar, card.children[1]);} else {card.appendChild(bar);}
    const wrapNodes=[];
    [...card.children].forEach(ch=>{
      if(ch===bar||ch.classList.contains('top')||ch.tagName==='H3'||ch.classList.contains('chips')||ch.classList.contains('card-conclusion')) return;
      if(ch.tagName==='DETAILS') return;
      wrapNodes.push(ch);
    });
    if(wrapNodes.length){
      const det=document.createElement('details');
      det.className='more-detail';
      const sm=document.createElement('summary'); sm.textContent='展开原作事实、循环与其它细节'; det.appendChild(sm);
      wrapNodes[0].before(det);
      wrapNodes.forEach(n=>det.appendChild(n));
    }
  });
}
enhanceReadability();

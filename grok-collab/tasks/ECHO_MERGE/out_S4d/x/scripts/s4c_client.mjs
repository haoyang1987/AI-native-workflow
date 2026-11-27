(()=>{
  const data=JSON.parse(document.getElementById('s4c-data').textContent);
  const state={wordIndex:0,examIndex:0,topic:'all',book:'all',unit:'all',query:'',comicPage:null,examAnswered:false};
  const $=(selector)=>document.querySelector(selector);
  const esc=(value)=>String(value??'').replace(/[&<>"']/g,(char)=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
  const route=()=>((location.hash||'#words').slice(1).split('?')[0]||'words');
  const categories=data.taxonomy.categories||[];
  const categoryById=Object.fromEntries(categories.map((item)=>[item.id,item]));
  const books=data.nav.books||[];
  const bookByName=Object.fromEntries(books.map((item)=>[item.book,item]));
  const allWords=data.words.items||[];
  function nav(){document.querySelectorAll('nav a').forEach((link)=>link.classList.toggle('active',link.getAttribute('href')==='#'+route()));}
  function topicLabel(id){return categoryById[id]?.name_zh||id;}
  function itemMatches(item){
    const query=state.query.toLowerCase();
    const text=[item.word,item.meaningZh,item.example_en,item.example_cn].join(' ').toLowerCase();
    const topicOk=state.topic==='all'||item.topics.includes(state.topic);
    const bookOk=state.book==='all'||item.nav.some((entry)=>entry.book===state.book);
    const unitOk=state.unit==='all'||item.nav.some((entry)=>entry.book===state.book&&entry.unit===state.unit);
    return (!query||text.includes(query))&&topicOk&&bookOk&&unitOk;
  }
  function filteredWords(){return allWords.filter(itemMatches);}
  function unitOptions(){return state.book==='all'?[]:(bookByName[state.book]?.units||[]);}
  function renderUnitOptions(){
    const units=unitOptions();
    return `<option value="all">全部 Unit</option>${units.map((unit)=>`<option value="${esc(unit.unit)}" ${state.unit===unit.unit?'selected':''}>${esc(unit.unit)} · ${unit.word_count} 词${unit.comic_page?` · 漫画第${unit.comic_page}页`:''}</option>`).join('')}`;
  }
  function renderNavTree(){
    const selected=state.book==='all'?null:bookByName[state.book];
    const visibleUnits=selected?.units||[];
    return `<section class="card nav-tree" id="book-unit-nav"><div class="eyebrow">分册 → Unit / 漫画页</div><p class="muted">先选分册，再选 Unit；没有真实 Unit 的词统一放入「大纲补充」。</p><div class="book-links"><button class="${state.book==='all'?'active':''}" data-book="all">全部分册</button>${books.map((book)=>`<button class="${state.book===book.book?'active':''}" data-book="${esc(book.book)}">${esc(book.book)} <span class="muted">${book.units.reduce((sum,u)=>sum+u.word_count,0)}</span></button>`).join('')}</div>${selected?`<div class="unit-list">${visibleUnits.map((unit)=>`<span class="unit-entry"><button class="unit-button ${state.unit===unit.unit?'active':''}" data-unit="${esc(unit.unit)}">${esc(unit.unit)} · ${unit.word_count}</button>${unit.comic_page?`<button class="comic-link" data-comic-page="${unit.comic_page}">漫画${unit.comic_page}</button>`:''}</span>`).join('')}</div>`:'<div class="safe">选择分册后显示该分册的 Unit 与漫画页入口。</div>'}</section>`;
  }
  function renderWords(){
    const root=$('#app');const filtered=filteredWords();const item=filtered[state.wordIndex%Math.max(1,filtered.length)]||null;
    const counts=data.stats.words.category_counts||{};
    root.innerHTML=`<section class="hero"><div class="eyebrow">S4c · 主题词库与分册导航</div><h1>词卡回忆</h1><p>先回忆词义，再主动揭示释义。主题来自本地释义、例句与规则词表；资料授权为 purchased-personal-use。</p><input id="word-search" class="search" placeholder="搜索英文词、释义或例句" value="${esc(state.query)}"><div class="filter-grid"><label class="filter-label"><span>主题筛选</span><select id="topic-filter" class="select" data-topic-selected="${esc(state.topic)}"><option value="all">全部主题 · ${allWords.length}</option>${categories.map((cat)=>`<option value="${cat.id}" ${state.topic===cat.id?'selected':''}>${esc(cat.name_zh)} · ${counts[cat.id]||0}</option>`).join('')}</select></label><label class="filter-label"><span>分册</span><select id="book-filter" class="select"><option value="all">全部分册</option>${books.map((book)=>`<option value="${esc(book.book)}" ${state.book===book.book?'selected':''}>${esc(book.book)}</option>`).join('')}</select></label><label class="filter-label"><span>Unit / 漫画页</span><select id="unit-filter" class="select" ${state.book==='all'?'disabled':''}>${renderUnitOptions()}</select></label></div><div class="topic-summary"><span class="topic-chip">当前 ${filtered.length} 词</span>${state.topic==='all'?'<span class="chip">可多标签筛选</span>':`<span class="topic-chip">${esc(topicLabel(state.topic))}</span>`}</div></section>${renderNavTree()}${!item?'<div class="empty">没有匹配词条</div>':`<article id="word-card" class="card" data-state="before"><div class="eyebrow">${esc(item.domain)} · ${esc(item.source.title)}</div><div class="term">${esc(item.word)}</div><div class="phonetic">${esc(item.phonetic||'')}</div><div class="chips">${item.topics.map((id)=>`<span class="topic-chip">${esc(topicLabel(id))}</span>`).join('')}<span class="chip">${esc(item.source.license)}</span></div><div class="chips">${item.nav.map((entry)=>`<span class="chip">${esc(entry.book)} · ${esc(entry.unit)}${entry.comic_page?` · 漫画第${entry.comic_page}页`:''}</span>`).join('')}</div><p class="safe">作答前仅显示词形与发音，请先在心里回忆。</p><button id="reveal-word" class="primary">我已回忆，显示释义</button></article><div class="grid" style="margin-top:14px"><button id="prev-word">上一张</button><button id="next-word">下一张</button><div class="muted" style="padding:9px 0;text-align:center">${state.wordIndex+1} / ${filtered.length}</div></div>`}`;
    $('#word-search')?.addEventListener('input',(event)=>{state.query=event.target.value;state.wordIndex=0;renderWords();});
    $('#topic-filter')?.addEventListener('change',(event)=>{state.topic=event.target.value;state.wordIndex=0;renderWords();});
    $('#book-filter')?.addEventListener('change',(event)=>{state.book=event.target.value;state.unit='all';state.wordIndex=0;renderWords();});
    $('#unit-filter')?.addEventListener('change',(event)=>{state.unit=event.target.value;state.wordIndex=0;renderWords();});
    document.querySelectorAll('[data-book]').forEach((button)=>button.addEventListener('click',()=>{state.book=button.dataset.book;state.unit='all';state.wordIndex=0;renderWords();}));
    document.querySelectorAll('[data-unit]').forEach((button)=>button.addEventListener('click',()=>{state.unit=button.dataset.unit;state.wordIndex=0;renderWords();}));
    document.querySelectorAll('[data-comic-page]').forEach((button)=>button.addEventListener('click',()=>{state.comicPage=Number(button.dataset.comicPage);location.hash='#comics';}));
    $('#prev-word')?.addEventListener('click',()=>{state.wordIndex=Math.max(0,state.wordIndex-1);renderWords();});
    $('#next-word')?.addEventListener('click',()=>{state.wordIndex+=1;renderWords();});
    $('#reveal-word')?.addEventListener('click',()=>{const card=$('#word-card');card.dataset.state='after';card.innerHTML=`<div class="eyebrow">${esc(item.domain)} · ${esc(item.source.title)}</div><div class="term">${esc(item.word)}</div><div class="phonetic">${esc(item.phonetic||'')}</div><div class="answer-panel"><div><b>释义：</b>${esc(item.meaningZh||item.pos_cn)}</div><p><b>例句：</b>${esc(item.example_en||'')}</p><p>${esc(item.example_cn||'')}</p><button id="hide-word">收起释义</button></div>`;$('#hide-word').addEventListener('click',renderWords);});
  }
  function examItems(){return data.exams.items.filter((item)=>Number.isInteger(item.answerIndex)&&item.options.length===4);}
  function renderExam(){
    const root=$('#app');const items=examItems();const item=items[state.examIndex%Math.max(1,items.length)];if(!item){root.innerHTML='<div class="empty">暂无可作答题目</div>';return;}state.examAnswered=false;
    root.innerHTML=`<section class="hero"><div class="eyebrow">S4c · 正式英语题库</div><h1>真题选择</h1><p>作答前只呈现题干与选项；提交后才显示反馈。</p></section><article id="exam-card" class="card" data-state="before"><div class="eyebrow">${esc(item.source.title)} · ${esc(item.section)}</div><div class="mcq-prompt">${esc(item.prompt)}</div><div class="options">${item.options.map((option,index)=>`<button class="option" data-index="${index}">${String.fromCharCode(65+index)}. ${esc(option)}</button>`).join('')}</div><p class="safe">作答前不会显示判分信息或解析。</p></article><div class="grid" style="margin-top:14px"><button id="prev-exam">上一题</button><button id="next-exam">下一题</button><div class="muted" style="padding:9px 0;text-align:center">${esc(item.id)}</div></div>`;
    $('#exam-card').querySelectorAll('.option').forEach((button)=>button.addEventListener('click',()=>{if(state.examAnswered)return;state.examAnswered=true;const selected=Number(button.dataset.index);const card=$('#exam-card');card.dataset.state='after';card.querySelectorAll('.option').forEach((node)=>{const index=Number(node.dataset.index);if(index===item.answerIndex)node.classList.add('correct');if(index===selected)node.classList.add('selected');if(index===selected&&index!==item.answerIndex)node.classList.add('wrong');});const panel=document.createElement('div');panel.className='answer-panel';panel.innerHTML=`<div class="feedback ${selected===item.answerIndex?'ok':'bad'}">${selected===item.answerIndex?'回答正确':'需要复盘'}</div><div>正确选项：${String.fromCharCode(65+item.answerIndex)}</div><div class="muted">${esc(item.explanation)}</div>`;card.append(panel);}));
    $('#prev-exam').addEventListener('click',()=>{state.examIndex=Math.max(0,state.examIndex-1);renderExam();});$('#next-exam').addEventListener('click',()=>{state.examIndex+=1;renderExam();});
  }
  function renderComics(){
    const root=$('#app');root.innerHTML=`<section class="hero"><div class="eyebrow">S4c · 漫画全量</div><h1>漫画词场</h1><p>18 页补充词漫画，每页有中文场景名；点词后才显示释义。</p></section><div class="grid">${data.comics.items.map((scene)=>`<article class="card comic" id="comic-page-${scene.page}"><div class="eyebrow">第 ${scene.page} 页 · ${esc(scene.scene_title||scene.title)} · ${esc(scene.source.license)}</div><img alt="${esc(scene.scene_title||scene.title)}" src="${scene.imageData}"><div class="hotspots">${scene.hotspots.map((hot)=>`<button class="hotspot" data-comic="${scene.page}" data-word="${esc(hot.word)}">${esc(hot.word)}</button>`).join('')}</div></article>`).join('')}</div>`;
    root.querySelectorAll('.hotspot').forEach((button)=>button.addEventListener('click',()=>{const scene=data.comics.items.find((item)=>item.page===Number(button.dataset.comic));const hot=scene.hotspots.find((item)=>item.word===button.dataset.word);button.parentElement.querySelector('.answer-panel')?.remove();const panel=document.createElement('div');panel.className='answer-panel';panel.innerHTML=`<b>${esc(hot.word)}</b><p class="safe">释义仅在主动点击后显示。</p><button class="primary">显示释义</button>`;panel.querySelector('button').addEventListener('click',()=>{const match=data.words.items.find((item)=>item.word.toLowerCase()===hot.word.toLowerCase());panel.innerHTML=`<b>${esc(hot.word)}</b><p>${match?esc(match.meaningZh):'释义待从词卡复核'}</p>`;});button.parentElement.append(panel);}));
    if(state.comicPage){const target=$(`#comic-page-${state.comicPage}`);if(target)target.scrollIntoView({block:'start'});state.comicPage=null;}
  }
  function renderFormal(){const root=$('#app');const stats=data.stats;root.innerHTML=`<section class="hero"><div class="eyebrow">S4c · D 正式数据</div><h1>正式资料并入</h1><p>保留 S4 底座，按 id 去重并记录来源。</p></section><div class="stats"><div class="stat"><b>${stats.words.population}</b><span class="muted">词条</span></div><div class="stat"><b>${Object.keys(stats.words.category_counts||{}).length}</b><span class="muted">主题</span></div><div class="stat"><b>${stats.words.outline_supplement_count}</b><span class="muted">大纲补充</span></div><div class="stat"><b>${stats.exams.totalItems||0}</b><span class="muted">英语题目</span></div><div class="stat"><b>${stats.comics.pages||0}</b><span class="muted">漫画页</span></div></div><div class="card" style="margin-top:14px"><p>主题筛选覆盖 15 类考研阅读常见题材；分册导航覆盖真实 Unit ${stats.words.unit_coverage.real_unit_count}/${stats.words.unit_coverage.total}。来源授权字段保留 purchased-personal-use。</p></div>`;}
  function render(){nav();if(route()==='words')renderWords();else if(route()==='comics')renderComics();else if(route()==='exam')renderExam();else renderFormal();}
  window.addEventListener('hashchange',render);render();
  window.__s4c={data,state,filteredWords};
})();

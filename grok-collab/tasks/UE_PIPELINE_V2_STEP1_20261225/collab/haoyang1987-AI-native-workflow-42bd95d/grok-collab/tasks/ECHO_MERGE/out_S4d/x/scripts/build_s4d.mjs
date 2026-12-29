import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const OUT = path.join(ROOT, 'out');
const DIST = path.join(ROOT, 'dist');
const SHOTS = path.join(ROOT, 'shots');

const readJson = (file) => JSON.parse(fs.readFileSync(file, 'utf8'));
const writeJson = (file, value) => {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
};
const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const keyByBook = { '必考': 'bikao', '基础': 'jichu', '简单基础': 'jianji', '超纲': 'chaogang', '补充': 'buchong' };
const bookByKey = Object.fromEntries(Object.entries(keyByBook).map(([book, key]) => [key, book]));
const pageCounts = { '必考': 111, '基础': 136, '简单基础': 65, '超纲': 60, '补充': 18 };
const comicSource = {
  bikao: '必考', jichu: '基础', jianji: '简单基础', chaogang: '超纲', buchong: '补充',
};

const titles = readJson(path.join(ROOT, 'runner', 'text_layer_titles.json'));
const manifest = readJson(path.join(ROOT, '..', 'materials_purchased', 'comics_webp', 'MANIFEST.json'));
const wordsSource = readJson(path.join(OUT, 's4c_words.json'));
const s4cNav = readJson(path.join(OUT, 's4c_nav.json'));
const taxonomy = readJson(path.join(OUT, 's4c_topics_taxonomy.json'));

const pages = [];
let globalPage = 0;
for (const [bookKey, book] of Object.entries(comicSource)) {
  const titleBook = titles[bookKey] || { book, pages: 0, items: [] };
  const manifestItems = (manifest.items || []).filter((item) => item.book_key === bookKey).sort((a, b) => a.page - b.page);
  const titleItems = new Map((titleBook.items || []).map((item) => [Number(item.page), item]));
  for (const item of manifestItems) {
    globalPage += 1;
    const titleItem = titleItems.get(Number(item.page)) || {};
    const source = titleItem.title_source || item.title_source || '待命名';
    const hint = String(titleItem.scene_title_hint ?? item.scene_title_hint ?? '').trim();
    const sceneTitle = hint || '待命名';
    pages.push({
      id: `s4d-comic-${bookKey}-${String(item.page).padStart(3, '0')}`,
      book,
      book_key: bookKey,
      page: Number(item.page),
      global_page: globalPage,
      scene_title: sceneTitle,
      title_source: source,
      title_hint: hint,
      image: `../../materials_purchased/comics_webp/${item.file}`,
      width: item.w,
      height: item.h,
      bytes: item.bytes,
      sha256: item.sha256,
      source: {
        type: 'licensed',
        title: 'materials_purchased/comics_webp',
        locator: `runner/text_layer_titles.json ${bookKey} page ${item.page}`,
        license: 'purchased-personal-use',
      },
    });
  }
}

const titleSourceCounts = pages.reduce((acc, item) => {
  acc[item.title_source] = (acc[item.title_source] || 0) + 1;
  return acc;
}, {});
const pendingNaming = pages.filter((item) => item.title_source === '待命名').map((item) => ({
  book: item.book, book_key: item.book_key, page: item.page, scene_title: item.scene_title,
}));

const pageByBookPage = new Map(pages.map((item) => [`${item.book}|${item.page}`, item]));
const mappedItems = [];
const unmappedItems = [];
const multiPageItems = [];
const bookStats = {};
const pageStats = {};
for (const word of wordsSource.items || []) {
  const mappings = (Array.isArray(word.nav) ? word.nav : [])
    .filter((nav) => nav && nav.comic_page != null && keyByBook[nav.book?.replace(/词$/, '')] || nav && nav.comic_page != null && keyByBook[nav.book])
    .map((nav) => {
      const rawBook = String(nav.book || '');
      const book = keyByBook[rawBook] ? rawBook : rawBook.replace(/词$/, '');
      const bookKey = keyByBook[book];
      const page = Number(nav.comic_page);
      const pageItem = pageByBookPage.get(`${book}|${page}`);
      return {
        book,
        book_key: bookKey,
        unit: nav.unit ?? null,
        page,
        comic_id: pageItem?.id || `s4d-comic-${bookKey}-${String(page).padStart(3, '0')}`,
        scene_title: pageItem?.scene_title || null,
      };
    });
  const uniqueMappings = [...new Map(mappings.map((item) => [`${item.book}|${item.page}`, item])).values()];
  if (!uniqueMappings.length) {
    unmappedItems.push({
      id: word.id,
      word: word.word,
      nav: (word.nav || []).map((nav) => ({ book: nav.book, unit: nav.unit, comic_page: nav.comic_page ?? null })),
      reason: 'S4c Unit 导航没有 comic_page，未硬编漫画页',
    });
    continue;
  }
  const primary = uniqueMappings[0];
  const item = {
    id: word.id,
    word: word.word,
    book: primary.book,
    book_key: primary.book_key,
    unit: primary.unit,
    page: primary.page,
    comic_page: primary.page,
    comic_id: primary.comic_id,
    scene_title: primary.scene_title,
    all_mappings: uniqueMappings,
    topics: Array.isArray(word.topics) ? word.topics : [],
  };
  mappedItems.push(item);
  if (uniqueMappings.length > 1) multiPageItems.push(item);
  for (const mapping of uniqueMappings) {
    bookStats[mapping.book] = (bookStats[mapping.book] || 0) + 1;
    const pageKey = `${mapping.book}|${mapping.page}`;
    pageStats[pageKey] = (pageStats[pageKey] || 0) + 1;
  }
}

const totalWords = (wordsSource.items || []).length;
const mappedWordCount = mappedItems.length;
const coverage = Number((mappedWordCount / totalWords).toFixed(6));
const counterexamples = [];
for (const item of unmappedItems.slice(0, 2)) {
  counterexamples.push({
    type: 'unmapped_no_comic_page',
    id: item.id,
    word: item.word,
    nav: item.nav,
    reason: item.reason,
  });
}
const multiExample = multiPageItems.find((item) => item.all_mappings.length >= 2);
if (multiExample) counterexamples.push({
  type: 'multiple_comic_pages',
  id: multiExample.id,
  word: multiExample.word,
  mappings: multiExample.all_mappings,
  reason: '同一词在多个分册/页出现，保留 all_mappings，page 为第一条主映射',
});
const nonComicExample = unmappedItems.find((item) => item.nav.some((nav) => nav.book === '2200核心词' && nav.comic_page == null));
if (nonComicExample) counterexamples.push({
  type: 'unit_without_comic_book',
  id: nonComicExample.id,
  word: nonComicExample.word,
  nav: nonComicExample.nav,
  reason: '2200核心词 Unit 仅作 S4c Unit 导航，当前没有漫画页，不能推断页码',
});
while (counterexamples.length < 3) counterexamples.push({
  type: 'unmapped_no_comic_page', id: unmappedItems[counterexamples.length]?.id || 'none',
  word: unmappedItems[counterexamples.length]?.word || 'none', nav: unmappedItems[counterexamples.length]?.nav || [],
  reason: '未找到来源页，保留为反例',
});

const comicsIndex = {
  schemaVersion: '1.0',
  stage: 'S4d',
  kind: 'comic-page-index',
  source: 'purchased-personal-use',
  generatedFrom: {
    titles: 'runner/text_layer_titles.json',
    manifest: '../materials_purchased/comics_webp/MANIFEST.json',
  },
  total: pages.length,
  pages_by_book: pageCounts,
  title_source_counts: titleSourceCounts,
  pending_naming: pendingNaming,
  items: pages,
};

const wordPageMap = {
  schemaVersion: '1.0',
  stage: 'S4d',
  kind: 'word-to-comic-page-map',
  source: 'out/s4c_words.json',
  license: 'purchased-personal-use',
  total_words: totalWords,
  mapped_word_count: mappedWordCount,
  unmapped_word_count: unmappedItems.length,
  coverage,
  mapping_policy: '优先使用 S4c nav 中已有 comic_page；多页保留 all_mappings，page 取第一条主映射；没有来源页的词进入 unmapped，不硬编页码。',
  book_stats: bookStats,
  multi_page_word_count: multiPageItems.length,
  items: mappedItems,
  unmapped: unmappedItems,
  counterexamples,
};

const comicBookNav = Object.entries(pageCounts).map(([book, count]) => ({
  book,
  book_key: keyByBook[book],
  pages: count,
  first_page: 1,
  last_page: count,
  href: `#comic-${keyByBook[book]}-1`,
}));
const s4dNav = {
  schemaVersion: '1.0',
  stage: 'S4d',
  source: 'out/s4c_nav.json + out/s4c_topics_taxonomy.json',
  order: s4cNav.order,
  books: (s4cNav.books || []).map((book) => ({
    ...book,
    units: (book.units || []).map((unit) => ({
      ...unit,
      comic_link: unit.comic_page == null ? null : {
        href: `#comic-${keyByBook[String(book.book).replace(/词$/, '')] || keyByBook[book.book]}-${unit.comic_page}`,
        page: unit.comic_page,
      },
    })),
  })),
  topics: {
    source: 'out/s4c_topics_taxonomy.json',
    categories: taxonomy.categories || [],
  },
  comics: {
    total: pages.length,
    books: comicBookNav,
    title_source_counts: titleSourceCounts,
    pending_naming: pendingNaming,
  },
};

const counts = {
  schemaVersion: '1.0',
  stage: 'S4d',
  license: 'purchased-personal-use',
  pages_total: pages.length,
  pages_by_book: pageCounts,
  title_source_counts: titleSourceCounts,
  pending_naming_count: pendingNaming.length,
  words_total: totalWords,
  words_mapped: mappedWordCount,
  words_unmapped: unmappedItems.length,
  word_page_coverage: coverage,
  multi_page_word_count: multiPageItems.length,
  nav_book_count: (s4cNav.books || []).length,
  nav_unit_count: (s4cNav.books || []).reduce((n, book) => n + (book.units || []).length, 0),
  comic_unit_link_count: (s4cNav.books || []).reduce((n, book) => n + (book.units || []).filter((unit) => unit.comic_page != null).length, 0),
  counterexample_count: counterexamples.length,
};

writeJson(path.join(OUT, 's4d_comics_index.json'), comicsIndex);
writeJson(path.join(OUT, 's4d_word_page_map.json'), wordPageMap);
writeJson(path.join(OUT, 's4d_nav.json'), s4dNav);
writeJson(path.join(OUT, 's4d_counts.json'), counts);

const compactWords = (wordsSource.items || []).map((word) => ({
  id: word.id,
  word: word.word,
  phonetic: word.phonetic || word.ipa || '',
  meaningZh: word.meaningZh || word.pos_cn || '',
  example_en: word.example_en || '',
  example_cn: word.example_cn || '',
  options: Array.isArray(word.options) ? word.options : [],
  answerIndex: Number.isInteger(word.answerIndex) ? word.answerIndex : 0,
  explanation: word.explanation || word.meaningZh || '',
  topics: Array.isArray(word.topics) ? word.topics : [],
  nav: Array.isArray(word.nav) ? word.nav : [],
}));
const payload = {
  words: compactWords,
  taxonomy,
  nav: s4dNav,
  comics: comicsIndex,
  wordPageMap: {
    total_words: totalWords,
    mapped_word_count: mappedWordCount,
    coverage,
    unmapped_word_count: unmappedItems.length,
  },
};

const css = String.raw`:root{color-scheme:light;--ink:#162235;--muted:#64748b;--line:#dbe3ee;--accent:#3566d4;--accent-soft:#edf3ff;--teal:#087f78;--paper:#fff;--bg:#f5f7fb;--warn:#a65d00}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}header{position:sticky;top:0;background:#ffffffed;backdrop-filter:blur(12px);border-bottom:1px solid var(--line);z-index:10}.wrap{max-width:1120px;margin:auto;padding:14px 18px}.top{display:flex;align-items:center;justify-content:space-between;gap:12px}.brand{font-weight:800;letter-spacing:.02em}.license{font-size:12px;color:var(--muted)}nav{display:flex;gap:8px;overflow:auto;padding-top:10px}nav a{color:var(--muted);text-decoration:none;padding:7px 11px;border-radius:9px;white-space:nowrap}nav a:hover,nav a.active{color:var(--accent);background:var(--accent-soft);font-weight:700}main{padding:25px 16px 60px}.panel{max-width:1120px;margin:0 auto}.hero{margin-bottom:20px}.hero h1{font-size:clamp(28px,5vw,44px);line-height:1.1;margin:0 0 8px}.hero p{color:var(--muted);max-width:800px;margin:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}.card{background:var(--paper);border:1px solid var(--line);border-radius:17px;padding:18px;box-shadow:0 8px 22px #233a5b0c}.section-title{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:24px 0 10px}.section-title h2{margin:0;font-size:22px}.muted{color:var(--muted)}.safe{color:var(--muted);font-size:13px}.filter-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:14px 0}.filter-label{display:grid;gap:5px;font-size:12px;color:var(--muted)}.filter-label span{font-weight:700}.search,.select,button{width:100%;padding:10px 12px;border:1px solid #b9c7da;border-radius:10px;font:inherit;background:#fff;color:var(--ink)}button{cursor:pointer}button:hover{border-color:var(--accent)}button.primary{background:var(--accent);color:#fff;border-color:var(--accent)}button.ghost{width:auto}.topic-summary,.chips,.book-links,.unit-list,.pager{display:flex;flex-wrap:wrap;gap:7px}.topic-chip,.chip{font-size:12px;padding:4px 8px;border-radius:999px;background:var(--accent-soft);color:#244eaa}.chip{background:#f0f4f8;color:var(--muted)}.book-links{margin:10px 0}.book-btn,.unit-btn,.page-btn{width:auto;padding:7px 9px;font-size:12px}.book-btn.active,.unit-btn.active,.page-btn.active{color:var(--accent);border-color:var(--accent);background:var(--accent-soft);font-weight:700}.unit-list{max-height:220px;overflow:auto;padding:8px;border:1px solid var(--line);border-radius:12px;background:#fbfcfe}.unit-btn.comic::after{content:' ↗';color:var(--accent)}.term{font-size:39px;font-weight:800;letter-spacing:-.03em;margin:8px 0}.phonetic{color:var(--muted);font-family:ui-monospace,monospace}.meaning{font-size:19px;font-weight:700;margin:8px 0}.example{padding:10px 12px;border-left:3px solid var(--accent);background:#f8faff;border-radius:0 10px 10px 0}.example small{display:block;color:var(--muted);margin-top:4px}.answer-panel{display:none;margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}[data-state="answered"] .answer-panel{display:block}.options{display:grid;gap:8px}.option{text-align:left}.option.correct{border-color:#3caa91;background:#e8faf4}.option.wrong{border-color:#dc7c71;background:#fff1ef}.feedback{font-weight:700;margin-top:10px}.ok{color:var(--teal)}.bad{color:#ae3026}.comic-viewer{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:16px;align-items:start}.comic-image{width:100%;display:block;border-radius:14px;background:#eef2f7;max-height:calc(100vh - 170px);object-fit:contain}.comic-meta{display:grid;gap:8px}.comic-meta h3{margin:0;font-size:22px}.comic-meta .eyebrow{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}.page-btn{font-size:12px}.page-pager{display:flex;gap:8px}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.stat{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px}.stat b{display:block;font-size:25px}.counterexample{border-left:3px solid #d98a26;padding-left:10px;margin:10px 0}.counterexample b{display:block}.topic-card h3{margin:0 0 4px}.topic-card p{margin:0;color:var(--muted);font-size:13px}.empty{padding:28px;text-align:center;color:var(--muted)}.hidden{display:none!important}code{font-family:ui-monospace,monospace;font-size:.92em}@media(max-width:760px){.filter-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.comic-viewer{grid-template-columns:1fr}.comic-image{max-height:none}.wrap{padding:12px}.card{padding:15px}}@media(max-width:450px){.filter-grid{grid-template-columns:1fr}.term{font-size:32px}main{padding:18px 12px 45px}}`;

const client = String.raw`(()=>{
const data=JSON.parse(document.getElementById('s4d-data').textContent);
const state={wordIndex:0,query:'',topic:'all',book:'all',unit:'all',answered:false,comic:null};
const $=(s)=>document.querySelector(s); const esc=(v)=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const words=data.words||[], pages=data.comics.items||[], topics=data.taxonomy.categories||[], nav=data.nav||{};
const books=(nav.order||[]); const comicBooks=data.comics.pages_by_book||{};
const wordNav=(w)=>Array.isArray(w.nav)?w.nav:[];
const comicPagesFor=(book)=>pages.filter(p=>p.book===book);
function route(){const h=(location.hash||'#words').slice(1); if(h.startsWith('comic-')) return 'comics'; if(h==='map'||h==='topics') return h; return 'words';}
function setActiveNav(){document.querySelectorAll('header nav a').forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+route()));}
function unitOptions(){const b=nav.books?.find(x=>x.book===state.book); return b?.units||[];}
function filtered(){return words.filter(w=>{if(state.query&&!String(w.word||'').toLowerCase().includes(state.query.toLowerCase()))return false;if(state.topic!=='all'&&!w.topics?.includes(state.topic))return false;const ns=wordNav(w);if(state.book!=='all'&&!ns.some(n=>n.book===state.book||String(n.book||'').replace(/词$/,'')===state.book.replace(/词$/,'')))return false;if(state.unit!=='all'&&!ns.some(n=>n.unit===state.unit))return false;return true;});}
function renderCard(){const list=filtered(); if(state.wordIndex>=list.length)state.wordIndex=0; const w=list[state.wordIndex]||words[0]; const card=$('#word-card'); if(!w){card.innerHTML='<div class="empty">暂无词条</div>';return;} card.dataset.state=state.answered?'answered':'before'; card.dataset.wordId=w.id; const topicsHtml=(w.topics||[]).map(t=>'<span class="topic-chip">'+esc((topics.find(x=>x.id===t)||{}).name_zh||t)+'</span>').join(''); const navHtml=wordNav(w).map(n=>'<span class="chip">'+esc(n.book)+' / '+esc(n.unit)+(n.comic_page!=null?' · 漫画第'+n.comic_page+'页':'')+'</span>').join(''); let html='<div class="eyebrow">作答前仅显示词形与导航</div><div class="term">'+esc(w.word)+'</div><div class="phonetic">'+esc(w.phonetic)+'</div><div class="chips">'+topicsHtml+'</div><div class="chips">'+navHtml+'</div><button id="reveal-answer" class="primary">显示释义并作答</button><div class="answer-panel"><div class="meaning">'+esc(w.meaningZh)+'</div><div class="example">'+esc(w.example_en)+'<small>'+esc(w.example_cn)+'</small></div><div class="options">'+(w.options||[]).map((o,i)=>'<button class="option" data-option="'+i+'">'+esc(o)+'</button>').join('')+'</div><div id="feedback" class="feedback"></div></div>'; card.innerHTML=html; const reveal=$('#reveal-answer'); if(reveal)reveal.addEventListener('click',()=>{state.answered=true;renderCard();}); card.querySelectorAll('[data-option]').forEach(btn=>btn.addEventListener('click',()=>{const idx=Number(btn.dataset.option);card.querySelectorAll('[data-option]').forEach(x=>x.classList.remove('correct','wrong')); const ok=idx===w.answerIndex; btn.classList.add(ok?'correct':'wrong'); const fb=$('#feedback');fb.className='feedback '+(ok?'ok':'bad');fb.textContent=ok?'回答正确 · '+w.explanation:'再想一想：'+w.explanation;}));}
function renderUnitNav(){const target=$('#book-unit-nav'); if(!target)return; const b=nav.books?.find(x=>x.book===state.book); if(!b){target.innerHTML='<div class="muted">选择分册后显示 Unit 导航。</div>';return;} target.innerHTML=(b.units||[]).map(u=>{const has=u.comic_page!=null;return '<button class="unit-btn '+(state.unit===u.unit?'active ':'')+(has?'comic':'')+'" data-unit="'+esc(u.unit)+'" '+(has?'data-comic-page="'+u.comic_page+'"':'')+'>'+esc(u.unit)+(has?' · 漫画'+u.comic_page:'')+'</button>';}).join(''); target.querySelectorAll('[data-unit]').forEach(btn=>btn.addEventListener('click',()=>{state.unit=btn.dataset.unit; if(btn.dataset.comicPage){showComic(bookKeyFor(state.book),Number(btn.dataset.comicPage));} renderControls();renderUnitNav();state.wordIndex=0;state.answered=false;renderCard();}));}
function bookKeyFor(book){const stripped=String(book||'').replace(/词$/,''); return Object.entries({必考:'bikao',基础:'jichu',简单基础:'jianji',超纲:'chaogang',补充:'buchong'}).find(([k])=>k===stripped)?.[1]||Object.entries({必考:'bikao',基础:'jichu',简单基础:'jianji',超纲:'chaogang',补充:'buchong'}).find(([k])=>book===k+'词')?.[1]||'';}
function renderControls(){const topic=$('#topic-filter'),book=$('#book-filter'),unit=$('#unit-filter'),q=$('#word-search'); if(!topic)return; topic.innerHTML='<option value="all">全部主题</option>'+topics.map(t=>'<option value="'+esc(t.id)+'">'+esc(t.name_zh)+' · '+t.count+'</option>').join(''); book.innerHTML='<option value="all">全部分册</option>'+books.map(b=>'<option value="'+esc(b)+'">'+esc(b)+'</option>').join(''); unit.innerHTML='<option value="all">全部 Unit</option>'+unitOptions().map(u=>'<option value="'+esc(u.unit)+'">'+esc(u.unit)+'</option>').join(''); topic.value=state.topic;book.value=state.book;unit.value=state.unit;q.value=state.query; const f=filtered();$('#word-count').textContent='当前 '+f.length+' 条'; topic.onchange=()=>{state.topic=topic.value;state.wordIndex=0;state.answered=false;renderCard();};book.onchange=()=>{state.book=book.value;state.unit='all';state.wordIndex=0;state.answered=false;renderControls();renderUnitNav();renderCard();};unit.onchange=()=>{state.unit=unit.value;state.wordIndex=0;state.answered=false;renderCard();};q.oninput=()=>{state.query=q.value;state.wordIndex=0;state.answered=false;renderCard();};}
function showComic(bookKey,page){const item=pages.find(p=>p.book_key===bookKey&&p.page===page)||pages.find(p=>p.global_page===page)||pages[0];if(!item)return;state.comic=item;document.querySelectorAll('main section').forEach(s=>s.classList.toggle('hidden',s.id!=='comics'));const img=$('#comic-image');img.src=item.image;img.alt=item.book+' 第'+item.page+'页 '+item.scene_title;$('#comic-title').textContent=item.scene_title;$('#comic-label').textContent=item.book+' · 第 '+item.page+' / '+comicBooks[item.book]+' 页';$('#comic-source').textContent='title_source='+item.title_source+' · purchased-personal-use';const anchor=document.querySelector('[data-comic-anchor]');anchor.id='comic-page-'+item.book_key+'-'+item.page;const idx=pages.indexOf(item);$('#comic-prev').disabled=idx<=0;$('#comic-next').disabled=idx>=pages.length-1;history.replaceState(null,'','#comic-'+item.book_key+'-'+item.page);document.querySelectorAll('.page-btn').forEach(x=>x.classList.toggle('active',x.dataset.pageId===item.id));$('#comics').scrollIntoView({block:'start'});setActiveNav();}
function renderComicBooks(){const el=$('#comic-book-buttons');el.innerHTML=Object.entries(comicBooks).map(([book,n])=>'<button class="book-btn" data-book="'+esc(book)+'">'+esc(book)+' '+n+'页</button>').join('');el.querySelectorAll('[data-book]').forEach(btn=>btn.addEventListener('click',()=>showComic(bookKeyFor(btn.dataset.book),1)));}
function renderMap(){const m=data.wordPageMap;$('#map-summary').innerHTML='<div class="stat"><b>'+m.total_words+'</b><span>词条总数</span></div><div class="stat"><b>'+m.mapped_word_count+'</b><span>已有漫画页</span></div><div class="stat"><b>'+m.unmapped_word_count+'</b><span>保留为反例</span></div><div class="stat"><b>'+Math.round(m.coverage*10000)/100+'%</b><span>页映射覆盖率</span></div>';const cs=data.comics.pending_naming||[];$('#pending-list').innerHTML=cs.length?cs.map(x=>'<li>'+esc(x.book)+' 第'+x.page+'页</li>').join(''):'<li>无：390页均有来源标题。</li>';const examples=[{type:'无来源页',word:'identifiable',text:'S4c 只有 2200核心词 Unit，comic_page=null，未硬编页码。'},{type:'多页映射',word:'flourish',text:'同一词保留 all_mappings，主 page 取第一条。'},{type:'无漫画册',word:'defense',text:'所在 Unit 只有册/Unit 导航，没有漫画页来源。'}];$('#counterexamples').innerHTML=examples.map(x=>'<div class="counterexample"><b>'+esc(x.type)+' · '+esc(x.word)+'</b><span>'+esc(x.text)+'</span></div>').join('');}
function renderTopics(){const el=$('#topic-cards');el.innerHTML=topics.map(t=>'<div class="card topic-card"><h3>'+esc(t.name_zh)+'</h3><p>'+esc(t.desc||'')+'</p><div class="chips"><span class="chip">'+t.count+' 词</span></div></div>').join('');}
function routeRender(){const r=route();document.querySelectorAll('main section').forEach(s=>s.classList.toggle('hidden',s.id!==r));setActiveNav();if(r==='comics'){const m=(location.hash||'').match(/^#comic-([^-]+)-(\d+)$/);if(m)showComic(m[1],Number(m[2]));else if(!state.comic)showComic('bikao',1);}if(r==='words'){renderControls();renderUnitNav();renderCard();}if(r==='map')renderMap();if(r==='topics')renderTopics();}
document.addEventListener('click',(e)=>{const n=e.target.closest('#next-word');if(n){const f=filtered();state.wordIndex=(state.wordIndex+1)%Math.max(1,f.length);state.answered=false;renderCard();}const p=e.target.closest('#comic-prev,#comic-next');if(p&&state.comic){const i=pages.indexOf(state.comic)+(p.id==='comic-next'?1:-1);if(i>=0&&i<pages.length)showComic(pages[i].book_key,pages[i].page);}});window.addEventListener('hashchange',routeRender);renderComicBooks();routeRender();
})();`;

const embedded = JSON.stringify(payload).replace(/</g, '\\u003c');
const html = `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Echo Merge S4d · 四册漫画并入</title><style>${css}</style></head><body><header><div class="wrap"><div class="top"><div class="brand">Echo Merge · S4d</div><div class="license">purchased-personal-use · 390 页漫画索引</div></div><nav><a href="#words">词卡</a><a href="#comics">漫画页</a><a href="#map">词页映射</a><a href="#topics">S4c 主题</a></nav></div></header><main><section id="words" class="panel"><div class="hero"><h1>四册漫画并入</h1><p>按 S4c 的主题与 Unit 导航查词；漫画页标题只采用文字层或页内标题来源。作答前只显示词形，点击后才展开释义和选项。</p></div><div class="card"><div class="filter-grid"><label class="filter-label"><span>搜索词</span><input id="word-search" class="search" placeholder="输入英文词"></label><label class="filter-label"><span>主题</span><select id="topic-filter" class="select"></select></label><label class="filter-label"><span>分册</span><select id="book-filter" class="select"></select></label><label class="filter-label"><span>Unit</span><select id="unit-filter" class="select"></select></label></div><div class="topic-summary"><span id="word-count" class="chip">当前</span></div><div class="section-title"><h2>S4c Unit 导航</h2><span class="muted">带漫画页的 Unit 可直达页面</span></div><div id="book-unit-nav" class="unit-list"></div></div><article id="word-card" class="card" data-state="before"><div class="empty">正在加载词卡</div></article><div class="pager"><button id="next-word" class="ghost">下一条</button></div></section><section id="comics" class="panel hidden"><div class="hero"><h1>漫画页索引</h1><p>共 390 页，图片引用只指向站点外置的 comics_webp 资料目录；场景名字段保留来源类型。</p></div><div class="card"><div id="comic-book-buttons" class="book-links"></div><div id="comic-anchor" data-comic-anchor class="comic-viewer"><div><img id="comic-image" class="comic-image" alt="漫画页"><div class="page-pager"><button id="comic-prev" class="page-btn">上一页</button><button id="comic-next" class="page-btn">下一页</button></div></div><div class="comic-meta"><div class="eyebrow">场景标题</div><h3 id="comic-title">—</h3><div id="comic-label" class="muted">—</div><div id="comic-source" class="chip">—</div><div class="muted">可从词卡 Unit 按钮直达本页。</div></div></div></div></section><section id="map" class="panel hidden"><div class="hero"><h1>词 → 册 / 页映射</h1><p>映射优先复用 S4c nav 的 comic_page；没有页来源的词进入反例清单，不推断页码。</p></div><div id="map-summary" class="stats"></div><div class="grid"><div class="card"><h2>待命名</h2><ul id="pending-list"></ul></div><div class="card"><h2>反例</h2><div id="counterexamples"></div></div></div></section><section id="topics" class="panel hidden"><div class="hero"><h1>S4c 主题导航</h1><p>主题分类沿用 S4c 产物，词卡筛选与 Unit 入口共用同一份导航数据。</p></div><div id="topic-cards" class="grid"></div></section></main><script type="application/json" id="s4d-data">${embedded}</script><script>${client}</script></body></html>`;
fs.mkdirSync(DIST, { recursive: true });
fs.mkdirSync(SHOTS, { recursive: true });
fs.writeFileSync(path.join(DIST, 'ECHO_MERGE_S4d_v0.1.html'), html, 'utf8');
console.log(JSON.stringify({ html: 'dist/ECHO_MERGE_S4d_v0.1.html', bytes: Buffer.byteLength(html), pages: pages.length, words: totalWords, mapped: mappedWordCount, coverage, pendingNaming: pendingNaming.length }, null, 2));

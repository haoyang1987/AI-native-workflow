/* One local prototype to test finding a reference and previewing it in place. */
"use strict";
(() => {
  const $ = id => document.getElementById(id);
  const node = (tag, cls, value) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (value !== undefined) el.textContent = value;
    return el;
  };
  const types = {video:"视频参考", direction:"创意方向", daily:"灵感日报", research:"专题研究"};
  const typesSingular = {video:"视频卡", direction:"方向卡", daily:"日报", research:"研究卡"};
  const filterNames = {project:"项目", platform:"来源", priority:"优先级", evidence:"证据级", topic:"主题", date:"日期"};
  const settings = {
    video:["project","platform","priority","evidence"],
    direction:["project","priority","evidence"],
    daily:["date","topic"],
    research:["priority","evidence"]
  };
  const showPerPage = 16;
  const featuredIds = ["v-itb-k2-growth","v-dome-keeper-release-k2-growth","v-this-war-of-mine-k2-growth"];
  const showcaseSummaries = [
    "观察敌方威胁出现后，小队如何换位守城。",
    "从地下采集到返回穹顶，观察撤离与回防的取舍。",
    "观察避难所内的资源选择，以及外出搜寻的代价。"
  ];
  const galleryOrder = [
    ...featuredIds,"v-rescue-hq-k2-rescue"
  ];
  const artRules = [
    [/into the breach|攻击预判|调位/i,"into-the-breach"],
    [/dome keeper|挖矿|采矿|地下/i,"dome-keeper"],
    [/this war of mine|废墟|避难所/i,"this-war-of-mine"],
    [/rescue hq|救援|调度/i,"rescue-hq"],
    [/kingdom rush|城堡|王国|塔防/i,"kingdom-rush"],
    [/they are billions|尸潮|僵尸|zombie|营地/i,"they-are-billions"],
    [/riftbreaker|机甲|太空|科幻|space/i,"riftbreaker"],
    [/snowrunner|雪|风暴|冰原|驾驶/i,"snowrunner"],
    [/factory|factorio|工厂|物流|产线|经营|工坊/i,"factory"],
    [/hole|merge|runner|puzzle|吞噬|合成|跑酷|解谜|拼图/i,"puzzle"]
  ];
  let catalog, records, byKey, featured = [], feature = 0;
  let state = {kind:"video", q:"", filters:{}, sort:"featured", page:1};
  let disposePlayer = null;
  const videoTitle = item => item.title.split(/[｜|]/)[0].trim() || item.title;
  const textTitle = item => item.kind === "video" ? videoTitle(item) : item.title;
  function safeURL(value) {
    try { const u = new URL(value);return ["https:","http:"].includes(u.protocol) ? u : null; }
    catch {return null;}
  }
  function platform(item) {
    const u = safeURL(item.sourceUrl);
    if (!u) return "";
    const host = u.hostname.toLowerCase().replace(/^www\./,"");
    const named = {
      "youtube.com":"YouTube","youtube-nocookie.com":"YouTube","youtu.be":"YouTube",
      "bilibili.com":"哔哩哔哩","store.steampowered.com":"Steam","play.google.com":"Google Play",
      "apps.apple.com":"App Store","funplus.com":"FunPlus","gamespot.com":"GameSpot"
    };
    return named[host] || host;
  }
  function artwork(item) {
    const fields = [textTitle(item),[item.category,item.kicker,item.directionTitle].filter(Boolean).join(" ")];
    for (const field of fields) {
      const rule = artRules.find(([expr]) => expr.test(field));
      if (rule) return rule[1];
    }
    return item.kind === "daily" ? "factory" : "puzzle";
  }
  function assetPath(slug) {return "../app/covers/" + slug + ".webp";}
  function setFeature(index) {
    if (!featured.length) return;
    feature = (index + featured.length) % featured.length;
    const item = featured[feature];
    const allowPreview=window.K2Player.canPreview(item.sourceUrl);
    $("focus-action-label").textContent=allowPreview ? "页内预览" : "查看片源";
    $("focus-play").querySelector(".tri").hidden=!allowPreview;
    $("focus-art").src = assetPath(artwork(item));
    $("feature-title").textContent = textTitle(item);
    $("focus-summary").textContent = showcaseSummaries[featuredIds.indexOf(item.id)];
    $("focus-pos").textContent = String(feature + 1).padStart(2,"0") + " / " + String(featured.length).padStart(2,"0");
    $("focus").hidden = false;
  }
  function values(item, key) {
    if (key === "platform") return [platform(item)].filter(Boolean);
    if (key === "topic") return item.topics || item.tags || [];
    return item[key] ? [item[key]] : [];
  }
  function buildTypes() {
    const nav = $("types");
    nav.replaceChildren();
    for (const [kind,label] of Object.entries(types)) {
      const button = node("button","tab",label);
      button.type = "button";button.dataset.kind = kind;
      button.append(node("span","counter",catalog.counts[kind]));
      button.setAttribute("aria-pressed",String(state.kind === kind));
      button.onclick = () => {
        if (state.kind === kind) return;
        state.kind = kind;state.filters={};state.page=1;
        buildTypes();buildFilters();renderResults();
      };
      nav.append(button);
    }
  }
  function buildFilters() {
    const box = $("filters");box.replaceChildren();
    const items = records.filter(x => x.kind === state.kind);
    for (const key of settings[state.kind]) {
      const wrap = node("label","select-wrap");
      const select = node("select");select.setAttribute("aria-label",filterNames[key]);select.dataset.filter=key;
      const options = [...new Set(items.flatMap(x=>values(x,key)))].sort((a,b)=>a.localeCompare(b,"zh-CN"));
      if (key === "date") options.reverse();
      select.add(new Option("全部"+filterNames[key],""));
      for (const value of options) select.add(new Option(value,value));
      select.value = state.filters[key] || "";
      select.onchange = () => {
        state.filters[key]=select.value;state.page=1;
        wrap.classList.toggle("active",Boolean(select.value));renderResults();
      };
      wrap.classList.toggle("active",Boolean(select.value));
      wrap.append(select);box.append(wrap);
    }
  }
  function clearFilters() {
    state.q="";state.filters={};state.page=1;$("search").value="";
    buildFilters();renderResults();
  }
  function selectItems() {
    const terms = state.q.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    const items = records.filter(item =>
      item.kind === state.kind && terms.every(t=>item._search.includes(t)) &&
      Object.entries(state.filters).every(([k,v])=>!v || values(item,k).includes(v)));
    if (state.sort === "title") items.sort((a,b)=>a.title.localeCompare(b.title,"zh-CN"));
    else if (state.sort === "featured" && state.kind === "video") {
      items.sort((a,b)=>(a._rank-b._rank));
    }
    return items;
  }
  function tags(item) {
    const row = node("div","meta-row");
    const labels = [item.priority, item.project || item.date].filter(Boolean);
    for (const label of labels) row.append(node("span","tag"+(label===item.priority?" priority":""),label));
    if (item.evidence) row.append(node("span","tag grade",item.evidenceLabel || "证据 "+item.evidence));
    return row;
  }
  function makeCard(item) {
    const card = node("article","card");
    card.dataset.id=item.id;
    const cover = node("button","cover");cover.type="button";
    const video = item.kind === "video";
    const playable = video && window.K2Player.canPreview(item.sourceUrl);
    cover.setAttribute("aria-label",(playable ? "打开预览 · " : "打开详情 · ")+item.title);
    const image = node("img");image.loading="lazy";image.decoding="async";image.alt="";image.src=assetPath(artwork(item));
    const action = node("span","cover-action");action.setAttribute("aria-hidden","true");
    if (playable) action.append(node("i","tri"));else action.textContent="↗";
    cover.append(image,node("span","source-badge",video ? (platform(item)||"底稿来源") : (item.date||typesSingular[item.kind])),node("span","art-credit","主题插画"),action);
    cover.onclick=()=>openDetail(item,playable);
    const info = node("div","card-info"), title = node("button","card-title",textTitle(item));
    title.type="button";title.title=item.title;title.onclick=()=>openDetail(item,false);
    const sub = item.kind==="video" ? (item.title.split(/[｜|]/).slice(1).join("｜") || item.category || item.directionTitle) :
      (item.kind==="daily" ? (item.topics||item.tags||[]).join(" / ") : (item.tags||[]).slice(0,3).join(" · "));
    info.append(title,node("p","card-subtitle",sub || item.kicker || item.project),tags(item));
    card.append(cover,info);return card;
  }
  function renderPages(count) {
    const pages=$("pages"), last=Math.ceil(count/showPerPage);pages.replaceChildren();
    if (last<=1) return;
    function go(n) {
      state.page=n;renderResults();$("collection-title").scrollIntoView({block:"start"});
    }
    const prev=node("button","","上一页"), next=node("button","","下一页"), jump=node("select");
    prev.disabled=state.page===1;next.disabled=state.page===last;
    prev.onclick=()=>go(state.page-1);next.onclick=()=>go(state.page+1);
    jump.setAttribute("aria-label","跳转页码");
    for(let i=1;i<=last;i++) jump.add(new Option(i+" / "+last+" 页",String(i)));
    jump.value=String(state.page);jump.onchange=()=>go(Number(jump.value));pages.append(prev,jump,next);
  }
  function renderResults() {
    const items=selectItems(), start=(state.page-1)*showPerPage;
    $("result").textContent=items.length+" 张"+typesSingular[state.kind];
    $("clear").hidden=!Boolean(state.q || Object.values(state.filters).some(Boolean));
    const cards=$("cards");cards.replaceChildren(...items.slice(start,start+showPerPage).map(makeCard));
    if(!items.length) {
      const empty=node("div","empty");
      empty.append(node("h3","","没有匹配的素材"),node("p","","可调整关键词或清除当前筛选。"));
      const reset=node("button","muted-button","清除筛选");reset.onclick=clearFilters;empty.append(reset);cards.append(empty);
    }
    renderPages(items.length);
  }
  function dispose() {
    if (disposePlayer) disposePlayer();
    disposePlayer=null;
  }
  function appendLink(container, link) {
    const url=safeURL(link.href);
    if(!url) return;
    const a=node("a","",link.label || url.hostname);a.href=url.href;a.target="_blank";a.rel="noopener noreferrer";
    a.referrerPolicy="no-referrer";container.append(a);
  }
  function showFields(container, fields) {
    for(const {label,text} of fields) {
      if (!text) continue;
      const part=node("div","field");
      if(label) part.append(node("h4","",label));
      part.append(node("p","",text));container.append(part);
    }
  }
  function relatedSection(label, items) {
    const section=node("section","detail-section"), list=node("div","related-list");
    section.append(node("h3","",label),list);
    for(const target of items) {
      const button=node("button","related",target.title);
      button.onclick=()=>openDetail(target,false);list.append(button);
    }
    return section;
  }
  function openDetail(item,start=false) {
    dispose();
    const dialog=$("detail"), box=$("detail-content");box.replaceChildren();
    dialog.querySelector(".dialog-type").textContent=typesSingular[item.kind]+" / 素材详情";
    const heading=node("h2","",item.title);heading.id="detail-title";
    const meta=tags(item);meta.classList.add("detail-meta");box.append(heading,meta);
    if(item.kind==="video" || (item.kind==="daily" && item.sourceUrl)) {
      const host=node("div","player-host");box.append(host);
      disposePlayer=window.K2Player.mount(host,{url:item.sourceUrl,title:item.title},{start});
    }
    const body=node("section","detail-section");
    const fields=(item.fields||[]).filter(f=>f.text);
    if(fields.length)showFields(body,fields);
    else body.append(node("p","",item.text || item.searchText || item.title));
    box.append(body);
    if (item.clip) {
      const clip=node("section","detail-section");
      clip.append(node("h3","",item.clip.title || "剪法参考"));
      showFields(clip,(item.clip.fields||[]).filter(f=>f.text && f.text!==item.clip.title));
      box.append(clip);
    }
    const direction=byKey.get("direction/"+item.directionId);
    if(direction) box.append(relatedSection("所属方向",[direction]));
    const related=(item.videoIds||[]).map(id=>byKey.get("video/"+id)).filter(Boolean);
    if(related.length) box.append(relatedSection("关联视频 · "+related.length,related));
    const links=node("div","detail-links"), urls=new Set();
    for(const link of item.links||[]) {
      if(!urls.has(link.href)){urls.add(link.href);appendLink(links,link);}
    }
    if(links.childNodes.length) {
      const section=node("section","detail-section");section.append(node("h3","","原始来源"),links);box.append(section);
    }
    const tech=node("div","technical","底稿 ID · ");tech.append(node("code","",item.id));
    if(item.kind==="video") tech.append(document.createTextNode(item.exportIndexed ? "　·　已进入原导出索引" : "　·　原导出索引缺此卡"));
    box.append(tech);
    if(!dialog.open) dialog.showModal();
    dialog.scrollTop=0;$("close").focus({preventScroll:true});
  }
  async function load() {
    if (location.protocol!=="file:") {
      const res=await fetch("/api/catalog");
      if (!res.ok) throw Error("HTTP "+res.status);
      return res.json();
    }
    await new Promise((resolve,reject)=>{
      const s=document.createElement("script");s.src="catalog.js";s.onload=resolve;
      s.onerror=()=>reject(Error("catalog.js 无法读取"));document.head.append(s);
    });
    return window.K2_CATALOG;
  }
  async function init() {
    catalog=await load();records=catalog.items;byKey=new Map(records.map(x=>[x.kind+"/"+x.id,x]));
    const preferred = galleryOrder.map(id=>byKey.get("video/"+id)).filter(Boolean);
    for(const name of ["Kingdom Rush","They Are Billions","The Riftbreaker","SnowRunner"]) {
      const first=records.find(x=>x.kind==="video" && videoTitle(x).toLowerCase()===name.toLowerCase());
      if(first) preferred.push(first);
    }
    for(const [i,item] of records.entries()){
      const top=preferred.indexOf(item);
      item._rank=top>=0 ? top : preferred.length+i;
      item._search=[item.title,item.project,item.category,item.kicker,item.searchText,item.text,item.directionTitle,item.id,item.sourceUrl,...(item.tags||[]),...(item.directionTags||[])].filter(Boolean).join(" ").toLocaleLowerCase();
    }
    if (location.protocol!=="file:" && !["localhost","127.0.0.1","[::1]"].includes(location.hostname)) {
      $("mode-label").textContent="内网预览";
    }
    $("edition").textContent=catalog.version;
    $("total").textContent=records.length+" 张馆藏卡片";
    featured=featuredIds.map(id=>byKey.get("video/"+id)).filter(Boolean);
    setFeature(0);buildTypes();buildFilters();renderResults();
  }
  $("focus-prev").onclick=()=>setFeature(feature-1);
  $("focus-next").onclick=()=>setFeature(feature+1);
  $("focus-play").onclick=()=>openDetail(featured[feature],true);
  $("focus-detail").onclick=()=>openDetail(featured[feature],false);
  $("search").oninput=e=>{state.q=e.target.value;state.page=1;renderResults();};
  $("sort").onchange=e=>{state.sort=e.target.value;state.page=1;renderResults();};
  $("clear").onclick=clearFilters;
  $("close").onclick=()=>$("detail").close();
  $("detail").addEventListener("close",dispose);
  $("detail").addEventListener("click",e=>{if(e.target===$("detail")){
    const r=e.target.getBoundingClientRect();
    if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom) e.target.close();
  }});
  document.addEventListener("keydown",e=>{
    if(e.key==="/"&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!$("detail").open&&!["INPUT","SELECT","TEXTAREA"].includes(document.activeElement.tagName)){
      e.preventDefault();$("search").focus();
    }
  });
  init().catch(err=>{$("result").textContent="读取素材失败，请检查本地预览文件或服务。";console.error(err);});
})();

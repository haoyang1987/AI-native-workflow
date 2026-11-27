import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const OUT = path.join(ROOT, 'out');
const DIST = path.join(ROOT, 'dist');

const readJson = (file) => JSON.parse(fs.readFileSync(file, 'utf8'));
const s4cWords = readJson(path.join(OUT, 's4c_words.json'));
const taxonomy = readJson(path.join(OUT, 's4c_topics_taxonomy.json'));
const nav = readJson(path.join(OUT, 's4c_nav.json'));
const comicsSource = readJson(path.join(OUT, 's4c_comics.json'));
const counts = readJson(path.join(OUT, 's4c_counts.json'));

const s4bHtml = fs.readFileSync(path.join(DIST, 'ECHO_MERGE_S4b_v0.1.html'), 'utf8');
const dataMarker = '<script type="application/json" id="s4b-data">';
const dataMarkerAt = s4bHtml.indexOf(dataMarker);
if (dataMarkerAt < 0) throw new Error('无法从冻结的 S4b HTML 提取内联数据');
const dataStart = dataMarkerAt + dataMarker.length;
const dataEnd = s4bHtml.indexOf('</script>', dataStart);
if (dataEnd < 0) throw new Error('S4b HTML 内联数据缺少结束标记');
const s4bData = JSON.parse(s4bHtml.slice(dataStart, dataEnd));

const oldComics = new Map((s4bData.comics?.items || []).map((item) => [item.page, item]));
const comicItems = comicsSource.items.map((item) => {
  const old = oldComics.get(item.page);
  let imageData = old?.imageData;
  if (!imageData && item.image) {
    const imagePath = path.join(DIST, item.image);
    imageData = `data:image/webp;base64,${fs.readFileSync(imagePath).toString('base64')}`;
  }
  return { ...item, imageData };
});

const payload = {
  words: s4cWords,
  taxonomy,
  nav,
  comics: { ...comicsSource, items: comicItems },
  exams: s4bData.exams,
  formal: s4bData.formal,
  stats: {
    words: counts,
    exams: s4bData.stats?.exams || {},
    comics: { ...(s4bData.stats?.comics || {}), pages: comicItems.length },
    formal: s4bData.stats?.formal || {},
  },
};

const embedded = JSON.stringify(payload).replace(/</g, '\\u003c');
const css = String.raw` :root{color-scheme:light;--ink:#17202a;--muted:#627080;--line:#dfe6ee;--accent:#2563eb;--accent-soft:#eef4ff;--ok:#0f766e;--bad:#b42318}*{box-sizing:border-box}body{margin:0;background:#f6f8fb;color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);z-index:5}.wrap{max-width:1080px;margin:auto;padding:16px}.top{display:flex;align-items:center;justify-content:space-between;gap:12px}.brand{font-weight:750;letter-spacing:.02em}.license{font-size:12px;color:var(--muted)}nav{display:flex;gap:8px;overflow:auto;padding-top:10px}nav a{color:var(--muted);text-decoration:none;padding:7px 10px;border-radius:8px;white-space:nowrap}nav a.active{color:var(--accent);background:var(--accent-soft);font-weight:650}main{padding:24px 16px}.panel{max-width:1080px;margin:0 auto}.hero{margin-bottom:18px}.hero h1{font-size:clamp(26px,5vw,42px);line-height:1.1;margin:0 0 8px}.hero p{color:var(--muted);margin:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 5px 18px #182b4610}.eyebrow{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}.term{font-size:34px;font-weight:760;letter-spacing:-.02em;margin:7px 0}.phonetic{color:var(--muted);font-family:ui-monospace,monospace}.chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}.chip{font-size:12px;padding:4px 8px;border:1px solid var(--line);border-radius:99px;color:var(--muted)}button{border:1px solid #b9c7da;background:#fff;border-radius:9px;padding:9px 12px;font:inherit;cursor:pointer}button.primary{background:var(--accent);border-color:var(--accent);color:#fff}.answer-panel{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}.safe{color:var(--muted);font-size:13px}.search,.select{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:10px;font:inherit;margin:8px 0 0;background:#fff}.filter-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:12px 0 16px}.filter-label{display:grid;gap:5px;font-size:12px;color:var(--muted)}.filter-label span{font-weight:650}.topic-summary{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.topic-chip{font-size:12px;padding:4px 8px;border-radius:99px;background:var(--accent-soft);color:#1d4ed8}.nav-tree{margin:14px 0}.book-links{display:flex;flex-wrap:wrap;gap:7px;margin:8px 0}.book-links button.active,.unit-button.active{border-color:var(--accent);color:var(--accent);background:var(--accent-soft)}.unit-list{display:flex;flex-wrap:wrap;gap:6px;max-height:240px;overflow:auto;padding:8px;border:1px solid var(--line);border-radius:12px;background:#fbfcfe}.unit-button{font-size:12px;padding:6px 8px}.comic-link{font-size:12px;padding:5px 8px;color:var(--accent)}.mcq-prompt{font-size:18px;font-weight:650;margin:6px 0 12px}.options{display:grid;gap:8px}.option{width:100%;text-align:left}.option.selected{border-color:var(--accent);background:var(--accent-soft)}.option.correct{border-color:#43a99c;background:#e8faf7}.option.wrong{border-color:#e98d84;background:#fff0ef}.feedback{font-weight:650}.ok{color:var(--ok)}.bad{color:var(--bad)}.comic{overflow:hidden}.comic img{width:100%;display:block;border-radius:12px;background:#eef1f4}.hotspots{display:flex;flex-wrap:wrap;gap:7px;margin-top:10px}.hotspot{font-size:13px}.muted{color:var(--muted)}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}.stat{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px}.stat b{display:block;font-size:24px}.empty{padding:28px;text-align:center;color:var(--muted)}code{font-family:ui-monospace,monospace;font-size:.92em}@media(max-width:640px){.filter-grid{grid-template-columns:1fr}.unit-list{max-height:190px}main{padding:18px 12px}.wrap{padding:12px}.card{padding:15px}.term{font-size:30px}}`;

const client = fs.readFileSync(path.join(ROOT, 'scripts', 's4c_client.mjs'), 'utf8');

const html = `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Echo Merge S4c</title><style>${css}</style></head><body><header><div class="wrap"><div class="top"><div class="brand">Echo Merge · S4c</div><div class="license">purchased-personal-use · schema 2.0</div></div><nav><a href="#words">词卡</a><a href="#comics">漫画</a><a href="#exam">真题</a><a href="#formal">正式数据</a></nav></div></header><main><div id="app" class="panel"></div></main><script type="application/json" id="s4c-data">${embedded}</script><script>${client}</script></body></html>`;
fs.writeFileSync(path.join(DIST, 'ECHO_MERGE_S4c_v0.1.html'), html, 'utf8');
console.log(JSON.stringify({file:'dist/ECHO_MERGE_S4c_v0.1.html',bytes:Buffer.byteLength(html),words:s4cWords.items.length,topics:taxonomy.categories.length,books:nav.books.length,comics:comicItems.length},null,2));

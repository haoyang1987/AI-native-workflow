import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const out = path.join(root, 'out_S5a');
const mockups = path.join(out, 'mockups');
fs.mkdirSync(mockups, { recursive: true });

const sceneBase = 'file:///C:/Users/Admin/Documents/Codex/echo_s5a_design/in/old_project/content/scenes/';
const sceneStudy = `${sceneBase}scene_study_v3.svg`;
const sceneInterview = `${sceneBase}scene_interview_v3.jpg`;
const sceneMeeting = `${sceneBase}scene_meeting_v3.svg`;

const css = `
:root {
  --ink: #15233b;
  --muted: #6f7e98;
  --muted-2: #93a0b7;
  --line: #dce4f1;
  --canvas: #f5f7fb;
  --surface: #ffffff;
  --surface-2: #f8faff;
  --primary: #4b63f6;
  --primary-2: #eef1ff;
  --accent: #ff7c5d;
  --mint: #2fb995;
  --gold: #f1b640;
  --lavender: #8c7cf3;
  --shadow: 0 18px 38px rgba(35, 57, 103, .09);
  font-family: "PingFang SC", "Microsoft YaHei", "Segoe UI", system-ui, sans-serif;
}
* { box-sizing: border-box; }
html, body { margin: 0; min-height: 100%; background: var(--canvas); color: var(--ink); }
body { padding-bottom: env(safe-area-inset-bottom); }
button { font: inherit; }
.mock-screen { min-height: 100vh; padding: 18px 14px 92px; }
.app-shell { width: min(100%, 760px); margin: 0 auto; }
.topbar { display:flex; align-items:center; justify-content:space-between; gap:14px; margin-bottom:18px; }
.brand { display:flex; align-items:center; gap:10px; }
.brand-mark { display:grid; place-items:center; width:34px; height:34px; border-radius:12px; color:#fff; background:linear-gradient(145deg, var(--primary), #7b86ff); font-weight:800; letter-spacing:-.04em; }
.brand-copy { display:grid; gap:2px; }
.brand-copy strong { font-size:15px; letter-spacing:-.02em; }
.brand-copy small { color:var(--muted); font-size:11px; }
.top-meta { display:flex; align-items:center; gap:8px; color:var(--muted); font-size:12px; }
.top-meta .avatar { display:grid; place-items:center; width:34px; height:34px; border:1px solid var(--line); border-radius:12px; background:#fff; color:var(--primary); font-weight:800; }
.eyebrow { color:var(--primary); font-size:11px; font-weight:800; letter-spacing:.12em; }
h1,h2,h3,p { margin:0; }
h1 { font-size:28px; line-height:1.15; letter-spacing:-.045em; }
h2 { font-size:22px; line-height:1.2; letter-spacing:-.035em; }
h3 { font-size:17px; line-height:1.3; }
p { font-size:14px; line-height:1.65; }
.muted { color:var(--muted); }
.muted-2 { color:var(--muted-2); }
.page-stack { display:grid; gap:14px; }
.card { border:1px solid var(--line); border-radius:22px; background:var(--surface); box-shadow:var(--shadow); }
.card.soft { background:linear-gradient(145deg,#fff,#f7f9ff); }
.card.pad { padding:18px; }
.hero { position:relative; overflow:hidden; padding:20px; color:#fff; border:0; background:linear-gradient(135deg,#3148c9 0%, #5c72ff 62%, #7887ff 100%); }
.hero::after { content:""; position:absolute; width:180px; height:180px; right:-70px; top:-78px; border-radius:50%; background:rgba(255,255,255,.14); box-shadow:-70px 120px 0 12px rgba(255,255,255,.08); }
.hero > * { position:relative; z-index:1; }
.hero h1 { max-width:16ch; margin-top:8px; }
.hero p { max-width:42ch; margin-top:8px; color:rgba(255,255,255,.82); }
.hero-row { display:flex; align-items:end; justify-content:space-between; gap:12px; margin-top:18px; }
.hero-stat { display:grid; gap:3px; }
.hero-stat strong { font-size:30px; line-height:1; letter-spacing:-.06em; }
.hero-stat span { color:rgba(255,255,255,.76); font-size:11px; }
.pill { display:inline-flex; align-items:center; gap:5px; min-height:30px; padding:0 10px; border-radius:10px; background:var(--primary-2); color:var(--primary); font-size:12px; font-weight:750; }
.pill.light { background:rgba(255,255,255,.18); color:#fff; }
.pill.mint { background:#e6f8f2; color:#168a6e; }
.pill.gold { background:#fff5d9; color:#9a6d0e; }
.pill.coral { background:#fff0eb; color:#cc5a40; }
.section-head { display:flex; align-items:flex-start; justify-content:space-between; gap:12px; margin-bottom:12px; }
.section-head > div { display:grid; gap:4px; }
.section-head p { color:var(--muted); font-size:12px; }
.button { display:inline-flex; align-items:center; justify-content:center; min-height:44px; padding:0 16px; border:1px solid transparent; border-radius:14px; font-size:14px; font-weight:800; text-decoration:none; }
.button.primary { color:#fff; background:var(--primary); }
.button.accent { color:#fff; background:var(--accent); }
.button.secondary { color:var(--primary); background:var(--primary-2); }
.button.ghost { color:var(--muted); border-color:var(--line); background:#fff; }
.button.small { min-height:36px; padding:0 12px; border-radius:11px; font-size:12px; }
.button-row { display:flex; flex-wrap:wrap; gap:8px; }
.metric-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px; }
.metric { display:grid; min-width:0; gap:3px; padding:13px 12px; border:1px solid var(--line); border-radius:16px; background:var(--surface-2); overflow:hidden; }
.metric strong { font-size:22px; letter-spacing:-.05em; }
.metric span { color:var(--muted); font-size:11px; }
.progress { height:8px; overflow:hidden; border-radius:99px; background:#edf0f7; }
.progress > span { display:block; height:100%; border-radius:inherit; background:linear-gradient(90deg,var(--accent),#ffb26c); }
.progress.indigo > span { background:linear-gradient(90deg,var(--primary),#8290ff); }
.progress.mint > span { background:linear-gradient(90deg,var(--mint),#7bd8bc); }
.action-list { display:grid; gap:9px; }
.action { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:14px; border:1px solid var(--line); border-radius:18px; background:#fff; }
.action-main { display:flex; align-items:center; gap:12px; min-width:0; }
.action-icon { display:grid; place-items:center; flex:0 0 38px; width:38px; height:38px; border-radius:13px; color:var(--primary); background:var(--primary-2); font-weight:800; }
.action-icon.coral { color:#cc5a40; background:#fff0eb; }
.action-icon.mint { color:#168a6e; background:#e6f8f2; }
.action-copy { display:grid; gap:3px; min-width:0; }
.action-copy strong { font-size:14px; }
.action-copy small { color:var(--muted); font-size:11px; line-height:1.4; }
.arrow { color:var(--primary); font-size:20px; }
.scene { position:relative; overflow:hidden; min-height:132px; border-radius:20px; background:#e7edf7; }
.scene img { display:block; width:100%; height:100%; min-height:132px; object-fit:cover; }
.scene-label { position:absolute; left:12px; bottom:10px; padding:6px 9px; border:1px solid rgba(255,255,255,.65); border-radius:9px; color:#fff; background:rgba(21,35,59,.74); font-size:11px; font-weight:700; }
.scene-badge { position:absolute; right:12px; top:10px; padding:6px 9px; border-radius:9px; color:#fff; background:rgba(75,99,246,.88); font-size:11px; font-weight:700; }
.typing-head { display:flex; align-items:center; justify-content:space-between; gap:12px; margin-bottom:12px; }
.typing-meta { display:flex; align-items:center; gap:8px; color:var(--muted); font-size:12px; }
.typing-meta strong { color:var(--ink); font-variant-numeric:tabular-nums; }
.typing-layout { display:grid; gap:14px; }
.question-pane, .answer-pane { display:grid; gap:13px; }
.prompt { display:grid; gap:7px; padding:14px; border-radius:17px; background:linear-gradient(145deg,#f7f8ff,#fff); border:1px solid #e0e5f8; }
.prompt small { color:var(--primary); font-weight:800; font-size:11px; }
.prompt strong { font-size:25px; line-height:1.25; letter-spacing:-.04em; }
.slots { display:flex; flex-wrap:wrap; align-items:flex-end; gap:12px 10px; padding:10px 2px 2px; }
.slot { display:grid; gap:5px; min-width:46px; }
.slot span { min-height:34px; padding:0 3px; border-bottom:2px solid #91a0ba; color:var(--ink); font-size:20px; line-height:1.6; text-align:center; }
.slot.empty span { color:var(--muted-2); border-bottom-color:var(--primary); }
.slot small { color:var(--muted); font-size:10px; text-align:center; }
.slot.wide { min-width:138px; }
.typing-note { display:flex; align-items:center; gap:8px; padding:10px 12px; border-radius:14px; color:#8b6210; background:#fff6dc; font-size:12px; line-height:1.4; }
.toolbar { display:grid; grid-template-columns:repeat(5,1fr); gap:6px; padding-top:8px; border-top:1px solid var(--line); }
.tool { display:grid; justify-items:center; gap:4px; padding:7px 3px; border:0; border-radius:11px; background:transparent; color:var(--muted); font-size:10px; }
.tool b { display:grid; place-items:center; width:28px; height:28px; border-radius:9px; color:var(--primary); background:var(--primary-2); font-size:14px; }
.tool.active b { color:#fff; background:var(--primary); }
.grammar-line { display:flex; flex-wrap:wrap; align-items:flex-end; gap:10px; padding-top:4px; }
.grammar-token { display:grid; gap:5px; min-width:54px; text-align:center; }
.grammar-token .role { display:inline-flex; justify-content:center; align-items:center; min-height:22px; padding:0 7px; border-radius:7px; color:#fff; font-size:10px; font-weight:800; }
.role.subject { background:#5d78f6; }
.role.verb { background:#3ab995; }
.role.object { background:#f1b640; color:#5a4207; }
.role.adverb { background:#9a86f1; }
.grammar-token strong { font-size:18px; letter-spacing:-.03em; }
.grammar-token small { color:var(--muted); font-size:10px; line-height:1.35; }
.grammar-tip { display:grid; gap:4px; padding:12px 13px; border-left:3px solid var(--accent); border-radius:0 13px 13px 0; background:#fff5ef; }
.grammar-tip strong { color:#b34f38; font-size:12px; }
.grammar-tip span { color:#825f55; font-size:11px; line-height:1.5; }
.completion { display:grid; gap:16px; padding:24px 18px; text-align:center; background:linear-gradient(145deg,#fff,#fff7f2); }
.completion-mark { display:grid; place-items:center; width:66px; height:66px; margin:0 auto; border-radius:22px; color:#fff; background:linear-gradient(145deg,var(--accent),#ffaf74); font-size:30px; }
.completion h1 { font-size:30px; }
.completion p { color:var(--muted); }
.completion .metric-grid { margin-top:2px; }
.completion .metric { background:#fff; }
.word-layout { display:grid; gap:14px; }
.word-card { display:grid; gap:12px; padding:20px; }
.word-kicker { color:var(--primary); font-size:11px; font-weight:800; letter-spacing:.1em; }
.word { font-size:42px; line-height:1; letter-spacing:-.06em; }
.phonetic { color:var(--primary); font-size:15px; }
.word-meta { display:flex; align-items:center; gap:8px; color:var(--muted); font-size:12px; }
.listen { display:inline-flex; align-items:center; gap:7px; min-height:42px; padding:0 12px; border:1px solid #cdd6ff; border-radius:13px; color:var(--primary); background:#f5f6ff; font-size:13px; font-weight:800; }
.choice-list { display:grid; gap:8px; margin-top:2px; }
.choice { display:flex; align-items:center; gap:11px; min-height:48px; padding:0 13px; border:1px solid var(--line); border-radius:14px; color:var(--ink); background:#fbfcff; font-size:13px; }
.choice-key { display:grid; place-items:center; flex:0 0 26px; width:26px; height:26px; border-radius:8px; color:var(--primary); background:var(--primary-2); font-size:12px; font-weight:800; }
.choice.selected { border-color:#9bd9c4; background:#effbf6; }
.choice.selected .choice-key { color:#fff; background:var(--mint); }
.meaning { display:grid; gap:5px; padding:13px 14px; border-radius:15px; background:#eef9f5; }
.meaning strong { color:#168a6e; font-size:13px; }
.meaning span { color:#4f6f67; font-size:12px; line-height:1.5; }
.bank-grid { display:grid; gap:9px; }
.search { display:flex; align-items:center; gap:8px; min-height:44px; padding:0 13px; border:1px solid var(--line); border-radius:14px; color:var(--muted); background:#fff; font-size:13px; }
.search span { color:var(--primary); font-size:16px; }
.word-row { display:grid; grid-template-columns:1fr auto; gap:10px; align-items:center; padding:13px 14px; border:1px solid var(--line); border-radius:15px; background:#fff; }
.word-row-main { display:grid; gap:4px; }
.word-row-main strong { font-size:17px; }
.word-row-main small { color:var(--muted); font-size:11px; }
.word-row > span { color:var(--primary); font-size:12px; font-weight:800; }
.reading-layout { display:grid; gap:14px; }
.reading-copy { display:grid; gap:12px; padding:18px; }
.reading-title { display:grid; gap:6px; }
.reading-title h1 { font-size:27px; }
.reading-title p { color:var(--muted); font-size:12px; }
.passage { display:grid; gap:11px; }
.passage p { color:#2b3a53; font-size:14px; line-height:1.72; }
.focus-list { display:grid; gap:8px; }
.focus-item { display:grid; grid-template-columns:1fr auto; gap:10px; align-items:center; padding:12px 13px; border-bottom:1px solid var(--line); }
.focus-item:last-child { border-bottom:0; }
.focus-item strong { font-size:13px; }
.focus-item small { display:block; margin-top:3px; color:var(--muted); font-size:11px; }
.review-list { display:grid; gap:9px; }
.review-item { display:grid; gap:8px; padding:14px; border:1px solid var(--line); border-radius:16px; background:#fff; }
.review-item-head { display:flex; align-items:center; justify-content:space-between; gap:10px; }
.review-item-head strong { font-size:15px; }
.review-item-head span { color:var(--accent); font-size:11px; font-weight:800; }
.review-item p { color:var(--muted); font-size:12px; }
.bar-chart { display:flex; align-items:end; gap:9px; height:148px; padding:12px 9px 0; border-bottom:1px solid var(--line); }
.bar { display:grid; align-content:end; gap:5px; flex:1; height:100%; }
.bar i { display:block; width:100%; min-height:10px; border-radius:9px 9px 3px 3px; background:linear-gradient(180deg,#8090ff,var(--primary)); }
.bar:nth-child(2) i,.bar:nth-child(5) i { background:linear-gradient(180deg,#72d3b4,var(--mint)); }
.bar:nth-child(3) i { background:linear-gradient(180deg,#ffbd7a,var(--accent)); }
.bar span { color:var(--muted); font-size:10px; text-align:center; }
.legend { display:flex; flex-wrap:wrap; gap:8px 14px; color:var(--muted); font-size:11px; }
.legend b { display:inline-block; width:8px; height:8px; margin-right:5px; border-radius:3px; background:var(--primary); }
.legend b.mint { background:var(--mint); }
.legend b.coral { background:var(--accent); }
.bottom-nav { position:fixed; left:50%; bottom:0; z-index:20; display:grid; grid-template-columns:repeat(6,1fr); gap:2px; width:min(calc(100% - 28px), 760px); transform:translateX(-50%); padding:8px 7px calc(8px + env(safe-area-inset-bottom)); border:1px solid var(--line); border-bottom:0; border-radius:20px 20px 0 0; background:rgba(255,255,255,.96); box-shadow:0 -8px 24px rgba(35,57,103,.06); backdrop-filter:blur(16px); }
.nav-item { display:grid; justify-items:center; gap:4px; min-height:44px; padding:4px 2px; color:#95a1b7; font-size:10px; font-weight:700; }
.nav-item b { display:grid; place-items:center; width:25px; height:25px; border-radius:8px; font-size:15px; font-weight:700; }
.nav-item.active { color:var(--primary); }
.nav-item.active b { color:#fff; background:var(--primary); }
.footnote { color:var(--muted-2); font-size:10px; text-align:center; }
.landscape-only { display:none; }
@media (min-width:768px) {
  .mock-screen { padding:30px 40px 110px; }
  .app-shell { width:min(100%, 1080px); }
  .bottom-nav { width:min(calc(100% - 80px), 1080px); padding-top:10px; }
  h1 { font-size:34px; }
  h2 { font-size:25px; }
  p { font-size:16px; }
  .hero { padding:28px; }
  .hero h1 { font-size:38px; }
  .scene img, .scene { min-height:205px; }
  .prompt strong { font-size:34px; }
  .slot span { font-size:25px; min-height:44px; }
  .slot { min-width:62px; }
  .slot.wide { min-width:190px; }
  .word { font-size:56px; }
  .word-card { padding:28px; }
  .reading-copy { padding:24px; }
  .passage p { font-size:16px; }
}
@media (min-width:1024px) and (orientation:landscape) {
  .mock-screen { padding:38px 48px 112px; }
  .app-shell { width:min(100%, 1140px); }
  .bottom-nav { width:min(calc(100% - 96px), 1140px); }
  .typing-layout, .word-layout, .reading-layout { grid-template-columns:1.05fr .95fr; gap:24px; align-items:stretch; }
  .typing-layout > .card, .word-layout > .card, .reading-layout > .card { min-height:560px; }
  .question-pane, .answer-pane { align-content:start; }
  .scene { min-height:300px; }
  .scene img { min-height:300px; }
  .landscape-only { display:inline-flex; }
}
@media (max-width:560px) {
  .top-meta span { display:none; }
  .hero-row { flex-wrap:wrap; }
  .hero-row .button { margin-left:auto; }
  .completion .metric strong { font-size:18px; }
}
`;
fs.writeFileSync(path.join(mockups, 'styles.css'), css, 'utf8');

const nav = (active) => `
<nav class="bottom-nav" aria-label="主导航">
  <div class="nav-item ${active==='home'?'active':''}"><b>⌂</b><span>今天</span></div>
  <div class="nav-item ${active==='practice'?'active':''}"><b>✓</b><span>练习</span></div>
  <div class="nav-item ${active==='wordbank'?'active':''}"><b>文</b><span>词库</span></div>
  <div class="nav-item ${active==='reading'?'active':''}"><b>阅</b><span>精读</span></div>
  <div class="nav-item ${active==='review'?'active':''}"><b>↻</b><span>复习</span></div>
  <div class="nav-item ${active==='progress'?'active':''}"><b>▥</b><span>进度</span></div>
</nav>`;

const top = (kicker, title, meta='今日 · 本地学习记录') => `
<header class="topbar">
  <div class="brand"><div class="brand-mark">E</div><div class="brand-copy"><strong>Echo Merge</strong><small>${kicker}</small></div></div>
  <div class="top-meta"><span>${meta}</span><div class="avatar">H</div></div>
</header>`;

const shell = (active, content, cls='') => `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>Echo Merge · ${active}</title><link rel="stylesheet" href="styles.css"></head><body><main class="mock-screen ${cls}"><div class="app-shell">${content}</div></main>${nav(active)}</body></html>`;

const typingToolbar = `<div class="toolbar"><div class="tool"><b>‹</b><span>上一句</span></div><div class="tool active"><b>◉</b><span>朗读</span></div><div class="tool"><b>◌</b><span>看答案</span></div><div class="tool"><b>☆</b><span>收藏</span></div><div class="tool"><b>›</b><span>下一句</span></div></div>`;

const pages = {
  home: shell('home', `${top('今日 · 练习起点','', '2026.11.04 · 周三')}
    <section class="page-stack">
      <article class="card hero"><span class="pill light">今日学习 · 12 分钟</span><h1>今天，让句子开口</h1><p>从一个真实句子开始，把中文提示变成可以说出口的英文。</p><div class="hero-row"><div class="hero-stat"><strong>3 / 5</strong><span>今日任务</span></div><div class="hero-stat"><strong>78</strong><span>本地内容</span></div><a class="button accent" href="#practice">继续练习</a></div></article>
      <article class="card pad"><div class="section-head"><div><span class="eyebrow">NEXT STEP</span><h2>接着上次的节奏</h2><p>中译英 · 第 1 句 / 20</p></div><span class="pill coral">08:42</span></div><div class="progress"><span style="width:18%"></span></div><div style="height:10px"></div><div class="button-row"><span class="pill mint">句库 · daily</span><span class="pill">自动判分</span></div></article>
      <article class="card pad"><div class="section-head"><div><span class="eyebrow">QUICK ENTRY</span><h2>快速进入</h2></div><span class="muted-2" style="font-size:12px">三条主线</span></div><div class="action-list"><div class="action"><div class="action-main"><div class="action-icon coral">句</div><div class="action-copy"><strong>中译英打字</strong><small>按单词分槽，空格进入下一格</small></div></div><span class="arrow">›</span></div><div class="action"><div class="action-main"><div class="action-icon mint">词</div><div class="action-copy"><strong>场景词卡</strong><small>outline · interview · candidate</small></div></div><span class="arrow">›</span></div></div></article>
    </section>`),
  practice: shell('practice', `${top('练习 · 选择一条路径','', '今日 0 / 20')}
    <section class="page-stack"><article class="card soft pad"><span class="eyebrow">PRACTICE HUB</span><h1>练习，把输入变成输出</h1><p class="muted" style="margin-top:9px">三种模块共享同一条本地复习记录，完成一项就能继续下一项。</p><div class="metric-grid" style="margin-top:16px"><div class="metric"><strong>20</strong><span>中译英句子</span></div><div class="metric"><strong>17</strong><span>场景词卡</span></div><div class="metric"><strong>9</strong><span>精读卡片</span></div></div></article>
      <article class="card pad"><div class="section-head"><div><span class="eyebrow">TODAY'S ROUTE</span><h2>今天的练习路线</h2><p>按难度渐进，完成后自动写入复习</p></div></div><div class="action-list"><div class="action"><div class="action-main"><div class="action-icon coral">01</div><div class="action-copy"><strong>中译英打字</strong><small>我每天早上读十分钟。 · 20 句</small></div></div><a class="button primary small" href="#typing">开始练习</a></div><div class="action"><div class="action-main"><div class="action-icon mint">02</div><div class="action-copy"><strong>场景词卡</strong><small>outline · 图书馆自习 · 6 个词</small></div></div><a class="button secondary small" href="#wordcard">打开词卡</a></div><div class="action"><div class="action-main"><div class="action-icon">03</div><div class="action-copy"><strong>精读</strong><small>A Small Habit, a Wider View · 3 段</small></div></div><a class="button ghost small" href="#reading">去精读</a></div></div></article></section>`),
  typing_active: shell('practice', `${top('练习 · 中译英打字','', '第 1 / 20 · 08:42')}
    <section class="page-stack"><div class="typing-head"><div><span class="eyebrow">CN → EN / TYPE</span><h1 style="font-size:28px">把中文提示写成英文</h1></div><div class="typing-meta"><strong>01 / 20</strong><span>·</span><span>08:42</span></div></div><div class="typing-layout"><article class="card pad question-pane"><div class="prompt"><small>英语 · 句子卡</small><strong>我每天早上读十分钟。</strong></div><div class="scene"><img src="${sceneStudy}" alt="图书馆自习场景"><span class="scene-badge">句库 · daily</span><span class="scene-label">配图位 · 句意先行</span></div><div class="typing-note"><b>⌁</b><span>按空格进入下一格，打完自动判，不需要检查按钮。</span></div></article><article class="card pad answer-pane"><div class="section-head"><div><span class="eyebrow">WORD SLOTS</span><h2>逐词输入</h2><p>当前焦点：第 2 格</p></div><span class="pill">自动判</span></div><div class="slots"><div class="slot"><span>I</span><small>1</small></div><div class="slot empty"><span>re▌</span><small>2</small></div><div class="slot empty"><span></span><small>3</small></div><div class="slot empty wide"><span></span><small>4</small></div><div class="slot empty wide"><span></span><small>5</small></div><div class="slot empty"><span></span><small>6</small></div></div><div class="typing-note"><b>●</b><span>空格 = 下一词 · 退格 = 回到上一格</span></div>${typingToolbar}</article></div></section>`),
  typing_done: shell('practice', `${top('练习 · 中译英完成','', '第 1 / 20 · 用时 00:34')}
    <section class="page-stack"><div class="typing-head"><div><span class="eyebrow">CN → EN / REVIEW</span><h1 style="font-size:28px">完成后，看懂句子骨架</h1></div><div class="typing-meta"><strong>01 / 20</strong><span>·</span><span>00:34</span></div></div><div class="typing-layout"><article class="card pad question-pane"><div class="prompt"><small>中文提示</small><strong>我每天早上读十分钟。</strong></div><div class="scene"><img src="${sceneStudy}" alt="图书馆自习场景"><span class="scene-badge">答对 · 100%</span><span class="scene-label">句意与画面对齐</span></div><div class="button-row"><span class="pill mint">已完成</span><span class="pill">写入复习</span></div></article><article class="card pad answer-pane"><div class="section-head"><div><span class="eyebrow">GRAMMAR MAP</span><h2>成分标注</h2><p>颜色只做层级提示，文字同步说明</p></div><span class="pill mint">Good</span></div><div class="grammar-line"><div class="grammar-token"><span class="role subject">主语</span><strong>I</strong><small>/aɪ/<br>我</small></div><div class="grammar-token"><span class="role verb">谓语</span><strong>read</strong><small>/riːd/<br>读</small></div><div class="grammar-token"><span class="role object">时长</span><strong>for 10 min</strong><small>/fə ˈten/<br>十分钟</small></div><div class="grammar-token"><span class="role adverb">时间</span><strong>every morning</strong><small>/ˈmɔːrnɪŋ/<br>每天早上</small></div></div><div class="grammar-tip"><strong>语法提示</strong><span>一般现在时：主语 + 动词 read + 时长 + 时间状语。</span></div>${typingToolbar}</article></div></section>`),
  pack_complete: shell('practice', `${top('练习 · 课包完成','', '今天 · 已完成')}
    <section class="page-stack"><article class="card completion"><div class="completion-mark">✓</div><div><span class="eyebrow">PACK COMPLETE</span><h1 style="margin-top:8px">这一组，完成了</h1><p style="margin-top:8px">中译英 20 句已经写入复习记录。</p></div><div class="metric-grid"><div class="metric"><strong>20</strong><span>完成句数</span></div><div class="metric"><strong>08:42</strong><span>用时</span></div><div class="metric"><strong>92%</strong><span>准确率</span></div></div><div class="button-row" style="justify-content:center"><a class="button accent" href="#next">继续下一课</a><a class="button ghost" href="#practice">返回练习</a></div></article><article class="card pad"><div class="section-head"><div><span class="eyebrow">NEXT REVIEW</span><h2>下一步会发生什么</h2><p>错题与新词会进入复习页，保留今天的节奏。</p></div></div><div class="progress mint"><span style="width:62%"></span></div><p class="muted" style="font-size:12px;margin-top:8px">下次复习：明天 · 6 张卡片</p></article></section>`),
  wordcard_before: shell('practice', `${top('练习 · 场景词卡','', '第 1 / 6 · 图书馆自习')}
    <section class="page-stack"><div class="typing-head"><div><span class="eyebrow">SCENE VOCAB</span><h1 style="font-size:28px">看词，先作答</h1></div><div class="typing-meta"><strong>01 / 06</strong><span>·</span><span>outline</span></div></div><div class="word-layout"><article class="card word-card"><span class="word-kicker">英语 · 场景词卡</span><div class="word">outline</div><div class="phonetic">/ˈaʊtlaɪn/</div><div class="word-meta"><span class="pill">n./v.</span><span>先听音，再选你理解的含义</span></div><button class="listen">◉ 点读 outline</button><div class="choice-list"><div class="choice"><span class="choice-key">A</span><span>提纲；概述</span></div><div class="choice"><span class="choice-key">B</span><span>结果；结论</span></div><div class="choice"><span class="choice-key">C</span><span>入口；通道</span></div></div><p class="muted-2" style="font-size:11px">作答前不显示卡片释义与例句；选完后在卡片内展开。</p></article><article class="card pad"><div class="scene" style="min-height:100%"><img src="${sceneStudy}" alt="图书馆自习场景"><span class="scene-badge">图书馆自习</span><span class="scene-label">点击词泡可换卡</span></div></article></div></section>`),
  wordcard_after: shell('practice', `${top('练习 · 场景词卡','', '第 1 / 6 · 已作答')}
    <section class="page-stack"><div class="typing-head"><div><span class="eyebrow">SCENE VOCAB / CHECK</span><h1 style="font-size:28px">选完，再把词放回场景</h1></div><div class="typing-meta"><strong>01 / 06</strong><span>·</span><span>Good</span></div></div><div class="word-layout"><article class="card word-card"><span class="word-kicker">英语 · 场景词卡</span><div class="word">outline</div><div class="phonetic">/ˈaʊtlaɪn/</div><div class="word-meta"><span class="pill mint">n./v.</span><span>已选 A</span></div><button class="listen">◉ 再听一次</button><div class="choice-list"><div class="choice selected"><span class="choice-key">✓</span><span>提纲；概述</span></div><div class="choice"><span class="choice-key">B</span><span>结果；结论</span></div><div class="choice"><span class="choice-key">C</span><span>入口；通道</span></div></div><div class="meaning"><strong>释义</strong><span>提纲；概述</span><span>She wrote an outline before reading the chapter.</span></div><div class="button-row"><a class="button primary small" href="#nextword">下一张</a><a class="button ghost small" href="#review">稍后复习</a></div></article><article class="card pad"><div class="scene" style="min-height:100%"><img src="${sceneStudy}" alt="图书馆自习场景"><span class="scene-badge">语境回放</span><span class="scene-label">outline · study</span></div></article></div></section>`),
  wordbank: shell('wordbank', `${top('词库 · 场景与词义','', '17 个场景词')}
    <section class="page-stack"><article class="card pad"><div class="section-head"><div><span class="eyebrow">WORD BANK</span><h1 style="font-size:30px">词库</h1><p>从真实场景里找到下一张卡</p></div><span class="pill">17 个</span></div><div class="search"><span>⌕</span><span>搜索 outline / interview / candidate</span></div><div class="button-row" style="margin-top:10px"><span class="pill coral">全部</span><span class="pill">考研</span><span class="pill">MBA</span><span class="pill">场景</span></div></article><article class="card pad"><div class="bank-grid"><div class="word-row"><div class="word-row-main"><strong>outline</strong><small>/ˈaʊtlaɪn/ · n./v. · 提纲；概述</small></div><span>6 次</span></div><div class="word-row"><div class="word-row-main"><strong>interview</strong><small>/ˈɪntəvjuː/ · n./v. · 面试；采访</small></div><span>4 次</span></div><div class="word-row"><div class="word-row-main"><strong>candidate</strong><small>/ˈkændɪdət/ · n. · 候选人；应试者</small></div><span>3 次</span></div><div class="word-row"><div class="word-row-main"><strong>deliberate</strong><small>/dɪˈlɪbərət/ · adj. · 有意的；刻意的</small></div><span>新词</span></div></div></article></section>`),
  reading: shell('reading', `${top('精读 · 英语短文','', '1 篇 · 3 段')}
    <section class="page-stack"><div class="reading-layout"><article class="card reading-copy"><div class="reading-title"><span class="eyebrow">READING / A SMALL HABIT</span><h1>A Small Habit, a Wider View</h1><p>原创英文短文改写 · 个人非商用</p></div><div class="passage"><p>When Mina began preparing for an important exam, she wanted a perfect study plan. She soon discovered that a plan was useful only when it left room for real life.</p><p>On busy days, she did not abandon the routine; she reduced it to one paragraph and wrote down one question.</p><p>After several weeks, Mina realized that progress was less about dramatic effort than about returning with attention.</p></div><div class="button-row"><span class="pill">朗读全文</span><span class="pill mint">已读 3 / 3 段</span></div></article><aside class="card pad"><div class="section-head"><div><span class="eyebrow">FOCUS</span><h2>重点词</h2><p>读完再收进复习</p></div></div><div class="focus-list"><div class="focus-item"><div><strong>deliberate</strong><small>有意的；刻意的</small></div><span class="pill small">adj.</span></div><div class="focus-item"><div><strong>sustainable</strong><small>可持续的；能长期坚持的</small></div><span class="pill mint">adj.</span></div><div class="focus-item"><div><strong>manageable</strong><small>可处理的；适度的</small></div><span class="pill">adj.</span></div><div class="focus-item"><div><strong>abandon</strong><small>放弃；中止</small></div><span class="pill coral">v.</span></div></div></aside></div></section>`),
  review: shell('review', `${top('复习 · 今天要回看的卡片','', '6 张待复习')}
    <section class="page-stack"><article class="card hero"><span class="pill light">REVIEW QUEUE</span><h1>把忘记的地方，留在今天</h1><p>按照 ts-fsrs 的节奏，先回看 6 张卡片。</p><div class="hero-row"><div class="hero-stat"><strong>6</strong><span>待复习</span></div><div class="hero-stat"><strong>4m</strong><span>预计用时</span></div><a class="button accent" href="#start">开始复习</a></div></article><article class="card pad"><div class="review-list"><div class="review-item"><div class="review-item-head"><strong>outline</strong><span>今天</span></div><p>场景词卡 · 图书馆自习</p><div class="progress mint"><span style="width:40%"></span></div></div><div class="review-item"><div class="review-item-head"><strong>interview</strong><span>今天</span></div><p>场景词卡 · 求职面试</p><div class="progress"><span style="width:58%"></span></div></div><div class="review-item"><div class="review-item-head"><strong>I read for ten minutes every morning.</strong><span>明天</span></div><p>中译英 · 句子卡</p><div class="progress indigo"><span style="width:78%"></span></div></div></div></article></section>`),
  progress: shell('progress', `${top('进度 · 看见长期变化','', '最近 7 天')}
    <section class="page-stack"><article class="card soft pad"><span class="eyebrow">PROGRESS</span><h1 style="margin-top:6px">稳定，比一次完成更重要</h1><p class="muted" style="margin-top:8px">把句子、词卡、精读放到同一张节奏图里。</p><div class="metric-grid" style="margin-top:16px"><div class="metric"><strong>42</strong><span>完成句子</span></div><div class="metric"><strong>17</strong><span>词卡</span></div><div class="metric"><strong>6</strong><span>复习日</span></div></div></article><article class="card pad"><div class="section-head"><div><span class="eyebrow">7-DAY RHYTHM</span><h2>近 7 天学习量</h2><p>以完成动作计数</p></div><span class="pill mint">+18%</span></div><div class="bar-chart"><div class="bar"><i style="height:42%"></i><span>一</span></div><div class="bar"><i style="height:64%"></i><span>二</span></div><div class="bar"><i style="height:78%"></i><span>三</span></div><div class="bar"><i style="height:52%"></i><span>四</span></div><div class="bar"><i style="height:88%"></i><span>五</span></div><div class="bar"><i style="height:36%"></i><span>六</span></div><div class="bar"><i style="height:70%"></i><span>日</span></div></div><div class="legend" style="margin-top:12px"><span><b></b>句子</span><span><b class="mint"></b>词卡</span><span><b class="coral"></b>精读</span></div></article></section>`)
};

for (const [id, html] of Object.entries(pages)) fs.writeFileSync(path.join(mockups, `${id}.html`), html, 'utf8');
console.log(`generated ${Object.keys(pages).length} mockups`);

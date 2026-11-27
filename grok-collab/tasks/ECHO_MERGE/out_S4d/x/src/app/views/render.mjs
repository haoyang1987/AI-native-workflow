import { bookLabel, subjectLabel } from '../../core/bank.mjs';
import { buildQueue, progressStats } from '../../core/queue.mjs';
import { State } from '../../core/scheduler.mjs';

function escapeHtml(value) {
  return String(value ?? '')
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');
}

function formatDate(value) {
  if (!Number.isFinite(value)) return '未安排';
  return new Intl.DateTimeFormat('zh-CN', {
    timeZone: 'Asia/Shanghai',
    month: 'numeric',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  }).format(new Date(value));
}

export function renderShell(route, content, stats) {
  const nav = [
    ['today', '今天', '⌂'],
    ['practice', '练习', '✓'],
    ['english', '词库', '文'],
    ['reading', '精读', '阅'],
    ['review', '复习', '↻'],
    ['progress', '进度', '▥'],
  ];
  return `
    <div class="app-shell">
      <header class="topbar">
        <div><p class="eyebrow">ECHO MERGE · S3</p><h1>轻量复习工作台</h1></div>
        <a class="icon-button" href="#settings" aria-label="设置">⚙</a>
      </header>
      <main class="page" id="page-content">${content}</main>
      <footer class="bottom-nav" aria-label="主导航">
        ${nav.map(([key, label, icon]) => `<a class="nav-item ${route === key || (key === 'practice' && route === 'cn2en') ? 'active' : ''}" href="#${key}"><span>${icon}</span><small>${label}</small></a>`).join('')}
      </footer>
      <div class="site-note">${stats?.totalCards ?? 0} 项内容 · 原创/已授权内容 · 数据保存在本机</div>
    </div>`;
}

export function renderToday(stats) {
  return `
    <section class="hero-card gradient-blue">
      <p class="eyebrow">今日节奏</p>
      <h2>把下一题答好</h2>
      <p class="muted light">词卡、数学、逻辑和中译英句卡共用一条本地复习队列。</p>
      <div class="metric-row">
        <div><strong>${stats.todayDue}</strong><span>今日到期</span></div>
        <div><strong>${stats.todayAnswered}</strong><span>今日已答</span></div>
        <div><strong>${stats.streakDays}</strong><span>连续天数</span></div>
      </div>
    </section>
    <section class="action-grid">
      <a class="action-card" href="#review"><span class="action-icon">↻</span><b>开始复习</b><small>优先处理到期卡片</small></a>
      <a class="action-card" href="#english"><span class="action-icon">A</span><b>打开词库</b><small>考研册与 MBA 册场景词泡</small></a>
      <a class="action-card" href="#math"><span class="action-icon">∑</span><b>数学小卷</b><small>20 道原创模拟题</small></a>
      <a class="action-card" href="#cn2en"><span class="action-icon">中→英</span><b>中译英打句</b><small>输入英文并获得语法提示</small></a>
    </section>
    <a class="reading-entry-card" href="#reading"><span class="reading-entry-icon">阅</span><span><b>打开精读样张</b><small>短文、侧栏考点与文后理解题，重点词句会进入本地复习</small></span><strong>→</strong></a>
    <section class="section-card">
      <div class="section-heading"><h3>学习概览</h3><a href="#progress">查看进度</a></div>
      <div class="progress-line"><span style="width:${stats.totalCards ? Math.round(stats.learnedCards / stats.totalCards * 100) : 0}%"></span></div>
      <p class="muted">已学习 ${stats.learnedCards} / ${stats.totalCards} 项，正确率 ${stats.accuracy == null ? '—' : `${Math.round(stats.accuracy * 100)}%`}</p>
    </section>`;
}

function renderFeedback(feedback) {
  if (!feedback) return '';
  const item = feedback.item;
  const isSentence = item?.kind === 'sentence';
  const detail = isSentence
    ? `<p>${escapeHtml(item.hint)}</p><p>${escapeHtml(item.grammar)}</p><small>参考答案：${escapeHtml(item.answer)}</small>`
    : `<p>${escapeHtml(item?.kind === 'vocab' ? item.example : item?.explanation)}</p><small>下次：${formatDate(feedback.card.due)}</small>`;
  return `<div class="feedback-box ${feedback.correct ? 'success' : 'retry'}"><b>${feedback.correct ? '回答正确，已加入复习队列' : '先记住这个答案，已安排再次复习'}</b>${detail}</div>`;
}

export function renderPractice(bank, store, now, mode = 'mixed', feedback = null) {
  const subjects = [
    ['mixed', '全部', '混合词卡、数学与逻辑'],
    ['math', '数学', '比例、计算与数量关系'],
    ['logic', '逻辑', '论证结构与选择偏差'],
  ];
  if (mode === 'english') subjects.unshift(['english', '词卡', '从场景气泡开始']);
  const candidates = buildQueue(bank, store, now).filter(({ item }) => {
    if (item.kind === 'sentence') return false;
    return mode === 'english' ? item.kind === 'vocab' : mode === 'mixed' || item.subject === mode;
  });
  const first = candidates[0];
  return `
    <section class="section-card">
      <div class="section-heading"><div><p class="eyebrow">练习</p><h2>选择一个练习段</h2></div></div>
      <div class="segmented">${subjects.map(([key, label, note]) => `<a class="segment ${mode === key ? 'selected' : ''}" href="#practice?mode=${key}"><b>${label}</b><small>${note}</small></a>`).join('')}</div>
      <a class="sentence-entry" href="#cn2en"><b>中译英打句</b><span>20 句 · 输入答案后写入复习</span><span>→</span></a>
    </section>
    ${first ? `${renderQuestionCard(first, 'practice')}${feedback && feedback.item?.kind !== 'sentence' ? renderFeedback(feedback) : ''}` : '<section class="empty-state">当前板块没有可练习内容。</section>'}`;
}

function renderQuestionCard(entry, context = 'practice') {
  const item = entry.item;
  const isVocab = item.kind === 'vocab';
  return `
    <section class="question-card" data-key="${escapeHtml(entry.key)}">
      <div class="question-meta"><span>${subjectLabel(item.subject)}</span><span>${isVocab ? '场景词卡' : '选择题'}</span></div>
      <h3>${escapeHtml(isVocab ? item.word : item.prompt)}</h3>
      ${isVocab ? `<p class="phonetic">${escapeHtml(item.phonetic)} · ${escapeHtml(item.pos)}</p><p class="muted">${escapeHtml(item.meaningZh)}</p><button class="listen-button" data-action="speak-word" data-word="${escapeHtml(item.id)}">🔊 点读 ${escapeHtml(item.word)}</button>` : ''}
      <div class="options">${item.options.map((option, index) => `<button class="option-button" data-action="answer" data-key="${escapeHtml(entry.key)}" data-correct="${index === item.answerIndex}" data-context="${context}">${escapeHtml(option)}</button>`).join('')}</div>
      <p class="muted hint">答对记为 Good，答错记为 Again。</p>
    </section>`;
}

export function renderEnglish(bank, scenes = [], book = 'kaoyan', sceneId = null) {
  const bookScenes = scenes.filter((scene) => scene.book === book);
  const scene = bookScenes.find((candidate) => candidate.sceneId === sceneId) || bookScenes[0] || null;
  const words = bank.items.filter((item) => item.kind === 'vocab' && item.book === book && (!scene || item.sceneId === scene.sceneId));
  const sceneImage = scene?.image || '';
  return `
    <section class="section-card vocab-page">
      <div class="section-heading"><div><p class="eyebrow">英语 · ${bookLabel(book)}</p><h2>${escapeHtml(scene?.title || '场景词卡')}</h2></div><span class="count-badge">${words.length} 词</span></div>
      <div class="book-switch"><a class="chip ${book === 'kaoyan' ? 'active' : ''}" href="#english?book=kaoyan">考研册</a><a class="chip ${book === 'mba' ? 'active' : ''}" href="#english?book=mba">MBA 册</a></div>
      <div class="scene-tabs">${bookScenes.map((candidate) => `<a class="chip ${candidate.sceneId === scene?.sceneId ? 'active' : ''}" href="#english?book=${candidate.book}&scene=${candidate.sceneId}">${escapeHtml(candidate.title)}</a>`).join('')}</div>
      ${scene ? `<div class="scene-board"><img src="${escapeHtml(sceneImage)}" alt="${escapeHtml(scene.title)}" />${words.map((word) => `<button class="hotspot vocab-bubble" style="left:${word.hotspot.x}%;top:${word.hotspot.y}%" title="点击发音：${escapeHtml(word.word)}" data-action="speak-word" data-word="${escapeHtml(word.id)}"><strong>${escapeHtml(word.word)}</strong><span>${escapeHtml(word.phonetic)}</span><em>${escapeHtml(word.meaningZh)}</em></button>`).join('')}</div>` : '<div class="empty-state"><div class="empty-icon">A</div><h2>暂无场景</h2><p>请先选择有词卡的册。</p></div>'}
      <p class="muted">每个气泡都显示英文、音标和中文；点击气泡会用浏览器 speechSynthesis 点读。</p>
      <a class="primary-button" href="#practice?mode=english">开始逐词练习（${bank.items.filter((item) => item.kind === 'vocab' && item.book === book).length} 词）</a>
    </section>`;
}

function readingKey(readingId, kind, itemId) {
  return `reading:${readingId}:${kind}:${itemId}`;
}

function renderReadingQuestion(reading, question, answers) {
  const answer = answers?.[`${reading.id}:${question.id}`];
  return `<article class="reading-question" data-reading-question="${escapeHtml(question.id)}">
    <div class="question-meta"><span>理解题</span><span>选择题</span></div>
    <h3>${escapeHtml(question.prompt)}</h3>
    <div class="options">${question.options.map((option, index) => {
      const selected = answer && answer.selectedIndex === index;
      const correct = answer && index === question.answerIndex;
      const state = answer ? (correct ? 'correct' : selected ? 'wrong' : '') : '';
      return `<button class="option-button ${state}" data-action="reading-answer" data-reading="${escapeHtml(reading.id)}" data-question="${escapeHtml(question.id)}" data-index="${index}" data-correct="${index === question.answerIndex}" ${answer ? 'disabled' : ''}>${escapeHtml(option)}</button>`;
    }).join('')}</div>
    ${answer ? `<div class="feedback-box ${answer.correct ? 'success' : 'retry'}"><b>${answer.correct ? '回答正确，已记录到精读复习' : '先记住这个判断，已安排再次复习'}</b><p>${escapeHtml(question.explanation)}</p></div>` : '<p class="muted hint">选出最能概括短文信息的答案。</p>'}
  </article>`;
}

export function renderReading(readings, store, answers = {}, readingId = null) {
  const readingItems = Array.isArray(readings?.items) ? readings.items : [];
  const reading = readingItems.find((item) => item.id === readingId) || readingItems[0];
  if (!reading) return '<section class="empty-state"><div class="empty-icon">阅</div><h2>暂无精读材料</h2><p>本阶段尚未载入本地阅读样张。</p></section>';
  const words = reading.focus?.words || [];
  const grammar = reading.focus?.grammar || [];
  const phrases = reading.focus?.phrases || [];
  const cardLabel = (kind, id) => store?.cards?.[readingKey(reading.id, kind, id)] ? '已写入复习' : '打开后建卡';
  const speak = (text, label = '点读') => `<button class="listen-button reading-listen" data-action="reading-speak" data-text="${escapeHtml(text)}">🔊 ${label}</button>`;
  return `<section class="reading-shell" id="reading-top">
    <div class="reading-main">
      <section class="section-card reading-intro" data-reading-section="passage">
        <div class="section-heading"><div><p class="eyebrow">独立入口 · 精读阅读</p><h2>${escapeHtml(reading.title)}</h2></div><span class="count-badge">${reading.paragraphs.length} 段</span></div>
        <div class="reading-source"><span>来源</span><b>${escapeHtml(reading.source.title)}</b><span>许可</span><b>${escapeHtml(reading.source.license)}</b></div>
        <div class="passage-copy">${reading.paragraphs.map((paragraph, index) => `<div class="passage-paragraph"><p>${escapeHtml(paragraph)}</p>${speak(paragraph, `点读第 ${index + 1} 段`)}</div>`).join('')}</div>
        <div class="reading-actions"><a class="secondary-button" href="#reading-questions">跳到文后题</a><a class="secondary-button" href="#progress">查看精读进度</a></div>
      </section>
      <section class="section-card reading-questions" id="reading-questions" data-reading-section="questions">
        <div class="section-heading"><div><p class="eyebrow">文后理解</p><h2>读完后选出答案</h2></div><span class="count-badge">${reading.questions.length} 题</span></div>
        <p class="muted">理解题独立计入精读卡片；每次作答都会沿用本地 ts-fsrs 复习间隔。</p>
        <div class="reading-question-list">${reading.questions.map((question) => renderReadingQuestion(reading, question, answers)).join('')}</div>
      </section>
    </div>
    <aside class="reading-sidebar" data-reading-section="sidebar">
      <div class="sidebar-heading"><p class="eyebrow">侧栏考点</p><h2>边读边记</h2><p class="muted">重点词句已为本地复习建卡，点击按钮可用浏览器 speechSynthesis 点读。</p></div>
      <details class="reading-panel" open><summary>重点词 <span>${words.length}</span></summary><div class="reading-panel-body">${words.map((item) => `<div class="focus-row"><div><b>${escapeHtml(item.term)}</b><span>${escapeHtml(item.pos)} · ${escapeHtml(item.meaningZh)}</span><small>${escapeHtml(cardLabel('word', item.id))}</small></div>${speak(item.term)}</div>`).join('')}</div></details>
      <details class="reading-panel" open><summary>语法 <span>${grammar.length}</span></summary><div class="reading-panel-body">${grammar.map((item) => `<div class="grammar-row"><b>${escapeHtml(item.label)}</b><code>${escapeHtml(item.pattern)}</code><p>${escapeHtml(item.explanation)}</p>${speak(item.example, '点读例句')}</div>`).join('')}</div></details>
      <details class="reading-panel" open><summary>可套用句式 <span>${phrases.length}</span></summary><div class="reading-panel-body">${phrases.map((item) => `<div class="focus-row phrase-row"><div><b>${escapeHtml(item.pattern)}</b><span>${escapeHtml(item.meaningZh)}</span><small>${escapeHtml(cardLabel('phrase', item.id))}</small></div>${speak(item.example, '点读')}</div>`).join('')}</div></details>
      <div class="license-note"><b>材料说明</b><p>${escapeHtml(reading.source.attribution || '本地原创改写')}</p><small>${escapeHtml(reading.source.locator || 'content/readings.s3.json')}</small></div>
    </aside>
  </section>`;
}

export function renderSentence(bank, store, now, feedback = null) {
  const entries = buildQueue(bank, store, now).filter(({ item }) => item.kind === 'sentence');
  const feedbackEntry = feedback?.item?.kind === 'sentence'
    ? { item: feedback.item, key: `sentence:${feedback.item.id}`, card: feedback.card }
    : null;
  const first = feedbackEntry || entries[0];
  if (!first) return '<section class="empty-state"><div class="empty-icon">中→英</div><h2>句包已完成</h2><p>当前没有待练习句子。</p></section>';
  const item = first.item;
  const sameFeedback = feedback?.item?.id === item.id && feedback.item.kind === 'sentence';
  return `
    <section class="section-card">
      <div class="section-heading"><div><p class="eyebrow">独立模块 · 中译英</p><h2>把中文提示写成英文</h2></div><span class="count-badge">20 句</span></div>
      <p class="muted">第 ${bank.items.filter((candidate) => candidate.kind === 'sentence').findIndex((candidate) => candidate.id === item.id) + 1} 句 · 答对/答错都会写入 ts-fsrs 复习。</p>
    </section>
    <section class="question-card sentence-card">
      <div class="question-meta"><span>英语</span><span>句子卡</span></div>
      <h3>${escapeHtml(item.prompt)}</h3>
      <label class="sentence-input-label" for="sentence-input"><span>输入英文</span><input id="sentence-input" autocomplete="off" value="${sameFeedback ? escapeHtml(feedback.input || '') : ''}" placeholder="Type your sentence…" /></label>
      <div class="sentence-actions"><button class="primary-button" data-action="sentence-check" data-item="${escapeHtml(item.id)}">检查答案</button><button class="secondary-button" data-action="speak-sentence" data-item="${escapeHtml(item.id)}">🔊 点读参考</button></div>
      <p class="muted hint">提示：${escapeHtml(item.hint)}</p>
      ${sameFeedback ? `${renderFeedback(feedback)}<button class="secondary-button" data-action="sentence-next">下一句</button>` : ''}
    </section>`;
}

export function renderReview(bank, store, now, feedback = null) {
  const queue = buildQueue(bank, store, now, { dueOnly: true });
  if (!queue.length) return `<section class="empty-state"><div class="empty-icon">✓</div><h2>今天没有到期卡片</h2><p>可以去词库、数学、逻辑或中译英开始新内容。</p><a class="primary-button" href="#english">打开词库</a></section>`;
  const answerable = queue.find((entry) => entry.item.kind !== 'sentence');
  return `<section class="section-card"><div class="section-heading"><div><p class="eyebrow">复习队列</p><h2>${queue.length} 项到期</h2></div></div>${queue.slice(0, 10).map((entry) => `<div class="review-row"><div><b>${escapeHtml(entry.item.kind === 'vocab' ? entry.item.word : entry.item.prompt)}</b><small>${subjectLabel(entry.item.subject)} · ${entry.card.state === State.New ? '新卡' : '待复习'}</small></div><span>${formatDate(entry.card.due)}</span></div>`).join('')}</section>${answerable ? `${renderQuestionCard(answerable, 'review')}${feedback && feedback.item?.kind !== 'sentence' ? renderFeedback(feedback) : ''}` : '<section class="section-card"><a class="primary-button" href="#cn2en">去练中译英句卡</a></section>'}`;
}

export function renderProgress(bank, store, now, readings = { items: [] }) {
  const stats = progressStats(bank, store, now);
  const subjectRows = Object.values(stats.bySubject).map((entry) => `<div class="stat-row"><span>${entry.label}</span><b>${entry.learned}/${entry.total}</b><span class="muted">${entry.due} 到期</span></div>`).join('');
  const bookRows = Object.values(stats.byBook).map((entry) => `<div class="stat-row"><span>${entry.label}</span><b>${entry.learned}/${entry.total}</b></div>`).join('');
  const readingRows = (readings?.items || []).map((reading) => {
    const total = (reading.focus?.words?.length || 0) + (reading.focus?.phrases?.length || 0) + (reading.questions?.length || 0);
    const prefix = `reading:${reading.id}:`;
    const stored = Object.keys(store?.cards || {}).filter((key) => key.startsWith(prefix)).length;
    const answered = (store?.log || []).filter((entry) => entry.key.startsWith(prefix)).length;
    const correct = (store?.log || []).filter((entry) => entry.key.startsWith(prefix) && entry.correct).length;
    return `<div class="reading-progress-card"><div><b>${escapeHtml(reading.title)}</b><span>${stored}/${total} 张精读卡已建</span></div><div class="reading-progress-metrics"><span>${answered} 次作答</span><span>${answered ? `${Math.round(correct / answered * 100)}%` : '—'} 正确</span><a href="#reading?id=${encodeURIComponent(reading.id)}">继续精读</a></div></div>`;
  }).join('');
  return `<section class="hero-card gradient-purple"><p class="eyebrow">进度 · S3</p><h2>${stats.learnedCards} / ${stats.totalCards}</h2><p class="muted light">已学习内容，连续 ${stats.streakDays} 天</p><div class="metric-row"><div><strong>${stats.todayAnswered}</strong><span>今日已答</span></div><div><strong>${stats.answerCount}</strong><span>累计作答</span></div><div><strong>${stats.accuracy == null ? '—' : `${Math.round(stats.accuracy * 100)}%`}</strong><span>正确率</span></div></div></section><section class="section-card"><div class="section-heading"><h3>精读进度</h3><a href="#reading">打开精读</a></div>${readingRows || '<p class="muted">打开精读样张后会在这里建立本地卡片。</p>'}</section><section class="section-card"><div class="section-heading"><h3>按科目</h3></div>${subjectRows || '<p class="muted">完成一题后这里会出现统计。</p>'}</section><section class="section-card"><div class="section-heading"><h3>按册</h3></div>${bookRows || '<p class="muted">暂无线下词册数据。</p>'}</section><section class="section-card"><div class="section-heading"><h3>复习入口</h3><a href="#review">打开复习队列</a></div><p class="muted">当前到期 ${stats.todayDue} 项，答过的句子、题卡和精读理解题会沿用 FSRS 间隔。</p></section>`;
}

export function renderSettings(store) {
  const buildSha = globalThis.__ECHO_BUILD_SHA__ || '开发构建';
  return `<section class="section-card"><p class="eyebrow">设置</p><h2>数据与迁移</h2><p class="muted">数据只保存在本机，可随时导出备份。导入会先校验，失败不会覆盖现有数据。</p><div class="settings-actions"><button class="primary-button" data-action="export">导出 JSON</button><label class="secondary-button">导入 JSON<input hidden type="file" accept="application/json" data-action="import-file" /></label><button class="danger-button" data-action="clear">清空本机数据</button></div><dl class="detail-list"><div><dt>存储版本</dt><dd>${escapeHtml(store.schemaVersion)}</dd></div><div><dt>已迁移来源</dt><dd>${store.migratedFrom.length ? store.migratedFrom.join('、') : '无'}</dd></div><div><dt>运行方式</dt><dd>本地优先 · 可离线</dd></div><div><dt>build SHA</dt><dd class="build-sha">${escapeHtml(buildSha)}</dd></div></dl></section>`;
}

export function renderWordPopover(word) {
  if (!word) return '';
  return `<div class="popover" role="dialog"><b>${escapeHtml(word.word)}</b><span>${escapeHtml(word.phonetic)} · ${escapeHtml(word.pos)}</span><p>${escapeHtml(word.meaningZh)}</p><small>${escapeHtml(word.example)}</small></div>`;
}

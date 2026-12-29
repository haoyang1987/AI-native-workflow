import { bookLabel, subjectLabel } from '../core/bank.mjs';
import { buildQueue, progressStats } from '../core/queue.mjs';
import { State } from '../core/scheduler.mjs';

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

function formatDuration(milliseconds) {
  if (!Number.isFinite(milliseconds) || milliseconds < 0) return '—';
  const totalMinutes = Math.round(milliseconds / 60000);
  if (totalMinutes < 60) return `${totalMinutes} 分钟`;
  const hours = Math.floor(totalMinutes / 60);
  const minutes = totalMinutes % 60;
  return minutes ? `${hours} 小时 ${minutes} 分钟` : `${hours} 小时`;
}

function logTimestamp(entry) {
  const candidate = [entry?.at, entry?.timestamp, entry?.answeredAt, entry?.createdAt, entry?.time, entry?.ts]
    .find((value) => value != null && value !== '');
  if (candidate == null) return null;
  const numeric = typeof candidate === 'number' ? candidate : Number(candidate);
  const parsed = Number.isFinite(numeric) ? numeric : Date.parse(String(candidate));
  if (!Number.isFinite(parsed)) return null;
  return parsed > 0 && parsed < 1e12 ? parsed * 1000 : parsed;
}

function sentenceCompletionStats(bank, store) {
  const sentences = (bank?.items || []).filter((item) => item.kind === 'sentence');
  const sentenceKeys = new Set(sentences.map((item) => `sentence:${item.id}`));
  const logs = (store?.log || []).filter((entry) => sentenceKeys.has(entry?.key));
  const latestByKey = new Map();
  for (const entry of logs) latestByKey.set(entry.key, entry);
  const timestamps = logs.map(logTimestamp).filter((value) => value != null);
  const correct = logs.filter((entry) => entry.correct === true).length;
  const accuracy = logs.length ? Math.round((correct / logs.length) * 100) : null;
  const duration = timestamps.length > 1
    ? formatDuration(Math.max(...timestamps) - Math.min(...timestamps))
    : '—';
  return {
    completed: latestByKey.size,
    total: sentences.length,
    duration,
    accuracy,
  };
}

export function renderShell(route, content, stats) {
  const nav = [
    ['today', '今天', '⌂'],
    ['practice', '练习', '✓'],
    ['english', '词库', '文'],
    ['comics', '漫画', '漫'],
    ['reading', '精读', '阅'],
    ['review', '复习', '↻'],
    ['progress', '进度', '▥'],
  ];
  return `
    <div class="app-shell">
      <header class="topbar">
        <div><p class="eyebrow">ECHO MERGE</p><h1>轻量复习工作台</h1></div>
        <a class="icon-button" href="#settings" aria-label="设置">⚙</a>
      </header>
      <main class="page" id="page-content">${content}</main>
      <nav class="bottom-nav site-nav" aria-label="主导航">
        ${nav.map(([key, label, icon]) => `<a class="nav-item ${route === key || (key === 'practice' && route === 'cn2en') || (key === 'comics' && route === 'comic-word') || (key === 'english' && route === 'topic') ? 'active' : ''}" href="#${key}"><span>${icon}</span><small>${label}</small></a>`).join('')}
      </nav>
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
      <a class="action-card" href="#comics"><span class="action-icon">漫</span><b>漫画学单词</b><small>按分册与页查看 390 张漫画场景</small></a>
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
      <div class="drill-entry-grid"><a class="drill-entry" href="#spell"><b>拼写练习</b><span>释义 + 音标 · 逐字母反馈</span><strong>→</strong></a><a class="drill-entry" href="#dictation"><b>听写练习</b><span>释义 + 发音 · 交卷判定</span><strong>→</strong></a></div>
    </section>
    ${first ? `${renderQuestionCard(first, 'practice')}${feedback && feedback.item?.kind !== 'sentence' ? renderFeedback(feedback) : ''}` : '<section class="empty-state">当前板块没有可练习内容。</section>'}`;
}

function drillWords(bank) {
  return (bank?.items || []).filter((item) => item.kind === 'vocab' && String(item.word || '').trim());
}

function drillItem(words, id) {
  return words.find((item) => item.id === id) || words[0] || null;
}

function normalizeSpelling(value) {
  return String(value || '').toLowerCase().replace(/[^a-z]/g, '');
}

function renderDrillProgress(done, total) {
  const safeTotal = Math.max(1, Number(total) || 1);
  const safeDone = Math.min(safeTotal, Math.max(0, Number(done) || 0));
  return `<div class="drill-progress" aria-label="练习进度"><div class="drill-progress-row"><span>本轮进度</span><b>${safeDone}/${safeTotal}</b></div><div class="drill-progress-track"><span style="width:${Math.round((safeDone / safeTotal) * 100)}%"></span></div></div>`;
}

function renderSpellSlots(item, draft, checked = false) {
  const answer = normalizeSpelling(item?.word);
  const typed = normalizeSpelling(draft);
  return `<div class="spell-slots" aria-label="逐字母反馈">${[...answer].map((letter, index) => {
    const value = typed[index] || '';
    const slotState = value ? (value === letter ? 'correct' : 'wrong') : 'empty';
    const finalState = checked && !value ? 'wrong' : slotState;
    return `<span class="spell-slot ${finalState}" aria-hidden="true">${escapeHtml(value)}</span>`;
  }).join('')}</div>`;
}

export function renderSpell(bank, progress = {}) {
  const words = drillWords(bank);
  const item = drillItem(words, progress.ids?.[progress.index || 0]);
  if (!item) return '<section class="empty-state"><h2>暂无拼写词卡</h2><p>当前词库没有可练习的词卡。</p></section>';
  const checked = Boolean(progress.checked);
  const correct = progress.lastResult?.correct === true;
  const done = Math.min(words.length, Number(progress.done) || 0);
  const hint = `${String(item.word).charAt(0).toLowerCase()} · ${String(item.word).length} 个字母`;
  return `<section class="drill-shell" data-view="spell" data-submit-state="${checked ? 'submitted' : 'before'}">
    <div class="drill-nav"><a class="secondary-button" href="#practice">← 练习</a><span class="drill-counter">拼写 · ${Math.min((progress.index || 0) + 1, words.length)}/${words.length}</span><button class="listen-button drill-audio" data-action="drill-speak" aria-label="播放发音">🔊 发音</button></div>
    <div class="drill-card"><p class="eyebrow">拼写练习</p><h1>根据提示写出单词</h1><p class="drill-phonetic">${escapeHtml(item.phonetic || '暂无音标')} · ${escapeHtml(item.pos || '')}</p><p class="drill-meaning">${escapeHtml(item.meaningZh || '')}</p><p class="drill-hint">首字母提示：<b>${escapeHtml(hint)}</b></p>${renderSpellSlots(item, progress.draft || '', checked)}
      <label class="drill-input-label" for="spell-input">输入拼写<input id="spell-input" class="drill-input" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="done" value="${escapeHtml(progress.draft || '')}" placeholder="输入英文" /></label>
      <div class="drill-actions"><button class="primary-button" data-action="spell-submit">${checked && correct ? '下一词 ↵' : checked ? '再试一次 ↵' : '提交 ↵'}</button><button class="secondary-button" data-action="drill-skip">跳过（Tab）</button></div>
      ${checked ? `<div class="drill-result ${correct ? 'success' : 'retry'}" aria-live="polite"><b>${correct ? '拼写正确，已写入复习队列' : '还差一点，已保留本词继续练习'}</b>${correct ? '' : '<span>逐字母反馈会在输入时更新。</span>'}</div>` : ''}
    </div>${renderDrillProgress(done, words.length)}<p class="drill-footnote">作答前不显示单词本身；Enter 提交，Tab 跳过。</p>
  </section>`;
}

export function renderDictation(bank, progress = {}) {
  const words = drillWords(bank);
  const queue = Array.isArray(progress.queue) ? progress.queue : words.map((item) => item.id);
  const item = drillItem(words, queue[0]);
  const completed = Array.isArray(progress.completed) ? progress.completed.length : 0;
  if (!item || !queue.length) return `<section class="drill-shell" data-view="dictation"><div class="drill-card drill-complete"><p class="eyebrow">听写练习</p><h1>本轮听写已完成</h1><p class="drill-meaning">所有词都已听写正确，结果已写入 Echo 复习队列。</p><a class="primary-button" href="#practice">返回练习</a></div>${renderDrillProgress(words.length, words.length)}</section>`;
  const checked = Boolean(progress.checked);
  const correct = progress.lastResult?.correct === true;
  return `<section class="drill-shell" data-view="dictation" data-submit-state="${checked ? 'submitted' : 'before'}">
    <div class="drill-nav"><a class="secondary-button" href="#practice">← 练习</a><span class="drill-counter">听写 · ${Math.min(completed + 1, words.length)}/${words.length}</span><button class="listen-button drill-audio" data-action="drill-speak" aria-label="播放发音">🔊 发音</button></div>
    <div class="drill-card"><p class="eyebrow">听写练习</p><h1>听发音，写出单词</h1><p class="drill-phonetic">${escapeHtml(item.phonetic || '暂无音标')} · ${escapeHtml(item.pos || '')}</p><p class="drill-meaning">${escapeHtml(item.meaningZh || '')}</p><label class="drill-input-label" for="dictation-input">输入完整拼写<input id="dictation-input" class="drill-input" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="done" value="${escapeHtml(progress.draft || '')}" placeholder="听发音后输入英文" /></label><div class="drill-actions"><button class="primary-button" data-action="dictation-submit">提交 ↵</button><button class="secondary-button" data-action="drill-skip">跳过（Tab）</button></div>${checked ? `<div class="drill-result ${correct ? 'success' : 'retry'}" aria-live="polite"><b>${correct ? '听写正确，进入下一词' : '未通过，已打乱回炉'}</b></div>` : ''}</div>${renderDrillProgress(completed, words.length)}<p class="drill-footnote">提交前只显示释义、音标和发音；Enter 提交，Tab 跳过。</p>
  </section>`;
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

function topicCategories(taxonomy) {
  return Array.isArray(taxonomy) ? taxonomy : (Array.isArray(taxonomy?.categories) ? taxonomy.categories : []);
}

function topicItems(words) {
  return Array.isArray(words) ? words : (Array.isArray(words?.items) ? words.items : []);
}

function topicCountMap(words) {
  const counts = new Map();
  for (const item of topicItems(words)) {
    for (const topic of Array.isArray(item.topics) ? item.topics : []) counts.set(topic, (counts.get(topic) || 0) + 1);
  }
  return counts;
}

function renderTopicTabs(taxonomy, words) {
  const counts = topicCountMap(words);
  return topicCategories(taxonomy).map((topic) => `<a class="topic-tab" href="#comics?topic=${encodeURIComponent(topic.id)}" aria-label="${escapeHtml(topic.name_zh)} ${counts.get(topic.id) || 0} 词，浏览漫画场景"><strong>${escapeHtml(topic.name_zh)}</strong><span>${counts.get(topic.id) || 0} 词 · 漫画场景 →</span></a>`).join('');
}

export function renderEnglish(bank, scenes = [], book = 'kaoyan', sceneId = null, taxonomy = [], topicWords = []) {
  const bookScenes = scenes.filter((scene) => scene.book === book);
  const scene = bookScenes.find((candidate) => candidate.sceneId === sceneId) || bookScenes[0] || null;
  const words = bank.items.filter((item) => item.kind === 'vocab' && item.book === book && (!scene || item.sceneId === scene.sceneId));
  const sceneImage = scene?.image || '';
  return `
    <section class="section-card vocab-page">
      <div class="section-heading"><div><p class="eyebrow">英语 · ${bookLabel(book)}</p><h2>${escapeHtml(scene?.title || '场景词卡')}</h2></div><span class="count-badge">${words.length} 词</span></div>
      <div class="topic-heading"><div><p class="eyebrow">主题浏览</p><h3>按阅读主题找词</h3></div><span class="muted">${topicItems(topicWords).length} 词 · 多主题分别计入</span></div>
      <nav class="topic-tabs" aria-label="主题页签">${renderTopicTabs(taxonomy, topicWords) || '<span class="muted">主题词库加载中…</span>'}</nav>
      <div class="book-switch"><a class="chip ${book === 'kaoyan' ? 'active' : ''}" href="#english?book=kaoyan">考研册</a><a class="chip ${book === 'mba' ? 'active' : ''}" href="#english?book=mba">MBA 册</a></div>
      <div class="scene-tabs">${bookScenes.map((candidate) => `<a class="chip ${candidate.sceneId === scene?.sceneId ? 'active' : ''}" href="#english?book=${candidate.book}&scene=${candidate.sceneId}">${escapeHtml(candidate.title)}</a>`).join('')}</div>
      ${scene ? `<div class="scene-board"><img src="${escapeHtml(sceneImage)}" alt="${escapeHtml(scene.title)}" />${words.map((word) => `<button class="hotspot vocab-bubble" style="left:${word.hotspot.x}%;top:${word.hotspot.y}%" title="点击发音：${escapeHtml(word.word)}" data-action="speak-word" data-word="${escapeHtml(word.id)}"><strong>${escapeHtml(word.word)}</strong><span>${escapeHtml(word.phonetic)}</span><em>${escapeHtml(word.meaningZh)}</em></button>`).join('')}</div>` : '<div class="empty-state"><div class="empty-icon">A</div><h2>暂无场景</h2><p>请先选择有词卡的册。</p></div>'}
      <p class="muted">每个气泡都显示英文、音标和中文；点击气泡会用浏览器 speechSynthesis 点读。</p>
      <a class="primary-button" href="#practice?mode=english">开始逐词练习（${bank.items.filter((item) => item.kind === 'vocab' && item.book === book).length} 词）</a>
    </section>`;
}

function comicPages(comics) {
  return Array.isArray(comics?.index?.items) ? comics.index.items : [];
}

function comicImage(item) {
  const source = item?.work_image || item?.image || '';
  const localPath = source.match(/(?:^|\/)comics_webp\/(.+)$/);
  return localPath ? `./comics_webp/${localPath[1]}` : source;
}

function comicMappings(word) {
  return [word, ...(Array.isArray(word.all_mappings) ? word.all_mappings : [])];
}

function comicPageKey(page) {
  return `${page.book_key}:${Number(page.page)}`;
}

function topicWordSet(words, topicId) {
  return new Set(topicItems(words)
    .filter((item) => item.kind === 'vocab' && Array.isArray(item.topics) && item.topics.includes(topicId))
    .map((item) => String(item.word || '').trim().toLowerCase()));
}

function comicWordsForPage(comics, page, topicWords = null) {
  return (Array.isArray(comics?.wordMap?.items) ? comics.wordMap.items : [])
    .filter((item) => topicWords
      ? topicWords.has(String(item.word || '').trim().toLowerCase()) && comicMappings(item).some((mapping) => comicPageKey(mapping) === comicPageKey(page))
      : item.book_key === page?.book_key && Number(item.page) === Number(page?.page));
}

function comicBookLabel(bookKey, pages) {
  return pages.find((item) => item.book_key === bookKey)?.book || bookKey;
}

export function renderComics(comics, bookKey = '', pageNumber = 0, topicId = '', words = [], taxonomy = []) {
  const allPages = comicPages(comics);
  const category = topicId ? topicCategories(taxonomy).find((item) => item.id === topicId) : null;
  if (topicId && !category) return '<section class="empty-state" data-view="topic-comic-empty"><h2>未找到该主题</h2><p>请返回词库，选择已有的阅读主题。</p><a class="secondary-button" href="#english">返回词库</a></section>';
  const themeWords = category ? topicWordSet(words, topicId) : null;
  const mappedPages = new Set((comics?.wordMap?.items || [])
    .filter((item) => themeWords?.has(String(item.word || '').trim().toLowerCase()))
    .flatMap((item) => comicMappings(item).map(comicPageKey)));
  const pages = category ? allPages.filter((item) => mappedPages.has(comicPageKey(item))) : allPages;
  if (category && !pages.length) return `<section class="empty-state" data-view="topic-comic-empty" data-topic="${escapeHtml(topicId)}"><p class="eyebrow">主题漫画</p><h2>${escapeHtml(category.name_zh)}</h2><p>该主题暂无已映射的漫画场景页。未可靠映射的词仍保留为 gap。</p><a class="secondary-button" href="#english">返回词库</a></section>`;
  if (!pages.length) return '<section class="empty-state"><h2>暂无漫画素材</h2><p>本地漫画索引未载入。</p></section>';
  const active = pages.find((item) => (!bookKey || item.book_key === bookKey) && (!pageNumber || Number(item.page) === pageNumber))
    || pages.find((item) => item.book_key === bookKey)
    || pages[0];
  const books = [...new Map(pages.map((item) => [item.book_key, item])).values()];
  const pageWords = comicWordsForPage(comics, active, themeWords);
  const counts = comics?.counts || {};
  const previous = pages[pages.indexOf(active) - 1];
  const next = pages[pages.indexOf(active) + 1];
  const pageHref = (item) => `#comics?${category ? `topic=${encodeURIComponent(topicId)}&` : ''}book=${encodeURIComponent(item.book_key)}&page=${item.page}`;
  const pager = `<div class="comic-pager" aria-label="漫画翻页"><a class="secondary-button ${previous ? '' : 'disabled'}" ${previous ? `href="${pageHref(previous)}"` : 'aria-disabled="true"'}>上一页</a><a class="secondary-button ${next ? '' : 'disabled'}" ${next ? `href="${pageHref(next)}"` : 'aria-disabled="true"'}>下一页</a></div>`;
  return `
    <section class="section-card comics-page" data-view="comic-entry" ${category ? `data-topic="${escapeHtml(topicId)}"` : ''} data-book="${escapeHtml(active.book_key)}" data-page="${active.page}">
      <div class="section-heading"><div><p class="eyebrow">${category ? '英语 · 主题漫画场景' : '英语 · 漫画学单词'}</p><h2>${category ? escapeHtml(category.name_zh) : '漫画入口'}</h2></div><span class="count-badge">${category ? pages.length : counts.pages_total || pages.length} 页</span></div>
      ${category ? `<div class="topic-comic-toolbar"><a class="secondary-button" href="#english">← 返回词库</a><span class="muted">本主题第 ${pages.indexOf(active) + 1} / ${pages.length} 页</span></div><p class="muted">${escapeHtml(category.desc || '')} 仅浏览该主题词条已映射的漫画页，未映射词保留为 gap。</p>` : `<p class="muted">S4d 已匹配 ${counts.words_mapped || 6468} / ${counts.words_total || 6983} 词；未匹配 ${counts.words_unmapped || 515} 词保留为 gap。按分册和页打开漫画场景，词卡只在打开答案后显示释义。</p>`}
      <div class="comic-book-switch">${books.map((item) => {
        const count = pages.filter((pageItem) => pageItem.book_key === item.book_key).length;
        return `<a class="chip ${active.book_key === item.book_key ? 'active' : ''}" href="${pageHref(pages.find((pageItem) => pageItem.book_key === item.book_key))}">${escapeHtml(item.book)} · ${count} 页</a>`;
      }).join('')}</div>
      <div class="comic-page-layout">
        <div class="comic-visual">
          ${category ? pager : ''}
          <img class="comic-scene-image" data-comic-scene-image src="${escapeHtml(comicImage(active))}" alt="${escapeHtml(active.book)} 第 ${active.page} 页 ${escapeHtml(active.scene_title)}" />
          ${category ? '' : pager}
        </div>
        <aside class="comic-meta-card">
          <p class="eyebrow">漫画场景页</p>
          <h3>${escapeHtml(active.scene_title || `第 ${active.page} 页`)}</h3>
          <p class="muted">${escapeHtml(active.book)} · 第 ${active.page} / ${allPages.filter((item) => item.book_key === active.book_key).length} 页${category ? ` · 本主题该分册 ${pages.filter((item) => item.book_key === active.book_key).length} 页` : ''}</p>
          <span class="chip">标题来源：${escapeHtml(active.title_source || 'S4d')}</span>
          <p class="muted">点击词卡查看单词与本页漫画；图片为本地工作副本，长边不超过 1600。</p>
          <div class="comic-word-chip-list">${pageWords.slice(0, 24).map((word) => `<a class="comic-word-chip" href="#comic-word?word=${encodeURIComponent(word.word)}">${escapeHtml(word.word)}</a>`).join('') || '<span class="muted">本页没有可展示的已匹配词。</span>'}</div>
        </aside>
      </div>
    </section>`;
}

export function renderTopicList(words = [], taxonomy = [], topicId = '') {
  const categories = topicCategories(taxonomy);
  const category = categories.find((item) => item.id === topicId) || categories[0];
  const activeId = category?.id || topicId;
  const items = topicItems(words).filter((item) => item.kind === 'vocab' && Array.isArray(item.topics) && item.topics.includes(activeId));
  if (!category) return '<section class="empty-state"><h2>暂无主题</h2><p>主题分类尚未载入。</p><a class="secondary-button" href="#english">返回词库</a></section>';
  return `<section class="section-card topic-list-page">
    <div class="topic-list-toolbar"><a class="secondary-button" href="#english">← 返回词库</a><span class="count-badge">${items.length} 词</span></div>
    <div class="section-heading"><div><p class="eyebrow">主题词列表</p><h2>${escapeHtml(category.name_zh)}</h2></div></div>
    <p class="muted">${escapeHtml(category.desc || '')} 一词多主题时会在每个对应页签中计入。</p>
    <div class="topic-word-list">${items.map((item) => `<a class="topic-word-row" href="#comic-word?word=${encodeURIComponent(item.id)}"><span class="topic-word-main"><b>${escapeHtml(item.word)}</b><small>${escapeHtml(item.phonetic || item.ipa || '')} · ${escapeHtml(item.meaningZh || '')}</small></span><span class="topic-word-action">漫画卡 →</span></a>`).join('')}</div>
  </section>`;
}

export function renderComicWord(bank, comics, query = '', answered = false, extraWords = []) {
  const vocab = [...new Map([...((bank?.items || [])), ...topicItems(extraWords)].filter((item) => item.kind === 'vocab').map((item) => [item.id, item])).values()];
  const raw = String(query || '').toLowerCase();
  const word = vocab.find((item) => item.id === query)
    || vocab.find((item) => String(item.word || '').toLowerCase() === raw)
    || vocab[0];
  if (!word) return '<section class="empty-state"><h2>暂无词卡</h2><p>当前词库没有可接入漫画的词卡。</p></section>';
  const mapped = (comics?.wordMap?.items || []).find((item) => String(item.word || '').toLowerCase() === String(word.word || '').toLowerCase());
  const page = mapped ? comicPages(comics).find((item) => item.book_key === mapped.book_key && Number(item.page) === Number(mapped.page)) : null;
  if (!mapped || !page) {
    return `<section class="section-card comic-wordcard" data-state="before"><p class="eyebrow">漫画单词卡</p><h2>${escapeHtml(word.word)}</h2><p class="muted">S4d 未找到可靠漫画页映射，保留为 gap，不硬配。</p><a class="secondary-button" href="#comics">返回漫画入口</a></section>`;
  }
  const answerPanel = answered
    ? `<div class="answer-panel"><p>${escapeHtml(word.meaningZh)}</p><p class="muted">${escapeHtml(word.example || '')}</p></div>`
    : '<div class="answer-panel" aria-hidden="true"></div>';
  return `
    <section class="section-card comic-wordcard" data-state="${answered ? 'answered' : 'before'}" data-word="${escapeHtml(word.word)}">
      <div class="section-heading"><div><p class="eyebrow">漫画单词卡 · ${escapeHtml(page.book)}</p><h2>${escapeHtml(word.word)}</h2></div><span class="count-badge">第 ${page.page} 页</span></div>
      <p class="phonetic comic-word-phonetic">${escapeHtml(word.phonetic || '')} · ${escapeHtml(word.pos || '')}</p>
      <div class="comic-word-image-wrap"><img class="comic-word-image" data-comic-word-image src="${escapeHtml(comicImage(page))}" alt="${escapeHtml(page.book)} ${page.page} ${escapeHtml(page.scene_title)}" /></div>
      <div class="comic-word-context"><span class="chip">${escapeHtml(page.scene_title || '漫画场景')}</span><span class="chip">${escapeHtml(mapped.unit || 'S4d')}</span><span class="chip">${escapeHtml(word.word)} · 漫画页 ${page.page}</span></div>
      <p class="muted comic-before-note">作答前只看词形、音标和漫画线索；点击按钮后才展开内容。</p>
      <div class="comic-word-actions"><button class="primary-button" data-action="reveal-comic-answer">${answered ? '答案已展开' : '显示答案并作答'}</button><a class="secondary-button" href="#comics?book=${encodeURIComponent(page.book_key)}&page=${page.page}">打开漫画场景页</a></div>
      ${answerPanel}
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
  if (!first) return '<section class="section-card"><p class="eyebrow">中译英 · 本轮练习</p><h2>当前句包已完成</h2><p class="muted">完成统计已单独整理，打开完成页查看句子数、用时和准确率。</p><a class="primary-button" href="#complete">查看完成页</a></section>';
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

export function renderComplete(bank, store) {
  const stats = sentenceCompletionStats(bank, store);
  const accuracy = stats.accuracy == null ? '—' : `${stats.accuracy}%`;
  return `<section class="hero-card gradient-purple completion-view" data-view="pack_complete">
    <p class="eyebrow">中译英 · 句包完成</p>
    <h2>这一课，收得很稳</h2>
    <p class="muted light">本轮句包已经完成，下面是这次练习留下的真实记录。</p>
    <div class="metric-row">
      <div><strong>${stats.completed}/${stats.total}</strong><span>完成句子数</span></div>
      <div><strong>${stats.duration}</strong><span>用时</span></div>
      <div><strong>${accuracy}</strong><span>准确率</span></div>
    </div>
  </section>
  <section class="section-card">
    <div class="section-heading"><div><p class="eyebrow">下一步</p><h2>继续保持节奏</h2></div></div>
    <p class="muted">下一课从场景词卡开始，完成后会继续沿用本地复习队列。</p>
    <div class="sentence-actions"><a class="primary-button" href="#practice?mode=english">继续下一课</a><a class="secondary-button" href="#progress">查看学习进度</a></div>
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
  return `<section class="hero-card gradient-purple"><p class="eyebrow">进度</p><h2>${stats.learnedCards} / ${stats.totalCards}</h2><p class="muted light">已学习内容，连续 ${stats.streakDays} 天</p><div class="metric-row"><div><strong>${stats.todayAnswered}</strong><span>今日已答</span></div><div><strong>${stats.answerCount}</strong><span>累计作答</span></div><div><strong>${stats.accuracy == null ? '—' : `${Math.round(stats.accuracy * 100)}%`}</strong><span>正确率</span></div></div></section><section class="section-card"><div class="section-heading"><h3>精读进度</h3><a href="#reading">打开精读</a></div>${readingRows || '<p class="muted">打开精读样张后会在这里建立本地卡片。</p>'}</section><section class="section-card"><div class="section-heading"><h3>按科目</h3></div>${subjectRows || '<p class="muted">完成一题后这里会出现统计。</p>'}</section><section class="section-card"><div class="section-heading"><h3>按册</h3></div>${bookRows || '<p class="muted">暂无线下词册数据。</p>'}</section><section class="section-card"><div class="section-heading"><h3>复习入口</h3><a href="#review">打开复习队列</a></div><p class="muted">当前到期 ${stats.todayDue} 项，答过的句子、题卡和精读理解题会沿用 FSRS 间隔。</p></section>`;
}

export function renderSettings(store) {
  const buildSha = globalThis.__ECHO_BUILD_SHA__ || '开发构建';
  return `<section class="section-card"><p class="eyebrow">设置</p><h2>数据与迁移</h2><p class="muted">数据只保存在本机，可随时导出备份。导入会先校验，失败不会覆盖现有数据。</p><div class="settings-actions"><button class="primary-button" data-action="export">导出 JSON</button><label class="secondary-button">导入 JSON<input hidden type="file" accept="application/json" data-action="import-file" /></label><button class="danger-button" data-action="clear">清空本机数据</button></div><dl class="detail-list"><div><dt>存储版本</dt><dd>${escapeHtml(store.schemaVersion)}</dd></div><div><dt>已迁移来源</dt><dd>${store.migratedFrom.length ? store.migratedFrom.join('、') : '无'}</dd></div><div><dt>运行方式</dt><dd>本地优先 · 可离线</dd></div><div><dt>build SHA</dt><dd class="build-sha">${escapeHtml(buildSha)}</dd></div></dl></section>`;
}

export function renderWordPopover(word) {
  if (!word) return '';
  return `<div class="popover" role="dialog"><b>${escapeHtml(word.word)}</b><span>${escapeHtml(word.phonetic)} · ${escapeHtml(word.pos)}</span><p>${escapeHtml(word.meaningZh)}</p><small>${escapeHtml(word.example)}</small></div>`;
}

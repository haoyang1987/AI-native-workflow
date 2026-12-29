import {
  createMemoryStorage,
  exportStore,
  importStore,
  loadStore,
  saveStore,
  clearStore,
} from './core/storage.mjs';
import {
  answerItem,
  ensureCard,
  progressStats,
} from './core/queue.mjs';
import {
  renderEnglish,
  renderComplete,
  renderComicWord,
  renderComics,
  renderPractice,
  renderSpell,
  renderDictation,
  renderReading,
  renderSentence,
  renderProgress,
  renderReview,
  renderSettings,
  renderShell,
  renderToday,
  renderWordPopover,
  renderTopicList,
} from './views/render.mjs';

const storage = typeof globalThis.localStorage === 'undefined'
  ? createMemoryStorage()
  : globalThis.localStorage;

const state = {
  bank: { items: [] },
  scenes: [],
  readings: { schemaVersion: '2.0', items: [] },
  comics: { index: { items: [] }, wordMap: { items: [] }, nav: {}, counts: {} },
  topicWords: { items: [] },
  topicTaxonomy: { categories: [] },
  store: loadStore(storage),
  wordPopover: null,
  feedback: null,
  readingAnswers: {},
  comicAnswer: false,
  spell: null,
  dictation: null,
};

const root = document.querySelector('#app');

function parseHash() {
  const raw = window.location.hash.replace(/^#\/?/, '') || 'today';
  const [path, query = ''] = raw.split('?');
  return { route: path || 'today', params: new URLSearchParams(query) };
}

async function loadJson(url, fallback) {
  try {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return await response.json();
  } catch {
    return fallback;
  }
}

const SCENE_FILES = [
  './content/scenes/interview_v3.json',
  './content/scenes/study_v3.json',
  './content/scenes/meeting_v3.json',
];

const READING_FILE = './content/readings.s3.json';
const COMICS_FILE = './content/comics_s4d.json';
const TOPIC_WORDS_FILE = './content/s4c_words.json';
const TOPIC_TAXONOMY_FILE = './content/s4c_topics_taxonomy.json';

function readingItems() {
  return Array.isArray(state.readings?.items) ? state.readings.items : [];
}

function readingCardKey(readingId, kind, itemId) {
  return `reading:${readingId}:${kind}:${itemId}`;
}

function ensureReadingCards(reading) {
  if (!reading) return;
  let changed = false;
  const now = currentNow();
  const targets = [
    ...(reading.focus?.words || []).map((item) => ['word', item.id]),
    ...(reading.focus?.phrases || []).map((item) => ['phrase', item.id]),
    ...(reading.questions || []).map((item) => ['question', item.id]),
  ];
  for (const [kind, itemId] of targets) {
    const key = readingCardKey(reading.id, kind, itemId);
    if (!state.store.cards[key]) {
      ensureCard(state.store, key, now);
      changed = true;
    }
  }
  if (changed) saveStore(storage, state.store);
}

async function loadContent() {
  if (globalThis.__ECHO_SINGLE__) {
    state.bank = globalThis.__ECHO_BANK__ || { items: [] };
    state.scenes = globalThis.__ECHO_SCENES__ || [];
    state.readings = globalThis.__ECHO_READINGS__ || { schemaVersion: '2.0', items: [] };
    state.comics = globalThis.__ECHO_COMICS__ || state.comics;
    state.topicWords = globalThis.__ECHO_TOPIC_WORDS__ || state.topicWords;
    state.topicTaxonomy = globalThis.__ECHO_TOPIC_TAXONOMY__ || state.topicTaxonomy;
    render();
    return;
  }
  state.bank = await loadJson('./content/bank.v2.json', globalThis.__ECHO_BANK__ || { items: [] });
  state.scenes = (await Promise.all(SCENE_FILES.map((file) => loadJson(file, null)))).filter(Boolean);
  state.readings = await loadJson(READING_FILE, { schemaVersion: '2.0', items: [] });
  state.comics = await loadJson(COMICS_FILE, state.comics);
  [state.topicWords, state.topicTaxonomy] = await Promise.all([
    loadJson(TOPIC_WORDS_FILE, { items: [] }),
    loadJson(TOPIC_TAXONOMY_FILE, { categories: [] }),
  ]);
  render();
}

function setRoute(route) {
  window.location.hash = route.startsWith('#') ? route : `#${route}`;
}

function currentNow() {
  return Date.now();
}

function vocabItems() {
  return (state.bank?.items || []).filter((item) => item.kind === 'vocab' && String(item.word || '').trim());
}

function syncDrillState() {
  const words = vocabItems();
  const ids = words.map((item) => item.id);
  const signature = ids.join('|');
  if (!state.spell || state.spell.signature !== signature) {
    state.spell = { signature, ids, index: 0, draft: '', checked: false, done: 0, lastResult: null };
  }
  if (!state.dictation || state.dictation.signature !== signature) {
    state.dictation = { signature, ids, queue: [...ids], completed: [], draft: '', checked: false, lastResult: null, wrong: 0 };
  }
}

function render() {
  if (!root) return;
  syncDrillState();
  const { route, params } = parseHash();
  const reading = readingItems().find((item) => item.id === (params.get('id') || readingItems()[0]?.id));
  if (route === 'reading') ensureReadingCards(reading);
  const stats = progressStats(state.bank, state.store, currentNow());
  let content;
  switch (route) {
    case 'practice':
      content = renderPractice(state.bank, state.store, currentNow(), params.get('mode') || 'mixed', state.feedback);
      break;
    case 'spell':
      content = renderSpell(state.bank, state.spell);
      break;
    case 'dictation':
      content = renderDictation(state.bank, state.dictation);
      break;
    case 'english':
      content = renderEnglish(state.bank, state.scenes, params.get('book') || 'kaoyan', params.get('scene'), state.topicTaxonomy, state.topicWords);
      break;
    case 'topic':
      content = renderTopicList(state.topicWords, state.topicTaxonomy, params.get('topic') || '');
      break;
    case 'comics':
      content = renderComics(state.comics, params.get('book') || '', Number(params.get('page') || 0), params.get('topic') || '', state.topicWords, state.topicTaxonomy);
      break;
    case 'comic-word':
      content = renderComicWord(state.bank, state.comics, params.get('word') || '', state.comicAnswer, state.topicWords);
      break;
    case 'reading':
      content = renderReading(state.readings, state.store, state.readingAnswers, params.get('id'));
      break;
    case 'cn2en':
      content = renderSentence(state.bank, state.store, currentNow(), state.feedback);
      break;
    case 'complete':
    case 'pack_complete':
      content = renderComplete(state.bank, state.store);
      break;
    case 'review':
      content = renderReview(state.bank, state.store, currentNow(), state.feedback);
      break;
    case 'progress':
      content = renderProgress(state.bank, state.store, currentNow(), state.readings);
      break;
    case 'settings':
      content = renderSettings(state.store);
      break;
    case 'math':
      content = renderPractice(state.bank, state.store, currentNow(), 'math');
      break;
    case 'logic':
      content = renderPractice(state.bank, state.store, currentNow(), 'logic');
      break;
    case 'today':
    default:
      content = renderToday(stats);
      break;
  }
  root.innerHTML = renderShell(route, `${content}${state.wordPopover ? renderWordPopover(state.wordPopover) : ''}`, stats);
}

function download(text, filename) {
  const blob = new Blob([text], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  link.click();
  URL.revokeObjectURL(url);
}

function speakText(text) {
  if (typeof globalThis.speechSynthesis === 'undefined' || !text) return;
  globalThis.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = 'en-US';
  utterance.rate = 0.9;
  globalThis.speechSynthesis.speak(utterance);
}

async function handleImport(file) {
  if (!file) return;
  try {
    const text = await file.text();
    const next = importStore(storage, text);
    state.store = next;
    window.alert('导入成功');
    render();
  } catch (error) {
    window.alert(`导入失败：${error.message}`);
  }
}

document.addEventListener('click', (event) => {
  const actionTarget = event.target.closest('[data-action]');
  if (!actionTarget) return;
  const action = actionTarget.dataset.action;
  if (action === 'drill-speak') {
    const currentId = window.location.hash.startsWith('#dictation') ? state.dictation?.queue?.[0] : state.spell?.ids?.[state.spell?.index || 0];
    const item = vocabItems().find((candidate) => candidate.id === currentId);
    if (item) speakText(item.word);
  } else if (action === 'drill-skip') {
    const route = parseHash().route;
    if (route === 'spell' && state.spell?.ids?.length) {
      state.spell.index = (state.spell.index + 1) % state.spell.ids.length;
      state.spell.draft = ''; state.spell.checked = false; state.spell.lastResult = null;
    } else if (route === 'dictation' && state.dictation?.queue?.length > 1) {
      state.dictation.queue.push(state.dictation.queue.shift());
      state.dictation.draft = ''; state.dictation.checked = false; state.dictation.lastResult = null;
    }
    render();
  } else if (action === 'spell-submit') {
    const words = vocabItems();
    const item = words.find((candidate) => candidate.id === state.spell?.ids?.[state.spell?.index || 0]);
    const input = document.querySelector('#spell-input');
    if (!item || !input || !state.spell) return;
    if (state.spell.checked && state.spell.lastResult?.correct) {
      state.spell.index = (state.spell.index + 1) % Math.max(1, state.spell.ids.length);
      state.spell.done = Math.min(state.spell.ids.length, (state.spell.done || 0) + 1);
      state.spell.draft = ''; state.spell.checked = false; state.spell.lastResult = null;
      render(); return;
    }
    if (state.spell.checked) {
      state.spell.draft = ''; state.spell.checked = false; state.spell.lastResult = null;
      render(); return;
    }
    const correct = normalizeDrillInput(input.value) === normalizeDrillInput(item.word);
    const result = answerItem(state.store, `vocab:${item.id}`, correct, currentNow(), { enable_fuzz: true });
    state.spell.draft = input.value; state.spell.checked = true; state.spell.lastResult = { correct, card: result.card };
    saveStore(storage, state.store); render();
  } else if (action === 'dictation-submit') {
    const item = vocabItems().find((candidate) => candidate.id === state.dictation?.queue?.[0]);
    const input = document.querySelector('#dictation-input');
    if (!item || !input || !state.dictation) return;
    const correct = normalizeDrillInput(input.value) === normalizeDrillInput(item.word);
    const result = answerItem(state.store, `vocab:${item.id}`, correct, currentNow(), { enable_fuzz: true });
    state.dictation.queue.shift();
    if (correct) state.dictation.completed.push(item.id);
    else { state.dictation.queue.push(item.id); state.dictation.wrong += 1; }
    state.dictation.draft = ''; state.dictation.checked = true; state.dictation.lastResult = { correct, card: result.card };
    saveStore(storage, state.store); render();
  } else if (action === 'answer') {
    const key = actionTarget.dataset.key;
    const correct = actionTarget.dataset.correct === 'true';
    const result = answerItem(state.store, key, correct, currentNow(), { enable_fuzz: true });
    state.feedback = { ...result, correct, item: state.bank.items.find((item) => `${item.kind}:${item.id}` === key) };
    saveStore(storage, state.store);
    actionTarget.closest('.question-card')?.querySelectorAll('button[data-action="answer"]').forEach((button) => {
      button.disabled = true;
      if (button === actionTarget) button.classList.add(correct ? 'correct' : 'wrong');
    });
    setTimeout(render, 220);
  } else if (action === 'sentence-check') {
    const item = state.bank.items.find((candidate) => candidate.id === actionTarget.dataset.item);
    const input = document.querySelector('#sentence-input');
    if (!item || !input) return;
    const normalize = (value) => String(value || '')
      .toLowerCase()
      .replace(/[’']/g, "'")
      .replace(/[^a-z0-9]+/g, ' ')
      .trim();
    const correct = normalize(input.value) === normalize(item.answer);
    const result = answerItem(state.store, `sentence:${item.id}`, correct, currentNow(), { enable_fuzz: true });
    state.feedback = { ...result, correct, item, input: input.value };
    saveStore(storage, state.store);
    render();
  } else if (action === 'sentence-next') {
    state.feedback = null;
    render();
  } else if (action === 'speak-word') {
    const word = state.bank.items.find((item) => item.id === actionTarget.dataset.word);
    if (!word) return;
    speakText(word.word);
    state.wordPopover = word;
    render();
  } else if (action === 'speak-sentence') {
    const item = state.bank.items.find((candidate) => candidate.id === actionTarget.dataset.item);
    if (!item) return;
    speakText(item.answer);
  } else if (action === 'reading-speak') {
    speakText(actionTarget.dataset.text || '');
  } else if (action === 'reading-answer') {
    const readingId = actionTarget.dataset.reading;
    const questionId = actionTarget.dataset.question;
    const reading = readingItems().find((item) => item.id === readingId);
    const question = reading?.questions?.find((item) => item.id === questionId);
    if (!reading || !question) return;
    const correct = actionTarget.dataset.correct === 'true';
    const key = readingCardKey(reading.id, 'question', question.id);
    const result = answerItem(state.store, key, correct, currentNow(), { enable_fuzz: true });
    state.readingAnswers[`${reading.id}:${question.id}`] = {
      correct,
      selectedIndex: Number(actionTarget.dataset.index),
      result,
    };
    saveStore(storage, state.store);
    render();
  } else if (action === 'show-word') {
    state.wordPopover = state.bank.items.find((item) => item.id === actionTarget.dataset.word) || null;
    render();
  } else if (action === 'reveal-comic-answer') {
    state.comicAnswer = true;
    render();
  } else if (action === 'export') {
    download(exportStore(state.store), `echo-merge-${new Date().toISOString().slice(0, 10)}.json`);
  } else if (action === 'clear') {
    if (window.confirm('确认清空本机复习数据吗？')) {
      clearStore(storage);
      state.store = loadStore(storage);
      render();
    }
  }
});

document.addEventListener('change', (event) => {
  if (event.target.matches('[data-action="import-file"]')) handleImport(event.target.files?.[0]);
});

function normalizeDrillInput(value) {
  return String(value || '').toLowerCase().replace(/[^a-z]/g, '');
}

document.addEventListener('input', (event) => {
  if (event.target.id === 'spell-input' && state.spell) {
    state.spell.draft = event.target.value;
    document.querySelectorAll('.spell-slot').forEach((slot, index) => {
      const answer = normalizeDrillInput(vocabItems().find((item) => item.id === state.spell.ids[state.spell.index])?.word || '');
      const typed = normalizeDrillInput(state.spell.draft);
      const value = typed[index] || '';
      slot.textContent = value;
      slot.className = `spell-slot ${value ? (value === answer[index] ? 'correct' : 'wrong') : 'empty'}`;
    });
  } else if (event.target.id === 'dictation-input' && state.dictation) {
    state.dictation.draft = event.target.value;
  }
});

document.addEventListener('keydown', (event) => {
  const route = parseHash().route;
  if (!['spell', 'dictation'].includes(route)) return;
  if (event.key === 'Enter') {
    event.preventDefault();
    document.querySelector(`[data-action="${route === 'spell' ? 'spell-submit' : 'dictation-submit'}"]`)?.click();
  } else if (event.key === 'Tab') {
    event.preventDefault();
    document.querySelector('[data-action="drill-skip"]')?.click();
  }
});

window.addEventListener('hashchange', () => {
  state.wordPopover = null;
  state.feedback = null;
  state.readingAnswers = {};
  state.comicAnswer = false;
  if (!parseHash().route.startsWith('spell')) state.spell = null;
  if (!parseHash().route.startsWith('dictation')) state.dictation = null;
  render();
  if (parseHash().route === 'comics' && parseHash().params.get('topic')) window.scrollTo(0, 0);
});

render();
loadContent();

if (location.protocol === 'http:' || location.protocol === 'https:') {
  navigator.serviceWorker?.register('./sw.js').catch(() => {});
}

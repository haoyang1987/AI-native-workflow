import {
  itemKey,
  subjectLabel,
  bookLabel,
} from './bank.mjs';
import {
  isDue,
  newCard,
  ratingForAnswer,
  review,
  State,
} from './scheduler.mjs';
import { createEmptyStore, assertValidStore } from './storage.mjs';

const DAY = 86400000;

function ensureStore(store) {
  const target = store || createEmptyStore();
  target.schemaVersion ||= '1.0';
  target.cards ||= {};
  target.log ||= [];
  target.settings ||= {};
  target.migratedFrom ||= [];
  return target;
}

export function keyFor(item) {
  return itemKey(item);
}

export function ensureCard(store, key, now = Date.now()) {
  const target = ensureStore(store);
  if (!target.cards[key]) target.cards[key] = newCard(now);
  return target.cards[key];
}

function itemFromKey(bank, key) {
  return bank?.items?.find((item) => itemKey(item) === key);
}

/** 生成混合队列：到期项优先，同一时间再按题库顺序。 */
export function buildQueue(bank, store, now = Date.now(), { dueOnly = false } = {}) {
  const target = ensureStore(store);
  const items = Array.isArray(bank?.items) ? bank.items : [];
  return items
    .map((item, index) => {
      const key = itemKey(item);
      const card = target.cards[key] || newCard(now);
      return {
        key,
        item,
        card,
        due: isDue(card, now),
        index,
      };
    })
    .filter((entry) => !dueOnly || entry.due)
    .sort((a, b) => Number(b.due) - Number(a.due) || a.card.due - b.card.due || a.index - b.index);
}

export const getQueue = buildQueue;
export const getDueQueue = (bank, store, now = Date.now()) => buildQueue(bank, store, now, { dueOnly: true });
export const getReviewQueue = getDueQueue;

/** 回答一题，写入统一卡片和日志；默认就地更新并返回摘要。 */
export function answerItem(store, itemOrKey, correct, now = Date.now(), options = {}) {
  const target = ensureStore(store);
  const key = keyFor(itemOrKey);
  const before = ensureCard(target, key, now);
  const rating = options.rating ?? ratingForAnswer(Boolean(correct));
  const after = review(before, rating, now, { enable_fuzz: options.enable_fuzz ?? false });
  target.cards[key] = after;
  const entry = {
    key,
    rating: Number(rating),
    correct: Boolean(correct),
    at: now instanceof Date ? now.getTime() : Number(now),
  };
  if (options.subject) entry.subject = options.subject;
  target.log.push(entry);
  return { store: target, key, card: after, logEntry: entry };
}

export const recordAnswer = answerItem;
export const reviewItem = answerItem;
export const answerQuestion = answerItem;

export function dueCount(bank, store, now = Date.now()) {
  return getDueQueue(bank, store, now).length;
}

function localDate(ms, timeZone = 'Asia/Shanghai') {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone,
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).format(new Date(ms));
}

function countStreak(log, now, timeZone) {
  const days = new Set(log.map((entry) => localDate(entry.at, timeZone)));
  let cursor = new Date(now);
  let streak = 0;
  while (days.has(localDate(cursor.getTime(), timeZone))) {
    streak += 1;
    cursor = new Date(cursor.getTime() - DAY);
  }
  return streak;
}

/** 进度统计纯函数，日期边界按 Asia/Shanghai。 */
export function progressStats(bank, store, now = Date.now(), timeZone = 'Asia/Shanghai') {
  const target = ensureStore(store);
  const items = Array.isArray(bank?.items) ? bank.items : [];
  const today = localDate(now instanceof Date ? now.getTime() : now, timeZone);
  const todayLog = target.log.filter((entry) => localDate(entry.at, timeZone) === today);
  const cards = items.map((item) => ({ item, key: itemKey(item), card: target.cards[itemKey(item)] }));
  const learned = cards.filter(({ card }) => card && card.state !== State.New);
  const bySubject = {};
  const byBook = {};
  for (const { item, card } of cards) {
    const subject = item.subject;
    bySubject[subject] ||= { total: 0, learned: 0, due: 0, label: subjectLabel(subject) };
    bySubject[subject].total += 1;
    if (card && card.state !== State.New) bySubject[subject].learned += 1;
    if (isDue(card || newCard(now), now)) bySubject[subject].due += 1;
    if (item.book) {
      byBook[item.book] ||= { total: 0, learned: 0, label: bookLabel(item.book) };
      byBook[item.book].total += 1;
      if (card && card.state !== State.New) byBook[item.book].learned += 1;
    }
  }
  const correct = target.log.filter((entry) => entry.correct).length;
  return {
    todayAnswered: todayLog.length,
    todayDue: cards.filter(({ card }) => isDue(card || newCard(now), now)).length,
    totalCards: items.length,
    storedCards: Object.keys(target.cards).length,
    learnedCards: learned.length,
    accuracy: target.log.length ? correct / target.log.length : null,
    correctCount: correct,
    answerCount: target.log.length,
    streakDays: countStreak(target.log, now instanceof Date ? now.getTime() : now, timeZone),
    bySubject,
    byBook,
  };
}

export const getProgressStats = progressStats;
export const statsForProgress = progressStats;
export { itemFromKey };

/** 将队列状态校验后返回，供设置页导出前使用。 */
export function validateQueueStore(store) {
  return assertValidStore(ensureStore(store));
}

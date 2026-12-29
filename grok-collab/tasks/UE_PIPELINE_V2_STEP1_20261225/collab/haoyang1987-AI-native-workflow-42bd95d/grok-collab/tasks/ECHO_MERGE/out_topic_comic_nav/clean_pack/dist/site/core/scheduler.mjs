/*
 * Echo Merge 的 ts-fsrs 5.3.1 适配层。
 * vendor 文件保持上游 MIT 版本；这里仅负责 Echo 的毫秒时间戳存储形状。
 */

import {
  createEmptyCard,
  fsrs,
  generatorParameters,
  Rating,
  State,
} from '../vendor/ts-fsrs-5.3.1.mjs';

const fuzzParameters = generatorParameters({ enable_fuzz: true });
const deterministicParameters = generatorParameters({ enable_fuzz: false });
const scheduler = fsrs(fuzzParameters);
const deterministicScheduler = fsrs(deterministicParameters);

const STATES = new Set([State.New, State.Learning, State.Review, State.Relearning]);
const RATINGS = new Set([Rating.Again, Rating.Hard, Rating.Good, Rating.Easy]);

function asDate(value, fallback = Date.now()) {
  if (value instanceof Date && !Number.isNaN(value.getTime())) return value;
  if (typeof value === 'number' || typeof value === 'string') {
    const date = new Date(value);
    if (!Number.isNaN(date.getTime())) return date;
  }
  return new Date(fallback);
}

function numeric(value, fallback = 0) {
  return typeof value === 'number' && Number.isFinite(value) ? value : fallback;
}

/** 将 ts-fsrs Card 转为 Echo 与 Dexie 共用的毫秒存储形状。 */
export function toData(card, fallbackNow = Date.now()) {
  if (!card || typeof card !== 'object') throw new TypeError('card 必须是对象');
  const data = {
    due: asDate(card.due, fallbackNow).getTime(),
    stability: numeric(card.stability),
    difficulty: numeric(card.difficulty),
    elapsed_days: numeric(card.elapsed_days),
    scheduled_days: numeric(card.scheduled_days),
    reps: Math.max(0, Math.trunc(numeric(card.reps))),
    lapses: Math.max(0, Math.trunc(numeric(card.lapses))),
    state: STATES.has(card.state) ? card.state : State.New,
    last_review: card.last_review == null
      ? fallbackNow
      : asDate(card.last_review, fallbackNow).getTime(),
  };
  if (card.learning_steps !== undefined) {
    data.learning_steps = Math.max(0, Math.trunc(numeric(card.learning_steps)));
  }
  return data;
}

/** 将 Echo 的毫秒存储形状恢复成 ts-fsrs Card。 */
export function fromData(data) {
  if (!data || typeof data !== 'object') throw new TypeError('卡片数据必须是对象');
  const state = Number(data.state);
  if (!STATES.has(state)) throw new RangeError('卡片 state 无效');
  return {
    due: asDate(data.due),
    stability: numeric(data.stability),
    difficulty: numeric(data.difficulty),
    elapsed_days: numeric(data.elapsed_days),
    scheduled_days: numeric(data.scheduled_days),
    reps: Math.max(0, Math.trunc(numeric(data.reps))),
    lapses: Math.max(0, Math.trunc(numeric(data.lapses))),
    learning_steps: data.learning_steps === undefined
      ? 0
      : Math.max(0, Math.trunc(numeric(data.learning_steps))),
    state,
    last_review: data.last_review == null ? undefined : asDate(data.last_review),
  };
}

/** 创建一张新卡，返回可直接 JSON.stringify 的数据。 */
export function newCard(now = Date.now()) {
  const date = asDate(now);
  return toData(createEmptyCard(date), date.getTime());
}

function normalizeRating(rating) {
  if (typeof rating === 'string') {
    const name = rating.charAt(0).toUpperCase() + rating.slice(1).toLowerCase();
    if (name !== 'Manual' && name in Rating) return Rating[name];
  }
  const value = Number(rating);
  if (!RATINGS.has(value)) throw new RangeError('评分必须是 Again、Hard、Good 或 Easy');
  return value;
}

/** 复习一张卡并返回更新后的存储数据。 */
export function review(card, rating, now = Date.now(), options = {}) {
  const date = asDate(now);
  const numericRating = normalizeRating(rating);
  const source = card && card.due instanceof Date ? card : fromData(card || newCard(date));
  const engine = options.enable_fuzz === false ? deterministicScheduler : scheduler;
  const preview = engine.repeat(source, date);
  const next = preview[numericRating];
  if (!next || !next.card) throw new Error('FSRS 未返回该评分的卡片');
  return toData(next.card, date.getTime());
}

/** 返回卡片在指定时刻是否到期。 */
export function isDue(card, now = Date.now()) {
  if (!card || typeof card !== 'object') return false;
  const due = card.due instanceof Date
    ? card.due.getTime()
    : numeric(card.due, Number.POSITIVE_INFINITY);
  return due <= asDate(now).getTime();
}

/** 三选一/选择题的统一评分：答对 Good，答错 Again。 */
export function ratingForAnswer(correct) {
  return correct ? Rating.Good : Rating.Again;
}

// 与 Echo 代码中的命名保持兼容，阶段二可直接替换调用方。
export const cardToData = toData;
export const dataToCard = fromData;

export {
  Rating,
  State,
  scheduler,
  deterministicScheduler,
  fuzzParameters,
  deterministicParameters,
};

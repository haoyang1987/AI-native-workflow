import assert from 'node:assert/strict';
import test from 'node:test';
import {
  createEmptyCard,
  Rating as VendorRating,
  fsrs,
  generatorParameters,
} from '../src/vendor/ts-fsrs-5.3.1.mjs';
import {
  fromData,
  newCard,
  review,
  toData,
  Rating,
  State,
} from '../src/core/scheduler.mjs';

const NOW = Date.UTC(2026, 0, 1, 8);

test('scheduler：新卡 Good 后进入学习且 due 晚于 now', () => {
  const card = newCard(NOW);
  const next = review(card, Rating.Good, NOW, { enable_fuzz: false });
  assert.notEqual(next.state, State.New);
  assert.ok(next.due > NOW);
});

test('scheduler：Review 状态 Again 会增加 lapses', () => {
  let card = newCard(NOW);
  let at = NOW;
  for (let index = 0; index < 2; index += 1) {
    card = review(card, Rating.Good, at, { enable_fuzz: false });
    at = card.due;
  }
  assert.equal(card.state, State.Review);
  const next = review(card, Rating.Again, at, { enable_fuzz: false });
  assert.equal(next.lapses, card.lapses + 1);
  assert.equal(next.state, State.Relearning);
});

test('scheduler：与 vendor ts-fsrs 结果逐字段一致', () => {
  const parameters = generatorParameters({ enable_fuzz: false });
  const vendorScheduler = fsrs(parameters);
  const source = createEmptyCard(new Date(NOW));
  const expected = vendorScheduler.repeat(source, new Date(NOW))[VendorRating.Good].card;
  const actual = review(toData(source, NOW), Rating.Good, NOW, { enable_fuzz: false });
  assert.deepEqual(actual, toData(expected, NOW));
});

test('scheduler：toData/fromData 往返不丢字段', () => {
  const card = review(newCard(NOW), Rating.Good, NOW, { enable_fuzz: false });
  assert.deepEqual(toData(fromData(card), NOW), card);
});

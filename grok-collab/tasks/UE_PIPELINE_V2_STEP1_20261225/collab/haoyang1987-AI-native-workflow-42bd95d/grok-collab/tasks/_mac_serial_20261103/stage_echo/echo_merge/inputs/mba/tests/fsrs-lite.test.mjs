import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { cardState, schedule, retrievability, DAY } = require('../fsrs-lite.js');

const t0 = Date.UTC(2026, 0, 1);
let card = cardState('test-card', t0);
assert.equal(card.state, 'new');
let result = schedule(card, 3, t0);
card = result.card;
assert.equal(card.state, 'review');
assert.ok(card.due > t0);
assert.ok(card.stability > 0);
assert.equal(card.reps, 1);

const t1 = t0 + 2 * DAY;
assert.ok(retrievability(card, t1) > 0 && retrievability(card, t1) < 1);
result = schedule(card, 1, t1);
assert.equal(result.card.state, 'relearning');
assert.equal(result.card.lapses, 1);
assert.ok(result.card.due > t1 && result.card.due - t1 < DAY);

result = schedule(result.card, 4, t1 + 15 * 60000);
assert.equal(result.card.state, 'review');
assert.ok(result.card.difficulty >= 1 && result.card.difficulty <= 10);
console.log('fsrs-lite tests passed');

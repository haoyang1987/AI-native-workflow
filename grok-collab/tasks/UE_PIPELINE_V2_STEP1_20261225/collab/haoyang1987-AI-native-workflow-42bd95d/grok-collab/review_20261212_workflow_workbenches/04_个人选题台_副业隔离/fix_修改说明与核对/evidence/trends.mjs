// From the FIX workspace: node --disable-warning=ExperimentalWarning evidence/trends.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { DatabaseSync } from 'node:sqlite';

const root = new URL('../src_fixed/', import.meta.url);
const source = readFileSync(new URL('src/worker.js', root), 'utf8');
const { route } = await import('data:text/javascript;base64,' +
  Buffer.from(source + '\nexport { route };').toString('base64'));
const db = new DatabaseSync(':memory:');
db.exec(readFileSync(new URL('schema.sql', root), 'utf8'));
const env = { DB: { prepare: sql => ({
  bind: (...values) => ({ all: () => ({ results: db.prepare(sql).all(...values) }) }),
}) } };
const end = Date.parse('2026-12-11T14:00:00.000Z');
const hours = n => n * 3_600_000;
const at = offset => new Date(end + offset).toISOString();
const insertTopic = db.prepare('INSERT INTO topics (id, title, track, created_at, updated_at) VALUES (?, ?, ?, ?, ?)');
const insertObs = db.prepare(`INSERT INTO observations (id, topic_id, observed_at, author_key, is_original, interaction_delta)
                              VALUES (?, ?, ?, ?, ?, ?)`);
let sequence = 0;
function topic(id, track = '市场趋势') {
  insertTopic.run(id, id, track, at(0), at(0));
}
function obs(id, offset, author, original, delta) {
  const timestamp = typeof offset === 'string' ? offset : at(offset);
  insertObs.run(String(++sequence), id, timestamp, author, original, delta);
}
async function trends(params = {}) {
  const url = new URL('https://offline.invalid/api/trends');
  url.search = new URLSearchParams(params).toString();
  const response = await route(new Request(url), env);
  assert.equal(response.status, 200);
  const data = await response.json();
  assert.equal(data.ok, true);
  return data.items;
}

const realNow = Date.now;
Date.now = () => end;
try {
  topic('mixed');
  obs('mixed', -hours(190), 'outside', 1, null);
  obs('mixed', -hours(100), 'returns', 1, 30);
  obs('mixed', -hours(48), 'early', 1, 2);
  obs('mixed', -hours(40), 'repost-then-original', 0, 4);
  obs('mixed', -hours(30), 'repeat', 1, 11);
  obs('mixed', -hours(24) - 1, 'before-mid', 1, 1);
  obs('mixed', -hours(24), 'repeat', 1, 13);
  obs('mixed', '2026-12-10T22:00:00+08:00', 'at-mid', 1, 3);
  obs('mixed', -hours(12), 'repost-then-original', 1, 10);
  obs('mixed', -hours(10), 'at-mid', 1, 6);
  obs('mixed', -hours(8), 'returns', 1, 5);
  obs('mixed', -1, null, 1, 0);
  obs('mixed', 0, 'end', 1, 99999);
  obs('mixed', 1, 'future', 1, null);
  topic('week-start', '自身优势');
  obs('week-start', -hours(168), 'week-start-author', 1, 3);
  topic('week-mid', '自身优势');
  obs('week-mid', -hours(84), 'week-mid-author', 1, 3);
  topic('before-week');
  obs('before-week', -hours(168) - 1, 'old', 1, 9);
  topic('before-48h');
  obs('before-48h', -hours(48) - 1, 'old-48h', 1, 9);
  topic('future-only');
  obs('future-only', 1, 'future-only', 1, 5);
  topic('end-only');
  obs('end-only', 0, 'end-only', 1, 5);
  topic('empty');
  topic('unnamed-and-repost', '自身优势');
  obs('unnamed-and-repost', -1000, 'source', 0, 2);
  obs('unnamed-and-repost', -1000, '   ', 1, null);

  const short = await trends();
  assert.deepEqual(short.map(item => item.id), ['mixed', 'unnamed-and-repost']);
  const first = short[0];
  assert.deepEqual(
    [first.window, first.authors_full, first.authors_half, first.interaction_sum, first.missing_interaction, first.latest_obs],
    ['48h', 6, 3, 55, false, at(-1)]
  );
  assert.deepEqual(
    [short[1].authors_full, short[1].authors_half, short[1].missing_interaction, short[1].track],
    [0, 0, true, '自身优势']
  );
  assert.deepEqual(short, await trends({ window: '48h' }));
  const week = await trends({ window: '7d' });
  assert.deepEqual(week.map(x => x.id).sort(), ['before-48h', 'mixed', 'unnamed-and-repost', 'week-mid', 'week-start']);
  assert.deepEqual(
    [week[0].authors_full, week[0].authors_half, week[0].interaction_sum, week[0].latest_obs],
    [6, 5, 85, at(-1)]
  );
  assert.equal(week.find(x => x.id === 'week-start').authors_half, 0);
  assert.equal(week.find(x => x.id === 'week-mid').authors_half, 1);
  console.log('PASS 48h / 7d: 半开窗口、半窗边界、跨时区等价时间、缺失互动、无观测、旧观测及未来观测。');
  console.log('PASS 独立原作者：同人跨半窗、后半窗重复、转载后原创、无作者、同一作者在两种跨度内首次出现的时间不同。');
  console.log('窗口汇总：48h 6 位原作者 / 后半窗首次出现 3 位 / 互动 55；7d 分别为 6 / 5 / 85。');

  for (let i = 0; i < 51; i++) {
    topic('ranked-' + i);
    obs('ranked-' + i, -1000, 'one', 1, 1);
  }
  assert.equal((await trends()).length, 50);
  assert.deepEqual((await trends({ track: '自身优势' })).map(x => x.id), ['unnamed-and-repost']);
  const market = await trends({ track: '市场趋势' });
  assert.equal(market.length, 50);
  assert.ok(market.every(x => x.track === '市场趋势'));
  console.log('PASS 两个赛道均按库值精确过滤，先过滤、再排行取前 50。');
} finally {
  Date.now = realNow;
  db.close();
}

import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(process.cwd());
const readJson = (file) => JSON.parse(fs.readFileSync(path.join(ROOT, file), 'utf8'));

test('S4c 类目、词条与抽检证据完整', () => {
  const taxonomy = readJson('out/s4c_topics_taxonomy.json');
  const s4b = readJson('out/s4b_words.json');
  const words = readJson('out/s4c_words.json');
  const audit = readJson('out/s4c_topic_audit.json');
  assert.equal(taxonomy.categories.length, 15);
  const ids = taxonomy.categories.map((item) => item.id);
  assert.equal(new Set(ids).size, ids.length);
  for (const category of taxonomy.categories) {
    assert.match(category.id, /^[a-z][a-z0-9_]+$/);
    assert.ok(category.name_zh && category.desc && Array.isArray(category.signals) && category.signals.length >= 3);
  }
  assert.equal(words.items.length, 6983);
  assert.deepEqual(new Set(words.items.map((item) => item.id)), new Set(s4b.items.map((item) => item.id)));
  const validTopics = new Set(ids);
  for (const item of words.items) {
    assert.ok(item.topics.length >= 1 && item.topics.length <= 3, item.id);
    assert.ok(item.topics.every((topic) => validTopics.has(topic)), item.id);
    assert.ok(item.topic_basis);
    assert.ok(Array.isArray(item.nav) && item.nav.length >= 1, item.id);
    assert.equal(item.source.license, 'purchased-personal-use');
  }
  assert.equal(audit.population, 6983);
  assert.equal(audit.sample_size, 350);
  assert.equal(audit.seed, 20261105);
  assert.equal(audit.items.length, 350);
  assert.equal(audit.reviewed, true);
  assert.equal(audit.fixed_count + audit.ok_count, 350);
  assert.equal(audit.accuracy, Number((audit.ok_count / audit.sample_size).toFixed(4)));
  const byId = new Map(words.items.map((item) => [item.id, item]));
  for (const item of audit.items) {
    assert.ok(byId.has(item.id));
    assert.ok(['ok', 'fixed'].includes(item.verdict));
    assert.deepEqual(item.topics_after, byId.get(item.id).topics);
  }
});

test('S4c 分册导航、漫画场景和计数一致', () => {
  const nav = readJson('out/s4c_nav.json');
  const words = readJson('out/s4c_words.json');
  const comics = readJson('out/s4c_comics.json');
  const counts = readJson('out/s4c_counts.json');
  const ids = new Set(words.items.map((item) => item.id));
  assert.equal(nav.item_count, 6983);
  assert.deepEqual(nav.order, ['简单基础词', '基础词', '必考词', '2200核心词', '超纲词', '补充词', '大纲补充']);
  for (const book of nav.books) for (const unit of book.units) {
    assert.ok(unit.word_count >= 1);
    for (const id of unit.word_ids) assert.ok(ids.has(id), `${book.book}/${unit.unit}/${id}`);
  }
  const supplement = nav.books.find((book) => book.book === '大纲补充');
  assert.equal(supplement.units[0].word_count, 410);
  assert.equal(comics.items.length, 18);
  const titles = comics.items.map((item) => item.scene_title);
  assert.equal(new Set(titles).size, 18);
  for (const title of titles) assert.match(title, /[\u3400-\u9fff]/);
  for (const item of comics.items) assert.equal(item.source.license, 'purchased-personal-use');
  assert.equal(counts.population, 6983);
  assert.equal(counts.outline_supplement_count, 410);
  assert.equal(counts.unit_coverage.real_unit_count, 6573);
  assert.equal(counts.audit.sample_size, 350);
  assert.ok(Object.values(counts.category_counts).every((count) => count >= 1));
  assert.ok(counts.max_single_category.share <= 0.6);
});

test('S4c 单文件页面与截图证据通过', () => {
  const html = fs.readFileSync(path.join(ROOT, 'dist', 'ECHO_MERGE_S4c_v0.1.html'), 'utf8');
  assert.equal(/https?:\/\//i.test(html), false);
  assert.match(html, /id="s4c-data"/);
  assert.match(html, /data-state="before"/);
  assert.match(html, /id="topic-filter"/);
  assert.match(html, /id="book-unit-nav"/);
  assert.match(html, /purchased-personal-use/);
  const report = readJson('shots/s4c_shots.json');
  assert.equal(report.passed, true);
  assert.deepEqual(report.screenshots.sort(), ['shots/s4c_01_topic_filter.png', 'shots/s4c_02_book_unit_nav.png', 'shots/s4c_03_card_no_answer_before.png'].sort());
  assert.equal(report.pageErrors.length, 0);
  assert.equal(report.evidence.topicFilter.selected, 'technology');
  assert.equal(report.evidence.bookUnitNav.book, '必考词');
  assert.equal(report.evidence.bookUnitNav.unit, 'Unit1-1');
  assert.equal(report.evidence.bookUnitNav.jumpedTo, 1);
  assert.equal(report.evidence.cardBefore.state, 'before');
  for (const file of report.screenshots) assert.ok(fs.statSync(path.join(ROOT, file)).size > 1000, file);
});

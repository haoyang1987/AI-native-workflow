import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(process.cwd());
const readJson = (file) => JSON.parse(fs.readFileSync(path.join(ROOT, file), 'utf8').replace(/^\uFEFF/, ''));

const pageCounts = { '必考': 111, '基础': 136, '简单基础': 65, '超纲': 60, '补充': 18 };
const bookKeys = { bikao: '必考', jichu: '基础', jianji: '简单基础', chaogang: '超纲', buchong: '补充' };
const allowedSources = new Set(['text_layer', 'title', '待命名']);

test('S4d 390 页场景索引与标题来源一致', () => {
  const index = readJson('out/s4d_comics_index.json');
  const titles = readJson('runner/text_layer_titles.json');
  assert.equal(index.total, 390);
  assert.equal(index.items.length, 390);
  assert.deepEqual(index.pages_by_book, pageCounts);
  assert.equal(index.pending_naming.length, 0);

  const seen = new Set();
  for (const item of index.items) {
    assert.ok(allowedSources.has(item.title_source), item.id);
    assert.ok(String(item.scene_title).trim(), item.id);
    assert.ok(item.source && item.source.license === 'purchased-personal-use', item.id);
    assert.match(item.image, /^\.\.\/\.\.\/materials_purchased\/comics_webp\/(bikao|jichu|jianji|chaogang|buchong)\/page_\d{3}\.webp$/);
    const key = `${item.book_key}:${item.page}`;
    assert.equal(seen.has(key), false, key);
    seen.add(key);
    const source = titles[item.book_key]?.items?.find((entry) => Number(entry.page) === item.page);
    assert.ok(source, key);
    assert.equal(item.scene_title, String(source.scene_title_hint ?? '').trim() || '待命名', key);
    assert.equal(item.title_source, source.title_source || '待命名', key);
  }
  for (const [bookKey, book] of Object.entries(bookKeys)) {
    const pages = index.items.filter((item) => item.book_key === bookKey);
    assert.equal(pages.length, pageCounts[book], book);
    assert.deepEqual(pages.map((item) => item.page), Array.from({ length: pageCounts[book] }, (_, i) => i + 1));
  }
  assert.deepEqual(index.title_source_counts, { text_layer: 372, title: 18 });
});

test('S4d 词页映射、反例与 S4c 导航计数完整', () => {
  const map = readJson('out/s4d_word_page_map.json');
  const nav = readJson('out/s4d_nav.json');
  const counts = readJson('out/s4d_counts.json');
  assert.equal(map.total_words, 6983);
  assert.equal(map.mapped_word_count + map.unmapped_word_count, map.total_words);
  assert.equal(map.mapped_word_count, 6468);
  assert.equal(map.unmapped_word_count, 515);
  assert.equal(map.coverage, 0.926249);
  assert.ok(map.counterexamples.length >= 3);
  assert.ok(map.counterexamples.some((item) => item.type === 'multiple_comic_pages'));
  assert.ok(map.counterexamples.some((item) => item.type === 'unit_without_comic_book'));
  for (const item of map.items) {
    assert.ok(item.word && item.book && Number.isInteger(item.page), item.id);
    assert.ok(item.page >= 1 && item.page <= pageCounts[item.book], item.id);
    assert.ok(Array.isArray(item.all_mappings) && item.all_mappings.length >= 1, item.id);
  }
  assert.deepEqual(nav.order, ['简单基础词', '基础词', '必考词', '2200核心词', '超纲词', '补充词', '大纲补充']);
  assert.equal(nav.comics.total, 390);
  assert.equal(counts.pages_total, 390);
  assert.equal(counts.words_total, 6983);
  assert.equal(counts.word_page_coverage, 0.926249);
  assert.equal(counts.counterexample_count, map.counterexamples.length);
  assert.equal(counts.nav_book_count, 7);
  assert.equal(counts.nav_unit_count, 484);
  assert.equal(counts.comic_unit_link_count, 351);
});

test('S4d 单文件、作答前隐藏答案与 iPad 截图证据通过', () => {
  const html = fs.readFileSync(path.join(ROOT, 'dist', 'ECHO_MERGE_S4d_v0.1.html'), 'utf8');
  assert.equal(/https?:\/\//i.test(html), false);
  assert.match(html, /id="s4d-data"/);
  assert.match(html, /data-state="before"/);
  assert.match(html, /\.answer-panel\{display:none/);
  assert.match(html, /id="book-unit-nav"/);
  assert.match(html, /id="comic-image"/);
  assert.match(html, /purchased-personal-use/);
  const report = readJson('shots/s4d_shots.json');
  assert.equal(report.passed, true);
  assert.equal(report.pageErrors.length, 0);
  assert.deepEqual(report.screenshots.sort(), [
    'shots/s4d_01_nav_reach.png',
    'shots/s4d_02_card_no_answer_before.png',
    'shots/s4d_03_ipad_portrait.png',
    'shots/s4d_04_ipad_landscape.png',
  ].sort());
  assert.equal(report.evidence.navReach.book, '必考词');
  assert.equal(report.evidence.navReach.unit, 'Unit1-1');
  assert.equal(report.evidence.navReach.hash, '#comic-bikao-1');
  assert.ok(report.evidence.navReach.imageWidth > 0);
  assert.equal(report.evidence.cardBefore.state, 'before');
  assert.equal(report.evidence.cardBefore.answerPanelDisplay, 'none');
  assert.deepEqual(report.evidence.ipadPortrait.viewport, { width: 768, height: 1024 });
  assert.deepEqual(report.evidence.ipadLandscape.viewport, { width: 1024, height: 768 });
  for (const file of report.screenshots) assert.ok(fs.statSync(path.join(ROOT, file)).size > 1000, file);
});

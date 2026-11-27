import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const read = (file) => JSON.parse(fs.readFileSync(path.join(ROOT, file), 'utf8'));

test('S4 A 词库样张包含四套来源并保留授权字段', () => {
  const bank = read('out/s4_words_sample.json');
  const stats = read('out/s4_words_stats.json');
  assert.equal(bank.schemaVersion, '2.0');
  assert.equal(bank.license.name, 'purchased-personal-use');
  assert.ok(bank.items.length >= 4);
  assert.ok(bank.items.every((item) => item.source?.license === 'purchased-personal-use' && item.sources?.length >= 1));
  assert.equal(stats.outlineCount, 5528);
  assert.equal(stats.duplicateCount, 0);
  assert.equal(stats.missingFieldCount, 0);
  assert.ok(stats.parseStats.every((item) => item.parse_rate === 1));
  assert.ok(bank.items.every((item) => item.ipa && item.pos_cn && item.example_en && item.example_cn && Array.isArray(item.sources)));
});

test('S4 C 题库覆盖四个年份/科目组合和答案抽查', () => {
  const bank = read('out/s4_exam_sample.json');
  const stats = read('out/s4_exam_stats.json');
  assert.equal(bank.schemaVersion, '2.0');
  assert.equal(bank.license.name, 'purchased-personal-use');
  assert.equal(bank.items.length, 160);
  assert.equal(stats.totalItems, 160);
  assert.equal(stats.clozeItems, 80);
  assert.equal(stats.readingItems, 80);
  assert.equal(stats.paperMeta.length, 4);
  assert.ok(stats.paperMeta.every((meta) => meta.clozeCount === 20 && meta.readingCount === 20 && meta.answerSpotChecks.length >= 5));
  assert.ok(bank.items.every((item) => Number.isInteger(item.answerIndex) && item.answerIndex >= 0 && item.answerIndex < item.options.length));
});

test('S4 B 漫画样张满足尺寸、体积和授权约束', () => {
  const scenes = read('dist/s4/comics/s4_comics.json');
  assert.equal(scenes.items.length, 3);
  assert.equal(scenes.source, 'purchased-personal-use');
  for (const scene of scenes.items) {
    assert.ok(scene.width <= 1080);
    assert.ok(scene.bytes <= 300 * 1024);
    assert.ok(scene.wordCount >= 17 && scene.wordCount <= 18);
    assert.ok(scene.hotspots.length >= 17);
    assert.equal(scene.source.license, 'purchased-personal-use');
    assert.ok(fs.existsSync(path.join(ROOT, 'dist', 's4', 'comics', scene.image.replace(/^comics[\\/]/, ''))));
  }
});

test('S4 单文件页面无外链并包含三轨交互证据', () => {
  const html = fs.readFileSync(path.join(ROOT, 'dist', 'ECHO_MERGE_S4_v0.1.html'), 'utf8');
  assert.equal(new RegExp('https?://', 'i').test(html), false);
  assert.match(html, /purchased-personal-use/);
  assert.match(html, /加入 FSRS/);
  assert.match(html, /判分：正确/);
  for (const file of ['shots/s4_01_word_sources.png', 'shots/s4_02_comic_scene.png', 'shots/s4_03_exam_mcq.png']) assert.ok(fs.existsSync(path.join(ROOT, file)));
});

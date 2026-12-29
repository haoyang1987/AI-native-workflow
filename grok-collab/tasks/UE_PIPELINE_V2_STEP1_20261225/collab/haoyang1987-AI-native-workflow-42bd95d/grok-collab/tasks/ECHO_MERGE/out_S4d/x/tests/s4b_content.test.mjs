import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const ROOT=path.resolve(process.cwd());
const readJson=(file)=>JSON.parse(fs.readFileSync(path.join(ROOT,file),'utf8'));

test('S4b 全量统计与 schema 2.0 输出存在',()=>{
  const counts=readJson('out/s4b_counts.json');const words=readJson('out/s4b_words.json');const exams=readJson('out/s4b_exams.json');const comics=readJson('out/s4b_comics.json');const formal=readJson('out/s4b_formal.json');
  assert.equal(words.schemaVersion,'2.0');assert.equal(exams.schemaVersion,'2.0');assert.equal(comics.schemaVersion,'2.0');assert.equal(formal.schemaVersion,'2.0');
  assert.ok(counts.words.outlineCount===5528);assert.ok(words.items.length>5000);assert.equal(counts.exams.paperCount,32);assert.equal(counts.exams.totalItems,1280);assert.equal(exams.items.length,1280);assert.equal(comics.items.length,18);assert.ok(formal.items.length>=80);assert.equal(counts.netemFullList.found,false);
});

test('漫画切图为本地 WebP 且每页不超过 300KB',()=>{
  const comics=readJson('out/s4b_comics.json');for(const item of comics.items){const file=path.join(ROOT,'dist',item.image);const bytes=fs.readFileSync(file);assert.ok(bytes.length<=300*1024,`${item.page} bytes=${bytes.length}`);assert.equal(bytes.subarray(0,4).toString('ascii'),'RIFF');assert.equal(bytes.subarray(8,12).toString('ascii'),'WEBP');assert.equal(item.source.license,'purchased-personal-use');}
});

test('单页应用无外链且包含作答前状态标记',()=>{
  const html=fs.readFileSync(path.join(ROOT,'dist','ECHO_MERGE_S4b_v0.1.html'),'utf8');assert.equal(/https?:\/\//i.test(html),false);assert.match(html,/data-state=\\?['"]before/);assert.match(html,/id=\\?['"]s4b-data/);assert.match(html,/purchased-personal-use/);
});

test('作答前截图证据通过',()=>{
  const report=readJson('shots/s4b_shots.json');assert.equal(report.passed,true);assert.deepEqual(report.screenshots.sort(),['shots/s4b_01_card_no_answer_before.png','shots/s4b_02_mcq_no_answer_before.png'].sort());for(const file of report.screenshots)assert.ok(fs.statSync(path.join(ROOT,file)).size>1000,file);assert.equal(report.evidence.words.state,'before');assert.equal(report.evidence.words.hasAnswerPanel,false);assert.equal(report.evidence.exam.state,'before');assert.equal(report.evidence.exam.markedOptionCount,0);assert.equal(report.pageErrors.length,0);
});

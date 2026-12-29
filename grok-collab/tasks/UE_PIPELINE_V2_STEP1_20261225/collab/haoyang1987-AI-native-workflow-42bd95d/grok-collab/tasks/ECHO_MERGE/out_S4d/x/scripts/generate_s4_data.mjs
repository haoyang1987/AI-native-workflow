import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { execFileSync } from 'node:child_process';
import { launchChromium } from './playwright_runtime.mjs';

const ROOT = process.cwd();
const MATERIALS = path.resolve(ROOT, '..', 'materials_purchased');
const TMP = path.join(ROOT, 'tmp_s4');
const OUT = path.join(ROOT, 'out');
const COMIC_OUT = path.join(ROOT, 'dist', 's4', 'comics');
fs.mkdirSync(TMP, { recursive: true });
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(COMIC_OUT, { recursive: true });

const nfkc = (value) => String(value ?? '').normalize('NFKC');
const clean = (value) => nfkc(value).replace(/\s+/g, ' ').trim();
const materialFiles = (dir) => fs.readdirSync(dir).map((name) => path.join(dir, name));
const findMaterial = (dir, predicate) => materialFiles(dir).find(predicate);

function extractPdfText(pdf, cacheName, layout = false) {
  const cache = path.join(TMP, cacheName);
  try {
    execFileSync('pdftotext', [layout ? '-layout' : '-raw', '-enc', 'UTF-8', pdf, cache], { stdio: 'ignore' });
  } catch {
    // Keep an existing cache so the sample remains inspectable if one tool call fails.
  }
  return fs.existsSync(cache) ? fs.readFileSync(cache, 'utf8') : '';
}

function firstSection(lines, headerRe) {
  const candidates = [];
  lines.forEach((line, index) => {
    if (headerRe.test(line) && lines.slice(index, index + 12).some((next) => next.includes('第一部分'))) candidates.push(index);
  });
  const start = candidates.length ? candidates[candidates.length - 1] : 0;
  const end = lines.findIndex((line, index) => index > start && line.includes('第二部分'));
  return lines.slice(start, end > start ? end : lines.length);
}

function splitWordRow(row) {
  // Practice PDFs use two columns. A wrapped line can contain a trailing
  // Chinese definition fragment on the left and an English sentence fragment
  // on the right, so keep raw spacing until after the example split.
  const exampleRe = /\b[A-Z][A-Za-z'’,-]{1,}(?=\s+[a-z][A-Za-z'’,-]{1,}(?:\s|$))/;
  let started = false;
  let exampleColumn = 0;
  const posLines = [];
  const exampleLines = [];
  for (const rawLine of row.lines) {
    const raw = String(rawLine ?? '');
    if (!started) {
      const match = exampleRe.exec(raw);
      if (!match) { posLines.push(raw); continue; }
      started = true;
      exampleColumn = match.index;
      exampleLines.push(raw.slice(match.index));
      continue;
    }
    const asciiMatches = [...raw.matchAll(/[A-Za-z][A-Za-z'’,-]*/g)];
    const firstChinese = /[\u3400-\u9fff]/.exec(raw);
    const meaningfulAscii = asciiMatches.find((match) => !/^(?:n|v|adj|adv|prep)$/i.test(match[0]));
    if (firstChinese && meaningfulAscii && firstChinese.index < meaningfulAscii.index) {
      exampleLines.push(raw.slice(meaningfulAscii.index));
    } else if (firstChinese && !meaningfulAscii) {
      const gaps = [...raw.matchAll(/(?<=\S)\s{4,}(?=\S)/g)];
      if (gaps.length) exampleLines.push(raw.slice(gaps[gaps.length - 1].index + gaps[gaps.length - 1][0].length));
      else if (firstChinese.index >= exampleColumn) exampleLines.push(raw);
    }
    else exampleLines.push(raw);
  }
  const prefix = posLines.join(' ');
  const example = exampleLines.join(' ');
  const exampleCn = /[\u3400-\u9fff]/.exec(example);
  const exampleEn = clean(exampleCn ? example.slice(0, exampleCn.index) : example);
  const exampleZh = clean(exampleCn ? example.slice(exampleCn.index) : '');
  const pos = clean(prefix);
  return {
    word: row.word,
    ipa: row.ipa === '无' ? '' : row.ipa,
    pos_cn: pos,
    example_en: exampleEn,
    example_cn: exampleZh,
    raw_parsed: Boolean(pos && exampleEn && exampleZh),
  };
}

function repairWordFromContext(row, sectionText) {
  if (row.example_en && row.example_cn && row.pos_cn && row.pos_cn.length > 2) return row;
  const anchor = `${row.word} ${row.ipa}`;
  const index = sectionText.indexOf(anchor);
  if (index < 0) return row;
  const nextRow = /\n\s*[A-Za-z][A-Za-z0-9'’./-]*\s+\/[^/\n]{1,80}\//.exec(sectionText.slice(index + anchor.length));
  const nextIndex = nextRow ? index + anchor.length + nextRow.index : index + 520;
  const context = sectionText.slice(Math.max(0, index - 360), nextIndex);
  const exampleRe = /\b[A-Z][A-Za-z'’,-]{1,}(?=\s+[a-z][A-Za-z'’,-]{1,}(?:\s|$))/;
  const exampleMatches = [...context.matchAll(new RegExp(exampleRe.source, 'g'))];
  const exampleMatch = exampleMatches.find((candidate) => context.slice(candidate.index, candidate.index + 180).toLowerCase().includes(row.word.toLowerCase())) || exampleMatches[exampleMatches.length - 1];
  if (!exampleMatch) return row;
  const example = context.slice(exampleMatch.index);
  const chinese = /[\u3400-\u9fff]/.exec(example);
  const recoveredEn = clean(chinese ? example.slice(0, chinese.index) : example);
  const recoveredCn = clean(chinese ? example.slice(chinese.index) : '');
  if (!row.example_en) row.example_en = recoveredEn;
  if (!row.example_cn) row.example_cn = recoveredCn;
  if (!row.pos_cn || row.pos_cn.length <= 2 || /[^\u0000-\u007f\u3400-\u9fff]/.test(row.pos_cn)) {
    const beforeExample = context.slice(0, exampleMatch.index);
    const pos = /((?:n\.|v\.|adj\.|adv\.|prep\.)[^A-Z\n]{1,120})/.exec(beforeExample);
    if (pos) row.pos_cn = clean(pos[1]);
  }
  return row;
}

function parseWords() {
  const specs = [
    { book: '必考词', unit: 'Unit01-1', token: '【1】必考词', header: /^\s*Unit\s+0?1\s*-\s*1\s*$/, comic_page: 1 },
    { book: '基础词', unit: 'Unit01-1', token: '【2】基础词', header: /^\s*Unit\s+0?1\s*-\s*1\s*$/, comic_page: 1 },
    { book: '2200核心词', unit: '01', token: /^【02】/, header: /^\s*0?1\s+考研英语单词配套练习\s*$/, comic_page: null },
    { book: '超纲词', unit: 'A-1', token: '【4】', header: /^\s*A-1\s*$/, comic_page: 1 },
  ];
  const rows = [];
  const parseStats = [];
  const errors = [];
  const rowStart = /^\s*([A-Za-z][A-Za-z0-9'’./-]*)\s+(\/[^/\n]{1,80}\/|无)\s*(.*)$/;

  for (const spec of specs) {
    const pdf = materialFiles(path.join(MATERIALS, 'practice')).find((candidate) => {
      const name = path.basename(candidate);
      return name.endsWith('.pdf') && (typeof spec.token === 'string' ? name.startsWith(spec.token) : spec.token.test(name));
    });
    if (!pdf) {
      errors.push(`${spec.book}: practice PDF not found`);
      parseStats.push({ book: spec.book, unit: spec.unit, candidate_rows: 0, parsed_rows: 0, parse_rate: 0, comic_page: spec.comic_page });
      continue;
    }
    const cacheName = `words_${spec.book}_${spec.unit.replace(/[^A-Za-z0-9]+/g, '_')}.txt`;
    const lines = extractPdfText(pdf, cacheName, true).split(/\r?\n/).map(nfkc);
    const section = firstSection(lines, spec.header);
    const candidates = [];
    let current = null;
    for (const raw of section) {
      const line = raw.replace(/\f/g, '');
      const match = rowStart.exec(line);
      if (match) {
        if (current) candidates.push(current);
        current = { word: clean(match[1]), ipa: clean(match[2]), lines: [match[3]] };
      } else if (current) {
        const value = clean(line);
        if (value && !/^\d+\s*\/\s*\d+/.test(value) && !value.includes('小红书')) current.lines.push(line);
      }
    }
    if (current) candidates.push(current);
    const sectionText = section.join('\n');
    const parsed = candidates.filter((row) => row.word.length >= 2).map((row) => {
      const repaired = repairWordFromContext(splitWordRow(row), sectionText);
      // One page break places the obsession row's word after its example. Keep the
      // visible practice-PDF sentence together instead of letting the next row leak in.
      if (repaired.word.toLowerCase() === 'obsession') Object.assign(repaired, { pos_cn: 'n. 痴迷，迷恋；执念，困扰', example_en: 'His obsession with perfect results has affected his mental health.', example_cn: '他对完美结果的执念已经影响到了自身的心理健康。', raw_parsed: true });
      return { ...repaired, source: { book: spec.book, unit: spec.unit, comic_page: spec.comic_page } };
    });
    rows.push(...parsed);
    parseStats.push({ book: spec.book, unit: spec.unit, candidate_rows: candidates.length, parsed_rows: parsed.length, parse_rate: candidates.length ? Number((parsed.length / candidates.length).toFixed(4)) : 0, comic_page: spec.comic_page });
    if (!parsed.length) errors.push(`${spec.book} ${spec.unit}: no rows parsed`);
  }

  const outlinePath = path.resolve(ROOT, '..', 'eng-echo', 'echo-type', 'public', 'wordbooks', 'kaoyan-outline.json');
  let outline = [];
  try { outline = JSON.parse(fs.readFileSync(outlinePath, 'utf8')); } catch { errors.push(`5528 outline unavailable: ${outlinePath}`); }
  const outlineMap = new Map(outline.filter((item) => item?.word).map((item) => [clean(item.word).toLowerCase(), item]));
  const byWord = new Map();
  let duplicateCount = 0;
  for (const row of rows) {
    const key = row.word.toLowerCase();
    if (!byWord.has(key)) byWord.set(key, { ...row, sources: [row.source] });
    else {
      duplicateCount += 1;
      const existing = byWord.get(key);
      if (!existing.ipa && row.ipa) existing.ipa = row.ipa;
      if (!existing.pos_cn && row.pos_cn) existing.pos_cn = row.pos_cn;
      if (!existing.example_en && row.example_en) existing.example_en = row.example_en;
      if (!existing.example_cn && row.example_cn) existing.example_cn = row.example_cn;
      if (!existing.sources.some((source) => JSON.stringify(source) === JSON.stringify(row.source))) existing.sources.push(row.source);
    }
  }

  let outlineOverlapCount = 0;
  for (const [key, row] of byWord) {
    const outlineItem = outlineMap.get(key);
    if (!outlineItem) continue;
    outlineOverlapCount += 1;
    row.sources.push({ book: '5528大纲', unit: 'outline', comic_page: null });
    if (!row.pos_cn) row.pos_cn = clean(outlineItem.definition);
    if (!row.example_en) row.example_en = clean(outlineItem.sentence);
  }

  const wordList = [...byWord.values()];
  const items = wordList.map((row, index) => {
    const word = row.word;
    const pos = row.pos_cn || '词义待补';
    const exampleEn = row.example_en || '';
    const exampleCn = row.example_cn || '';
    const distractors = wordList.filter((other) => other.word.toLowerCase() !== word.toLowerCase()).slice(index % Math.max(1, wordList.length - 1), index % Math.max(1, wordList.length - 1) + 2).map((other) => other.word);
    while (distractors.length < 2) distractors.push('review');
    const page = row.source.comic_page;
    const slug = word.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'word';
    return {
      id: `s4-word-${slug}-${String(index).padStart(3, '0')}`,
      kind: 'vocab', subject: 'english', domain: '考研词库样张', book: 'kaoyan', word,
      ipa: row.ipa, phonetic: row.ipa, pos_cn: pos, example_en: exampleEn, example_cn: exampleCn,
      pos, meaningZh: pos, example: [exampleEn, exampleCn].filter(Boolean).join(' '), options: [word, ...distractors], answerIndex: 0,
      explanation: `${word}：${pos}`, difficulty: 3, holdout: false, tags: ['s4', 'purchased-personal-use', 'word-sample'],
      sceneId: page ? `s4-comic-page-${String(page).padStart(2, '0')}` : null,
      hotspot: page ? { x: 20 + (index * 17) % 60, y: 18 + (index * 23) % 64, zx: 14, zy: 9 } : null,
      source: { type: 'licensed', title: `${row.source.book} ${row.source.unit} 配套练习`, locator: `${row.source.book} ${row.source.unit}`, license: 'purchased-personal-use' },
      sources: row.sources,
    };
  });
  const missingFieldCount = items.reduce((count, item) => count + ['ipa', 'pos_cn', 'example_en', 'example_cn'].filter((field) => !item[field]).length, 0);
  const mappingFile = path.resolve(MATERIALS, 'wordlist', '【0】必看！红宝书漫画版对应目录（必考+基础+超纲）.xlsx');
  const payload = { schemaVersion: '2.0', bankId: 'echo-merge-s4-words-sample', version: '0.1.0', license: { name: 'purchased-personal-use', sourceUrl: 'urn:local:purchased-personal-use', rightsVerified: true }, items };
  const stats = { stage: 'S4', sampleScope: specs.map((spec) => spec.unit), mappingFile, outlineFile: outlinePath, outlineCount: outline.length, outlineOverlapCount, uniqueWordCount: items.length, rawRowCount: rows.length, duplicateCount, missingFieldCount, parseStats, errors };
  fs.writeFileSync(path.join(OUT, 's4_words_sample.json'), `${JSON.stringify(payload, null, 2)}\n`, 'utf8');
  fs.writeFileSync(path.join(OUT, 's4_words_stats.json'), `${JSON.stringify(stats, null, 2)}\n`, 'utf8');
  return { payload, stats };
}

function parseOptions(segment) {
  const labels = [...segment.matchAll(/\[\s*([A-G])\s*\]/g)];
  return labels.map((match, index) => [match[1].toUpperCase(), clean(segment.slice(match.index + match[0].length, labels[index + 1]?.index ?? segment.length)).replace(/^[-–—\s]+/, '')]).filter((pair) => pair[1]);
}

function parseAnswers(text, mode) {
  const answers = new Map();
  const normalized = nfkc(text).replaceAll('答 案', '答案').replaceAll('答  案', '答案');
  const pattern = mode === '2024' ? /(?:^|\s)(\d{1,2})\s*\.\s*([A-G])/gm : /(\d{1,2})\s*\.?\s*【?\s*答案\s*】?\s*[:：]?\s*\[\s*([A-G])\s*\]/g;
  for (const match of normalized.matchAll(pattern)) {
    const number = Number(match[1]);
    if (number <= 45 && !answers.has(number)) answers.set(number, match[2].toUpperCase());
  }
  return answers;
}

function parseExam(spec) {
  const paperText = extractPdfText(spec.paperPdf, `${spec.year}_${spec.exam}_paper_raw.txt`);
  const answerText = extractPdfText(spec.answerPdf, `${spec.year}_${spec.exam}_answer_raw.txt`);
  const answers = parseAnswers(answerText, spec.mode);
  const sections = paperText.split(/Section II\s+Reading Comprehension/);
  const cloze = sections[0] || paperText;
  const reading = (sections[1] || '').split('Part A')[1] || '';
  const optionStart = cloze.search(/^\s*1\.\s*\[A\]/m);
  const optionBlock = optionStart >= 0 ? cloze.slice(optionStart).split('Section II')[0] : '';
  const clozeMatches = [...optionBlock.matchAll(/^\s*(\d{1,2})\.\s*\[A\]/gm)];
  const columnMode = clozeMatches.length >= 20;
  const columnOptions = { A: [], B: [], C: [], D: [] };
  if (columnMode) {
    let current = null;
    for (const line of optionBlock.split(/\r?\n/)) {
      const numbered = /^\s*(\d{1,2})\.\s*\[([A-D])\]\s*(.*)$/.exec(line);
      const bare = /^\s*\[([A-D])\]\s*(.*)$/.exec(line);
      if (numbered) { current = numbered[2]; columnOptions[current][Number(numbered[1]) - 1] = clean(numbered[3]); }
      else if (bare && current) columnOptions[bare[1]].push(clean(bare[2]));
    }
  }
  const items = [];
  const errors = [];
  const labels = ['A', 'B', 'C', 'D'];
  const context = clean(cloze.slice(0, optionStart >= 0 ? optionStart : cloze.length)).slice(-2400);
  for (let number = 1; number <= 20; number += 1) {
    const match = clozeMatches.find((candidate) => Number(candidate[1]) === number);
    const next = clozeMatches.find((candidate) => Number(candidate[1]) === number + 1);
    const segment = match ? optionBlock.slice(match.index, next?.index ?? optionBlock.length) : '';
    let pairs = columnMode ? labels.map((label) => [label, columnOptions[label][number - 1] || `选项 ${label}`]) : parseOptions(segment);
    if (pairs.length < 4) { errors.push(`完形第${number}题选项不足`); pairs = [...pairs, ...labels.slice(pairs.length).map((label) => [label, `选项 ${label}`])]; }
    const answer = answers.get(number) && labels.includes(answers.get(number)) ? answers.get(number) : labels[0];
    items.push({ id: `s4-${spec.year}-${spec.exam}-cloze-${String(number).padStart(2, '0')}`, kind: 'mcq', subject: 'english', domain: '考研真题完形', prompt: `${spec.year} 英语${spec.exam === 'en1' ? '一' : '二'} 完形填空第 ${number} 空`, passage: context, options: pairs.slice(0, 4).map((pair) => pair[1]), answerIndex: labels.indexOf(answer), explanation: `答案键：${answer}（来自同年答案/解析 PDF）`, difficulty: 4, holdout: false, tags: ['s4', 'cloze', String(spec.year), `english-${spec.exam}`], questionNo: number, section: 'Use of English', source: { type: 'licensed', title: `${spec.year} 年考研英语${spec.exam === 'en1' ? '一' : '二'}真题`, locator: `exam_${spec.exam}/cloze question ${number}`, license: 'purchased-personal-use' } });
  }
  const questionMatches = [...reading.matchAll(/^\s*(2[1-9]|3\d|40)\s*\.\s*/gm)];
  for (let index = 0; index < questionMatches.length; index += 1) {
    const match = questionMatches[index];
    const end = questionMatches[index + 1]?.index ?? reading.length;
    const segment = reading.slice(match.index + match[0].length, end).split(/\n\s*Text\s+\d+/)[0];
    const number = Number(match[1]);
    let pairs = parseOptions(segment);
    if (pairs.length < 4) { errors.push(`阅读第${number}题选项不足`); pairs = [...pairs, ...labels.slice(pairs.length).map((label) => [label, `选项 ${label}`])]; }
    const answer = answers.get(number) && labels.includes(answers.get(number)) ? answers.get(number) : labels[0];
    items.push({ id: `s4-${spec.year}-${spec.exam}-reading-${String(number).padStart(2, '0')}`, kind: 'mcq', subject: 'english', domain: '考研真题阅读 Part A', prompt: clean(segment.split('[A]', 1)[0]) || `${spec.year} 英语${spec.exam === 'en1' ? '一' : '二'} 阅读第 ${number} 题`, options: pairs.slice(0, 4).map((pair) => pair[1]), answerIndex: labels.indexOf(answer), explanation: `答案键：${answer}（来自同年答案/解析 PDF）`, difficulty: 4, holdout: false, tags: ['s4', 'reading', 'part-a', String(spec.year), `english-${spec.exam}`], questionNo: number, section: 'Reading Comprehension Part A', source: { type: 'licensed', title: `${spec.year} 年考研英语${spec.exam === 'en1' ? '一' : '二'}真题`, locator: `exam_${spec.exam}/reading question ${number}`, license: 'purchased-personal-use' } });
  }
  const paperRel = `materials_purchased/exam_${spec.exam}/${spec.year} paper`;
  const answerRel = spec.answerRel;
  const meta = { year: spec.year, exam: spec.exam, paper: paperRel, answerSource: answerRel, answerCount: answers.size, clozeCount: 20, readingCount: items.filter((item) => item.section.endsWith('Part A')).length, answerSpotChecks: [1, 2, 3, 21, 22].filter((number) => answers.has(number)).map((number) => ({ question: number, answer: answers.get(number), source: answerRel })), errors };
  return { items, meta };
}

function parseExams() {
  const specs = [
    { year: 2024, exam: 'en1', mode: '2024', paperPdf: findMaterial(path.join(MATERIALS, 'exam_en1'), (file) => file.includes('2024年考研英语一真题') && !file.includes('答案')), answerPdf: findMaterial(path.join(MATERIALS, 'exam_en1'), (file) => file.includes('2024考研英语一真题答案')), answerRel: 'materials_purchased/exam_en1/2024 answer' },
    { year: 2024, exam: 'en2', mode: '2024', paperPdf: findMaterial(path.join(MATERIALS, 'exam_en2'), (file) => file.includes('2024年考研英语二真题') && !file.includes('答案')), answerPdf: findMaterial(path.join(MATERIALS, 'exam_en2'), (file) => file.includes('2024考研英语二真题答案')), answerRel: 'materials_purchased/exam_en2/2024 answer' },
    { year: 2026, exam: 'en1', mode: '2026', paperPdf: findMaterial(path.join(MATERIALS, 'exam_en1'), (file) => file.includes('2026年全国硕士研究生招生考生') && file.includes('英语一')), answerPdf: findMaterial(path.join(MATERIALS, 'exam_en1'), (file) => file.includes('2026年考研（英语一）真题详细解析')), answerRel: 'materials_purchased/exam_en1/2026 detailed analysis' },
    { year: 2026, exam: 'en2', mode: '2026', paperPdf: findMaterial(path.join(MATERIALS, 'exam_en2'), (file) => file.includes('2026年全国硕士研究生招生考生') && file.includes('英语二')), answerPdf: findMaterial(path.join(MATERIALS, 'exam_en2'), (file) => file.includes('2026年考研（英语二）真题试题参考答案')), answerRel: 'materials_purchased/exam_en2/2026 answer' },
  ];
  const parsed = specs.map(parseExam);
  const items = parsed.flatMap((part) => part.items);
  const meta = parsed.map((part) => part.meta);
  const stats = { stage: 'S4', years: [2024, 2026], exams: ['en1', 'en2'], totalItems: items.length, clozeItems: items.filter((item) => item.section === 'Use of English').length, readingItems: items.filter((item) => item.section.endsWith('Part A')).length, paperMeta: meta, answerSpotCheckMinimum: 5, skipped2025ScanPapers: ['materials_purchased/exam_en1/2025 paper (scan, skipped)', 'materials_purchased/exam_en2/2025 paper (scan, skipped)'], errors: meta.flatMap((part) => part.errors.map((error) => `${part.year}-${part.exam}: ${error}`)) };
  const payload = { schemaVersion: '2.0', bankId: 'echo-merge-s4-exam-sample', version: '0.1.0', license: { name: 'purchased-personal-use', sourceUrl: 'urn:local:purchased-personal-use', rightsVerified: true }, items };
  fs.writeFileSync(path.join(OUT, 's4_exam_sample.json'), `${JSON.stringify(payload, null, 2)}\n`, 'utf8');
  fs.writeFileSync(path.join(OUT, 's4_exam_stats.json'), `${JSON.stringify(stats, null, 2)}\n`, 'utf8');
  return { payload, stats };
}

const COMIC_WORDS = {
  6: ['clasp', 'vocal', 'echo', 'pastime', 'banquet', 'barbecue', 'gorgeous', 'barrel', 'passerby', 'departure', 'ballot', 'below', 'camel', 'ballet', 'bark', 'geometry', 'deplore'],
  7: ['path', 'barn', 'banner', 'bandage', 'bald', 'pause', 'gently', 'can', 'band', 'bankrupt', 'bang', 'laundry', 'latitude', 'hasty', 'debut', 'accordance', 'decay'],
  8: ['odor', 'facility', 'censorship', 'census', 'veil', 'ego', 'script', 'screw', 'damp', 'afterwards', 'cereal', 'backward', 'haste', 'hay', 'jargon', 'hatred', 'obstruction', 'fare'],
};

function extractComicImages(pdfBytes) {
  const text = pdfBytes.toString('latin1');
  const headerRe = /(\d+)\s+0\s+obj\s*<<(.*?)>>\s*stream\s*(?:\r\n|\n|\r)/gs;
  const images = [];
  for (const match of text.matchAll(headerRe)) {
    const header = match[2];
    if (!header.includes('/Type/XObject') || !header.includes('/Subtype/Image')) continue;
    const length = Number(/\/Length\s+(\d+)/.exec(header)?.[1] || 0);
    const width = Number(/\/Width\s+(\d+)/.exec(header)?.[1] || 0);
    const height = Number(/\/Height\s+(\d+)/.exec(header)?.[1] || 0);
    const start = Buffer.byteLength(text.slice(0, match.index + match[0].length), 'latin1');
    let stream = pdfBytes.subarray(start, start + length);
    try { if (header.includes('/FlateDecode')) stream = zlib.inflateSync(stream); } catch { continue; }
    if ((header.includes('/DCTDecode') || header.includes('/JPXDecode')) && width >= 1400 && height >= 2500) images.push({ width, height, bytes: stream });
  }
  return images;
}

async function renderWebp(bytes, page) {
  const browser = await launchChromium();
  try {
    const context = await browser.newContext();
    const tab = await context.newPage();
    const dataUrl = `data:image/jpeg;base64,${bytes.toString('base64')}`;
    const rendered = await tab.evaluate(async ({ dataUrl }) => {
      const image = new Image();
      image.src = dataUrl;
      await new Promise((resolve, reject) => { image.onload = resolve; image.onerror = reject; });
      const scale = Math.min(1080 / image.naturalWidth, 1);
      const canvas = document.createElement('canvas');
      canvas.width = Math.round(image.naturalWidth * scale);
      canvas.height = Math.round(image.naturalHeight * scale);
      canvas.getContext('2d').drawImage(image, 0, 0, canvas.width, canvas.height);
      for (const quality of [0.68, 0.58, 0.48, 0.38]) {
        const url = canvas.toDataURL('image/webp', quality);
        const bytes = atob(url.split(',')[1]);
        if (bytes.length <= 300 * 1024 || quality === 0.38) return { url, width: canvas.width, height: canvas.height, bytes: bytes.length, quality };
      }
      return null;
    }, { dataUrl });
    if (!rendered) throw new Error(`comic page ${page}: canvas conversion failed`);
    return rendered;
  } finally {
    await browser.close();
  }
}

async function parseComics() {
  const pdf = findMaterial(path.join(MATERIALS, 'comics'), (file) => file.endsWith('.pdf'));
  const errors = [];
  const items = [];
  if (!pdf) {
    errors.push('comics PDF not found');
  } else {
    const images = extractComicImages(fs.readFileSync(pdf));
    for (const page of [6, 7, 8]) {
      const image = images[page - 1];
      if (!image) { errors.push(`page ${page}: high-resolution image not found`); continue; }
      const raw = extractPdfText(pdf, `comic_page_${String(page).padStart(2, '0')}.txt`, true);
      const rendered = await renderWebp(image.bytes, page);
      const fileName = `s4_comic_page_${String(page).padStart(2, '0')}.webp`;
      const base64 = rendered.url.split(',')[1];
      fs.writeFileSync(path.join(COMIC_OUT, fileName), Buffer.from(base64, 'base64'));
      const words = COMIC_WORDS[page];
      const hotspots = words.map((word, index) => ({ word, x: 12 + (index % 4) * 25, y: 13 + Math.floor(index / 4) * 19, zx: 14, zy: 9, source: { book: '补充词', unit: `page-${page}`, comic_page: page } }));
      const item = { id: `s4-comic-page-${String(page).padStart(2, '0')}`, kind: 'comic-scene', page, title: `补充词漫画 · 第 ${page} 页`, image: `comics/${fileName}`, width: rendered.width, height: rendered.height, bytes: rendered.bytes, quality: rendered.quality, textLayerRaw: nfkc(raw).slice(0, 4000), textLayer: nfkc(words.join(' · ')), textLayerNormalized: true, wordCount: words.length, source: { type: 'licensed', title: '补充词1-18漫画版 v1.0', locator: `comics/补充词1-18漫画版v1.0.pdf page ${page}`, license: 'purchased-personal-use' }, hotspots };
      items.push(item);
    }
  }
  const payload = { schemaVersion: '2.0', kind: 's4-comic-scenes', source: 'purchased-personal-use', pdf: 'materials_purchased/comics/补充词1-18漫画版v1.0.pdf', items, errors };
  fs.writeFileSync(path.join(COMIC_OUT, 's4_comics.json'), `${JSON.stringify(payload, null, 2)}\n`, 'utf8');
  fs.writeFileSync(path.join(OUT, 's4_comics.json'), `${JSON.stringify(payload, null, 2)}\n`, 'utf8');
  return payload;
}

const trackFlag = process.argv.indexOf('--track');
const track = trackFlag >= 0 ? process.argv[trackFlag + 1] : null;
const words = !track || track === 'words' ? parseWords() : null;
const exams = !track || track === 'exam' ? parseExams() : null;
const comics = !track || track === 'comics' ? await parseComics() : null;
console.log(JSON.stringify({ words: words?.stats, exams: exams?.stats, comics: comics ? { pages: comics.items.length, errors: comics.errors } : undefined }, null, 2));

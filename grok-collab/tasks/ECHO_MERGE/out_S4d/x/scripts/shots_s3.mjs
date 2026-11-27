import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'shots');
const SINGLE = path.join(ROOT, 'dist', 'ECHO_MERGE_S3_v0.1.html');

async function waitApp(page) {
  await page.waitForSelector('.app-shell', { state: 'visible', timeout: 20000 });
}

async function openReading(page, fileUrl) {
  await page.goto(`${fileUrl}#/reading`, { waitUntil: 'load' });
  await waitApp(page);
  await page.waitForSelector('.reading-shell', { state: 'visible', timeout: 20000 });
}

async function shot(page, file, target, checks, captureElement = false) {
  if (target) await page.locator(target).scrollIntoViewIfNeeded();
  const evidence = await page.evaluate((expected) => {
    const body = document.body.innerText;
    return {
      missing: expected.filter((text) => !body.includes(text)),
      excerpt: body.replace(/\s+/g, ' ').slice(0, 280),
    };
  }, checks);
  if (evidence.missing.length) throw new Error(`${file} 缺少页面证据：${evidence.missing.join('、')}`);
  if (captureElement) await page.locator(target).screenshot({ path: path.join(SHOTS, file) });
  else await page.screenshot({ path: path.join(SHOTS, file), fullPage: false });
  return { file: `shots/${file}`, target, checks, ...evidence };
}

async function main() {
  await mkdir(SHOTS, { recursive: true });
  const fileUrl = pathToFileURL(SINGLE).href;
  const browser = await launchChromium();
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 3,
    isMobile: true,
  });
  const page = await context.newPage();
  const screenshots = [];
  const evidence = {};
  try {
    await page.goto(`${fileUrl}#/today`, { waitUntil: 'load' });
    await page.evaluate(() => {
      localStorage.clear();
      localStorage.setItem('echo.merge.v1', JSON.stringify({ schemaVersion: '1.0', cards: {}, log: [], settings: {}, migratedFrom: [] }));
    });
    await openReading(page, fileUrl);

    evidence.passage = await page.evaluate(() => ({
      title: document.querySelector('.reading-intro h2')?.textContent.trim(),
      paragraphs: document.querySelectorAll('.passage-paragraph').length,
      source: document.querySelector('.reading-source')?.textContent.replace(/\s+/g, ' ').trim(),
      speakButtons: document.querySelectorAll('[data-action="reading-speak"]').length,
      speechSynthesis: typeof window.speechSynthesis === 'object',
    }));
    await page.evaluate(() => {
      window.__s3SpeechCalls = 0;
      const synth = window.speechSynthesis;
      if (synth && !synth.__s3Wrapped) {
        const originalSpeak = synth.speak.bind(synth);
        synth.speak = (utterance) => {
          window.__s3SpeechCalls += 1;
          return originalSpeak(utterance);
        };
        synth.__s3Wrapped = true;
      }
    });
    await page.locator('[data-action="reading-speak"]').first().click();
    evidence.passage.speechCalls = await page.evaluate(() => window.__s3SpeechCalls || 0);
    if (evidence.passage.paragraphs < 3 || evidence.passage.speakButtons < 8 || !evidence.passage.source || !evidence.passage.speechSynthesis || evidence.passage.speechCalls < 1) {
      throw new Error(`精读开篇证据不足：${JSON.stringify(evidence.passage)}`);
    }
    screenshots.push(await shot(page, 's3_01_passage.png', '.reading-intro', ['A Small Habit, a Wider View', 'When Mina began', 'CC0-1.0']));

    evidence.sidebar = await page.evaluate(() => ({
      panels: [...document.querySelectorAll('.reading-panel')].map((panel) => ({
        title: panel.querySelector('summary')?.textContent.replace(/\s+/g, ' ').trim(),
        open: panel.open,
      })),
      words: document.querySelectorAll('.focus-row').length,
      grammar: document.querySelectorAll('.grammar-row').length,
      phrases: document.querySelectorAll('.phrase-row').length,
    }));
    if (evidence.sidebar.panels.length !== 3 || evidence.sidebar.panels.some((panel) => !panel.open) || evidence.sidebar.words < 4 || evidence.sidebar.grammar < 2 || evidence.sidebar.phrases < 3) {
      throw new Error(`侧栏证据不足：${JSON.stringify(evidence.sidebar)}`);
    }
    screenshots.push(await shot(page, 's3_02_sidebar.png', '.reading-sidebar', ['重点词', 'Instead of + doing', 'leave room for real life'], true));

    await page.locator('#reading-questions').scrollIntoViewIfNeeded();
    const answerButton = page.locator('[data-action="reading-answer"][data-question="q-main-change"][data-index="1"]');
    await answerButton.click();
    await page.waitForSelector('[data-reading-question="q-main-change"] .feedback-box', { state: 'visible', timeout: 20000 });
    evidence.questions = await page.evaluate(() => {
      const stored = JSON.parse(localStorage.getItem('echo.merge.v1') || '{}');
      return {
        questionCount: document.querySelectorAll('[data-reading-question]').length,
        optionCount: document.querySelectorAll('[data-reading-question] .option-button').length,
        feedback: Boolean(document.querySelector('[data-reading-question="q-main-change"] .feedback-box')),
        fsrsQuestionKey: Object.keys(stored.cards || {}).find((key) => key.includes(':question:q-main-change')) || null,
        logCount: stored.log?.length || 0,
      };
    });
    if (evidence.questions.questionCount < 2 || evidence.questions.optionCount < 6 || !evidence.questions.feedback || !evidence.questions.fsrsQuestionKey || evidence.questions.logCount < 1) {
      throw new Error(`理解题/FSRS 证据不足：${JSON.stringify(evidence.questions)}`);
    }
    screenshots.push(await shot(page, 's3_03_questions.png', '#reading-questions', ['文后理解', 'What change helped Mina', '回答正确，已记录到精读复习']));

    await page.goto(`${fileUrl}#/progress`, { waitUntil: 'load' });
    await waitApp(page);
    await page.waitForSelector('.reading-progress-card', { state: 'visible', timeout: 20000 });
    evidence.progress = await page.evaluate(() => ({
      hasReadingProgress: Boolean(document.querySelector('.reading-progress-card')),
      hasContinueLink: Boolean(document.querySelector('a[href^="#reading"]')),
      storedLabel: document.querySelector('.reading-progress-card span')?.textContent.trim(),
      hasReviewEntry: Boolean(document.querySelector('a[href="#review"]')),
    }));
    if (!evidence.progress.hasReadingProgress || !evidence.progress.hasContinueLink || !evidence.progress.hasReviewEntry) {
      throw new Error(`进度证据不足：${JSON.stringify(evidence.progress)}`);
    }
    screenshots.push(await shot(page, 's3_04_progress.png', '.reading-progress-card', ['精读进度', '精读卡已建', '打开复习队列']));

    const storage = await page.evaluate(() => JSON.parse(localStorage.getItem('echo.merge.v1') || '{}'));
    const delta = {
      passed: true,
      evidence,
      readingCardKeys: Object.keys(storage.cards || {}).filter((key) => key.startsWith('reading:')),
      readingLogEntries: (storage.log || []).filter((entry) => entry.key.startsWith('reading:')).length,
      rule: '精读重点词、可套用句式和理解题使用独立 reading:* key 写入 ts-fsrs；点读入口调用 speechSynthesis；单文件无运行时外链。',
      capturedAt: new Date().toISOString(),
    };
    await writeFile(path.join(SHOTS, 's3_delta.json'), `${JSON.stringify(delta, null, 2)}\n`, 'utf8');
    const report = {
      passed: true,
      browser: 'Playwright Chromium API（本机 Chrome executable）',
      executable: chromePath(),
      fileUrl,
      viewport: { width: 390, height: 844 },
      deviceScaleFactor: 3,
      isMobile: true,
      screenshots,
      evidence,
      delta: 'shots/s3_delta.json',
      capturedAt: new Date().toISOString(),
    };
    await writeFile(path.join(SHOTS, 's3_shots.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
    console.log(JSON.stringify(report, null, 2));
  } finally {
    await context.close();
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
});

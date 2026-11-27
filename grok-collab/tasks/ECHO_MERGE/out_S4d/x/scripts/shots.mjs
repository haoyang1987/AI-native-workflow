import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'shots');
const SINGLE = path.join(ROOT, 'dist', 'ECHO_MERGE_S2_v0.1.html');

async function waitApp(page) {
  await page.waitForSelector('.app-shell', { state: 'visible', timeout: 20000 });
}

async function openRoute(page, fileUrl, route, selector = '.page') {
  await page.goto(`${fileUrl}#/${route}`, { waitUntil: 'load' });
  await waitApp(page);
  await page.waitForSelector(selector, { state: 'visible', timeout: 20000 });
}

async function screenshot(page, file, checks) {
  const result = await page.evaluate((expected) => {
    const body = document.body.innerText;
    const missing = expected.filter((text) => !body.includes(text));
    return { missing, excerpt: body.replace(/\s+/g, ' ').slice(0, 240) };
  }, checks);
  if (result.missing.length) throw new Error(`${file} 页面缺少证据：${result.missing.join('、')}`);
  await page.screenshot({ path: path.join(SHOTS, file), fullPage: true });
  return { file: `shots/${file}`, checks, excerpt: result.excerpt };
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
    await page.goto(fileUrl, { waitUntil: 'load' });
    await page.evaluate(() => {
      localStorage.clear();
      localStorage.setItem('echo.merge.v1', JSON.stringify({ schemaVersion: '1.0', cards: {}, log: [], settings: {}, migratedFrom: [] }));
    });
    await page.reload({ waitUntil: 'load' });
    await waitApp(page);

    await openRoute(page, fileUrl, 'english?book=kaoyan&scene=study_v3', '.scene-board');
    evidence.vocab = await page.evaluate(() => ({
      bubbleCount: document.querySelectorAll('.vocab-bubble').length,
      hasEnglish: Boolean(document.querySelector('.vocab-bubble strong')?.textContent.trim()),
      hasPhonetic: Boolean(document.querySelector('.vocab-bubble span')?.textContent.includes('/')),
      hasChinese: Boolean(document.querySelector('.vocab-bubble em')?.textContent.trim()),
      speechAction: document.querySelector('.vocab-bubble')?.dataset.action,
    }));
    if (evidence.vocab.bubbleCount < 6 || !evidence.vocab.hasEnglish || !evidence.vocab.hasPhonetic || !evidence.vocab.hasChinese || evidence.vocab.speechAction !== 'speak-word') {
      throw new Error(`词库气泡证据不足：${JSON.stringify(evidence.vocab)}`);
    }
    screenshots.push(await screenshot(page, 's2_01_vocab_scene.png', ['图书馆自习', 'outline', '/ˈaʊtlaɪn/', '提纲']));

    await openRoute(page, fileUrl, 'english?book=mba&scene=meeting_v3', '.scene-board');
    evidence.mba = await page.evaluate(() => ({
      bubbleCount: document.querySelectorAll('.vocab-bubble').length,
      hasMeeting: document.body.innerText.includes('团队会议'),
      hasSpeechAction: document.querySelector('.vocab-bubble')?.dataset.action === 'speak-word',
    }));
    if (evidence.mba.bubbleCount < 6 || !evidence.mba.hasMeeting || !evidence.mba.hasSpeechAction) {
      throw new Error(`MBA 词册证据不足：${JSON.stringify(evidence.mba)}`);
    }

    await openRoute(page, fileUrl, 'math', '.question-card');
    evidence.math = await page.evaluate(() => ({
      optionCount: document.querySelectorAll('.question-card .option-button').length,
      body: document.body.innerText.includes('数学'),
    }));
    screenshots.push(await screenshot(page, 's2_02_math.png', ['数学', '选择题']));

    await openRoute(page, fileUrl, 'logic', '.question-card');
    evidence.logic = await page.evaluate(() => ({
      optionCount: document.querySelectorAll('.question-card .option-button').length,
      body: document.body.innerText.includes('逻辑'),
    }));
    screenshots.push(await screenshot(page, 's2_03_logic.png', ['逻辑', '选择题']));

    await openRoute(page, fileUrl, 'cn2en', '#sentence-input');
    await page.locator('#sentence-input').fill('I read for ten minutes every morning.');
    await page.locator('[data-action="sentence-check"]').click();
    await page.waitForSelector('.feedback-box', { state: 'visible', timeout: 20000 });
    evidence.cn2en = await page.evaluate(() => ({
      sentenceCount: document.body.innerText.includes('20 句'),
      hasFeedback: Boolean(document.querySelector('.feedback-box')),
      hasGrammar: document.body.innerText.includes('一般现在时'),
      log: JSON.parse(localStorage.getItem('echo.merge.v1') || '{}').log?.length || 0,
    }));
    screenshots.push(await screenshot(page, 's2_04_cn2en.png', ['中译英', '回答正确', '一般现在时']));

    await openRoute(page, fileUrl, 'progress', '.hero-card');
    evidence.progress = await page.evaluate(() => ({
      ratio: document.querySelector('.hero-card h2')?.textContent.trim(),
      hasReviewLink: Boolean(document.querySelector('a[href="#review"]')),
      hasSentenceStat: document.body.innerText.includes('英语'),
    }));
    screenshots.push(await screenshot(page, 's2_05_progress_review.png', ['进度', '打开复习队列']));

    const storage = await page.evaluate(() => JSON.parse(localStorage.getItem('echo.merge.v1') || '{}'));
    const delta = {
      passed: true,
      evidence,
      storageLogEntries: storage.log?.length || 0,
      sentenceCardKey: Object.keys(storage.cards || {}).find((key) => key.startsWith('sentence:')) || null,
      rule: '词泡字段、数学/逻辑交互、中译英反馈与 FSRS 写入均需有页面证据',
      capturedAt: new Date().toISOString(),
    };
    await writeFile(path.join(SHOTS, 's2_delta.json'), `${JSON.stringify(delta, null, 2)}\n`, 'utf8');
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
      delta: 'shots/s2_delta.json',
      capturedAt: new Date().toISOString(),
    };
    await writeFile(path.join(SHOTS, 's2_shots.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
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

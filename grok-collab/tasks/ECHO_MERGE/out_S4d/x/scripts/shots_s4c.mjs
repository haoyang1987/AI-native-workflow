import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'shots');
const HTML = path.join(ROOT, 'dist', 'ECHO_MERGE_S4c_v0.1.html');

async function main() {
  await fs.mkdir(SHOTS, { recursive: true });
  const browser = await launchChromium();
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true });
  const page = await context.newPage();
  const pageErrors = [];
  page.on('pageerror', (error) => pageErrors.push(error.message));
  const report = {
    passed: false,
    browser: 'Playwright Chromium',
    executable: chromePath(),
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 3,
    isMobile: true,
    screenshots: [],
    evidence: {},
    pageErrors,
  };
  const url = pathToFileURL(HTML).href;
  try {
    await page.goto(`${url}?shot=1#words`, { waitUntil: 'load', timeout: 120000 });
    await page.waitForSelector('#topic-filter');
    await page.waitForSelector('#word-card[data-state="before"]');
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.selectOption('#topic-filter', 'technology');
    await page.waitForSelector('#word-card[data-state="before"]');
    const topicValue = await page.locator('#topic-filter').inputValue();
    const topicCount = Number((await page.locator('.topic-summary').innerText()).match(/当前\s+(\d+)/)?.[1] || 0);
    const topicCardState = await page.locator('#word-card').getAttribute('data-state');
    const topicPanelCount = await page.locator('#word-card .answer-panel').count();
    report.evidence.topicFilter = { selected: topicValue, filteredCount: topicCount, cardState: topicCardState, answerPanelCount: topicPanelCount };
    if (topicValue !== 'technology' || topicCount < 1 || topicCardState !== 'before' || topicPanelCount !== 0) throw new Error('主题筛选或作答前状态异常');
    await page.screenshot({ path: path.join(SHOTS, 's4c_01_topic_filter.png'), fullPage: true });
    report.screenshots.push('shots/s4c_01_topic_filter.png');

    await page.goto(`${url}?shot=2#words`, { waitUntil: 'load', timeout: 120000 });
    await page.waitForSelector('#book-filter');
    await page.selectOption('#book-filter', '必考词');
    await page.waitForSelector('#unit-filter:not([disabled])');
    await page.selectOption('#unit-filter', 'Unit1-1');
    await page.waitForSelector('#book-unit-nav');
    await page.evaluate(() => window.scrollTo(0, 0));
    const bookValue = await page.locator('#book-filter').inputValue();
    const unitValue = await page.locator('#unit-filter').inputValue();
    const navCount = await page.locator('#book-unit-nav [data-unit]').count();
    const comicLink = page.locator('[data-comic-page="1"]').first();
    const comicLinkCount = await page.locator('[data-comic-page="1"]').count();
    await page.screenshot({ path: path.join(SHOTS, 's4c_02_book_unit_nav.png'), fullPage: true });
    report.screenshots.push('shots/s4c_02_book_unit_nav.png');
    if (comicLinkCount < 1) throw new Error('Unit 漫画页入口缺失');
    await comicLink.click();
    await page.waitForSelector('#comic-page-1');
    report.evidence.bookUnitNav = { book: bookValue, unit: unitValue, unitButtons: navCount, comicLinkCount, jumpedTo: await page.locator('#comic-page-1').count() };
    if (bookValue !== '必考词' || !unitValue.includes('Unit1-1') || navCount < 1) throw new Error('分册或 Unit 导航异常');

    await page.goto(`${url}?shot=3#words`, { waitUntil: 'load', timeout: 120000 });
    await page.waitForSelector('#word-card[data-state="before"]');
    await page.evaluate(() => window.scrollTo(0, 0));
    const beforeState = await page.locator('#word-card').getAttribute('data-state');
    const beforeText = await page.locator('#word-card').innerText();
    const beforePanelCount = await page.locator('#word-card .answer-panel').count();
    report.evidence.cardBefore = { state: beforeState, answerPanelCount: beforePanelCount, containsMeaningLabel: beforeText.includes('释义：'), textExcerpt: beforeText.replace(/\s+/g, ' ').slice(0, 240) };
    if (beforeState !== 'before' || beforePanelCount !== 0 || beforeText.includes('释义：')) throw new Error('词卡作答前泄露释义');
    await page.screenshot({ path: path.join(SHOTS, 's4c_03_card_no_answer_before.png'), fullPage: true });
    report.screenshots.push('shots/s4c_03_card_no_answer_before.png');
    if (pageErrors.length) throw new Error(`页面运行时错误：${pageErrors.join('；')}`);
    report.passed = true;
    report.capturedAt = new Date().toISOString();
    await fs.writeFile(path.join(SHOTS, 's4c_shots.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
    console.log(JSON.stringify(report, null, 2));
  } finally {
    await context.close();
    await browser.close();
  }
}

main().catch((error) => { console.error(error.stack || error); process.exitCode = 1; });

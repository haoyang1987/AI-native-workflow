import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'shots');
const HTML = path.join(ROOT, 'dist', 'ECHO_MERGE_S4d_v0.1.html');
const URL = pathToFileURL(HTML).href;

async function main() {
  await fs.mkdir(SHOTS, { recursive: true });
  const browser = await launchChromium();
  const report = {
    passed: false,
    browser: 'Playwright Chromium',
    executable: chromePath(),
    screenshots: [],
    pageErrors: [],
    evidence: {},
  };
  try {
    const portrait = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true });
    const page = await portrait.newPage();
    page.on('pageerror', (error) => report.pageErrors.push(`portrait: ${error.message}`));

    await page.goto(`${URL}#words`, { waitUntil: 'load', timeout: 120000 });
    await page.waitForSelector('#word-card[data-state="before"]');
    await page.selectOption('#book-filter', '必考词');
    await page.waitForSelector('#unit-filter');
    await page.selectOption('#unit-filter', 'Unit1-1');
    const unitButton = page.locator('#book-unit-nav [data-comic-page="1"]').first();
    if (await unitButton.count() !== 1) throw new Error('Unit1-1 漫画入口缺失');
    await unitButton.click();
    await page.waitForSelector('#comics:not(.hidden)');
    await page.waitForSelector('#comic-image');
    await page.waitForFunction(() => document.querySelector('#comic-image')?.naturalWidth > 0);
    const navEvidence = {
      book: await page.locator('#book-filter').inputValue(),
      unit: await page.locator('#unit-filter').inputValue(),
      hash: await page.evaluate(() => location.hash),
      title: await page.locator('#comic-title').innerText(),
      imageWidth: await page.locator('#comic-image').evaluate((img) => img.naturalWidth),
    };
    report.evidence.navReach = navEvidence;
    if (navEvidence.book !== '必考词' || !navEvidence.unit.includes('Unit1-1') || navEvidence.hash !== '#comic-bikao-1' || navEvidence.imageWidth < 1) {
      throw new Error('S4c Unit 导航未到达漫画页');
    }
    await page.screenshot({ path: path.join(SHOTS, 's4d_01_nav_reach.png'), fullPage: true });
    report.screenshots.push('shots/s4d_01_nav_reach.png');
    await portrait.close();

    const portraitCard = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true });
    const cardPage = await portraitCard.newPage();
    cardPage.on('pageerror', (error) => report.pageErrors.push(`card: ${error.message}`));
    await cardPage.goto(`${URL}#words`, { waitUntil: 'load', timeout: 120000 });
    await cardPage.waitForSelector('#word-card[data-state="before"]');
    const before = await cardPage.locator('#word-card').evaluate((el) => ({
      state: el.getAttribute('data-state'),
      answerPanelCount: el.querySelectorAll('.answer-panel').length,
      answerPanelDisplay: el.querySelector('.answer-panel') ? getComputedStyle(el.querySelector('.answer-panel')).display : null,
      text: el.innerText,
    }));
    report.evidence.cardBefore = before;
    if (before.state !== 'before' || before.answerPanelCount !== 1 || before.answerPanelDisplay !== 'none' || before.text.includes('太阳散发') || before.text.includes('释义：')) {
      throw new Error('作答前泄露答案或释义');
    }
    await cardPage.screenshot({ path: path.join(SHOTS, 's4d_02_card_no_answer_before.png'), fullPage: true });
    report.screenshots.push('shots/s4d_02_card_no_answer_before.png');
    await portraitCard.close();

    const portraitComic = await browser.newContext({ viewport: { width: 768, height: 1024 }, deviceScaleFactor: 2, isMobile: true });
    const portraitComicPage = await portraitComic.newPage();
    portraitComicPage.on('pageerror', (error) => report.pageErrors.push(`ipad-portrait: ${error.message}`));
    await portraitComicPage.goto(`${URL}#comic-bikao-1`, { waitUntil: 'load', timeout: 120000 });
    await portraitComicPage.waitForSelector('#comics:not(.hidden)');
    await portraitComicPage.waitForFunction(() => document.querySelector('#comic-image')?.naturalWidth > 0);
    report.evidence.ipadPortrait = { viewport: { width: 768, height: 1024 }, title: await portraitComicPage.locator('#comic-title').innerText() };
    await portraitComicPage.screenshot({ path: path.join(SHOTS, 's4d_03_ipad_portrait.png'), fullPage: true });
    report.screenshots.push('shots/s4d_03_ipad_portrait.png');
    await portraitComic.close();

    const landscape = await browser.newContext({ viewport: { width: 1024, height: 768 }, deviceScaleFactor: 2, isMobile: false });
    const landscapePage = await landscape.newPage();
    landscapePage.on('pageerror', (error) => report.pageErrors.push(`ipad-landscape: ${error.message}`));
    await landscapePage.goto(`${URL}#comic-bikao-1`, { waitUntil: 'load', timeout: 120000 });
    await landscapePage.waitForSelector('#comics:not(.hidden)');
    await landscapePage.waitForFunction(() => document.querySelector('#comic-image')?.naturalWidth > 0);
    report.evidence.ipadLandscape = { viewport: { width: 1024, height: 768 }, title: await landscapePage.locator('#comic-title').innerText() };
    await landscapePage.screenshot({ path: path.join(SHOTS, 's4d_04_ipad_landscape.png'), fullPage: true });
    report.screenshots.push('shots/s4d_04_ipad_landscape.png');
    await landscape.close();

    if (report.pageErrors.length) throw new Error(`页面运行时错误：${report.pageErrors.join('；')}`);
    report.passed = true;
    report.capturedAt = new Date().toISOString();
    await fs.writeFile(path.join(SHOTS, 's4d_shots.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
    console.log(JSON.stringify(report, null, 2));
  } finally {
    await browser.close();
  }
}

main().catch((error) => { console.error(error.stack || error); process.exitCode = 1; });

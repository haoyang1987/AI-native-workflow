import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'shots');
const SINGLE = path.join(ROOT, 'dist', 'ECHO_MERGE_S4_v0.1.html');

async function evidence(page, checks) {
  const body = await page.locator('body').innerText();
  return { missing: checks.filter((x) => !body.includes(x)), excerpt: body.replace(/\s+/g, ' ').slice(0, 260) };
}

async function main() {
  await mkdir(SHOTS, { recursive: true });
  const fileUrl = pathToFileURL(SINGLE).href;
  const browser = await launchChromium();
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true });
  const page = await context.newPage();
  const pageErrors = [];
  page.on('pageerror', (error) => pageErrors.push(error.message));
  const report = { passed: false, browser: 'Playwright Chromium', executable: chromePath(), viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, screenshots: [], evidence: {} };
  try {
    await page.goto(`${fileUrl}#words`, { waitUntil: 'load' });
    await page.evaluate(() => localStorage.clear());
    await page.waitForSelector('#words.active .s4-word-card');
    report.evidence.words = await evidence(page, ['来源标签', 'Unit01-1', 'license=purchased-personal-use', '加入 FSRS']);
    if (report.evidence.words.missing.length) throw new Error(`词库截图证据缺失：${report.evidence.words.missing.join('、')}`);
    await page.locator('.s4-word-card').screenshot({ path: path.join(SHOTS, 's4_01_word_sources.png') });
    report.screenshots.push('shots/s4_01_word_sources.png');

    await page.goto(`${fileUrl}#comics`, { waitUntil: 'load' });
    await page.waitForSelector('#comics.active .s4-scene-card');
    report.evidence.comicsBefore = await evidence(page, ['补充词漫画', '第 6 页', 'purchased-personal-use']);
    const hotspot = page.locator('#comics.active .s4-hotspot').first();
    await hotspot.click();
    await page.waitForSelector('#comics.active .s4-pop');
    report.evidence.comics = await evidence(page, ['补充词漫画', '第 6 页', 'purchased-personal-use', '加入 FSRS']);
    if (report.evidence.comics.missing.length) throw new Error(`漫画截图证据缺失：${report.evidence.comics.missing.join('、')}`);
    await page.evaluate(() => { const header = document.querySelector('.s4-header'); if (header) header.style.position = 'static'; });
    await page.locator('#comics.active .s4-scene-card').screenshot({ path: path.join(SHOTS, 's4_02_comic_scene.png') });
    report.screenshots.push('shots/s4_02_comic_scene.png');

    await page.goto(`${fileUrl}#exam`, { waitUntil: 'load' });
    await page.waitForSelector('#exam.active .s4-option');
    report.evidence.examBefore = await evidence(page, ['2026 英语二', 'license=purchased-personal-use']);
    await page.locator('#exam.active .s4-option[data-opt="3"]').click();
    await page.waitForSelector('#exam.active .s4-feedback.correct');
    report.evidence.exam = await evidence(page, ['2026 英语二', '判分：正确', '答案依据']);
    if (report.evidence.exam.missing.length) throw new Error(`题库截图证据缺失：${report.evidence.exam.missing.join('、')}`);
    await page.locator('#exam.active .s4-card').screenshot({ path: path.join(SHOTS, 's4_03_exam_mcq.png') });
    report.screenshots.push('shots/s4_03_exam_mcq.png');

    if (pageErrors.length) throw new Error(`页面运行时错误：${pageErrors.join('；')}`);
    report.pageErrors = pageErrors;
    report.passed = true;
    report.capturedAt = new Date().toISOString();
    await writeFile(path.join(SHOTS, 's4_shots.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
    console.log(JSON.stringify(report, null, 2));
  } finally {
    await context.close();
    await browser.close();
  }
}

main().catch((error) => { console.error(error.stack || error); process.exitCode = 1; });

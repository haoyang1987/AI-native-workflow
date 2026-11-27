import { createRequire } from 'node:module';
import path from 'node:path';
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(import.meta.url);

function playwrightCorePath() {
  const candidates = [
    process.env.PLAYWRIGHT_CORE_PATH,
    path.join(ROOT, 'node_modules', 'playwright-core'),
    path.join(process.env.APPDATA || '', 'npm', 'node_modules', 'rea-agents', 'node_modules', 'playwright-core'),
  ].filter(Boolean);
  const found = candidates.find((candidate) => existsSync(path.join(candidate, 'package.json')));
  if (!found) throw new Error('找不到 Playwright Core；请先安装 Playwright Chromium 或设置 PLAYWRIGHT_CORE_PATH');
  return found;
}

export function chromePath() {
  const candidates = [
    process.env.CHROME_PATH,
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
  ].filter(Boolean);
  const found = candidates.find((candidate) => existsSync(candidate));
  if (!found) throw new Error('找不到 Chromium/Chrome 可执行文件');
  return found;
}

export function loadChromium() {
  const { chromium } = require(playwrightCorePath());
  return chromium;
}

export async function launchChromium(options = {}) {
  const chromium = loadChromium();
  return chromium.launch({ headless: true, executablePath: chromePath(), ...options });
}

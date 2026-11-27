import { createReadStream, existsSync, statSync } from 'node:fs';
import { mkdir, writeFile } from 'node:fs/promises';
import { spawn } from 'node:child_process';
import http from 'node:http';
import net from 'node:net';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = path.join(ROOT, 'dist', 'site');
const SHOTS = path.join(ROOT, 'shots');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.png': 'image/png',
  '.txt': 'text/plain; charset=utf-8',
};

async function freePort() {
  const probe = net.createServer();
  return new Promise((resolve, reject) => {
    probe.once('error', reject);
    probe.listen(0, '127.0.0.1', () => {
      const port = probe.address().port;
      probe.close(() => resolve(port));
    });
  });
}

async function waitForHttp(port, timeoutMs = 1800) {
  const started = Date.now();
  while (Date.now() - started < timeoutMs) {
    try {
      const response = await fetch(`http://127.0.0.1:${port}/index.html`);
      if (response.ok) return;
    } catch {
      // 服务尚未监听，继续短暂探测。
    }
    await new Promise((resolve) => setTimeout(resolve, 50));
  }
  throw new Error(`静态服务未在 ${timeoutMs}ms 内监听`);
}

async function startPythonServer() {
  const port = await freePort();
  return new Promise((resolve, reject) => {
    const child = spawn('python3', ['-m', 'http.server', String(port), '--bind', '127.0.0.1', '--directory', SITE], {
      stdio: 'ignore',
      windowsHide: true,
    });
    let settled = false;
    const fail = (error) => {
      if (settled) return;
      settled = true;
      child.kill();
      reject(error);
    };
    child.once('error', fail);
    child.once('exit', (code) => {
      if (!settled && code && code !== 0) fail(new Error(`python3 http.server 退出码 ${code}`));
    });
    waitForHttp(port).then(() => {
      if (settled) return;
      settled = true;
      resolve({
        port,
        type: 'python3 -m http.server',
        stop: () => { child.kill(); },
      });
    }).catch(fail);
  });
}

async function startNodeServer() {
  const server = http.createServer((request, response) => {
    try {
      const url = new URL(request.url || '/', 'http://127.0.0.1');
      const decoded = decodeURIComponent(url.pathname);
      const relative = decoded === '/' ? 'index.html' : decoded.replace(/^\/+/, '');
      const target = path.resolve(SITE, relative);
      if (!target.startsWith(`${SITE}${path.sep}`) && target !== SITE) {
        response.writeHead(403); response.end('Forbidden'); return;
      }
      if (!existsSync(target) || statSync(target).isDirectory()) {
        response.writeHead(404); response.end('Not found'); return;
      }
      const type = MIME[path.extname(target).toLowerCase()] || 'application/octet-stream';
      response.writeHead(200, { 'Content-Type': type, 'Cache-Control': 'no-cache' });
      createReadStream(target).pipe(response);
    } catch {
      response.writeHead(400); response.end('Bad request');
    }
  });
  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const address = server.address();
      resolve({
        server,
        port: address.port,
        type: 'node 内置 http.server（python3 不可用时的 Win11 回退）',
        stop: () => new Promise((done) => server.close(done)),
      });
    });
  });
}

async function startServer() {
  try {
    return await startPythonServer();
  } catch {
    return startNodeServer();
  }
}

async function waitApp(page) {
  await page.waitForSelector('.app-shell', { state: 'visible', timeout: 20000 });
}

async function checkRoute(page, base, route) {
  await page.evaluate((value) => { window.location.hash = `#/${value}`; }, route);
  try {
    await page.reload({ waitUntil: 'domcontentloaded', timeout: 20000 });
  } catch {
    // 离线刷新可能在网络层报告失败，但缓存页面仍会继续渲染；下面按页面证据判断。
  }
  await waitApp(page);
  const evidence = await page.evaluate((value) => {
    const body = document.body.innerText;
    const image = document.querySelector('.scene-board img');
    return {
      route: value,
      hasShell: Boolean(document.querySelector('.app-shell')),
      hasPageContent: Boolean(document.querySelector('.page')),
      hasExpectedText: value === 'today'
        ? body.includes('今日节奏')
        : value === 'english'
          ? body.includes('求职面试') && Boolean(document.querySelector('.scene-board'))
          : body.includes('复习') || body.includes('没有到期卡片'),
      imageLoaded: value === 'english' ? Boolean(image && image.naturalWidth > 0) : true,
      excerpt: body.replace(/\s+/g, ' ').slice(0, 180),
    };
  }, route);
  if (!evidence.hasShell || !evidence.hasPageContent || !evidence.hasExpectedText || !evidence.imageLoaded) {
    throw new Error(`离线页面证据不足：${JSON.stringify(evidence)}`);
  }
  return evidence;
}

async function main() {
  await mkdir(SHOTS, { recursive: true });
  const { port, type, stop } = await startServer();
  const browser = await launchChromium();
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 3,
    isMobile: true,
    serviceWorkers: 'allow',
  });
  const page = await context.newPage();
  const base = `http://127.0.0.1:${port}`;
  let passed = true;
  let error = null;
  let routes = [];
  let cacheNames = [];
  try {
    await page.goto(`${base}/index.html#/today`, { waitUntil: 'networkidle', timeout: 30000 });
    await waitApp(page);
    await page.evaluate(async () => {
      await navigator.serviceWorker.ready;
    });
    await page.reload({ waitUntil: 'networkidle', timeout: 30000 });
    await waitApp(page);
    const registration = await page.evaluate(async () => {
      const reg = await navigator.serviceWorker.ready;
      return { scope: reg.scope, controller: Boolean(navigator.serviceWorker.controller) };
    });
    if (!registration.controller) throw new Error(`Service Worker 未接管页面：${JSON.stringify(registration)}`);
    cacheNames = await page.evaluate(() => caches.keys());
    await context.setOffline(true);
    for (const route of ['today', 'english', 'review']) routes.push(await checkRoute(page, base, route));
  } catch (caught) {
    passed = false;
    error = caught.stack || String(caught);
  } finally {
    await context.setOffline(false).catch(() => {});
    await context.close();
    await browser.close();
    await stop();
  }
  const report = {
    passed,
    server: { type, base },
    browser: 'Playwright Chromium API（本机 Chrome executable）',
    executable: chromePath(),
    serviceWorker: { cacheNames },
    routes,
    error,
    checkedAt: new Date().toISOString(),
  };
  await writeFile(path.join(SHOTS, 'offline.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
  console.log(JSON.stringify(report, null, 2));
  if (!passed) process.exitCode = 1;
}

main().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
});

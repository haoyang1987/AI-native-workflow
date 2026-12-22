import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { mkdtemp, readdir, rm } from 'node:fs/promises';
import { homedir, tmpdir } from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

async function chromium() {
  if (process.env.CHROME_BIN) return process.env.CHROME_BIN;
  const cache = path.join(homedir(), '.cache/puppeteer/chrome-headless-shell');
  const versions = (await readdir(cache).catch(() => [])).sort((a, b) =>
    b.localeCompare(a, 'en', { numeric: true }),
  );
  for (const version of versions) {
    for (const arch of ['arm64', 'x64']) {
      const exe = path.join(cache, version, 'chrome-headless-shell-mac-' + arch, 'chrome-headless-shell');
      if (existsSync(exe)) return exe;
    }
  }
  return '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
}

/** Transport uses two inherited pipes; no debugger or HTTP listener is created. */
export async function openPage(htmlPath, { width = 1080, height = 1920, seed = 1, studio = true } = {}) {
  const profile = await mkdtemp(path.join(tmpdir(), 'k2-chrome-'));
  const proc = spawn(
    await chromium(),
    [
      '--headless',
      '--remote-debugging-pipe',
      '--user-data-dir=' + profile,
      '--disable-background-networking',
      '--no-first-run',
      '--no-default-browser-check',
      '--disable-component-update',
      '--disable-sync',
      '--disable-extensions',
      '--host-resolver-rules=MAP * ~NOTFOUND',
      '--no-proxy-server',
      '--use-angle=metal',
      '--disable-background-timer-throttling',
      '--disable-renderer-backgrounding',
      '--autoplay-policy=no-user-gesture-required',
      '--window-size=' + width + ',' + height,
      'about:blank',
    ],
    { stdio: ['ignore', 'ignore', 'pipe', 'pipe', 'pipe'] },
  );
  let serial = 0,
    ended = false,
    sessionId,
    stderr = '',
    fragments = [];
  const waiting = new Map();
  proc.stderr.on('data', (data) => {
    stderr = (stderr + data.toString()).slice(-4000);
  });
  function fail(error) {
    ended = true;
    for (const waiter of waiting.values()) waiter.reject(error);
    waiting.clear();
  }
  proc.once('error', fail);
  proc.once('exit', (code) => fail(new Error('Chrome exited ' + code + ' ' + stderr)));
  proc.stdio[3].on('error', fail);
  proc.stdio[4].on('data', (chunk) => {
    let start = 0,
      end;
    while ((end = chunk.indexOf(0, start)) >= 0) {
      fragments.push(chunk.subarray(start, end));
      const msg = JSON.parse(
        (fragments.length === 1 ? fragments[0] : Buffer.concat(fragments)).toString('utf8'),
      );
      fragments = [];
      start = end + 1;
      const entry = waiting.get(msg.id);
      if (!entry) continue;
      waiting.delete(msg.id);
      if (msg.error) entry.reject(new Error(JSON.stringify(msg.error)));
      else entry.resolve(msg.result);
    }
    if (start < chunk.length) fragments.push(chunk.subarray(start));
  });
  const send = (method, params = {}, sid = sessionId) =>
    new Promise((resolve, reject) => {
      if (ended) return reject(new Error('Chrome unavailable ' + stderr));
      const id = ++serial;
      const timer = setTimeout(() => {
        waiting.delete(id);
        reject(new Error('CDP timed out: ' + method));
      }, 60000);
      waiting.set(id, {
        resolve: (r) => {
          clearTimeout(timer);
          resolve(r);
        },
        reject: (e) => {
          clearTimeout(timer);
          reject(e);
        },
      });
      proc.stdio[3].write(JSON.stringify({ id, method, params, sessionId: sid }) + '\0');
    });
  async function evaluate(expression) {
    const result = await send('Runtime.evaluate', {
      expression,
      awaitPromise: true,
      returnByValue: true,
      userGesture: true,
    });
    if (result.exceptionDetails)
      throw new Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text);
    return result.result.value;
  }
  async function close() {
    if (proc.pid && proc.exitCode === null && proc.signalCode === null) {
      const exit = new Promise((r) => proc.once('exit', r));
      proc.kill('SIGTERM');
      const killer = setTimeout(() => proc.kill('SIGKILL'), 1800);
      await exit;
      clearTimeout(killer);
    }
    await rm(profile, { recursive: true, force: true, maxRetries: 3 });
  }
  try {
    const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
    sessionId = (await send('Target.attachToTarget', { targetId, flatten: true })).sessionId;
    await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });
    await send('Network.enable');
    await send('Network.setBlockedURLs', { urls: ['http://*', 'https://*', 'ws://*', 'wss://*'] });
    const url = pathToFileURL(path.resolve(htmlPath));
    url.searchParams.set('seed', String(seed));
    if (studio) url.searchParams.set('studio', '1');
    const nav = await send('Page.navigate', { url: url.href });
    if (nav.errorText) throw new Error(nav.errorText);
    const until = performance.now() + 20000;
    while (!(await evaluate("document.readyState==='complete' && !!window.__STUDIO__"))) {
      if (performance.now() > until) {
        const message = await evaluate('document.body?.innerText?.trim().slice(0,256)');
        throw new Error('Studio did not initialize in ' + htmlPath + (message ? ' — ' + message : ''));
      }
      await new Promise((r) => setTimeout(r, 20));
    }
    return {
      send,
      evaluate,
      close,
      screenshot: async () =>
        Buffer.from((await send('Page.captureScreenshot', { format: 'png' })).data, 'base64'),
    };
  } catch (error) {
    await close();
    throw error;
  }
}

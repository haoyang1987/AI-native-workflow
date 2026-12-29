import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import {
  existsSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync, writeFileSync,
} from "node:fs";
import { basename, dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const out = join(root, "output");
const browserEvidence = join(out, "browser_evidence");
const utf8 = new TextDecoder("utf-8", { fatal: true });
const statics = JSON.parse(utf8.decode(readFileSync(join(out, "VALIDATION.json"))));
const artifact = join(out, "k2_ref_library_v8_3_2.html");
const sha256 = bytes => createHash("sha256").update(bytes).digest("hex");
const storageKey = "k2IncubationReferenceVideoMarksV1";
const fields = [
  "项目", "方向", "机制分类", "参考原型视频", "视频链接", "优先级", "备注", "观察片段", "原作事实",
  "项目改造启发", "目标助手", "标记状态", "证据级",
];
const offlineProbe = "https://ux1-offline-probe.invalid/blocked-by-local-browser-test";
const originPath = process.env.ProgramFiles ?? "C:\\Program Files";
const x86Path = process.env["ProgramFiles(x86)"] ?? "C:\\Program Files (x86)";
const chrome = [
  join(originPath, "Google/Chrome/Application/chrome.exe"),
  join(x86Path, "Google/Chrome/Application/chrome.exe"),
  join(x86Path, "Microsoft/Edge/Application/msedge.exe"),
].find(existsSync);
const evidence = {
  stage: "UX1", result: "FAIL", artifact: statics.artifact, browserExecutable: chrome,
  viewport: { width: 1440, height: 980 }, checks: {}, files: [],
  interaction: "Chromium DevTools Input mouse and keyboard events, native file downloads, local file URLs",
};

const promiseWithDeadline = (promise, name, ms = 6000) => {
  let deadline;
  const timeout = new Promise((_, reject) => {
    deadline = setTimeout(() => reject(new Error("Timed out: " + name)), ms);
  });
  return Promise.race([promise, timeout]).finally(() => clearTimeout(deadline));
};

class DevTools {
  constructor(socket) {
    this.socket = socket;
    this.id = 0;
    this.pending = new Map();
    this.listeners = new Set();
    socket.addEventListener("message", ({ data }) => {
      const message = JSON.parse(data);
      if (message.id) {
        this.pending.get(message.id)?.(message);
        return;
      }
      for (const listener of this.listeners) listener(message);
    });
  }

  async send(method, params = {}, sessionId) {
    const id = ++this.id;
    const result = new Promise((resolve, reject) => {
      this.pending.set(id, message => {
        if (message.error) reject(new Error(method + " " + JSON.stringify(message.error)));
        else resolve(message.result);
      });
      this.socket.send(JSON.stringify({ id, method, params, sessionId }));
    });
    try {
      return await promiseWithDeadline(result, method);
    } finally {
      this.pending.delete(id);
    }
  }

  next(method, sessionId, predicate = () => true) {
    let listener;
    const event = new Promise(resolve => {
      listener = message => {
        if (message.method === method && message.sessionId === sessionId && predicate(message.params)) {
          resolve(message.params);
        }
      };
      this.listeners.add(listener);
    });
    return promiseWithDeadline(event, method).finally(() => this.listeners.delete(listener));
  }
}

const hitTest = selector => {
  const element = document.querySelector(selector);
  if (!element || element.getClientRects().length === 0) return null;
  const point = () => {
    const box = element.getBoundingClientRect();
    const x = Math.round((Math.max(0, box.left) + Math.min(innerWidth, box.right)) / 2);
    const y = Math.round((Math.max(0, box.top) + Math.min(innerHeight, box.bottom)) / 2);
    return element.contains(document.elementFromPoint(x, y)) ? { x, y } : null;
  };
  const initial = point();
  if (initial) return initial;
  element.scrollIntoView({ block: "center", inline: "nearest", behavior: "instant" });
  return point();
};

class Page {
  constructor(client, sessionId, contextId, profile) {
    this.client = client;
    this.id = sessionId;
    this.contextId = contextId;
    this.profile = profile;
    this.exceptions = [];
    this.requests = new Map();
    this.http = [];
    this.blocked = [];
    this.listener = ({ method, params, sessionId: session }) => {
      if (session !== this.id) return;
      if (method === "Runtime.exceptionThrown") this.exceptions.push(params.exceptionDetails);
      if (method === "Network.requestWillBeSent" && /^https?:/i.test(params.request.url)) {
        this.requests.set(params.requestId, params.request.url);
        this.http.push(params.request.url);
      }
      if (method === "Network.loadingFailed" && this.requests.has(params.requestId)) {
        this.blocked.push({ url: this.requests.get(params.requestId), reason: params.blockedReason,
          error: params.errorText });
      }
    };
    client.listeners.add(this.listener);
  }

  send(method, params) {
    return this.client.send(method, params, this.id);
  }

  async read(fn, ...args) {
    const expression = "(" + fn.toString() + ")(" + args.map(arg => JSON.stringify(arg)).join(",") + ")";
    const { result, exceptionDetails } = await this.send("Runtime.evaluate", {
      expression, returnByValue: true, awaitPromise: true,
    });
    if (exceptionDetails) throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
    return result.value;
  }

  async navigate(path, seed) {
    let script;
    if (seed) {
      script = await this.send("Page.addScriptToEvaluateOnNewDocument", {
        source: "localStorage.setItem(" + JSON.stringify(storageKey) + ", " + JSON.stringify(seed) + ");",
      });
    }
    const loaded = this.client.next("Page.loadEventFired", this.id);
    await Promise.all([loaded, this.send("Page.navigate", { url: pathToFileURL(path).href })
      .then(result => assert.equal(result.errorText, undefined))]);
    if (script) await this.send("Page.removeScriptToEvaluateOnNewDocument", { identifier: script.identifier });
    assert.equal(await this.read(() => document.characterSet), "UTF-8");
    assert.equal(await this.read(() => location.protocol), "file:");
  }

  async reload() {
    await Promise.all([this.client.next("Page.loadEventFired", this.id), this.send("Page.reload", { ignoreCache: true })]);
  }

  async click(selector) {
    const point = await this.read(hitTest, selector);
    assert.ok(point, "Element is hidden or covered: " + selector);
    for (const type of ["mousePressed", "mouseReleased"]) {
      await this.send("Input.dispatchMouseEvent", { type, ...point, button: "left", clickCount: 1 });
    }
  }

  async key(key, code, windowsVirtualKeyCode, modifiers = 0) {
    for (const type of ["rawKeyDown", "keyUp"]) {
      await this.send("Input.dispatchKeyEvent", { type, key, code, windowsVirtualKeyCode, modifiers });
    }
  }

  async fill(selector, value) {
    await this.click(selector);
    await this.key("a", "KeyA", 65, 2);
    if (value) await this.send("Input.insertText", { text: value });
    else await this.key("Backspace", "Backspace", 8);
    assert.equal(await this.read(sel => document.querySelector(sel).value, selector), value);
  }

  async chooseSozai(selector) {
    await this.read(sel => document.querySelector(sel).focus(), selector);
    await this.key("End", "End", 35);
    await this.key("ArrowUp", "ArrowUp", 38);
    assert.equal(await this.read(sel => document.querySelector(sel).value, selector), "Sozai");
  }

  async visible(selector) {
    return this.read(sel => !!document.querySelector(sel)?.getClientRects().length, selector);
  }

  async mark(id) {
    return this.read((sel, key) => {
      const card = document.querySelector(sel);
      return {
        id: card.dataset.videoId, status: card.dataset.videoStatus,
        active: card.querySelector("button.mark-btn.active").dataset.mark,
        note: card.querySelector(".video-note").value, observe: card.querySelector(".video-observe").value,
        target: card.querySelector(".video-target").value, stored: JSON.parse(localStorage.getItem(key))[card.dataset.videoId],
      };
    }, id, storageKey);
  }

  async download(ext, name) {
    const willBegin = this.client.next("Browser.downloadWillBegin");
    const completed = this.client.next("Browser.downloadProgress", undefined, event => event.state === "completed");
    const [started, done] = await Promise.all([willBegin, completed, this.click("#export-" + ext)]);
    assert.equal(started.guid, done.guid);
    assert.equal(started.suggestedFilename, "参考原型库_已选视频." + ext);
    assert.ok(started.url.startsWith("blob:"));
    const bytes = readFileSync(join(this.profile, "downloads", started.guid));
    saveEvidence(name + "." + ext, bytes);
    return bytes;
  }

  async close() {
    this.client.listeners.delete(this.listener);
    await this.client.send("Target.disposeBrowserContext", { browserContextId: this.contextId });
  }
}

function saveEvidence(name, bytes) {
  const path = join(browserEvidence, name);
  writeFileSync(path, bytes);
  evidence.files.push({ path, bytes: bytes.length, sha256: sha256(bytes) });
}

async function openPage(client, profile) {
  const { browserContextId } = await client.send("Target.createBrowserContext", { disposeOnDetach: true });
  const { targetId } = await client.send("Target.createTarget", { url: "about:blank", browserContextId });
  const { sessionId } = await client.send("Target.attachToTarget", { targetId, flatten: true });
  const page = new Page(client, sessionId, browserContextId, profile);
  await Promise.all([page.send("Page.enable"), page.send("Runtime.enable"), page.send("Network.enable"),
    page.send("Emulation.setDeviceMetricsOverride", { ...evidence.viewport, deviceScaleFactor: 1, mobile: false }),
    client.send("Browser.setDownloadBehavior", { behavior: "allowAndName", browserContextId, eventsEnabled: true,
      downloadPath: join(profile, "downloads") })]);
  await page.send("Network.setBlockedURLs", { urls: ["http://*", "https://*", "ws://*", "wss://*"] });
  return page;
}

function csvRows(bytes) {
  assert.ok(bytes.subarray(0, 3).equals(Buffer.from([0xef, 0xbb, 0xbf])), "Expected UTF-8 CSV BOM");
  const csv = utf8.decode(bytes);
  const quotedField = /"((?:[^"]|"")*)"([,\n]|$)/gy;
  const records = [];
  let record = [];
  while (quotedField.lastIndex < csv.length) {
    const match = quotedField.exec(csv);
    assert.ok(match, "Unexpected CSV field quoting");
    record.push(match[1].replaceAll('""', '"'));
    if (match[2] !== ",") {
      records.push(record);
      record = [];
    }
  }
  assert.equal(record.length, 0);
  return records;
}

async function checkDownloads(page, name) {
  const json = JSON.parse(utf8.decode(await page.download("json", name)));
  const [csvHeader, ...csv] = csvRows(await page.download("csv", name));
  assert.deepEqual(csvHeader, fields);
  assert.ok(json.every(row => row && typeof row === "object" && !Array.isArray(row)));
  for (const row of json) assert.deepEqual(Object.keys(row), fields);
  assert.deepEqual(csv, json.map(row => fields.map(key => row[key])));
  return { json, csvHeader };
}

const select = (attribute, value) => "[" + attribute + "=" + JSON.stringify(value) + "]";
const tab = value => select("data-project-tab", value);
const row = value => ".video-card" + select("data-video-id", value);
const clip = value => select("data-w6-clip", value);
const label = value => ".mark-btn" + select("data-mark", value);
const w6Jump = 'a[href="#dir-inc-w6-84"]';
const legacyNote = '旧标记兼容, "双引号"';
const legacyObserve = "00:11–00:15";

async function markAndFill(page, card, status, note, observe) {
  await page.click(card + " " + label(status));
  await page.fill(card + " .video-note", note);
  await page.fill(card + " .video-observe", observe);
  await page.chooseSozai(card + " .video-target");
  const mark = await page.mark(card);
  assert.deepEqual(mark.stored, { status, note, observe, target: "Sozai" });
  assert.equal(mark.active, status);
  return mark;
}

async function testBase(client, profile) {
  const page = await openPage(client, profile);
  await page.navigate(join(root, "raw", "base_v8_3_1.html"));
  const id = await page.read(() => document.querySelector('[data-dir-id="k2-growth"] .video-card').dataset.videoId);
  const card = row(id);
  const details = '[data-dir-id="k2-growth"] details:has(' + card + ')';
  if (!(await page.read(sel => document.querySelector(sel).open, details))) {
    await page.click(details + " > summary");
  }
  const mark = await markAndFill(page, card, "已选", legacyNote, legacyObserve);
  const downloads = await checkDownloads(page, "v8_3_1_browser_sample");
  assert.equal(downloads.json.length, 1);
  assert.equal(downloads.json[0]["备注"], legacyNote);
  assert.equal(downloads.json[0]["观察片段"], legacyObserve);
  assert.equal(downloads.json[0]["目标助手"], "Sozai");
  const seed = await page.read(key => localStorage.getItem(key), storageKey);
  assert.deepEqual(page.exceptions, []);
  assert.deepEqual(page.http, []);
  evidence.checks.baselineExport = {
    result: "PASS", fields: downloads.csvHeader, rowCount: downloads.json.length, legacyMark: mark,
  };
  await page.close();
  return { seed, mark, rows: downloads.json };
}

async function checkTabsAndAnchors(page) {
  const inventories = await page.read(() => Object.fromEntries(
    ["direction", "video", "daily", "research"].map(kind => [
      kind, document.querySelectorAll('[data-kind="' + kind + '"]').length,
    ])));
  assert.deepEqual(inventories, { direction: 64, video: 207, daily: 40, research: 4 });
  const allAnchors = await page.read(() => {
    const ids = [...document.querySelectorAll("[id]")].map(element => element.id);
    const targets = [...document.querySelectorAll('a[href^="#"]')].map(a => a.hash.slice(1));
    return { count: ids.length, distinct: new Set(ids).size, targets: targets.length,
      unresolved: targets.filter(id => !document.getElementById(decodeURIComponent(id))) };
  });
  assert.equal(allAnchors.count, allAnchors.distinct);
  assert.deepEqual(allAnchors.unresolved, []);
  assert.ok(await page.visible("#k2-growth"));
  assert.ok(!(await page.visible("#dir-inc-w6-84")));
  await page.click('a[href="#k2-growth"]');
  const k2Position = await anchorPosition(page, "#k2-growth");
  await page.click(tab("灵感日报"));
  assert.ok(await page.visible("#daily-intel"));
  assert.ok(!(await page.visible("#direction-section")));
  const readDaily = () => page.read(() => [...document.querySelectorAll(".daily-card")]
    .filter(element => element.getClientRects().length)
    .map(element => ({ id: element.id, date: element.dataset.date, topics: element.dataset.topics })));
  const daily = await readDaily();
  assert.equal(daily.length, 40);
  assert.equal(daily.filter(item => item.date === "2026-11-23").length, 8);
  await page.click('.date-nav a[href="#daily-2026-11-23"]');
  assert.equal(await page.read(() => location.hash), "#daily-2026-11-23");
  assert.ok(await page.visible("#daily-2026-11-23"));
  await page.click('button[data-topic="K2"]');
  const topical = await readDaily();
  assert.ok(topical.length > 0 && topical.length < 40);
  assert.ok(topical.every(item => item.topics.split(" ").includes("K2")));
  await page.click('button[data-topic="all"]');
  await page.fill("#search", "先抽建筑产线");
  assert.deepEqual((await readDaily()).map(item => item.id), ["daily-20261123-01"]);
  await page.fill("#search", "");
  await page.click(tab("新孵化项目"));
  await page.click(w6Jump);
  assert.ok(await page.visible("#dir-inc-w6-84"));
  assert.ok(!(await page.visible("#daily-intel")));
  assert.ok(await page.visible(tab("新孵化项目") + ".active"));
  evidence.checks.tabsAndAnchors = { result: "PASS", inventories, anchors: allAnchors,
    k2Position, w6Position: await anchorPosition(page, "#dir-inc-w6-84"),
    dailyVisible: daily.length, nov23Visible: 8, k2TopicVisible: topical.length, dailySearch: "daily-20261123-01" };
}

async function anchorPosition(page, selector) {
  const position = await page.read(sel => ({
    top: document.querySelector(sel).getBoundingClientRect().top,
    stickyBottom: document.getElementById("subnav").getBoundingClientRect().bottom, viewport: innerHeight,
  }), selector);
  assert.ok(position.top + 2 >= position.stickyBottom && position.top < position.viewport, JSON.stringify(position));
  return position;
}

async function visibleClips(page) {
  return page.read(() => [...document.querySelectorAll("[data-w6-clip]")]
    .filter(element => element.getClientRects().length).map(element => element.dataset.w6Clip));
}

async function checkFiltersAndClips(page) {
  const mapping = statics.links.w6_video_crosswalk;
  const all = mapping.map(row => row.key);
  assert.deepEqual(await visibleClips(page), all);
  const evidenceGroups = {};
  for (const level of ["A", "B", "C"]) {
    await page.click(".ev-filter" + select("data-ev", level));
    const matched = mapping.filter(item => item.evidence === level).map(item => item.key);
    assert.deepEqual(await visibleClips(page), matched);
    evidenceGroups[level] = matched;
  }
  await page.click('.ev-filter[data-ev="all"]');
  for (const [level, id] of [["P1", "#dir-inc-w6-87"], ["P2", "#dir-inc-w6-89"], ["P0", "#dir-inc-w6-84"]]) {
    await page.click(".priority-filter" + select("data-priority", level));
    assert.ok(await page.visible(id));
    assert.deepEqual(await visibleClips(page), level === "P0" ? all : []);
  }
  await page.click('.priority-filter[data-priority="all"]');
  await page.fill("#search", "GIANT RUSH!");
  assert.deepEqual(await visibleClips(page), ["86_1", "86_2"]);
  await page.fill("#search", "异色掉级");
  assert.deepEqual(await visibleClips(page), ["86_1", "86_2"]);
  await page.fill("#search", "86_2");
  assert.deepEqual(await visibleClips(page), ["86_2"]);
  await page.fill("#search", "");
  assert.deepEqual(await visibleClips(page), all);
  evidence.checks.filters = {
    result: "PASS", evidenceGroups, priorities: ["P0", "P1", "P2"], search: ["GIANT RUSH!", "异色掉级", "86_2"],
  };

  const expanded = [];
  for (const item of mapping) {
    const selector = clip(item.key);
    await page.click(selector + " > details > summary");
    const state = await page.read(sel => {
      const block = document.querySelector(sel);
      const card = block.closest(".video-card");
      const detail = block.querySelector("details");
      return { open: detail.open, visible: !!detail.querySelector("p").getClientRects().length,
        labels: [...block.querySelectorAll("dt")].map(dt => dt.textContent),
        firstThree: block.querySelector("dd").textContent, details: detail.innerText,
        href: card.querySelector('a[href^="http"]').getAttribute("href"), cardId: card.id };
    }, selector);
    assert.ok(state.open && state.visible);
    assert.deepEqual(state.labels, ["首 3 秒", "主体", "结尾"]);
    assert.ok(state.details.includes(item.coverage) && state.details.includes("逐帧微调"));
    assert.equal(state.href, item.url);
    assert.equal(state.cardId, item.card_dom_id);
    expanded.push({ key: item.key, cardId: state.cardId, firstThree: state.firstThree, link: state.href });
    await page.click(selector + " > details > summary");
    assert.equal(await page.read(sel => document.querySelector(sel + " > details").open, selector), false);
  }
  await page.click("#w6-clip-scope > summary");
  const scope = await page.read(() => document.querySelector("#w6-clip-scope").innerText);
  assert.ok(["1292.6", "前 3 分钟", "(5)", "(16)", "(22)", "(23)", "【假设】"].every(token => scope.includes(token)));
  await page.click("#w6-clip-scope > summary");
  await page.click(clip("86_1") + " > details > summary");
  const correction = await page.read(() => document.querySelector('[data-w6-clip="86_1"] details').innerText);
  assert.ok(["同色小人", "掉级缩小", "终点踢 Boss", "无合球或合成决策"].every(token => correction.includes(token)));
  await page.read(() => {
    const panel = document.querySelector('#w6-clip-86-1');
    const stickyBottom = document.querySelector("#subnav").getBoundingClientRect().bottom;
    window.scrollBy({ top: panel.getBoundingClientRect().top - stickyBottom - 70, behavior: "instant" });
  });
  const shot = await page.send("Page.captureScreenshot", { format: "png", fromSurface: true });
  saveEvidence("w6_86_browser.png", Buffer.from(shot.data, "base64"));
  await page.click(clip("86_1") + " > details > summary");
  evidence.checks.clipPanels = { result: "PASS", expanded, scopeAndTheory: [5, 16, 22, 23], correction: true };
}

async function checkMarksAndExport(page, legacy) {
  const selected = row("v-w6-84-3-inc-w6-84");
  const high = row("v-w6-86-1-inc-w6-86");
  const excluded = row("v-w6-86-2-inc-w6-86");
  const first = await markAndFill(page, selected, "已选", '剪法测试, "闭合"', "00:18–00:21");
  const second = await markAndFill(page, high, "高优先级", "核对 86 收同色", "00:10–00:13");
  await page.click(excluded + " " + label("已排除"));
  const third = await page.mark(excluded);
  assert.equal(third.stored.status, "已排除");
  assert.equal(await page.read(sel => getComputedStyle(document.querySelector(sel)).opacity, excluded), "0.55");
  await page.reload();
  assert.deepEqual(await page.mark(row(legacy.mark.id)), legacy.mark);
  await page.click(w6Jump);
  const actual = [await page.mark(selected), await page.mark(high), await page.mark(excluded)];
  assert.deepEqual(actual, [first, second, third]);
  const statusFilters = {};
  for (const [status, wanted] of [["已排除", ["86_2"]], ["已选", ["84_3"]], ["高优先级", ["86_1"]],
    ["未选", ["84_1", "84_2", "85_1", "85_2", "85_3"]]]) {
    await page.click(".video-filter" + select("data-video-filter", status));
    statusFilters[status] = await visibleClips(page);
    assert.deepEqual(statusFilters[status], wanted);
  }
  await page.click('.video-filter[data-video-filter="all"]');
  assert.equal((await visibleClips(page)).length, 8);
  const downloads = await checkDownloads(page, "v8_3_2_browser_sample");
  assert.deepEqual(downloads.json.slice(0, 1), legacy.rows);
  assert.equal(downloads.json.length, 3);
  const newRows = downloads.json.slice(1);
  for (const [index, key] of ["84_3", "86_1"].entries()) {
    const old = actual[index];
    const source = statics.links.w6_video_crosswalk.find(item => item.key === key);
    const entry = newRows[index];
    assert.equal(entry["视频链接"], source.url);
    assert.equal(entry["备注"], old.note);
    assert.equal(entry["观察片段"], old.observe);
    assert.equal(entry["目标助手"], old.target);
    assert.equal(entry["标记状态"], old.status);
    assert.equal(entry["证据级"], source.evidence);
  }
  assert.ok(newRows[1]["方向"].includes("收同色变大/终点踢 Boss"));
  assert.ok(newRows[1]["原作事实"].includes("掉级缩小"));
  assert.ok(!downloads.json.some(entry => entry["视频链接"].endsWith("clUiLhAnHDQ")));
  evidence.checks.marksAndReload = { result: "PASS", storageKey, marksAfterReload: actual,
    originalMarkAfterReload: legacy.mark, statusFilters, excludedOpacity: 0.55 };
  evidence.checks.currentDownloads = {
    result: "PASS", fields: downloads.csvHeader, rowCount: downloads.json.length, legacyRowPreserved: true,
    exportedVideoUrls: downloads.json.map(item => item["视频链接"]), excludedRowOmitted: true,
  };
}

async function offlineCheck(page) {
  assert.deepEqual(page.http, []);
  assert.deepEqual(page.exceptions, []);
  const result = await page.read(url => fetch(url).then(() => "UNEXPECTED_RESPONSE", () => "blocked"), offlineProbe);
  assert.equal(result, "blocked");
  assert.deepEqual(page.http, [offlineProbe]);
  assert.ok(page.blocked.some(row => row.url === offlineProbe && row.reason === "inspector"));
  evidence.checks.offline = {
    result: "PASS", policy: "CDP blocked all HTTP(S)/WS(S); browser DNS and loopback-only proxy deny external access",
    libraryHttpRequests: 0, probe: page.blocked, scriptExceptions: page.exceptions,
  };
}

function startBrowser(profile) {
  assert.ok(chrome, "Installed Chrome or Edge was not found");
  const child = spawn(chrome, [
    "--headless=new", "--no-sandbox", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--disable-extensions",
    "--disable-background-networking", "--disable-component-update", "--disable-sync", "--disable-quic",
    "--host-resolver-rules=MAP * ~NOTFOUND", "--proxy-server=http://127.0.0.1:9", "--proxy-bypass-list=<-loopback>",
    "--remote-debugging-address=127.0.0.1", "--remote-debugging-port=0",
    "--user-data-dir=" + profile, "about:blank",
  ], { stdio: ["ignore", "ignore", "pipe"], windowsHide: true });
  const safe = realpathSync(profile);
  assert.equal(dirname(safe), realpathSync(out));
  assert.ok(basename(safe).startsWith(".ux1-chrome-"));
  child.once("close", () => {
    rmSync(safe, { recursive: true, force: true });
  });
  return child;
}

async function connect(child) {
  let stderr = "";
  const address = await promiseWithDeadline(new Promise((resolve, reject) => {
    child.once("error", reject);
    child.once("exit", code => reject(new Error("Browser exited before CDP was ready (" + code + ")\n" + stderr)));
    child.stderr.on("data", chunk => {
      stderr = (stderr + chunk).slice(-12000);
      const match = stderr.match(/DevTools listening on (ws:\/\/127\.0\.0\.1:\d+\/devtools\/browser\/[0-9a-f-]+)/);
      if (match) resolve(match[1]);
    });
  }), "local browser CDP");
  const socket = new WebSocket(address);
  await promiseWithDeadline(new Promise((resolve, reject) => {
    socket.addEventListener("open", resolve, { once: true });
    socket.addEventListener("error", () => reject(new Error("Local CDP connection failed")), { once: true });
  }), "local browser WebSocket");
  return new DevTools(socket);
}

async function main() {
  assert.deepEqual(statics.export.fields, fields);
  assert.equal(sha256(readFileSync(artifact)), statics.artifact.sha256);
  mkdirSync(browserEvidence, { recursive: true });
  const profile = mkdtempSync(join(out, ".ux1-chrome-"));
  const child = startBrowser(profile);
  let diagnostics = "";
  child.stderr.on("data", chunk => { diagnostics = (diagnostics + chunk).slice(-12000); });
  let client;
  try {
    client = await connect(child);
    evidence.browserVersion = await client.send("Browser.getVersion");
    const legacy = await testBase(client, profile);
    const page = await openPage(client, profile);
    await page.navigate(artifact, legacy.seed);
    assert.deepEqual(await page.mark(row(legacy.mark.id)), legacy.mark);
    await checkTabsAndAnchors(page);
    await checkFiltersAndClips(page);
    await checkMarksAndExport(page, legacy);
    await offlineCheck(page);
    await page.close();
    evidence.result = "PASS";
  } catch (error) {
    evidence.browserDiagnostics = diagnostics;
    throw error;
  } finally {
    if (client) {
      await client.send("Browser.close").catch(error => console.error(error.message));
      client.socket.close();
    } else {
      child.kill();
    }
  }
}

try {
  await main();
} catch (error) {
  evidence.error = error.stack;
  console.error(error.stack);
  process.exitCode = 1;
}
writeFileSync(join(out, "BROWSER_VALIDATION.json"), JSON.stringify(evidence, null, 2) + "\n", "utf8");
console.log(JSON.stringify({ result: evidence.result, checks: Object.keys(evidence.checks), files: evidence.files.length }));

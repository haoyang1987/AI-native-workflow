/* Optional development check. Run with an existing Playwright Chromium installation. */
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { execFileSync } = require("node:child_process");
const crypto = require("node:crypto");
const out = path.resolve(__dirname, "..");
const evidence = path.join(out,"evidence");
const preview = pathToFileURL(path.join(out,"preview","index.html")).href;
const digest = b => crypto.createHash("sha256").update(b).digest("hex");
function viaStdio(route) {
  const message = execFileSync("python3",[path.join(out,"app","serve.py"),"--stdio"],{
    input:"GET "+route+" HTTP/1.0\r\nHost: localhost\r\n\r\n", maxBuffer:32*1024*1024,
    stdio:["pipe","pipe","pipe"]
  });
  const offset = message.indexOf("\r\n\r\n");
  assert(offset>0);
  const headers = message.subarray(0,offset).toString("utf8");
  return {code:Number(headers.match(/^HTTP\/1\.[01] (\d+)/)[1]),
    type:headers.match(/Content-Type: ([^\r\n]+)/i)[1],
    body:message.subarray(offset+4)};
}
async function run() {
  const args=process.env.K2_CHROME_SINGLE_PROCESS==="1" ?
    ["--single-process","--in-process-gpu","--no-zygote","--disable-gpu"] : [];
  const browser=await chromium.launch({executablePath:process.env.K2_CHROME || undefined,args});
  try {
    const page=await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
    const errors=[], external=[];
    page.on("pageerror",e=>errors.push(e.message));
    await page.route(/^https?:\/\//,route=>{external.push(route.request().url());return route.abort();});
    await page.goto(preview);
    await page.locator(".card").first().waitFor();
    const info=()=>page.evaluate(()=>({
      category:document.querySelector(".tab[aria-pressed=true]").innerText,
      result:document.querySelector("#result").innerText,
      countOnPage:document.querySelectorAll(".card").length,
      titles:[...document.querySelectorAll(".card-title")].slice(0,4).map(e=>e.textContent),
      viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
      columns:getComputedStyle(document.querySelector("#cards")).gridTemplateColumns
    }));
    async function shot(name) {
      await page.evaluate(()=>Promise.all([...document.querySelectorAll("img")].filter(
        img=>img.getBoundingClientRect().top < innerHeight).map(img=>img.decode())));
      await page.screenshot({path:path.join(evidence,name+".png"),animations:"disabled"});
    }
    const checks={browser:browser.version(),desktop:await info()};
    assert.equal(checks.desktop.result,"207 张视频卡");
    assert.equal(await page.locator("iframe,video").count(),0);
    await shot("desktop");
    await page.locator("#search").fill("Dome Keeper");
    await page.getByLabel("项目",{exact:true}).selectOption("K2 新包装方向");
    checks.combined=await info();assert(checks.combined.countOnPage>0 && checks.combined.countOnPage<16);
    await shot("filtered");
    await page.locator("#clear").click();
    await page.getByRole("button",{name:"下一页",exact:true}).click();
    checks.page2=await info();assert.notDeepEqual(checks.page2.titles,checks.desktop.titles);
    await page.locator("#sort").selectOption("title");checks.titleSort=await info();
    await page.locator("#sort").selectOption("featured");
    await page.locator("#search").fill("ZZzNoSuchGame13579");assert.equal(await page.locator(".empty h3").innerText(),"没有匹配的素材");
    await page.locator(".empty button").click();
    await page.locator("[data-kind=direction]").click();
    checks.direction=await info();
    await page.locator(".card-title").first().click();
    assert.equal(await page.locator("dialog[open] .related").count(),3);
    await page.locator(".related").first().click();
    assert.equal(await page.locator(".k2p").getAttribute("data-state"),"idle");
    assert.equal(await page.locator("iframe,video").count(),0);
    assert.equal(await page.locator(".k2p-link").getAttribute("href"),"https://www.youtube.com/watch?v=jkb4F7OuB0A");
    await page.keyboard.press("Escape");assert.equal(await page.locator("dialog[open]").count(),0);
    await page.locator("[data-kind=daily]").click();checks.daily=await info();
    await page.getByLabel("日期",{exact:true}).selectOption("2026-11-23");
    assert.equal((await info()).result,"8 张日报");
    await page.locator("[data-kind=research]").click();checks.research=await info();assert.equal(checks.research.countOnPage,4);
    await page.locator("[data-kind=video]").click();
    for (const w of [320,390,768,1440]) {
      await page.setViewportSize({width:w,height:w<400?844:1000});
      const metrics=await info();assert.equal(metrics.documentWidth,w);
      checks["layout"+w]=metrics;
    }
    await page.setViewportSize({width:390,height:844});await page.evaluate(()=>scrollTo(0,0));await shot("mobile");
    await page.locator("#search").fill("Dome Keeper");
    await page.getByLabel("项目",{exact:true}).selectOption("K2 新包装方向");
    await page.locator("#collection-title").evaluate(e=>e.scrollIntoView());
    await shot("mobile-filtered");checks.mobileFilter=await info();
    assert.equal(await page.locator("iframe,video").count(),0);
    assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
    checks.pageErrors=errors;checks.externalRequestsBeforePlayback=external.length;
    const db=path.join(out,"data","library.sqlite");
    const before=digest(await fs.readFile(db));
    const first=viaStdio("/api/catalog"), restart=viaStdio("/api/catalog");
    assert.equal(first.code,200);assert.equal(restart.code,200);assert(first.body.equals(restart.body));
    const snapshot=await fs.readFile(path.join(out,"preview","catalog.js"));
    assert(snapshot.equals(Buffer.concat([Buffer.from("window.K2_CATALOG="),first.body,Buffer.from(";\n")])));
    const after=digest(await fs.readFile(db));assert.equal(before,after);
    const contents=JSON.parse(first.body);
    const health={transport:"独立启动两次 serve.py --stdio，以标准流驱动同一 HTTP 请求处理器",counts:contents.counts,
      indexed:contents.indexed,dbBefore:before,dbAfter:after,catalogueFirst:digest(first.body),
      catalogueAfterRestart:digest(restart.body),fileSnapshotMatchesHTTP:true};
    assert.equal(viaStdio("/data/library.sqlite").code,404);
    // Open the HTTP-mode frontend using the real application's response bytes (no TCP listener).
    await page.unroute(/^https?:\/\//);
    const transportOrigins=new Set(["http://127.0.0.1:8788","http://library.invalid"]);
    await page.route(/^https?:\/\//,async route=>{
      const url=new URL(route.request().url());
      if(!transportOrigins.has(url.origin)){
        external.push(url.href);return route.abort();
      }
      const r=viaStdio(url.pathname);
      await route.fulfill({status:r.code,contentType:r.type,body:r.body});
    });
    await page.goto("http://127.0.0.1:8788/preview/");await page.locator(".card").first().waitFor();
    health.browserHTTP=await info();assert.equal(health.browserHTTP.result,"207 张视频卡");
    assert.equal(await page.locator("#focus-action-label").innerText(),"页内预览");
    await page.goto("http://library.invalid/preview/");await page.locator(".card").first().waitFor();
    assert.equal(await page.locator("#mode-label").innerText(),"内网预览");
    assert.equal(await page.locator("#focus-action-label").innerText(),"查看片源");
    await page.locator("#focus-play").click();
    const privateFallback={media:await page.locator("iframe,video").count(),
      status:await page.locator(".k2p-status").innerText(), externalRequests:external.length,
      original:await page.locator(".k2p-link").getAttribute("href")};
    assert.equal(privateFallback.media,0);assert.equal(privateFallback.externalRequests,0);
    assert.equal(privateFallback.original,"https://www.youtube.com/watch?v=jkb4F7OuB0A");
    checks.privateOriginFallback=privateFallback;
    assert.deepEqual(errors,[]);
    await fs.writeFile(path.join(evidence,"persistence.json"),JSON.stringify(health,null,2)+"\n");
    await fs.writeFile(path.join(evidence,"ui-check.json"),JSON.stringify(checks,null,2)+"\n");
    console.log("OK",checks.desktop.result,checks.combined.result,checks.layout390.columns,health.counts);
  } finally {await browser.close();}
}
run().catch(e=>{console.error(e);process.exitCode=1;});

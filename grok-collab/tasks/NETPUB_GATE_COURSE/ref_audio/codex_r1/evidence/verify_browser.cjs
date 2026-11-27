const fs = require("fs");
const path = require("path");
const os = require("os");
const {pathToFileURL} = require("url");
const {chromium} = require(path.join(os.homedir(),".cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright"));
const root = path.dirname(__dirname);
const index = JSON.parse(fs.readFileSync(path.join(root,"evidence/alignment_index.json"), "utf8"));
const file = pathToFileURL(path.join(root,"COMPARE_AUDIO_R1.html")).href;
const exceptions = [], network = [];
function insist(test,message) { if (!test) throw new Error(message); }
(async () => {
  const browser = await chromium.launch({executablePath:"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    headless:true, args:["--disable-background-networking","--disable-component-update","--no-first-run","--mute-audio"]});
  try {
    const ctx = await browser.newContext({offline:true, viewport:{width:1440,height:940}});
    const page = await ctx.newPage();
    page.on("pageerror",e=>exceptions.push(e.message));
    page.on("request",r=>{if (/^https?:/.test(r.url())) network.push(r.url());});
    await page.goto(file);
    await page.screenshot({path:path.join(root,"evidence","offline_desktop.png")});
    const results = {};
    for (const k of ["A","B"]) {
      await page.locator('.record-tabs a[data-key="'+k+'"]').click();
      const panel = page.locator('#'+k);
      insist(await panel.isVisible(), k+" 未显示");
      insist(!await page.locator(k==="A"?"#B":"#A").isVisible(), k+" 切换失败");
      insist(await panel.locator("article").count()===index[k].sections.length,k+" 对照段数");
      insist(await panel.locator(".old [data-line]").count()===index[k].old_count,k+" 旧稿条目");
      insist(await panel.locator(".new [data-line]").count()===index[k].new_count,k+" 新稿条目");
      const disclosure=panel.locator(".exact").first();
      await disclosure.locator("summary").click();
      insist(await disclosure.locator(".line").first().isVisible(),k+" 逐句时标未显示");
      const player=panel.locator("audio");
      await page.waitForFunction(k=>Number.isFinite(document.querySelector("#"+k+" audio").duration),k,{timeout:12000});
      const duration=await player.evaluate(p=>{p.muted=true;return p.duration;});
      insist(Math.abs(duration-index[k].duration_s)<.2,k+" 原音时长");
      await panel.locator(".review summary").click();
      const checks=await panel.locator(".review li").count();
      const expected = index[k].sections.reduce((sum,g)=>sum+g.checks.length,0);
      insist(checks===expected && checks>0,k+" 待核项");
      const go=panel.locator(".review li a").last(), target=await go.getAttribute("href");
      await go.click();
      await page.waitForFunction(hash=>location.hash===hash,target);
      insist(await page.locator(target).isVisible(),k+" 待核跳转");
      const button=panel.locator(".seg-top .listen").last();
      const start=Number(await button.getAttribute("data-start"));
      await button.click();
      await page.waitForFunction(({k,start})=>{
        const a=document.querySelector("#"+k+" audio");return !a.paused && a.currentTime>=start-.15 && a.currentTime<start+3;
      },{k,start},{timeout:10000});
      const played=await player.evaluate(a=>{const t=a.currentTime;a.pause();return t;});
      const short=panel.locator(".check .short").last();
      const reviewStart=Number(await short.getAttribute("data-start"));
      await short.click();
      await page.waitForFunction(({k,reviewStart})=>{
        const a=document.querySelector("#"+k+" audio");
        return !a.paused && Math.abs(a.currentTime-reviewStart)<3;
      },{k,reviewStart},{timeout:10000});
      const reviewPlayed=await player.evaluate(a=>{const t=a.currentTime;a.pause();return t;});
      results[k]={source_duration_s:duration,played_from_s:played,review_clip_played_from_s:reviewPlayed,checked_section_count:index[k].sections.length,
         old_rows:index[k].old_count,new_rows:index[k].new_count,review_count:checks};
    }
    await page.setViewportSize({width:390,height:844});
    await page.locator('.record-tabs a[data-key="A"]').click();
    await page.screenshot({path:path.join(root,"evidence","offline_mobile.png")});
    const over=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);
    insist(!over,"窄屏出现横向溢出");
    const nojs=await browser.newContext({javaScriptEnabled:false,offline:true,viewport:{width:1050,height:800}});
    const staticPage=await nojs.newPage(); await staticPage.goto(file);
    const fallback={};
    for (const k of ["A","B"]) {
      fallback[k]=await staticPage.locator("#"+k+" .segment:visible").count();
      insist(fallback[k]===index[k].sections.length,k+" 无脚本正文");
    }
    insist(!network.length,"出现网络资源");
    insist(!exceptions.length,"脚本异常");
    const proof={result:"PASS",verified_at:new Date().toISOString(),browser:browser.version(),
      offline:true, external_http_requests:network, script_errors:exceptions, mobile_overflow:over,
      no_javascript_visible_sections:fallback, recordings:results};
    fs.writeFileSync(path.join(root,"evidence/browser_offline.json"),JSON.stringify(proof,null,2)+"\n");
    console.log(JSON.stringify(proof));
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});

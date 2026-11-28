import { mkdir, writeFile } from "node:fs/promises";
import { startServer } from "./serve.mjs";
import { startChromium } from "./local-chromium.mjs";

const folder = process.argv[2] ?? "evidence/preflight-view";
await mkdir(folder, { recursive: true });
const local = process.argv[3] ? null : await startServer();
const url = process.argv[3] ?? local.url;
let browser;
try {
  browser = await startChromium(process.env.CHROME_PATH ?? "C:/Program Files/Google/Chrome/Application/chrome.exe",
    { software: process.env.K2_SOFTWARE_VIEW === "1", headless: process.env.K2_HEADLESS === "1" });
  console.log("browser", browser.version, browser.gpu, browser.headless);
  const page = await browser.newPage({ width: 540, height: 960 });
  page.pageError = error => console.error(error);
  await page.goto(new URL("/?audit=1", url).href);
  await page.waitForFunction(() => !!document.documentElement.dataset.ready);
  console.log(await page.evaluate(() => ({
    ready: document.documentElement.dataset.ready, error: document.querySelector("#error").textContent,
    renderer: window.implement?.state.view.sample()
  })));
  if (!await page.evaluate(() => !!window.implement)) throw new Error("View did not start");
  for (const t of [0, 16, 24, 36, 48, 60, 72]) {
    if (t) {
      await page.keyboard.down("Space");
      await page.evaluate(n => window.implement.runTicks(n - window.implement.state.sim.tick), t);
    }
    const frame = await page.evaluate(() => window.implement.capture());
    await writeFile(folder + "/tick-" + t + ".png", Buffer.from(frame, "base64"));
    console.log("tick", t, JSON.stringify(await page.evaluate(() => window.implement.state.view.heroPose())));
  }
  await page.keyboard.up("Space");
  await page.close();
} catch (error) {
  const log = (browser?.logs ?? "") + "\n" + error.stack;
  await writeFile(folder + "/launch.log", log, "utf8");
  console.error(log);
  throw error;
} finally {
  try { await browser?.close(); }
  finally { local?.server.close(); }
}

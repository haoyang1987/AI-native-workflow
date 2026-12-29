import { spawn } from "node:child_process";
import { mkdir, readFile, mkdtemp } from "node:fs/promises";
import { join, resolve } from "node:path";
import { setTimeout as delay } from "node:timers/promises";
import { ws as WebSocket } from "playwright-core/lib/utilsBundle";

class DevTools {
  nextId = 0;
  pending = new Map();
  pages = new Map();

  constructor(socket) {
    this.socket = socket;
    socket.addEventListener("message", ({ data }) => {
      const message = JSON.parse(data);
      if (message.id !== undefined) {
        const call = this.pending.get(message.id);
        if (!call) return;
        this.pending.delete(message.id);
        clearTimeout(call.timeout);
        if (message.error) call.reject(new Error(call.method + ": " + message.error.message));
        else call.resolve(message.result);
      } else {
        this.pages.get(message.sessionId)?.onEvent(message);
      }
    });
    socket.addEventListener("close", ({ code, reason }) => {
      for (const call of this.pending.values()) {
        clearTimeout(call.timeout);
        call.reject(new Error(`Chromium connection closed (${code} ${reason}): ${call.method}`));
      }
      this.pending.clear();
    });
  }

  send(method, params = {}, sessionId) {
    if (this.socket.readyState !== WebSocket.OPEN) throw new Error("Chromium is disconnected");
    const id = ++this.nextId;
    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        this.pending.delete(id);
        reject(new Error("Chromium command timed out: " + method));
      }, method === "Runtime.evaluate" ? 180000 : 30000);
      this.pending.set(id, { resolve, reject, method, timeout });
      this.socket.send(JSON.stringify({ id, method, params, sessionId }));
    });
  }
}

class LocalPage {
  constructor(cdp, sessionId, targetId) {
    this.cdp = cdp;
    this.sessionId = sessionId;
    this.targetId = targetId;
    this.keyboard = { down: key => this.key("keyDown", key), up: key => this.key("keyUp", key) };
  }

  send(method, params) { return this.cdp.send(method, params, this.sessionId); }

  onEvent({ method, params }) {
    if (method === "Runtime.exceptionThrown" && this.pageError) {
      this.pageError(params.exceptionDetails.exception?.description ?? params.exceptionDetails.text);
    }
    if (method === "Fetch.requestPaused") {
      this.send("Fetch.fulfillRequest", { requestId: params.requestId, ...this.response })
        .catch(error => { this.interceptionError = error; });
    }
  }

  async replaceResponse(url, contentType, body) {
    this.response = { responseCode: 200, responseHeaders: [{ name: "Content-Type", value: contentType }],
      body: Buffer.from(body).toString("base64") };
    await this.send("Fetch.enable", { patterns: [{ urlPattern: url }] });
  }

  async goto(url) {
    const result = await this.send("Page.navigate", { url });
    if (result.errorText) throw new Error(url + ": " + result.errorText);
  }

  async evaluate(fn, arg) {
    if (this.interceptionError) throw this.interceptionError;
    const result = await this.send("Runtime.evaluate", { expression: `(${fn})(${JSON.stringify(arg)})`,
      awaitPromise: true, returnByValue: true, userGesture: true });
    if (result.exceptionDetails) {
      throw new Error(result.exceptionDetails.exception?.description ?? result.exceptionDetails.text);
    }
    return result.result.value;
  }

  async waitForFunction(fn, { timeout = 30000 } = {}) {
    const deadline = Date.now() + timeout;
    do {
      if (await this.evaluate(fn)) return;
      await delay(40);
    } while (Date.now() < deadline);
    throw new Error("Chromium page condition timed out: " + fn);
  }

  key(type, key) {
    const keys = { ArrowLeft: 37, ArrowUp: 38, ArrowRight: 39, ArrowDown: 40, Space: 32 };
    const virtualKey = keys[key];
    if (!virtualKey) throw new Error("Unsupported verification key: " + key);
    return this.send("Input.dispatchKeyEvent", { type, key: key === "Space" ? " " : key,
      code: key, windowsVirtualKeyCode: virtualKey });
  }

  async screenshot() {
    const { data } = await this.send("Page.captureScreenshot", { format: "png" });
    return Buffer.from(data, "base64");
  }

  async close() {
    this.cdp.pages.delete(this.sessionId);
    await this.cdp.send("Target.closeTarget", { targetId: this.targetId });
  }
}

export async function startChromium(executablePath, { headless = false, software = false } = {}) {
  const profile = await mkdtemp(resolve(".browser-implement-v1_3-"));
  const runtimeTemp = join(profile, "temp");
  await mkdir(runtimeTemp);
  const child = spawn(executablePath, [...(headless ? ["--headless=new"] : []),
    ...(software ? ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] : []),
    "--remote-debugging-port=0", "--remote-debugging-address=127.0.0.1",
    "--user-data-dir=" + profile, "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
    "--disable-default-apps", "--disable-component-update", "--disable-sync", "--no-pings", "--disable-gpu-shader-disk-cache",
    "--no-proxy-server", "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost, EXCLUDE 127.0.0.1",
    "--enable-logging=stderr", "--log-level=1", "about:blank"], {
    windowsHide: headless, stdio: ["ignore", "ignore", "pipe"], env: { ...process.env, TMP: runtimeTemp, TEMP: runtimeTemp }
  });
  let stderr = "", startError;
  child.stderr.setEncoding("utf8").on("data", text => { stderr = (stderr + text).slice(-10000); });
  child.once("error", error => { startError = error; });
  child.once("exit", (code, signal) => {
    if (code || signal) console.error("Chromium exited", code ?? signal, stderr);
  });
  let socket;
  try {
    const deadline = Date.now() + 15000;
    let address;
    while (!address && Date.now() < deadline) {
      if (startError) throw startError;
      if (child.exitCode !== null) break;
      const data = await readFile(join(profile, "DevToolsActivePort"), "utf8").catch(error => {
        if (!["ENOENT", "EBUSY", "EACCES"].includes(error.code)) throw error;
        return "";
      });
      const [port, route] = data.trim().split(/\r?\n/);
      if (/^\d+$/.test(port) && route?.startsWith("/devtools/browser/")) address = "ws://127.0.0.1:" + port + route;
      else await delay(80);
    }
    if (!address) throw new Error("Chromium DevTools did not start. " + stderr);
    socket = new WebSocket(address, { perMessageDeflate: false, handshakeTimeout: 5000 });
    await new Promise((ready, reject) => {
      socket.addEventListener("open", ready, { once: true });
      socket.addEventListener("error", error => reject(new Error("Cannot connect to local Chromium", { cause: error })), { once: true });
    });
    const cdp = new DevTools(socket);
    const { product } = await cdp.send("Browser.getVersion");
    const info = await cdp.send("SystemInfo.getInfo");
    return {
      version: product,
      gpu: info.gpu.auxAttributes.glRenderer,
      headless,
      software,
      get logs() { return stderr; },
      async newPage({ width, height }) {
        const { targetId } = await cdp.send("Target.createTarget", { url: "about:blank" });
        const { sessionId } = await cdp.send("Target.attachToTarget", { targetId, flatten: true });
        const page = new LocalPage(cdp, sessionId, targetId);
        cdp.pages.set(sessionId, page);
        await page.send("Page.enable");
        await page.send("Runtime.enable");
        await page.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: false });
        await page.send("Page.bringToFront");
        return page;
      },
      async close() {
        try {
          if (socket.readyState === WebSocket.OPEN) await cdp.send("Browser.close");
        }
        catch (error) {
          if (socket.readyState === WebSocket.OPEN) throw error;
        }
        finally { socket.close(); }
      }
    };
  } catch (error) {
    socket?.close();
    child.stderr.destroy();
    child.unref();
    throw error;
  }
}

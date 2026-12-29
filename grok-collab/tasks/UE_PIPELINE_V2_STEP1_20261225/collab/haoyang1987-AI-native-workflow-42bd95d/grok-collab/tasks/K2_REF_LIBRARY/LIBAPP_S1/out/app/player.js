/* Only a selected public video ID or recognized media URL is sent to its provider. */
(() => {
  "use strict";

  const mounts = new WeakMap();
  let activeStop = null;
  let sequence = 0;

  function classify(value) {
    let url;
    try {
      const raw = String(value || "").trim();
      url = /^\/(?!\/)/.test(raw) ? new URL(raw, location.href) : new URL(raw);
      if (!["http:", "https:"].includes(url.protocol) || url.username || url.password) {
        throw new Error("unsupported source");
      }
    } catch {
      return {kind: "unavailable", url: "", provider: "", reason: "这条记录缺少可打开的 HTTP(S) 原链接。"};
    }
    const original = url.href;
    const host = url.hostname.toLowerCase();
    const path = url.pathname;
    const page = (provider, reason) => ({kind: "page", provider, url: original, reason});
    if (["www.youtube.com", "youtube.com", "m.youtube.com", "youtu.be", "www.youtube-nocookie.com"].includes(host)) {
      let id = "";
      if (host === "youtu.be") id = path.slice(1);
      else if (path === "/watch") id = url.searchParams.get("v") || "";
      else id = path.match(/^\/(?:embed|shorts)\/([\w-]{11})\/?$/)?.[1] || "";
      if (/^[\w-]{11}$/.test(id)) return {kind: "youtube", provider: "YouTube", id, url: original};
      return page("YouTube", path === "/results"
        ? "原链接是 YouTube 搜索结果页，底稿未指定其中哪一条视频。"
        : "原链接没有可识别的 YouTube 单片 ID。");
    }
    if (["bilibili.com", "www.bilibili.com", "m.bilibili.com"].includes(host)) {
      const id = path.match(/^\/video\/(BV[0-9A-Za-z]{10})\/?$/)?.[1];
      if (!id) return page("哔哩哔哩", "原链接缺少可识别的哔哩哔哩单片 ID。");
      const part = url.searchParams.get("p") || "1";
      return {kind: "bilibili", provider: "哔哩哔哩", id, part: /^[1-9]\d{0,4}$/.test(part) ? part : "1", url: original};
    }
    const stores = {"store.steampowered.com": "Steam", "play.google.com": "Google Play", "apps.apple.com": "App Store"};
    if (Object.hasOwn(stores, host)) {
      return page(stores[host], "原链接是 " + stores[host] + " 商店详情页，底稿未提供独立片源或官方播放器地址。");
    }
    if (host === "www.gamespot.com") return page("GameSpot", "底稿提供了 GameSpot 视频介绍页，未附可核实的官方嵌入地址。");
    if (host === "funplus.com" || host === "www.funplus.com") return page("FunPlus", "原链接是游戏官网，底稿未提供独立片源或官方播放器地址。");
    if (/\.(?:mp4|webm|ogv|mov|m4v)$/i.test(path)) {
      return {kind: "native", provider: "媒体文件", url: original};
    }
    return page(host, "底稿提供的是网页链接，目前没有可核实的媒体直链或官方播放器地址。");
  }

  function neutralLoopback(address = location) {
    return ["http:", "https:"].includes(address.protocol)
      && ["127.0.0.1", "localhost", "[::1]"].includes(address.hostname);
  }

  function safeEmbedContainer() {
    function neutral(address) {
      return (address.protocol === "file:" && !address.hostname) || neutralLoopback(address);
    }
    if (!neutral(location)) return false;
    if (window.parent === window) return true;
    // Cross-origin children can read ancestorOrigins even with no Referer and an opaque sandbox.
    const ancestors = location.ancestorOrigins;
    if (!ancestors?.length) return false;
    return Array.from(ancestors).every((origin) => {
      try { return neutral(new URL(origin)); }
      catch { return false; }
    });
  }

  function previewMode(source) {
    if (source.kind === "native") return "available";
    if (source.kind === "youtube" || source.kind === "bilibili") {
      return safeEmbedContainer() ? "available" : "protected-origin";
    }
    return source.kind;
  }

  function canPreview(url) { return previewMode(classify(url)) === "available"; }

  function makeEmbed(source, observe) {
    if (source.kind === "youtube") {
      const url = new URL("https://www.youtube-nocookie.com/embed/" + source.id);
      url.search = new URLSearchParams({autoplay: "1", controls: "1", playsinline: "1"}).toString();
      if (observe) {
        url.searchParams.set("enablejsapi", "1");
        url.searchParams.set("origin", location.origin);
      }
      return url;
    }
    const url = new URL("https://player.bilibili.com/player.html");
    url.search = new URLSearchParams({bvid: source.id, p: source.part, autoplay: "1"}).toString();
    return url;
  }

  function el(tag, className, label) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (label) element.textContent = label;
    return element;
  }

  function button(className, label) {
    const element = el("button", className, label);
    element.type = "button";
    return element;
  }

  const youtubeErrors = {
    2: "YouTube 返回 2，播放器认为视频参数无效。",
    5: "YouTube 返回 5，这个浏览器的 HTML5 播放器未能播放该片。",
    100: "YouTube 返回 100，视频可能已移除或设为私密。",
    101: "YouTube 返回 101，片主限制了站外嵌入。",
    150: "YouTube 返回 150，片主限制了站外嵌入。",
    153: "YouTube 返回 153，平台未能确认嵌入客户端身份或来源。"
  };
  const mediaErrors = {
    1: "浏览器中止了这次媒体请求。",
    2: "浏览器报告媒体网络错误，请检查连通性或打开原链接。",
    3: "浏览器未能解码收到的媒体。",
    4: "媒体地址或格式无法由浏览器识别，请打开原链接核对。"
  };

  function mount(host, item, options = {}) {
    mounts.get(host)?.();
    const source = classify(item?.url);
    const title = String(item?.title || "参考视频");
    const mode = previewMode(source);
    const root = el("section", "k2p");
    root.setAttribute("aria-label", title + "，页内预览");
    root.dataset.provider = source.kind;
    const stage = el("div", "k2p-stage");
    const bar = el("div", "k2p-bar");
    const status = el("p", "k2p-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");
    const actions = el("div", "k2p-actions");
    const retry = button("k2p-control", "重新加载");
    const resize = button("k2p-control", "放大");
    resize.setAttribute("aria-pressed", "false");
    retry.hidden = true;
    resize.hidden = true;
    actions.append(retry, resize);
    if (source.url) {
      const link = el("a", "k2p-link", "打开原链接 ↗");
      link.href = source.url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.referrerPolicy = "no-referrer";
      actions.append(link);
    }
    bar.append(status, actions);
    root.append(stage, bar);
    host.replaceChildren(root);

    let cancelAttempt = null;
    const lifetime = new AbortController();

    function report(state, message) {
      root.dataset.state = state;
      if (status.textContent !== message) status.textContent = message;
    }

    function clearAttempt() {
      cancelAttempt?.();
      cancelAttempt = null;
      if (activeStop === idle) activeStop = null;
    }

    function idle() {
      clearAttempt();
      retry.hidden = true;
      resize.hidden = true;
      const content = el("div", "k2p-intro");
      if (mode === "available") {
        const open = button("k2p-start", "播放预览");
        open.setAttribute("aria-label", "页内播放 " + title);
        open.addEventListener("click", start);
        content.append(open);
        report("idle", source.provider + " · 点击后加载");
      } else if (mode === "protected-origin") {
        content.append(el("span", "k2p-placeholder-title", "通过原链接观看"));
        report("protected-origin", "第三方播放器可读取当前入口的主机名。在本机文件或回环地址打开本库可页内预览，也可直接打开原链接。");
      } else {
        content.append(el("span", "k2p-placeholder-title", source.url ? "仅可查看原网页" : "缺少来源链接"));
        report(source.kind, source.reason);
      }
      stage.replaceChildren(content);
    }

    function start() {
      if (mode !== "available") return;
      if (activeStop && activeStop !== idle) activeStop();
      clearAttempt();
      activeStop = idle;
      const controller = new AbortController();
      const events = {signal: controller.signal};
      const deadline = Date.now() + 12000;
      let timeout = 0;
      let handshake = 0;
      let media;
      let playerReady = false;
      const track = (target, name, handler) => target.addEventListener(name, handler, events);
      function fail(message) {
        clearTimeout(timeout);
        clearInterval(handshake);
        report("error", message);
      }
      cancelAttempt = () => {
        controller.abort();
        clearTimeout(timeout);
        clearInterval(handshake);
        if (media?.tagName === "VIDEO") {
          media.pause();
          media.removeAttribute("src");
          media.load();
        }
        media?.remove();
      };
      retry.hidden = false;
      resize.hidden = false;
      report("loading", "正在请求 " + source.provider + "，可在画面内播放或暂停。");
      timeout = setTimeout(() => {
        if (root.dataset.state === "loading") {
          if (navigator.onLine === false) {
            report("error", "浏览器当前处于离线状态。联网后可重新加载或打开原链接。");
          } else if (source.kind === "native") {
            report("unconfirmed", "浏览器尚未开始播放。可点画面内播放，或打开原链接核对媒体访问情况。");
          } else {
            report("unconfirmed", "跨站播放器未返回播放状态。若画面无法播放，可打开原链接检查网络、登录或嵌入限制。");
          }
        }
        clearInterval(handshake);
      }, 12000);

      if (source.kind === "native") {
        media = el("video", "k2p-media");
        media.controls = true;
        media.playsInline = true;
        media.preload = "none";
        media.setAttribute("aria-label", title);
        track(media, "playing", () => {
          clearTimeout(timeout);
          report("playing", "正在播放，可在画面内暂停。");
        });
        track(media, "pause", () => {
          if (!media.ended && !media.error) report("paused", "已暂停");
        });
        track(media, "ended", () => report("ended", "播放结束"));
        track(media, "error", () => fail(mediaErrors[media.error?.code] || "浏览器未能加载媒体，错误原因未返回。"));
        stage.replaceChildren(media);
        media.src = source.url;
        media.play().catch((error) => {
          if (controller.signal.aborted || media.error) return;
          if (error.name === "NotAllowedError") report("ready", "浏览器要求手动开始，请点画面内播放。");
          else fail("浏览器未能开始播放，请打开原链接核对。");
        });
        return;
      }

      // File and private hosts never send their origin, internal path or card title to a provider.
      const loopback = neutralLoopback();
      const observe = source.kind === "youtube" && loopback;
      const url = makeEmbed(source, observe);
      media = el("iframe", "k2p-media");
      media.id = "public-clip-" + (++sequence);
      media.title = source.provider + " 播放器";
      media.referrerPolicy = loopback ? "origin" : "no-referrer";
      media.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
      media.allowFullscreen = true;
      media.setAttribute("sandbox", "allow-scripts allow-same-origin allow-presentation");
      track(media, "error", () => fail(navigator.onLine === false
        ? "浏览器当前处于离线状态。联网后可重新加载或打开原链接。"
        : "浏览器报告官方播放器加载失败，请检查网络或打开原链接。"));

      if (observe) {
        const send = (data) => media.contentWindow?.postMessage(
          JSON.stringify({...data, id: media.id, channel: "widget"}), url.origin
        );
        const listen = () => {
          if (Date.now() >= deadline) clearInterval(handshake);
          else send({event: "listening"});
        };
        track(media, "load", () => {
          if (playerReady || Date.now() >= deadline) return;
          clearInterval(handshake);
          handshake = setInterval(listen, 600);
          listen();
        });
        track(window, "message", (event) => {
          if (event.source !== media.contentWindow || event.origin !== url.origin) return;
          let data;
          try { data = typeof event.data === "string" ? JSON.parse(event.data) : event.data; }
          catch { return; }
          if (!data || typeof data !== "object") return;
          if (data.event === "onReady") {
            playerReady = true;
            clearInterval(handshake);
            for (const name of ["onStateChange", "onError"]) send({event: "command", func: "addEventListener", args: [name]});
            if (["loading", "unconfirmed"].includes(root.dataset.state)) report("ready", "播放器已就绪，可在画面内播放或暂停。");
          } else if (data.event === "onError") {
            fail(youtubeErrors[data.info] || "YouTube 报告播放失败，未返回可识别的原因。");
          } else {
            const state = data.event === "onStateChange" ? data.info
              : ["infoDelivery", "initialDelivery"].includes(data.event) ? data.info?.playerState : null;
            if (state === 1) {
              clearTimeout(timeout);
              report("playing", "正在播放，可在画面内暂停。");
            } else if (state === 2) report("paused", "已暂停");
            else if (state === 0) report("ended", "播放结束");
          }
        });
      }
      // A cross-origin iframe also fires load for some network and permission errors.
      // Its load event alone never changes the UI to ready or playing.
      media.src = url.href;
      stage.replaceChildren(media);
    }

    function syncSize() {
      const expanded = document.fullscreenElement === root || root.classList.contains("k2p-theater");
      resize.textContent = expanded ? "还原" : "放大";
      resize.setAttribute("aria-pressed", String(expanded));
    }
    async function toggleSize() {
      if (document.fullscreenElement === root) {
        try { await document.exitFullscreen(); } catch { /* Browser may have handled Escape. */ }
      } else if (root.classList.contains("k2p-theater")) {
        root.classList.remove("k2p-theater");
      } else {
        try {
          if (!root.requestFullscreen) throw new Error("fullscreen unavailable");
          await root.requestFullscreen();
        } catch {
          if (!lifetime.signal.aborted) root.classList.add("k2p-theater");
        }
      }
      syncSize();
    }
    retry.addEventListener("click", start, {signal: lifetime.signal});
    resize.addEventListener("click", toggleSize, {signal: lifetime.signal});
    document.addEventListener("fullscreenchange", syncSize, {signal: lifetime.signal});
    root.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && root.classList.contains("k2p-theater")) {
        event.preventDefault();
        event.stopPropagation();
        root.classList.remove("k2p-theater");
        syncSize();
        resize.focus();
      }
    }, {signal: lifetime.signal});
    function destroy() {
      if (lifetime.signal.aborted) return;
      clearAttempt();
      lifetime.abort();
      root.remove();
      mounts.delete(host);
    }
    mounts.set(host, destroy);
    idle();
    if (options.start === true && mode === "available") start();
    return destroy;
  }

  window.K2Player = Object.freeze({classify, canPreview, mount});
})();
